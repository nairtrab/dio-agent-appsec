# Entrega do Projeto — DIO Agent (AppSec e Segurança Defensiva)

Esta pasta reúne todo o material pronto para entrega do projeto:

## 📁 Estrutura

- `dio-agent-main/`: repositório completo e organizado do projeto:
  - `AGENTS.md`: definição do agente, base de conhecimento e regras obrigatórias de segurança.
  - `agent/persona.md`: personalidade do mentor com especialização em segurança defensiva.
  - `agent/knowledge/defensive-security.md`: base de conhecimento em tríade CIA, CWE/CVE/MITRE ATT&CK, AppSec e hardening de laboratório.
  - `skills/vulnerability-analysis/SKILL.md`: skill passo a passo para análise defensiva sem respostas prontas.
  - `agent/app.py`: código de autenticação corrigido contra SQL Injection (consulta parametrizada, validação de entrada e PBKDF2 + salt).
  - `README.md`: documentação atualizada com a nova skill, resumo da extensão de segurança e **novo modelo de prompt** (melhoria escolhida).
- `prints/`: evidências dos testes realizados no Hermes:
  - `01-analise-vulnerabilidade-app-py.jpg`: análise inicial do `app.py` (identificação de SQL Injection, `CWE-89`, `MITRE ATT&CK T1190` e reescrita segura).
  - `02-validacao-correcao-sql-injection.jpg`: nova varredura confirmando a mitigação com consulta parametrizada.
  - `03-teste-contexto-servidor-ubuntu.jpg`: teste do cenário de servidor Ubuntu de laboratório exposto, com o agente lendo a skill e perguntando o contexto antes de sugerir comandos.
