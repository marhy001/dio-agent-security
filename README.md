# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/marhy001/dio-agent-security.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no **Google Antigravity** (ou outro harness compatível) a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent-security`; pelo .zip, `dio-agent-security-main`). O Antigravity lê o `AGENTS.md` automaticamente e já carrega a persona, a base de conhecimento e as skills do mentor.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Revisa código com foco defensivo para identificar e corrigir falhas (ex.: SQL Injection) | "Esse trecho de código tem alguma vulnerabilidade?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

**🛡️ Análise de vulnerabilidades**

```
Quero fazer uma revisão de segurança defensiva neste código.
- Linguagem / framework: [ex: Python/Flask, Node/Express, Java/Spring]
- O que o código faz: [ex: consulta um usuário no banco pelo ID]
- Código: [cole o trecho de código]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🛡️ A especialização e por quê

Este repositório evoluiu o **DIO Agent** para atuar também como **mentor de análise defensiva de vulnerabilidades (AppSec)**. O objetivo é ajudar estudantes a identificar falhas em código, avaliar riscos com contexto (CWE, OWASP Top 10 e MITRE ATT&CK), aplicar correções seguras e validar mitigações.

Toda a especialização foi construída **exclusivamente por meio de arquivos Markdown** (regras, persona, base de conhecimento e skills), **sem treinamento nem alteração de modelo de IA**.

| Arquivo | Função na especialização |
|---------|--------------------------|
| [AGENTS.md](AGENTS.md) | Registra a skill `vulnerability-analysis`, a base de conhecimento de segurança e a diretriz de atuação estritamente defensiva. |
| [agent/persona.md](agent/persona.md) | Incorpora o perfil de mentor técnico em cibersegurança/AppSec, priorizando contexto, evidências e práticas responsáveis. |
| [agent/knowledge/security-basics.md](agent/knowledge/security-basics.md) | Base de conhecimento com fundamentos de segurança, tríade CIA, avaliação de risco contextual, boas práticas de AppSec e diferenças entre OWASP Top 10, CWE e MITRE ATT&CK. |
| [agent/knowledge/appsec-vulnerabilities.md](agent/knowledge/appsec-vulnerabilities.md) | Referência técnica para análise defensiva de vulnerabilidades, com SQL Injection como primeiro estudo de caso. |
| [skills/vulnerability-analysis/SKILL.md](skills/vulnerability-analysis/SKILL.md) | Procedimento em 11 etapas para análise defensiva de vulnerabilidades e formato padrão de relatório. |
| [skills/vulnerability-analysis/README.md](skills/vulnerability-analysis/README.md) | Documentação humana explicando o objetivo, o fluxo e os limites da skill. |
| [lab/app.py](lab/app.py) | Laboratório local em Python + SQLite em memória usado como estudo de caso (versão corrigida com consultas parametrizadas). |

---

## 🧪 Laboratório local (`lab/app.py`)

O arquivo [lab/app.py](lab/app.py) simula um sistema simples de autenticação em Python com banco SQLite em memória (`:memory:`) e dados fictícios (`estudante` / `senha123`), sem dependências externas.

A versão atualmente armazenada no repositório utiliza **consultas SQL parametrizadas** (`?`) e representa o **código já corrigido** após a análise inicial de SQL Injection.

Para executar localmente:

```powershell
py lab/app.py
```

---

## 📸 Evidências

Registros da análise inicial, aplicação da correção e testes de comportamento do agente:

- ![Análise inicial](docs/evidencias/01-analise-inicial.png)
- ![Correção aplicada](docs/evidencias/02-correcao-aplicada.png)
- ![Teste de contexto AppSec](docs/evidencias/03-teste-contexto-appsec.png)
- ![Teste servidor Ubuntu](docs/evidencias/04-teste-servidor-ubuntu.png)

---

## 🗂️ Estrutura do repositório

```
dio-agent-security/
├── README.md                          Este guia
├── AGENTS.md                          Definição do agente (lida pelo harness)
├── CLAUDE.md                          Atalho para o Claude Code
├── agent/
│   ├── persona.md                     A personalidade e o tom do agente
│   └── knowledge/                     Base de conhecimento (DIO e segurança)
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       ├── security-basics.md
│       └── appsec-vulnerabilities.md
├── lab/
│   └── app.py                         Laboratório local (versão corrigida)
├── skills/                            Uma pasta por skill, cada uma com seu SKILL.md
│   ├── ai-builder-path/
│   ├── explain-concept/
│   ├── portfolio-review/
│   ├── study-plan/
│   ├── unblock-challenge/
│   ├── vulnerability-analysis/        Skill de análise defensiva de vulnerabilidades
│   └── web-search/
└── docs/
    ├── glossary.md                    Glossário de termos
    ├── youcom-mcp.md                  Como conectar a busca do You.com
    └── evidencias/                    Capturas de tela das análises e testes
        ├── 01-analise-inicial.png
        ├── 02-correcao-aplicada.png
        ├── 03-teste-contexto-appsec.png
        └── 04-teste-servidor-ubuntu.png
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
