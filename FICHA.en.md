# The 4 levels worksheet

The diagnosis can't see your cloud account. These answers are yours. Facts checked on December 24, 2026; apps change, so check the source.

## 1. Files: where is my work?

| Where I work | What happens |
|---|---|
| Code tab in the Claude app | You choose: `Local` uses your files; `Cloud` runs on Anthropic's servers ([source](https://code.claude.com/docs/en/desktop)) |
| Claude Cowork (Pro, Max, Ultra) | Since October 6, 2026, new tasks run in the cloud; your folders stay on your computer ([source](https://support.claude.com/en/articles/15520349-use-claude-cowork-on-web-desktop-and-mobile)) |
| New Claude Projects (beta) | The work is split into conversations that run in the cloud; the documentation also describes running on your computer ([source](https://code.claude.com/docs/en/claude-projects)) |
| Codex, in the ChatGPT app | You choose under "Work in": this computer or the cloud ([source](https://developers.openai.com/codex/environments/modes)) |

- What currently exists only in one account:
- I requested the export on (date):

## 2. Program: can I open the same folder in another one?

| Program | Reads instructions from | Reads project skills from |
|---|---|---|
| Claude Code | `CLAUDE.md` (which can point to `AGENTS.md`) | `.claude/skills` |
| Codex | `AGENTS.md` | `.agents/skills` |
| Antigravity | `AGENTS.md` or `GEMINI.md` | `.agents/skills` |
| OpenCode | `AGENTS.md`; without it, `CLAUDE.md` | `.opencode/skills`, `.claude/skills`, `.agents/skills` |

- My second program:
- I tested the switch on (date):

## 3. Model: who receives what I send?

The request goes to whoever **runs** the model, not to whoever created it. An open model created in China can run at a company in the United States. See the [list of providers](https://openrouter.ai/providers): headquarters, whether it trains on your data, and how long it keeps it. Headquarters is the company's country, not a guarantee of where the server is.

| Model | Who runs it | Headquarters country | Trains on my data? | Keeps it for how long? |
|---|---|---|---|---|
| | | | | |

## 4. Robots: what works on its own?

Claude Duet, dots (ChatGPT), Grok Bot, and Gemini agent run in each company's own cloud. If the account stops, they stop.

| Task | In which account | What stops if it disappears | I recreated it elsewhere on (date) |
|---|---|---|---|
| | | | |

**Options that run on your computer, besides this kit's robot:**

| Program | License | Watch out |
|---|---|---|
| [OpenBot](https://github.com/openbot-hub/openbot) | PolyForm Noncommercial: the code is visible, but it isn't free for commercial use | the data stays on your computer, but it isn't an offline program |
| [Hermes Agent](https://github.com/NousResearch/hermes-agent) | MIT | keep it updated: there are published security advisories |
| [OpenClaw](https://github.com/openclaw/openclaw) | MIT | keep it updated: there are published critical advisories |

The fact that an app offers Claude login doesn't mean Anthropic allows it. Check the terms.

## To decide today

- Which work would stop first if I couldn't log in tomorrow?
- Who else depends on this same account?
- I'll test the switch again on:
