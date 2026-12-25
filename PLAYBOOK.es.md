# Playbook: IA Sin Dependencia, de la carpeta vacía al robot

## 1. Lo que vas a construir

Una carpeta que se abre en más de un programa de IA y un robot que prueba con otra IA cuando la primera falla.

```mermaid
flowchart LR
  A[Diagnóstico] --> B[1. Archivos en tu computadora]
  B --> C[2. Misma carpeta en dos programas]
  C --> D[3. Segundo modelo]
  D --> E[4. Robot con respaldo]
  E --> F[Agenda]
```

## 2. Antes de empezar

- Python 3.9+ y git. Probado en Linux.
- Dos programas de IA con la sesión iniciada, para los pasos 4 y 6: Claude Code, Codex, Antigravity CLI u OpenCode.
- Costo del kit: cero. Los pasos 4 y 6 consumen la cuota de tu plan.

## 3. El árbol final

```
meu-projeto/
├── AGENTS.md           las instrucciones, una sola vez
├── CLAUDE.md           una línea: @AGENTS.md
├── ESTADO.md           lo que se hizo y lo que falta
├── .agents/skills/     skills del proyecto
└── opencode.json       opcional: el segundo modelo
meu-robo/
├── TAREFA.md           lo que hace
├── MEMORIA.md          lo que necesita recordar; solo tú lo cambias
├── robo.json           la carpeta que lee y el orden de los programas
├── saidas/             las respuestas
└── execucoes.jsonl     qué programa respondió y cuál falló
```

## 4. Pasos

### Paso 1 · Descargar y probar — 🧠 tú
```bash
git clone https://github.com/linnoff88-dev/arckhe-ia-sem-dependencia && cd ia-sem-dependencia
python3 -m unittest discover -s testes -p 'teste_*.py'
```
Verificación: la última línea dice `OK`.

### Paso 2 · Diagnóstico — ⚙️ programa
```bash
python3 niveis.py diagnostico ~/projetos/meu-projeto
python3 niveis.py plano ~/projetos/meu-projeto
```
Verificación: aparecen los 4 niveles (en portugués: Arquivos, Programa, Modelo, Robôs), y el archivo `MEU-PLANO.md` existe. El archivo se crea en la carpeta en la que estás, la del kit. Completa también la `FICHA.es.md`.

### Paso 3 · Carpeta lista — ⚙️ programa, con tu sí
```bash
python3 niveis.py pasta ~/projetos/meu-projeto --simular
python3 niveis.py pasta ~/projetos/meu-projeto
```
Verificación: ejecútalo de nuevo; dice `A pasta já está pronta para mais de um programa de IA.` (la carpeta ya está lista para más de un programa de IA). Si avisa que `CLAUDE.md` y `AGENTS.md` son diferentes, une los dos a mano.

### Paso 4 · Prueba de cambio — 🤖 IA
Practica con el taller ficticio, cuya prueba empieza fallando:
```bash
cp -r exemplo/oficina ~/oficina
python3 niveis.py pasta ~/oficina
python3 niveis.py prova ~/oficina --tarefa exemplo/tarefa.md \
  --teste "python3 testar.py" --proteger testar.py --motores claude,agy
```
Cambia `claude,agy` por los programas que el diagnóstico encontró en tu computadora, por sus nombres cortos: `claude`, `codex`, `agy` u `opencode`. Verificación: la columna "antes" dice `falha` (falla); en "depois" (después), `PASSOU` (pasó) quiere decir que ese programa hizo la tarea. El original no cambia.

### Paso 5 · Segundo modelo — 🧠 tú eliges
```bash
python3 niveis.py modelo ~/projetos/meu-projeto --perfil local --modelo NOME_NO_OLLAMA
```
Ollama es un programa gratuito que ejecuta modelos en tu computadora; instálalo antes y usa el nombre de un modelo que ya hayas descargado. Verificación: abre OpenCode en la carpeta y haz una pregunta sencilla. Para deshacerlo, borra el `opencode.json`.

### Paso 6 · Robot — 🤖 IA
```bash
python3 niveis.py robo criar ~/meu-robo --le ~/projetos/meu-projeto --motores claude,agy
# edita ~/meu-robo/TAREFA.md
python3 niveis.py robo rodar ~/meu-robo
```
Verificación: hay un archivo nuevo en `saidas/`. Léelo y compáralo con tus archivos: la IA se equivoca.

### Paso 7 · Agendar — 🧠 tú
```bash
python3 niveis.py robo agenda ~/meu-robo --hora 08:00
```
Pega la línea en el `crontab -e`. Al día siguiente, revisa `saidas/` y `agenda.log`.

## 5. Si algo sale mal

| Lo que aparece | Qué hacer |
|---|---|
| `não está instalado` (no está instalado) | instala el programa o quítalo de `--motores` |
| `sem cota ou sem login` (sin cuota o sin sesión iniciada) | abre el programa a mano y mira su aviso |
| `passou do teto` (superó el tope) | aumenta `teto_segundos` en el `robo.json` o `--teto` en la prueba |
| `o teste já passava antes` (la prueba ya pasaba antes) | elige una prueba que hoy falle |
| `este robô já está rodando` (este robot ya está en ejecución) | espera; el bloqueo de una ejecución que se cayó vence solo |
