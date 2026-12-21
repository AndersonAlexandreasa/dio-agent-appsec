"""
Aplicação Flask de laboratório com consultas SQL parametrizadas (mitigação de SQLi).
Uso exclusivamente educacional em ambiente de laboratório local.
"""

from pathlib import Path
import sqlite3

from flask import Flask, redirect, render_template_string, request, session, url_for

app = Flask(__name__)
app.secret_key = "chave-de-laboratorio-sqli-apenas-local"

DB_PATH = Path(__file__).resolve().parent / "lab_sqli.db"

BASE_TEMPLATE = """
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Lab SQL Injection - Desafio 3</title>
    <style>
        body { font-family: system-ui, -apple-system, sans-serif; max-width: 860px; margin: 2rem auto; padding: 0 1rem; background: #0f172a; color: #e2e8f0; }
        .banner { background: #7f1d1d; border: 1px solid #ef4444; padding: 0.75rem 1rem; border-radius: 8px; margin-bottom: 1.5rem; font-size: 0.9rem; }
        .card { background: #1e293b; border: 1px solid #334155; border-radius: 10px; padding: 1.25rem; margin-bottom: 1.5rem; }
        h1, h2 { margin-top: 0; color: #38bdf8; }
        label { display: block; margin: 0.5rem 0 0.25rem; font-weight: 600; }
        input[type="text"], input[type="password"] { width: 100%; box-sizing: border-box; padding: 0.55rem; border-radius: 6px; border: 1px solid #475569; background: #0f172a; color: #f8fafc; }
        button { margin-top: 0.9rem; padding: 0.6rem 1.1rem; border: none; border-radius: 6px; background: #0284c7; color: #fff; font-weight: 600; cursor: pointer; }
        button:hover { background: #0369a1; }
        .query-box { background: #020617; border-left: 4px solid #f59e0b; padding: 0.75rem; font-family: monospace; overflow-x: auto; margin-top: 1rem; font-size: 0.9rem; }
        .error { background: #450a0a; border: 1px solid #dc2626; padding: 0.75rem; border-radius: 6px; margin-top: 1rem; color: #fecaca; }
        .success { background: #052e16; border: 1px solid #16a34a; padding: 0.75rem; border-radius: 6px; margin-top: 1rem; color: #bbf7d0; }
        table { width: 100%; border-collapse: collapse; margin-top: 1rem; }
        th, td { border: 1px solid #334155; padding: 0.55rem; text-align: left; }
        th { background: #0f172a; color: #38bdf8; }
        nav { display: flex; gap: 1rem; margin-bottom: 1.25rem; }
        nav a { color: #38bdf8; text-decoration: none; font-weight: 600; }
        nav a:hover { text-decoration: underline; }
    </style>
</head>
<body>
    <div class="banner">
        <strong>Ambiente de Laboratório (Corrigido):</strong> Aplicação protegida com consultas parametrizadas contra SQL Injection. Execute apenas localmente para fins de estudo.
    </div>

    <nav>
        <a href="{{ url_for('index') }}">Início / Busca</a>
        <a href="{{ url_for('login') }}">Login</a>
        {% if session.get('user') %}
            <a href="{{ url_for('logout') }}">Sair ({{ session['user']['username'] }})</a>
        {% endif %}
    </nav>

    {% block content %}{% endblock %}
</body>
</html>
"""

INDEX_BODY = """
    <div class="card">
        <h1>Catálogo de Produtos (Busca Parametrizada)</h1>
        <form method="GET" action="{{ url_for('index') }}">
            <label for="q">Buscar produto por nome:</label>
            <input type="text" id="q" name="q" value="{{ search_term }}" placeholder="Ex: Notebook">
            <button type="submit">Buscar</button>
        </form>

        {% if executed_query %}
            <div class="query-box">
                <strong>SQL executado:</strong><br>{{ executed_query }}
            </div>
        {% endif %}

        {% if error %}
            <div class="error"><strong>Erro SQL:</strong> {{ error }}</div>
        {% endif %}

        <table>
            <thead>
                <tr>
                    <th>ID</th>
                    <th>Nome</th>
                    <th>Categoria</th>
                    <th>Preço (R$)</th>
                </tr>
            </thead>
            <tbody>
                {% for row in products %}
                    <tr>
                        <td>{{ row[0] }}</td>
                        <td>{{ row[1] }}</td>
                        <td>{{ row[2] }}</td>
                        <td>{{ row[3] }}</td>
                    </tr>
                {% else %}
                    <tr><td colspan="4">Nenhum resultado encontrado.</td></tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
"""

