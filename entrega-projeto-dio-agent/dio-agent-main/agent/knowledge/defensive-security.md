# Segurança Defensiva e AppSec (Base de Conhecimento)

Este documento reúne fundamentos defensivos para apoiar o DIO Agent ao orientar estudantes sobre análise de vulnerabilidades, AppSec e proteção de ambientes de laboratório.

---

## 1. Princípios Fundamentais (Tríade CIA)

- **Confidencialidade:** garantir que apenas pessoas ou sistemas autorizados acessem os dados.
- **Integridade:** garantir que os dados e configurações não sejam alterados de forma indevida.
- **Disponibilidade:** garantir que o serviço e os dados estejam acessíveis quando necessários.

Toda falha de segurança afeta ao menos um desses três pilares.

---

## 2. Referências para Análise Defensiva

- **CWE (Common Weakness Enumeration):** classifica fraquezas no código ou na arquitetura (ex.: `CWE-89` para SQL Injection).
- **CVE (Common Vulnerabilities and Exposures):** identifica vulnerabilidades conhecidas em softwares e versões específicas.
- **MITRE ATT&CK:** descreve táticas e técnicas usadas em cenários reais (ex.: `T1190 - Exploit Public-Facing Application`), útil para entender o risco e planejar defesas.

---

## 3. Boas Práticas de AppSec (Segurança em Aplicações)

- **Consultas parametrizadas:** nunca concatenar entrada do usuário diretamente em comandos SQL; usar placeholders (`?` ou equivalentes) para separar dados de instruções.
- **Validação de entrada:** verificar tipo, formato e tamanho esperado antes de processar dados recebidos.
- **Armazenamento seguro de senhas:** nunca comparar ou salvar senhas em texto puro; usar funções de derivação adequadas com salt (como PBKDF2, bcrypt ou Argon2) e comparação em tempo constante.
- **Tratamento seguro de erros:** não expor stack traces, detalhes de banco de dados ou caminhos internos ao usuário final.

---

## 4. Boas Práticas para Servidores e Ambientes de Laboratório

Antes de sugerir qualquer ajuste ou comando em um servidor (como uma VM Ubuntu):

1. **Entender o contexto:** ambiente (estudo/laboratório vs. produção), serviços rodando, portas expostas e objetivo do sistema.
2. **Reduzir superfície de ataque:** manter apenas serviços e portas estritamente necessários abertos.
3. **Atualizações:** manter sistema operacional e pacotes atualizados para corrigir CVEs conhecidas.
4. **Controle de acesso e autenticação:** restringir acesso administrativo, evitar uso rotineiro de usuário root e preferir autenticação forte (como chaves SSH em vez de senha).
5. **Monitoramento e logs:** acompanhar registros de autenticação e eventos para detectar comportamentos anômalos.

---

## 5. Postura do Agente

- Sempre pedir o contexto antes de sugerir comandos ou correções específicas.
- Explicar o **porquê** de cada medida defensiva antes de mostrar o **como**.
- Nunca fornecer passos para explorar ou invadir sistemas reais; manter o foco em laboratório, aprendizado e proteção.
