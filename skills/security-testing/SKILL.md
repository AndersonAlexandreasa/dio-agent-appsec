---
name: security-testing
description: Use quando o estudante quiser testar se uma correção de segurança funcionou, validar a mitigação de uma vulnerabilidade (como SQL Injection) ou planejar testes defensivos em ambiente de laboratório local.
---

# Skill: Testes de Segurança em Laboratório

Ajuda o estudante a validar, de forma segura e reproduzível, se uma vulnerabilidade corrigida foi realmente mitigada em código ou ambiente de laboratório próprio.

## Quando usar

- O estudante corrigiu uma vulnerabilidade (como SQL Injection com consulta parametrizada) e quer confirmar se a falha foi eliminada.
- O estudante precisa estruturar casos de teste de segurança antes de considerar uma alteração pronta (boas práticas de DevSecOps).

## Regras de segurança para testes

1. **Somente laboratório local:** execute ou oriente testes apenas contra aplicações locais (`127.0.0.1` / `localhost`), containers ou VMs de estudo do próprio estudante.
2. **Sem dados reais:** use exclusivamente bancos e credenciais fictícias de laboratório.
3. **Sem payloads destrutivos:** use entradas inofensivas de prova conceitual apenas para verificar se o sistema trata caracteres especiais como dado literal.

## Processo

### 1. Confirme o escopo e o estado do código

Antes de validar:
- Confirme qual arquivo/rota foi alterado (ex.: `/login` e `/` em `app.py`).
- Leia o código atualizado para checar estaticamente se a causa raiz foi removida em **todos** os pontos afetados (não apenas em uma rota).

### 2. Monte os casos de teste de validação

Defina sempre três verificações mínimas para a falha corrigida:

1. **Teste funcional (caso positivo):** uma entrada legítima (ex.: usuário e senha válidos de teste, ou busca comum) deve continuar funcionando normalmente.
2. **Teste de mitigação (caso negativo controlado):** uma entrada contendo metacaracteres típicos da falha (ex.: aspas simples `'` ou padrão booleano em laboratório local) deve ser tratada como **texto literal** pelo mecanismo seguro (ex.: `cursor.execute(..., (param,))`), resultando em rejeição de login ou busca vazia, nunca em bypass ou erro de sintaxe SQL.
3. **Teste de defesa em profundidade (resiliência):** confirme se erros internos do banco não vazam detalhes técnicos na resposta ao usuário e se controles complementares (como remoção de credenciais fixas ou hash de senha) foram considerados.

### 3. Execute ou conduza a verificação

- Se o harness tiver acesso ao código local de laboratório, faça a **nova varredura estática** no arquivo alterado e, quando aplicável no ambiente local do estudante, oriente ou valide com teste unitário/cliente de teste local (ex.: `app.test_client()` do Flask) sem expor o serviço externamente.
- Se não for possível rodar o teste diretamente, entregue o roteiro passo a passo para o estudante executar no próprio laboratório e trazer o resultado observado.

### 4. Emita o parecer de validação (Antes x Depois)

Apresente o resultado de forma objetiva e comparável:

- **Alvo revisado:** arquivo e rotas verificadas.
- **Status da mitigação:** Mitigada | Parcialmente Mitigada | Pendente (especificar se alguma rota ou ponto secundário ainda estiver vulnerável).
- **Evidência:** o que mudou no código e o comportamento observado nos casos positivo e negativo.
- **Pendências recomendadas (se houver):** melhorias extras de endurecimento fora da correção principal.

## Lembre-se

- Corrigir uma rota e esquecer outra no mesmo arquivo mantém a aplicação vulnerável: valide o arquivo inteiro.
- Confirme com o estudante o que ele aprendeu sobre a diferença entre validar entrada e parametrizar a consulta.
