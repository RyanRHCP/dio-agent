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

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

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
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa vulnerabilidades, avalia riscos (OWASP, CWE, MITRE ATT&CK), orienta correções e valida mitigações | "Analise este `app.py` e classifique o risco da falha." |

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
Analise o arquivo lab/app.py do meu ambiente de laboratório.
- Identifique a vulnerabilidade e explique a causa raiz.
- Classifique o risco usando a matriz 3x3.
- Relacione com OWASP Top 10, CWE e MITRE ATT&CK quando aplicável.
- Proponha a correção com código seguro e explique como validar.
```

**🖥️ Hardening de servidor Ubuntu**

```
Subi um servidor Ubuntu de laboratório exposto à internet e quero deixá-lo seguro.
Antes de me recomendar comandos, faça as perguntas necessárias para entender meu cenário.
```

---

## 🛡️ Especialização em Cibersegurança e AppSec

Este repositório estende o **DIO Agent** original com uma especialização focada em **cibersegurança defensiva, análise de vulnerabilidades e segurança de aplicações (AppSec)** — sem alterar nem remover nenhuma funcionalidade existente.

A especialização é implementada por meio de **skill, base de conhecimento e ajuste de persona** (sem treinamento de modelos):

- **Objetivo:** transformar o DIO Agent em um mentor técnico capaz de identificar vulnerabilidades, investigar causa raiz, classificar riscos, mapear referências de mercado (`OWASP Top 10`, `CWE` e `MITRE ATT&CK`), recomendar código seguro e validar correções.
- **Como a skill `vulnerability-analysis` funciona:** ao detectar uma dúvida ou arquivo relacionado à segurança, o agente carrega [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) e consulta [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md). Ele primeiro coleta contexto (sem tirar conclusões precipitadas), analisa evidências, calcula a severidade pela matriz de risco e orienta a correção e a validação.

### 📊 Melhoria adicional: análise padronizada de riscos

Todas as análises de vulnerabilidades seguem um formato consistente de **10 itens**:

1. Identificação da vulnerabilidade
2. Descrição técnica
3. Evidências encontradas
4. Causa raiz
5. Impacto potencial (Tríade CIA)
6. Probabilidade de exploração
7. Severidade (`Crítica`, `Alta`, `Média` ou `Baixa`)
8. Referências técnicas (`OWASP Top 10`, `CWE` e `MITRE ATT&CK`)
9. Recomendações de correção
10. Validação após a correção

A severidade é justificada pela **Matriz de Risco 3x3**:

| Probabilidade \ Impacto | Baixo | Médio | Alto |
|-------------------------|-------|-------|------|
| **Alta** | Média | Alta | **Crítica** |
| **Média** | Baixa | Média | Alta |
| **Baixa** | Baixa | Baixa | Média |

### 🚀 Como instalar e executar o DIO Agent com Hermes

1. Instale o **Hermes** seguindo a documentação oficial: https://hermes-agent.nousresearch.com/docs
2. Clone este repositório (ou baixe o `.zip` no GitHub) e entre na pasta do projeto (a que contém o arquivo `AGENTS.md`).
3. Abra o projeto no Hermes para que ele carregue automaticamente o `AGENTS.md`, a persona em `agent/persona.md`, a base de conhecimento e as skills em `skills/`.
4. Inicie uma conversa natural pedindo uma análise de segurança de um arquivo de laboratório (ex.: `lab/app.py`) ou de um cenário de infraestrutura.

### 🧪 Como executar os testes do laboratório

O diretório `lab/` contém um ambiente didático local (usando SQLite em memória, sem acesso à rede) para validar os **Testes 1, 2 e 3**:

```bash
python lab/test_sql_injection.py
```

Consulte o passo a passo completo, os prompts sugeridos e os resultados esperados em [`lab/TESTES.md`](lab/TESTES.md).

### 📄 Arquivos criados e modificados na especialização

**Criados:**
- `skills/vulnerability-analysis/SKILL.md` — roteiro da skill e formato padronizado de 10 itens
- `skills/vulnerability-analysis/README.md` — documentação da skill e critérios de uso
- `agent/knowledge/security-basics.md` — base de conhecimento de fundamentos de cibersegurança
- `lab/app.py` — exemplo didático vulnerável a SQL Injection (Teste 1)
- `lab/app_secure.py` — versão corrigida com consultas parametrizadas (Teste 2)
- `lab/test_sql_injection.py` — validação automatizada local dos Testes 1 e 2
- `lab/TESTES.md` — documentação dos Testes 1, 2 e 3

**Modificados:**
- `agent/persona.md` — diretrizes de mentor de Segurança da Informação e AppSec
- `AGENTS.md` — inclusão de `security-basics.md` e registro da skill `vulnerability-analysis`
- `README.md` — documentação da especialização, testes, melhoria e evidências

### 📸 Evidências recomendadas (capturas de tela)

Antes de publicar a entrega final no GitHub, adicione capturas de tela em uma pasta `docs/evidencias/` (ou diretamente neste README) demonstrando:

1. **Execução do script de laboratório:** saída do comando `python lab/test_sql_injection.py` comprovando o bypass no `lab/app.py` e o bloqueio no `lab/app_secure.py`.

   ![Execução do teste automatizado de SQL Injection](docs/evidencias/teste-sql-injection.png)

2. **Teste 1 no agente (SQL Injection):** conversa com o DIO Agent analisando `lab/app.py` no formato padronizado de 10 itens, com matriz de risco e referências (`CWE-89`, `OWASP A03:2021`, `MITRE ATT&CK`).
3. **Teste 2 no agente (Validação da correção):** conversa analisando `lab/app_secure.py`, confirmando mitigação do SQL Injection e apontando riscos residuais.
4. **Teste 3 no agente (Servidor Ubuntu):** conversa demonstrando que o agente faz as perguntas de contexto (finalidade, portas, autenticação, firewall, hospedagem e backups) **antes** de apresentar recomendações.

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                        Este guia
├── AGENTS.md                        Definição do agente (lida pelo harness)
├── CLAUDE.md                        Atalho para o Claude Code
├── agent/
│   ├── persona.md                   A personalidade, tom e postura AppSec do agente
│   └── knowledge/                   Base de conhecimento (DIO e cibersegurança)
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md       Fundamentos de cibersegurança e AppSec
├── skills/                          Uma pasta por skill, cada uma com o seu SKILL.md
│   └── vulnerability-analysis/      Skill de análise de vulnerabilidades
│       ├── SKILL.md
│       └── README.md
├── lab/                             Laboratório local e testes práticos
│   ├── app.py                       Exemplo vulnerável (SQL Injection)
│   ├── app_secure.py                Exemplo corrigido (queries parametrizadas)
│   ├── test_sql_injection.py        Validação automatizada local
│   └── TESTES.md                    Roteiro dos Testes 1, 2 e 3
└── docs/
    ├── glossary.md                  Glossário de termos
    └── youcom-mcp.md                Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