LOGIN_BODY = """
    <div class="card">
        <h1>Autenticação (Login Parametrizado)</h1>
        {% if session.get('user') %}
            <div class="success">
                Autenticado como <strong>{{ session['user']['username'] }}</strong>
                (perfil: <code>{{ session['user']['role'] }}</code>)<br>
                Nota secreta: <code>{{ session['user']['secret_note'] }}</code>
            </div>
        {% endif %}

        <form method="POST" action="{{ url_for('login') }}">
            <label for="username">Usuário:</label>
            <input type="text" id="username" name="username" required>
            <label for="password">Senha:</label>
            <input type="password" id="password" name="password">
            <button type="submit">Entrar</button>
        </form>

        {% if executed_query %}
            <div class="query-box">
                <strong>SQL executado:</strong><br>{{ executed_query }}
            </div>
        {% endif %}

        {% if error %}
            <div class="error">{{ error }}</div>
        {% endif %}
    </div>
"""


def get_db_connection() -> sqlite3.Connection:
    """Abre uma conexão com o banco SQLite do laboratório."""
    return sqlite3.connect(DB_PATH)


def init_db() -> None:
    """Cria e popula as tabelas iniciais caso ainda não existam."""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                role TEXT NOT NULL,
                secret_note TEXT NOT NULL
            )
            """
        )
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                category TEXT NOT NULL,
                price REAL NOT NULL
            )
            """
        )

        cursor.execute("SELECT COUNT(*) FROM users")
        if cursor.fetchone()[0] == 0:
            cursor.executemany(
                "INSERT INTO users (username, password, role, secret_note) VALUES (?, ?, ?, ?)",
                [
                    ("admin", "S3nh@SuperForte!2026", "administrador", "FLAG{sqli_admin_bypass_ok}"),
                    ("alice", "alice123", "usuario", "Anotacao pessoal da Alice"),
                    ("bob", "bob456", "usuario", "Anotacao pessoal do Bob"),
                ],
            )

        cursor.execute("SELECT COUNT(*) FROM products")
        if cursor.fetchone()[0] == 0:
            cursor.executemany(
                "INSERT INTO products (name, category, price) VALUES (?, ?, ?)",
                [
                    ("Notebook Pro", "Informática", 5499.90),
                    ("Teclado Mecânico", "Periféricos", 349.00),
                    ("Mouse Óptico", "Periféricos", 129.50),
                    ("Monitor 27 Polegadas", "Monitores", 1899.00),
                ],
            )
        conn.commit()


def render_page(body_template: str, **context) -> str:
    """Renderiza uma página estendendo o layout base em string."""
    full_template = BASE_TEMPLATE.replace("{% block content %}{% endblock %}", body_template)
    return render_template_string(full_template, **context)


@app.route("/", methods=["GET"])
def index():
    """Página inicial com busca de produtos protegida por consulta parametrizada."""
    search_term = request.args.get("q", "")
    products = []
    error = None

    query = "SELECT id, name, category, price FROM products WHERE name LIKE ?"
    search_pattern = f"%{search_term}%"

    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query, (search_pattern,))
            products = cursor.fetchall()
    except sqlite3.Error:
        error = "Não foi possível concluir a busca no momento."

    return render_page(
        INDEX_BODY,
        search_term=search_term,
        products=products,
        executed_query=query,
        error=error,
    )


@app.route("/login", methods=["GET", "POST"])
def login():
    """Página de login protegida contra SQL Injection com consulta parametrizada."""
    executed_query = None
    error = None

    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        executed_query = (
            "SELECT id, username, role, secret_note FROM users "
            "WHERE username = ? AND password = ?"
        )

        try:
            with get_db_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(executed_query, (username, password))
                row = cursor.fetchone()

            if row:
                session["user"] = {
                    "id": row[0],
                    "username": row[1],
                    "role": row[2],
                    "secret_note": row[3],
                }
            else:
                error = "Usuário ou senha inválidos."
        except sqlite3.Error:
            error = "Erro interno ao processar autenticação."

    return render_page(
        LOGIN_BODY,
        executed_query=executed_query,
        error=error,
    )


@app.route("/logout", methods=["GET"])
def logout():
    """Encerra a sessão atual."""
    session.pop("user", None)
    return redirect(url_for("login"))


if __name__ == "__main__":
    init_db()
    # Escuta apenas em localhost (127.0.0.1) por segurança do laboratório.
    app.run(host="127.0.0.1", port=5000, debug=False)
