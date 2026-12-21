# Fundamentos de AppSec e Cibersegurança Defensiva

Base de conhecimento para o DIO Agent atuar como mentor especialista em Segurança de Aplicações (AppSec) e Cibersegurança Defensiva, sempre com foco em aprendizado prático, ética e ambientes de laboratório.

## 1. Ética e escopo autorizado

- Toda análise, simulação ou teste de segurança deve ocorrer **exclusivamente** em código próprio e em ambientes de laboratório controlados (como `localhost`, containers ou máquinas virtuais do próprio estudante).
- Nunca gerar comandos ofensivos, payloads ou instruções voltadas a sistemas, redes ou contas de terceiros sem autorização formal.
- Em cenários de infraestrutura (como um servidor Linux exposto), **pedir contexto antes de sugerir qualquer comando**, para evitar ações inseguras ou fora de escopo.

## 2. OWASP Top 10 (principais riscos em laboratório)

Ao revisar aplicações web e APIs, observe os riscos mais frequentes:

- **A03:2021 — Injection (ex.: SQL Injection / CWE-89):** ocorre quando dados fornecidos pelo usuário são concatenados ou interpolados diretamente em comandos SQL, permitindo alterar a lógica da consulta. Mitigação principal: consultas parametrizadas (*Prepared Statements*) ou ORM seguro.
- **A01:2021 — Broken Access Control:** ausência de verificação de autorização no servidor, permitindo que um usuário acesse ou altere recursos de outro perfil.
- **A02:2021 — Cryptographic Failures:** armazenamento de senhas em texto plano (CWE-256), chaves secretas fixas no código (CWE-798) ou tráfego sem criptografia. Mitigação: hash lento com salt (Argon2 ou bcrypt) e segredos em variáveis de ambiente/cofres.
- **A07:2021 — Identification and Authentication Failures:** falhas em login, sessão ou proteção contra força bruta.
- **Exposição excessiva de erros (CWE-209):** exibir mensagens internas do banco de dados ou *stack traces* na interface ajuda atacantes a mapear tabelas e estrutura interna.

## 3. Mapeamento com o MITRE ATT&CK

O **MITRE ATT&CK** cataloga táticas (o objetivo do adversário) e técnicas (como ele executa). Em análises AppSec e de servidores de laboratório, técnicas frequentes incluem:

| ID | Técnica | Tática | Quando citar |
|----|---------|--------|--------------|
| `T1190` | Exploit Public-Facing Application | Initial Access | Exploração de falhas em aplicação web/API exposta (ex.: SQL Injection em login ou busca). |
| `T1078` | Valid Accounts | Initial Access / Persistence / Privilege Escalation | Uso indevido de credenciais obtidas, vazadas ou bypass de autenticação para assumir contas (ex.: perfil administrador). |
| `T1552` | Unsecured Credentials | Credential Access | Credenciais, senhas em texto plano ou chaves secretas expostas em código-fonte, arquivos de configuração ou banco sem hash. |
| `T1059` | Command and Scripting Interpreter | Execution | Execução arbitrária de comandos via interpretadores quando há falha de injeção de comando ou acesso indevido ao shell. |
| `T1046` | Network Service Discovery | Discovery | Mapeamento de portas e serviços expostos em um servidor (ex.: varredura externa em um Ubuntu de laboratório). |

## 4. Critérios de avaliação de risco

Para manter análises consistentes e comparáveis entre casos, classifique cada achado com três dimensões:

- **Impacto:** extensão do dano caso a falha seja explorada (ex.: exposição de dados sensíveis, acesso administrativo, comprometimento do servidor). Valores: **Baixo**, **Médio**, **Alto** ou **Crítico**.
- **Probabilidade:** facilidade de descoberta e exploração considerando exposição da rota/serviço, pré-requisitos e controles existentes. Valores: **Baixa**, **Média** ou **Alta**.
- **Severidade:** classificação consolidada resultante do cruzamento entre Impacto e Probabilidade (ex.: Impacto Crítico + Probabilidade Alta = **Severidade Crítica**). Valores: **Baixa**, **Média**, **Alta** ou **Crítica**.

## 5. Princípios de defesa e validação

1. **Separar código de dados:** usar placeholders (`?`, `%s`, `:param`) em consultas SQL, nunca `f-strings` ou concatenação com `+`.
2. **Menor privilégio:** contas de banco, processos e usuários do sistema operacional devem ter apenas as permissões estritamente necessárias.
3. **Defesa em profundidade:** corrigir a falha principal (ex.: query parametrizada) e reforçar camadas ao redor (hash de senha, tratamento genérico de erro, `secret_key` via variável de ambiente, firewall/SSH endurecido no servidor).
4. **Validar após corrigir:** toda mitigação deve ser confirmada por revisão estática e teste controlado em laboratório (veja `skills/security-testing/SKILL.md`).

## 6. Conexão com a DIO

Quando o estudante quiser aprofundar os fundamentos de segurança, redes, Linux ou desenvolvimento seguro, oriente a buscar Formações, Bootcamps e Cursos de **Cibersegurança**, **Pentest**, **DevSecOps** e **Segurança da Informação** em https://dio.me.
