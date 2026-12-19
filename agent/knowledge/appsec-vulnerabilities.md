# Segurança de Aplicações (AppSec) — Análise Defensiva

Contexto técnico de referência para revisão de código com foco defensivo. O agente consulta este arquivo sob demanda quando a conversa envolve análise de vulnerabilidades.

## Princípios da análise defensiva

- **Objetivo:** identificar riscos no código, explicar o porquê da falha e orientar a correção segura (remediação).
- **Escopo ético:** nunca gerar payloads de ataque ou exploits funcionais contra sistemas reais. Exemplos devem ser estritamente educacionais e focados em prevenção.
- **Prioridade:** entender o fluxo de dados (de onde vem a entrada do usuário até onde ela é usada — *source* → *sink*).

---

## Estudo de caso 1: SQL Injection (SQLi)

**O que é:** ocorre quando dados fornecidos pelo usuário são concatenados diretamente em uma consulta SQL sem parametrização, permitindo alterar a lógica da query.

**Como identificar na revisão de código:**
- Concatenação de strings (`+`, `.`, template strings/f-strings) montando comandos SQL com variáveis vindas de requisições HTTP, formulários, parâmetros de URL ou headers.
- Ausência de *prepared statements* / *parameterized queries* ou uso incorreto de ORMs (ex.: métodos `raw()` recebendo strings interpoladas).

**Impacto:**
- Leitura não autorizada de dados sensíveis do banco.
- Alteração ou exclusão de registros.
- Bypass de autenticação.

**Como corrigir (Remediação):**
- **Consultas parametrizadas (*Prepared Statements*):** separar o comando SQL dos dados usando placeholders (`?`, `$1`, `:param`). O banco trata a entrada apenas como dado, nunca como comando.
- **ORM seguro:** usar os métodos nativos de query builder/ORM que parametrizam automaticamente.
- **Validação e menor privilégio:** validar tipo/formato da entrada e garantir que o usuário do banco tenha apenas as permissões mínimas necessárias.
