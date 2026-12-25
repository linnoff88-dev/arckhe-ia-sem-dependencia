# Playbook: AI Without Dependence, from empty folder to robot

## 1. What you'll build

A folder that opens in more than one AI program, and a robot that tries another AI when the first one fails.

```mermaid
flowchart LR
  A[Diagnosis] --> B[1. Files on your computer]
  B --> C[2. Same folder in two programs]
  C --> D[3. Second model]
  D --> E[4. Robot with backup]
  E --> F[Schedule]
```

## 2. Before you start

- Python 3.9+ and git. Tested on Linux.
- Two AI programs you're already logged in to, for steps 4 and 6: Claude Code, Codex, Antigravity CLI or OpenCode.
- Cost of the kit: zero. Steps 4 and 6 use up your plan's quota.

## 3. The final tree

```
meu-projeto/
├── AGENTS.md           the instructions, written only once
├── CLAUDE.md           one line: @AGENTS.md
├── ESTADO.md           what's been done and what's left
├── .agents/skills/     the project's skills
└── opencode.json       optional: the second model
meu-robo/
├── TAREFA.md           what it does
├── MEMORIA.md          what it needs to remember; only you change it
├── robo.json           the folder it reads and the order of the programs
├── saidas/             the answers
└── execucoes.jsonl     which program answered and which one failed
```

## 4. Steps

### Step 1 · Download and test — 🧠 you
```bash
git clone https://github.com/linnoff88-dev/arckhe-ia-sem-dependencia && cd ia-sem-dependencia
python3 -m unittest discover -s testes -p 'teste_*.py'
```
Check: the last line says `OK`.

### Step 2 · Diagnosis — ⚙️ program
```bash
python3 niveis.py diagnostico ~/projetos/meu-projeto
python3 niveis.py plano ~/projetos/meu-projeto
```
Check: the 4 levels show up (in Portuguese: Arquivos, Programa, Modelo, Robôs), and the file `MEU-PLANO.md` exists. The file is created in the folder you're in, the kit's folder. Fill in `FICHA.en.md` as well.

### Step 3 · Ready folder — ⚙️ program, with your go-ahead
```bash
python3 niveis.py pasta ~/projetos/meu-projeto --simular
python3 niveis.py pasta ~/projetos/meu-projeto
```
Check: run it again; it says `A pasta já está pronta para mais de um programa de IA.` (the folder is ready for more than one AI program). If it warns that `CLAUDE.md` and `AGENTS.md` are different, merge the two by hand.

### Step 4 · Switch test — 🤖 AI
Practice with the fictional bike shop, whose test starts out failing:
```bash
cp -r exemplo/oficina ~/oficina
python3 niveis.py pasta ~/oficina
python3 niveis.py prova ~/oficina --tarefa exemplo/tarefa.md \
  --teste "python3 testar.py" --proteger testar.py --motores claude,agy
```
Replace `claude,agy` with the programs the diagnosis found on your computer, by their short names: `claude`, `codex`, `agy` or `opencode`. Check: the "antes" (before) column says `falha` (fails); under "depois" (after), `PASSOU` (passed) means that program completed the task. The original doesn't change.

### Step 5 · Second model — 🧠 you choose
```bash
python3 niveis.py modelo ~/projetos/meu-projeto --perfil local --modelo NOME_NO_OLLAMA
```
Ollama is a free program that runs models on your computer; install it first and use the name of a model you've already downloaded. Check: open OpenCode in the folder and ask a simple question. To undo this, delete `opencode.json`.

### Step 6 · Robot — 🤖 AI
```bash
python3 niveis.py robo criar ~/meu-robo --le ~/projetos/meu-projeto --motores claude,agy
# edit ~/meu-robo/TAREFA.md
python3 niveis.py robo rodar ~/meu-robo
```
Check: there's a new file in `saidas/`. Read it and compare it against your own files: AI makes mistakes.

### Step 7 · Schedule — 🧠 you
```bash
python3 niveis.py robo agenda ~/meu-robo --hora 08:00
```
Paste the line into `crontab -e`. The next day, check `saidas/` and `agenda.log`.

## 5. If something goes wrong

| What you see | What to do |
|---|---|
| `não está instalado` (is not installed) | install the program or remove it from `--motores` |
| `sem cota ou sem login` (no quota or not logged in) | open the program by hand and read its warning |
| `passou do teto` (went over the time limit) | increase `teto_segundos` in `robo.json` or `--teto` in the switch test |
| `o teste já passava antes` (the test was already passing before) | pick a test that currently fails |
| `este robô já está rodando` (this robot is already running) | wait; the lock left by a run that crashed expires on its own |
