# Ficha dos 4 níveis

O diagnóstico não enxerga a sua conta na nuvem. Estas respostas são suas. Fatos conferidos em 24/12/2026; os apps mudam, confira a fonte.

## 1. Arquivos: onde está o meu trabalho?

| Onde eu trabalho | O que acontece |
|---|---|
| Aba Code do app do Claude | Você escolhe: `Local` usa os seus arquivos; `Cloud` roda nos servidores da Anthropic ([fonte](https://code.claude.com/docs/en/desktop)) |
| Cowork do Claude (Pro, Max, Ultra) | Desde 06/10/2026, tarefas novas rodam na nuvem; as suas pastas ficam no computador ([fonte](https://support.claude.com/en/articles/15520349-use-claude-cowork-on-web-desktop-and-mobile)) |
| Projects novos do Claude (beta) | O trabalho se divide em conversas que rodam na nuvem; a documentação também descreve rodar no seu computador ([fonte](https://code.claude.com/docs/en/claude-projects)) |
| Codex, no app do ChatGPT | Você escolhe em "Work in": este computador ou nuvem ([fonte](https://developers.openai.com/codex/environments/modes)) |

- O que hoje só existe numa conta:
- Pedi a exportação em (data):

## 2. Programa: consigo abrir a mesma pasta em outro?

| Programa | Lê as instruções de | Lê as skills do projeto de |
|---|---|---|
| Claude Code | `CLAUDE.md` (que pode apontar para o `AGENTS.md`) | `.claude/skills` |
| Codex | `AGENTS.md` | `.agents/skills` |
| Antigravity | `AGENTS.md` ou `GEMINI.md` | `.agents/skills` |
| OpenCode | `AGENTS.md`; sem ele, `CLAUDE.md` | `.opencode/skills`, `.claude/skills`, `.agents/skills` |

- Meu segundo programa:
- Testei a troca em (data):

## 3. Modelo: quem recebe o que eu envio?

O pedido vai para quem **roda** o modelo, não para quem o criou. Um modelo aberto criado na China pode rodar numa empresa dos Estados Unidos. Veja a [lista de provedores](https://openrouter.ai/providers): sede, se treina com os seus dados e por quanto tempo guarda. Sede é o país da empresa, não a garantia de onde fica o servidor.

| Modelo | Quem roda | País da sede | Treina com meus dados? | Guarda por quanto tempo? |
|---|---|---|---|---|
| | | | | |

## 4. Robôs: o que trabalha sozinho?

Claude Duet, dots (ChatGPT), Grok Bot e Gemini agent rodam na nuvem da própria empresa. Se a conta para, eles param.

| Tarefa | Em qual conta | O que para se ela sumir | Recriei fora em (data) |
|---|---|---|---|
| | | | |

**Opções que rodam no seu computador, além do robô deste kit:**

| Programa | Licença | Atenção |
|---|---|---|
| [OpenBot](https://github.com/openbot-hub/openbot) | PolyForm Noncommercial: o código é visível, mas não é livre para uso comercial | os dados ficam no computador, mas não é um programa sem internet |
| [Hermes Agent](https://github.com/NousResearch/hermes-agent) | MIT | mantenha atualizado: há avisos de segurança publicados |
| [OpenClaw](https://github.com/openclaw/openclaw) | MIT | mantenha atualizado: há avisos críticos publicados |

O app oferecer login do Claude não quer dizer que a Anthropic permite. Confira os termos.

## Para decidir hoje

- Qual trabalho pararia primeiro se eu não conseguisse entrar amanhã?
- Quem mais depende dessa mesma conta?
- Vou testar a troca de novo em:
