# Fundamentos de Segurança da Informação

Base de conhecimento introdutória sobre conceitos essenciais de Segurança da Informação e Segurança de Aplicações (AppSec), com foco defensivo e educacional.

---

## 1. Conceitos fundamentais

- **Vulnerabilidade:** fraqueza ou falha em um sistema, código, configuração ou processo que pode comprometer a segurança.
- **Ameaça:** qualquer agente, evento ou circunstância com potencial de explorar uma vulnerabilidade ou causar dano a um ativo.
- **Risco:** probabilidade de uma ameaça explorar uma vulnerabilidade, combinada com o impacto que isso causaria ao negócio ou aos usuários.
- **Exploração:** ato de utilizar uma vulnerabilidade para provocar um comportamento não autorizado ou obter acesso indevido.
- **Superfície de ataque:** soma de todos os pontos por onde um sistema pode receber entradas ou ser acessado (rotas de API, formulários, portas abertas, dependências, etc.). Quanto menor a superfície, menor a exposição.

---

## 2. Tríade CIA

Os três pilares que orientam a proteção da informação:

- **Confidencialidade:** garantir que apenas pessoas ou sistemas autorizados tenham acesso aos dados.
- **Integridade:** assegurar que os dados não sejam alterados, corrompidos ou destruídos de forma não autorizada.
- **Disponibilidade:** manter sistemas e dados acessíveis e operacionais quando usuários autorizados precisarem deles.

---

## 3. Avaliação de risco

Classificar uma falha vai além de olhar apenas para o código isolado:

- **Impacto:** consequência técnica ou de negócio caso a vulnerabilidade seja explorada (ex.: vazamento de dados, indisponibilidade).
- **Probabilidade:** chance real de a falha ser descoberta e explorada, considerando exposição e barreiras existentes.
- **Severidade:** nível de prioridade para correção, resultado da combinação entre impacto e probabilidade.
- **Importância do contexto:** a severidade de uma vulnerabilidade **depende diretamente do contexto**. Uma mesma falha crítica em uma API pública pode ter severidade baixa ou informativa em um script local isolado sem dados sensíveis.

---

## 4. Fundamentos de segurança em aplicações

Boas práticas defensivas essenciais no desenvolvimento:

- **Consultas SQL parametrizadas:** separar a estrutura do comando SQL dos dados enviados pelo usuário (usando *prepared statements* / placeholders), prevenindo SQL Injection.
- **Armazenamento seguro de senhas:** nunca salvar senhas em texto puro; utilizar funções de *hash* criptográfico lentas e próprias para senhas (com *salt*).
- **Princípio do menor privilégio:** conceder a usuários, serviços e contas de banco apenas as permissões estritamente necessárias para suas funções.
- **Validação de entradas:** verificar tipo, formato, tamanho e limites de todo dado externo antes de processá-lo, sem confiar na validação apenas do lado do cliente.
- **Tratamento seguro de erros:** exibir mensagens genéricas ao usuário final e registrar detalhes técnicos apenas em logs internos protegidos, evitando expor *stack traces* ou estrutura do banco.
- **Atualizações e dependências:** manter bibliotecas, frameworks e sistemas atualizados para corrigir vulnerabilidades conhecidas em componentes de terceiros.

---

## 5. Referências de segurança

Cada estrutura abaixo possui uma finalidade distinta e complementar — elas **não** são equivalentes:

- **OWASP Top 10:** lista de conscientização que reúne os **riscos mais críticos** em aplicações web/APIs (ex.: *Injection*, *Broken Access Control*). Serve como guia de prioridade para equipes de desenvolvimento.
- **CWE (*Common Weakness Enumeration*):** catálogo padronizado que classifica **tipos específicos de fraquezas** no código ou na arquitetura (ex.: CWE-89 para SQL Injection).
- **MITRE ATT&CK:** base de conhecimento que descreve **táticas e técnicas reais** observadas no comportamento de adversários (como atacantes agem após ou durante uma invasão), usada para defesa, detecção e análise de ameaças.
