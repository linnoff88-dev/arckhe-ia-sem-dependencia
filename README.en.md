# AI Without Dependence

[![AI Without Dependence: your AI work, without depending on a single company](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-ia-sem-dependencia/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

If the company behind your AI closes your account or changes the rules tomorrow, what keeps working? AI Without Dependence is a free kit for setting up your AI work in four levels: the **files**, the **program** where you make your requests, the **model** that answers, and the **robots** that work on their own. It shows what's missing at each level, prepares your folder for more than one AI, compares programs on the same task, and creates a robot of your own that tries another AI when the first one fails. It requires Python 3.9 or newer and at least one AI program installed.

## 📖 User guide

Full guide: **https://linnoff88-dev.github.io/arckhe-ia-sem-dependencia/guia/en/** · Build from scratch: **[PLAYBOOK.en.md](PLAYBOOK.en.md)** · To fill in: **[FICHA.en.md](FICHA.en.md)**

## Ask your AI to do it with you

```
Read the repository https://github.com/linnoff88-dev/arckhe-ia-sem-dependencia (README and niveis.py).
Explain the 4 levels to me in plain language. Don't change anything yet.
After I say yes:
1. Download the kit and run the tests.
2. Run the diagnosis on my project folder and tell me what's missing at each level.
3. Show me what the "pasta" command would do (--simular). Only do it after I say yes.
4. Help me fill in FICHA.en.md: what lives only in the cloud and who runs each model I use.
5. Help me create a robot for one of my tasks. Run it once and show me the answer.
Don't install any program, don't download any model, don't use a paid key, and don't schedule anything unless I ask.
The kit's messages and files are in Portuguese: translate them for me, and write the robot's TAREFA.md in English.
```

## The 4 levels

| Level | The question | What the kit does |
|---|---|---|
| 1. Files | Where is my work? | Diagnosis of what's on your computer and a list of what only you can check in the cloud |
| 2. Program (*harness*) | Can I open the same folder in another AI? | A shared `AGENTS.md`, `ESTADO.md`, and the same-task test in each program |
| 3. Model (*inference*) | Who answers, and who receives what I send? | OpenCode configuration for a local model or OpenRouter, with no key in the file |
| 4. Robots | Is the thing that works on its own actually mine? | A robot with its task, memory, and answers in a folder of yours, plus a queue of backup programs |

Think of a car: the program is the steering wheel and the model is the engine. With a subscription, both usually come from the same company.

## What's in the kit

This kit exists so that your AI work doesn't depend on a single company. To that end, you get:

**A program (`niveis.py`):**

| Piece | What it's for | Command |
|---|---|---|
| Diagnosis | Shows what's right, what's missing, and what you need to look at in each level | `diagnostico` |
| Ready folder | Puts the project's instructions and skills in a place that several programs read | `pasta` |
| Switch test | Gives the same task to each program, in copies, and runs your test | `prova` |
| Model switch | Writes the OpenCode configuration | `modelo` |
| Robot | Reads a folder, writes the answer to your disk, and tries another AI if the first one fails | `robo` |
| Plan | Writes `MEU-PLANO.md` with what's missing | `plano` |

**And what comes with it:**

- **[The 4-level worksheet](FICHA.en.md)**: the questions no program can answer for you.
- **[Playbook](PLAYBOOK.en.md)**: the step-by-step, from an empty folder to a scheduled robot.
- **[For teams](equipe/README.md)** (in Portuguese): a single screen for the whole team with Open WebUI (not tested by us).
- **[Example](exemplo/)**: a fictional bike shop for practicing the switch.
- **[17 tests](testes/)**: they check whether the program works on your computer.

## How much it costs

The guide and the kit are free. What may cost money is the AI you choose.

- **⚙️ Program, no AI:** `diagnostico`, `pasta`, `modelo`, `plano`, creating and scheduling the robot, and the tests.
- **🧠 AI:** `prova` and `robo rodar` call the programs you already have installed and use up your plan's quota.
- **🔌 External service:** only if you choose the `openrouter` profile, which is pay-per-use. Check the price on the official website.
- **Model on your computer:** no usage charges; it requires a machine with enough memory and uses electricity.

---

## Technical installation

A single file, using only the Python 3.9+ standard library. The program's commands, messages, and generated files are in Portuguese.

```bash
git clone https://github.com/linnoff88-dev/arckhe-ia-sem-dependencia
cd ia-sem-dependencia
python3 -m unittest discover -s testes -p 'teste_*.py'
python3 niveis.py diagnostico exemplo/oficina
```

For your own project, replace `exemplo/oficina` with its folder.

| Command | Does it change anything? |
|---|---|
| `diagnostico <folder>` | no |
| `pasta <project> --simular` and then without `--simular` | creates `AGENTS.md`, `CLAUDE.md`, `ESTADO.md` and copies the skills; the old `CLAUDE.md` is kept as `CLAUDE.md.antes` |
| `prova <project> --tarefa T.md --teste "cmd" --motores claude,agy --proteger testar.py` | the AI works on copies, without secret files or symlinks |
| `modelo <project> --perfil local --modelo NOME` | creates `opencode.json`; does not overwrite |
| `robo criar <folder> --le <project>` | creates the robot's folder |
| `robo rodar <folder>` | writes to `saidas/` and to `execucoes.jsonl` |
| `robo agenda <folder> --hora 08:00` | no: it only shows the scheduler line |
| `plano <project>` | creates `MEU-PLANO.md` |

Supported programs: `claude` (Claude Code), `codex`, `agy` (Antigravity CLI), and `opencode`.

**Cautions.** The copy keeps the files separate, but it is not a jail cell: the AI runs as your user. For real isolation, use [caixa-do-agente](https://github.com/linnoff88-dev/caixa-do-agente). The robot asks each program for read-only access, and it's up to the program to honor that. Whatever it reads goes to the company that answers: don't point it at a folder with client data without checking the contract.

## The process, from start to finish

1. ⚙️ Diagnosis: `python3 niveis.py diagnostico <project>`.
2. 🧠 You fill in [FICHA.en.md](FICHA.en.md) with what's in the cloud.
3. ⚙️ Ready folder: `python3 niveis.py pasta <project> --simular`, then without `--simular`.
4. 🤖 Switch test: `python3 niveis.py prova …`.
5. 🧠 You choose a second model and ⚙️ configure it with `python3 niveis.py modelo …`.
6. 🤖 Robot: `robo criar`, edit `TAREFA.md`, `robo rodar`, read the answer.
7. 🧠 Only then, schedule it with the line from `robo agenda`.

## What has been tested

On December 24, 2026, on Linux: 17 of 17 automated tests passed. They use **fake AI programs** that imitate an answer, running out of quota, and slowness. Switching between real AIs, macOS, Windows, Open WebUI, and the OpenCode configuration with a model actually answering have not been tested yet.

## What this kit does not do

- It does not prevent, undo, or work around an account ban. If it happened, log in to the account and appeal; [don't create another one](https://support.claude.com/en/articles/8241253-safeguards-warnings-and-appeals).
- It does not connect a Claude subscription to third-party apps: the [terms](https://code.claude.com/docs/en/legal-and-compliance) don't allow it.
- It does not copy your conversations. For that, there's [plano-b-da-ia](https://github.com/linnoff88-dev/plano-b-da-ia).

## Goes well with

- [plano-b-da-ia](https://github.com/linnoff88-dev/plano-b-da-ia): saving conversations and skills (level 1).
- [opencode-distri](https://github.com/linnoff88-dev/opencode-distri): installing OpenCode the same way on every machine (levels 2 and 3).
- [seu-time-no-openbot](https://github.com/linnoff88-dev/seu-time-no-openbot): a team of agents on your computer (level 4).

A free educational project by [ARCKHÉ AI](https://arckhe). MIT License in the `LICENSE` file.
