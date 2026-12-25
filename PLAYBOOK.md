# Playbook: IA sem dependência, da pasta vazia ao robô

## 1. O que você vai construir

Uma pasta que abre em mais de um programa de IA e um robô que tenta outra IA quando a primeira falha.

```mermaid
flowchart LR
  A[Diagnóstico] --> B[1. Arquivos no seu computador]
  B --> C[2. Mesma pasta em dois programas]
  C --> D[3. Segundo modelo]
  D --> E[4. Robô com reserva]
  E --> F[Agenda]
```

## 2. Antes de começar

- Python 3.9+ e git. Testado em Linux.
- Dois programas de IA com login feito, para os passos 4 e 6: Claude Code, Codex, Antigravity CLI ou OpenCode.
- Custo do kit: zero. Os passos 4 e 6 gastam a cota do seu plano.

## 3. A árvore final

```
meu-projeto/
├── AGENTS.md           as instruções, uma vez só
├── CLAUDE.md           uma linha: @AGENTS.md
├── ESTADO.md           o que foi feito e o que falta
├── .agents/skills/     skills do projeto
└── opencode.json       opcional: o segundo modelo
meu-robo/
├── TAREFA.md           o que ele faz
├── MEMORIA.md          o que ele precisa lembrar; só você muda
├── robo.json           a pasta que ele lê e a ordem dos programas
├── saidas/             as respostas
└── execucoes.jsonl     qual programa respondeu e qual falhou
```

## 4. Passos

### Passo 1 · Baixar e testar — 🧠 você
```bash
git clone https://github.com/linnoff88-dev/arckhe-ia-sem-dependencia && cd ia-sem-dependencia
python3 -m unittest discover -s testes -p 'teste_*.py'
```
Conferência: a última linha diz `OK`.

### Passo 2 · Diagnóstico — ⚙️ programa
```bash
python3 niveis.py diagnostico ~/projetos/meu-projeto
python3 niveis.py plano ~/projetos/meu-projeto
```
Conferência: aparecem os 4 níveis, e o arquivo `MEU-PLANO.md` existe. O arquivo nasce na pasta em que você está, a do kit. Preencha também a `FICHA.md`.

### Passo 3 · Pasta pronta — ⚙️ programa, com o seu sim
```bash
python3 niveis.py pasta ~/projetos/meu-projeto --simular
python3 niveis.py pasta ~/projetos/meu-projeto
```
Conferência: rode de novo; ele diz que a pasta já está pronta. Se avisar que `CLAUDE.md` e `AGENTS.md` são diferentes, junte os dois à mão.

### Passo 4 · Prova de troca — 🤖 IA
Treine com a oficina fictícia, cujo teste começa falhando:
```bash
cp -r exemplo/oficina ~/oficina
python3 niveis.py pasta ~/oficina
python3 niveis.py prova ~/oficina --tarefa exemplo/tarefa.md \
  --teste "python3 testar.py" --proteger testar.py --motores claude,agy
```
Troque `claude,agy` pelos programas que o diagnóstico listou no seu computador, pelos nomes curtos: `claude`, `codex`, `agy` ou `opencode`. Conferência: a coluna "antes" diz `falha`; em "depois", `PASSOU` quer dizer que aquele programa fez a tarefa. O original não muda.

### Passo 5 · Segundo modelo — 🧠 você escolhe
```bash
python3 niveis.py modelo ~/projetos/meu-projeto --perfil local --modelo NOME_NO_OLLAMA
```
O Ollama é um programa gratuito que roda modelos no seu computador; instale antes e use o nome de um modelo que você já baixou. Conferência: abra o OpenCode na pasta e faça uma pergunta simples. Para voltar atrás, apague o `opencode.json`.

### Passo 6 · Robô — 🤖 IA
```bash
python3 niveis.py robo criar ~/meu-robo --le ~/projetos/meu-projeto --motores claude,agy
# edite ~/meu-robo/TAREFA.md
python3 niveis.py robo rodar ~/meu-robo
```
Conferência: há um arquivo novo em `saidas/`. Leia e confira com os seus arquivos: IA erra.

### Passo 7 · Agendar — 🧠 você
```bash
python3 niveis.py robo agenda ~/meu-robo --hora 08:00
```
Cole a linha no `crontab -e`. No dia seguinte, confira `saidas/` e `agenda.log`.

## 5. Se algo der errado

| O que aparece | O que fazer |
|---|---|
| `não está instalado` | instale o programa ou tire-o de `--motores` |
| `sem cota ou sem login` | abra o programa à mão e veja o aviso dele |
| `passou do teto` | aumente `teto_segundos` no `robo.json` ou `--teto` na prova |
| `o teste já passava antes` | escolha um teste que hoje falhe |
| `este robô já está rodando` | espere; a trava de uma rodada que caiu vence sozinha |
