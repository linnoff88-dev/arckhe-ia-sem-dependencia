# Ficha de los 4 niveles

El diagnóstico no ve tu cuenta en la nube. Estas respuestas son tuyas. Datos verificados el 24/12/2026; las apps cambian, verifica la fuente.

## 1. Archivos: ¿dónde está mi trabajo?

| Dónde trabajo | Qué sucede |
|---|---|
| Pestaña Code de la app de Claude | Tú eliges: `Local` usa tus archivos; `Cloud` se ejecuta en los servidores de Anthropic ([fuente](https://code.claude.com/docs/en/desktop)) |
| Cowork de Claude (Pro, Max, Ultra) | Desde el 06/10/2026, las tareas nuevas se ejecutan en la nube; tus carpetas quedan en la computadora ([fuente](https://support.claude.com/en/articles/15520349-use-claude-cowork-on-web-desktop-and-mobile)) |
| Projects nuevos de Claude (beta) | El trabajo se divide en conversaciones que se ejecutan en la nube; la documentación también describe cómo ejecutarlo en tu computadora ([fuente](https://code.claude.com/docs/en/claude-projects)) |
| Codex, en la app de ChatGPT | Tú eliges en "Work in": esta computadora o la nube ([fuente](https://developers.openai.com/codex/environments/modes)) |

- Lo que hoy solo existe en una cuenta:
- Pedí la exportación el (fecha):

## 2. Programa: ¿puedo abrir la misma carpeta en otro?

| Programa | Lee las instrucciones de | Lee las skills del proyecto de |
|---|---|---|
| Claude Code | `CLAUDE.md` (que puede apuntar a `AGENTS.md`) | `.claude/skills` |
| Codex | `AGENTS.md` | `.agents/skills` |
| Antigravity | `AGENTS.md` o `GEMINI.md` | `.agents/skills` |
| OpenCode | `AGENTS.md`; sin él, `CLAUDE.md` | `.opencode/skills`, `.claude/skills`, `.agents/skills` |

- Mi segundo programa:
- Probé el cambio el (fecha):

## 3. Modelo: ¿quién recibe lo que envío?

La solicitud va a quien **ejecuta** el modelo, no a quien lo creó. Un modelo abierto creado en China puede ejecutarse en una empresa de Estados Unidos. Consulta la [lista de proveedores](https://openrouter.ai/providers): sede, si entrena con tus datos y por cuánto tiempo los guarda. La sede es el país de la empresa, no la garantía de dónde está el servidor.

| Modelo | Quién lo ejecuta | País de la sede | ¿Entrena con mis datos? | ¿Por cuánto tiempo los guarda? |
|---|---|---|---|---|
| | | | | |

## 4. Robots: ¿qué trabaja solo?

Claude Duet, dots (ChatGPT), Grok Bot y Gemini agent se ejecutan en la nube de la propia empresa. Si la cuenta se detiene, ellos se detienen.

| Tarea | En qué cuenta | Qué se detiene si desaparece | La recreé afuera el (fecha) |
|---|---|---|---|
| | | | |

**Opciones que se ejecutan en tu computadora, además del robot de este kit:**

| Programa | Licencia | Atención |
|---|---|---|
| [OpenBot](https://github.com/openbot-hub/openbot) | PolyForm Noncommercial: el código es visible, pero no es libre para uso comercial | los datos quedan en la computadora, pero no es un programa sin internet |
| [Hermes Agent](https://github.com/NousResearch/hermes-agent) | MIT | mantenlo actualizado: hay avisos de seguridad publicados |
| [OpenClaw](https://github.com/openclaw/openclaw) | MIT | mantenlo actualizado: hay avisos críticos publicados |

Que la app ofrezca iniciar sesión con Claude no quiere decir que Anthropic lo permita. Revisa los términos.

## Para decidir hoy

- ¿Qué trabajo se detendría primero si mañana no pudiera entrar?
- ¿Quién más depende de esta misma cuenta?
- Voy a probar el cambio de nuevo el:
