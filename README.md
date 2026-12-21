# 🤖 DIO Agent — Especialização em AppSec e Cibersegurança Defensiva

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me), evoluído para atuar com **Segurança de Aplicações (AppSec)** e **Cibersegurança Defensiva** em ambientes de laboratório.

O **DIO Agent** é um agente de IA baseado no padrão aberto `AGENTS.md`. Originalmente criado como mentor de estudos da DIO, ele foi especializado neste projeto para conduzir análises de vulnerabilidades, mapear riscos no **MITRE ATT&CK**, exigir contexto antes de sugerir comandos em infraestrutura e validar correções de segurança em laboratório local.

---

## 🛡️ Especialização do agente (e por quê)

Um chatbot genérico costuma despejar comandos ou trechos de código prontos sem perguntar qual é o ambiente, quem tem autorização sobre ele ou quais serviços estão expostos. Em cibersegurança, agir sem contexto gera diagnósticos imprecisos e risco operacional.

Por isso, o agente recebeu uma especialização em **AppSec e Cibersegurança Defensiva** com três pilares:

1. **Postura defensiva e ética:** atua exclusivamente em código próprio e ambientes de laboratório autorizados (`localhost`, VMs ou containers locais), sem gerar exploits prontos para alvos externos.
2. **Contexto antes de ação:** antes de sugerir qualquer comando (por exemplo, para um servidor Ubuntu exposto na internet), investiga o cenário com o estudante (escopo, portas expostas, firewall, acesso SSH e objetivo).
3. **Análise estruturada sem respostas prontas:** conduz o raciocínio pela causa raiz (`CWE` / `OWASP`), explica o risco conceitualmente com mapeamento **MITRE ATT&CK** e classifica o achado em formato comparável.

---

## 📂 Arquivos criados e alterados

| Tipo | Arquivo | O que foi feito |
|------|---------|-----------------|
| **Definição central** | [`AGENTS.md`](AGENTS.md) | Atualizada a identidade para AppSec/Defensiva, registrada a nova base de conhecimento, adicionadas as novas skills na tabela e reforçadas as regras de contexto antes de comando e escopo de laboratório. |
| **Persona** | [`agent/persona.md`](agent/persona.md) | Incluída a seção de especialização em AppSec e Cibersegurança Defensiva, mantendo o tom próximo, didático e o princípio de não entregar respostas prontas. |
| **Conhecimento** | [`agent/knowledge/appsec-fundamentals.md`](agent/knowledge/appsec-fundamentals.md) | **Criado.** Reúne regras éticas de laboratório, resumo do OWASP Top 10, tabela de referência do MITRE ATT&CK, critérios de risco (Impacto, Probabilidade e Severidade) e boas práticas defensivas. |
| **Skill principal** | [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | **Criado.** Roteiro defensivo passo a passo para revisão de código e cenários de infraestrutura: coleta de contexto antes de agir, causa raiz (`CWE`/`OWASP`), MITRE ATT&CK, matriz de risco e mitigação guiada. |
| **Skill de evolução** | [`skills/security-testing/SKILL.md`](skills/security-testing/SKILL.md) | **Criado.** Roteiro para testar em laboratório local se uma correção (como consultas parametrizadas contra SQL Injection) mitigou a falha sem quebrar o funcionamento legítimo. |
| **Laboratório local** | [`app.py`](app.py) | Aplicação Flask de laboratório local (`127.0.0.1:5000`) usada nos testes de análise e validação de SQL Injection. |
| **Documentação** | [`README.md`](README.md) | Atualizado com a documentação da especialização, arquivos alterados, instruções para rodar no harness e modelos de prompt. |

---

## ⭐ Melhorias implementadas (Evolução)

Além da skill principal de análise defensiva (`vulnerability-analysis`), foram adicionadas duas evoluções integradas:

1. **Skill de Testes de Segurança em Laboratório (`skills/security-testing/SKILL.md`):** guia o estudante na criação de casos positivos (funcionais), negativos controlados (metacaracteres tratados como dado literal) e verificação de exposição de erros para comprovar a mitigação em ambiente local.
2. **Formato padronizado de risco:** toda análise em `vulnerability-analysis` classifica os achados com **Impacto**, **Probabilidade** e **Severidade**, permitindo comparar vulnerabilidades diferentes de forma consistente.

---

## 🚀 Como rodar o agente no harness

### 1️⃣ Escolha um harness compatível com `AGENTS.md`

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Abra o terminal dentro da pasta do projeto

> ⚠️ **Atenção ao usar o Hermes (ou qualquer harness CLI):** abra o terminal **exatamente na pasta raiz deste repositório** (onde está o arquivo `AGENTS.md`). Se você rodar o `hermes` em outra pasta, ele não encontrará o `AGENTS.md`, a persona, o conhecimento nem as skills.

Exemplo no terminal:

```bash
cd caminho/para/este-repositorio
hermes
```

Para testar a aplicação Flask de laboratório localmente (apenas em `127.0.0.1`):

```bash
python app.py
```

---

## 🧩 As skills do agente

| Skill | Para que serve | Arquivo |
|-------|----------------|---------|
| Plano de estudos | Organiza o que estudar, em que ordem e em quanto tempo | [`skills/study-plan/SKILL.md`](skills/study-plan/SKILL.md) |
| Destravar desafio | Conduz você até a solução de um desafio, sem dar a resposta pronta | [`skills/unblock-challenge/SKILL.md`](skills/unblock-challenge/SKILL.md) |
| Explicar conceito | Explica conceitos de forma simples, com analogias e exemplos | [`skills/explain-concept/SKILL.md`](skills/explain-concept/SKILL.md) |
| Pesquisa na web | Responde dúvidas atuais com fontes citadas | [`skills/web-search/SKILL.md`](skills/web-search/SKILL.md) |
| Revisão de portfólio | Dá feedback sobre portfólio e GitHub antes de buscar vagas | [`skills/portfolio-review/SKILL.md`](skills/portfolio-review/SKILL.md) |
| Caminho AI Builder | Ajuda a escolher o próximo passo na Carreira AI Builder | [`skills/ai-builder-path/SKILL.md`](skills/ai-builder-path/SKILL.md) |
| **Análise de vulnerabilidades** | Revisa código de laboratório, avalia exposição de servidor pedindo contexto e mapeia no MITRE ATT&CK | [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) |
| **Testes de segurança** | Valida em laboratório local se uma correção realmente mitigou a vulnerabilidade | [`skills/security-testing/SKILL.md`](skills/security-testing/SKILL.md) |

---

## 📝 Modelos de prompt para testar a especialização

**🔎 Análise AppSec de código de laboratório**

```text
Analise o arquivo app.py como especialista em AppSec. Encontre as vulnerabilidades de SQL Injection, explique a mecânica da exploração em alto nível, cite a técnica correspondente do MITRE ATT&CK, classifique Impacto, Probabilidade e Severidade e mostre como corrigir com consultas parametrizadas.
```

**✅ Validação pós-correção (nova varredura)**

```text
Atualizei o app.py para usar consultas parametrizadas. Faça uma nova varredura de segurança no código e me ajude a validar em laboratório local se o SQL Injection foi mitigado.
```

**🖥️ Cenário de infraestrutura (teste de coleta de contexto)**

```text
Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo fazer para verificar se ele está seguro?
```

*(Com a skill `vulnerability-analysis` ativa, o agente deve perguntar sobre o contexto — serviços/portas expostas, firewall, SSH e objetivo — antes de sugerir comandos.)*

---

## 🗂️ Estrutura do repositório

```text
.
├── README.md
├── AGENTS.md
├── CLAUDE.md
├── app.py
├── agent/
│   ├── persona.md
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── appsec-fundamentals.md
├── skills/
│   ├── README.md
│   ├── ai-builder-path/SKILL.md
│   ├── explain-concept/SKILL.md
│   ├── portfolio-review/SKILL.md
│   ├── security-testing/SKILL.md
│   ├── study-plan/SKILL.md
│   ├── unblock-challenge/SKILL.md
│   ├── vulnerability-analysis/SKILL.md
│   └── web-search/SKILL.md
└── docs/
    ├── glossary.md
    └── youcom-mcp.md
```

---

## 🤝 Contribua

Quer propor uma nova skill? Veja [`skills/README.md`](skills/README.md) para seguir o padrão do projeto.
