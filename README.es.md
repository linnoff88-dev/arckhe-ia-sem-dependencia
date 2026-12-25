# IA Sin Dependencia

[![IA Sin Dependencia: tu trabajo con IA, sin depender de una sola empresa](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-ia-sem-dependencia/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Si la empresa de tu IA cierra tu cuenta o cambia las reglas mañana, ¿qué sigue funcionando? IA Sin Dependencia es un kit gratuito para armar tu trabajo con IA en cuatro niveles: los **archivos**, el **programa** donde haces tus pedidos, el **modelo** que responde y los **robots** que trabajan solos. Muestra lo que falta en cada nivel, prepara la carpeta para más de una IA, compara programas en la misma tarea y crea un robot tuyo, que prueba con otra IA cuando la primera falla. Necesita Python 3.9 o más reciente y al menos un programa de IA instalado.

## 📖 Guía de uso

Guía completa: **https://linnoff88-dev.github.io/arckhe-ia-sem-dependencia/guia/es/** · Construir desde cero: **[PLAYBOOK.es.md](PLAYBOOK.es.md)** · Para completar: **[FICHA.es.md](FICHA.es.md)**

## Pídele a tu IA que lo haga contigo

```
Lee el repositorio https://github.com/linnoff88-dev/arckhe-ia-sem-dependencia (README y niveis.py).
Explícame los 4 niveles en lenguaje sencillo. No cambies nada todavía.
Después de mi sí:
1. Descarga el kit y ejecuta las pruebas.
2. Ejecuta el diagnóstico en la carpeta de mi proyecto y dime qué falta en cada nivel.
3. Muéstrame lo que haría el comando "pasta" (--simular). Hazlo solo con mi sí.
4. Ayúdame a completar la FICHA.es.md: qué está solo en la nube y quién ejecuta cada modelo que uso.
5. Ayúdame a crear un robot para una tarea mía. Ejecútalo una vez y muéstrame la respuesta.
No instales programas, no descargues modelos, no uses claves de pago y no agendes nada sin que yo lo pida.
Los mensajes y archivos del kit están en portugués: tradúcelos para mí y escribe la TAREFA.md del robot en español.
```

## Los 4 niveles

| Nivel | La pregunta | Qué hace el kit |
|---|---|---|
| 1. Archivos | ¿Dónde está mi trabajo? | Diagnóstico de lo que está en tu computadora y lista de lo que solo tú puedes verificar en la nube |
| 2. Programa (*harness*) | ¿Puedo abrir la misma carpeta en otra IA? | `AGENTS.md` común, `ESTADO.md` y la prueba de la misma tarea en cada programa |
| 3. Modelo (*inferencia*) | ¿Quién responde, y quién recibe lo que envío? | Configuración de OpenCode para modelo local u OpenRouter, sin clave en el archivo |
| 4. Robots | ¿Lo que trabaja solo es mío? | Robot con tarea, memoria y respuestas en una carpeta tuya, y una fila de programas de respaldo |

Piensa en un auto: el programa es el volante y el modelo es el motor. En la suscripción, los dos suelen venir de la misma empresa.

## Qué incluye el kit

Este kit sirve para que tu trabajo con IA no dependa de una sola empresa. Para eso, recibes:

**Un programa (`niveis.py`):**

| Pieza | Para qué sirve | Comando |
|---|---|---|
| Diagnóstico | Muestra lo que está bien, lo que falta y lo que necesitas revisar en cada nivel | `diagnostico` |
| Carpeta lista | Deja las instrucciones y las skills del proyecto en un lugar que varios programas leen | `pasta` |
| Prueba de cambio | Da la misma tarea a cada programa, en copias, y ejecuta tu prueba | `prova` |
| Cambio de modelo | Escribe la configuración de OpenCode | `modelo` |
| Robot | Lee una carpeta, escribe la respuesta en tu disco y prueba con otra IA si la primera falla | `robo` |
| Plan | Escribe el `MEU-PLANO.md` con lo que falta | `plano` |

**Y lo que viene incluido:**

- **[Ficha de los 4 niveles](FICHA.es.md)**: las preguntas que ningún programa responde por ti.
- **[Playbook](PLAYBOOK.es.md)**: el paso a paso, de la carpeta vacía al robot agendado.
- **[Para equipos](equipe/README.md)** (en portugués): una pantalla única para el equipo con Open WebUI (no probado por nosotros).
- **[Ejemplo](exemplo/)**: un taller de bicicletas ficticio para practicar el cambio.
- **[17 pruebas automáticas](testes/)**: verifican si el programa funciona en tu computadora.

## Cuánto cuesta

La guía y el kit son gratuitos. Lo que puede costar es la IA que elijas.

- **⚙️ Programa, sin IA:** `diagnostico`, `pasta`, `modelo`, `plano`, crear y agendar el robot, y las pruebas automáticas.
- **🧠 IA:** `prova` y `robo rodar` llaman a los programas que ya instalaste y consumen la cuota de tu plan.
- **🔌 Servicio externo:** solo si eliges el perfil `openrouter`, que se paga por uso. Consulta el precio en el sitio oficial.
- **Modelo en tu computadora:** sin cobro por uso; exige una máquina con memoria y consume energía.

---

## Instalación técnica

Un solo archivo, con la biblioteca estándar de Python 3.9+. Los comandos, los mensajes y los archivos que genera el programa están en portugués.

```bash
git clone https://github.com/linnoff88-dev/arckhe-ia-sem-dependencia
cd ia-sem-dependencia
python3 -m unittest discover -s testes -p 'teste_*.py'
python3 niveis.py diagnostico exemplo/oficina
```

Para tu proyecto, cambia `exemplo/oficina` por la carpeta de tu proyecto.

| Comando | ¿Cambia algo? |
|---|---|
| `diagnostico <carpeta>` | no |
| `pasta <proyecto> --simular` y después sin `--simular` | crea `AGENTS.md`, `CLAUDE.md`, `ESTADO.md` y copia las skills; el `CLAUDE.md` anterior queda en `CLAUDE.md.antes` |
| `prova <proyecto> --tarefa T.md --teste "cmd" --motores claude,agy --proteger testar.py` | la IA trabaja en copias, sin archivos secretos ni enlaces simbólicos |
| `modelo <proyecto> --perfil local --modelo NOME` | crea `opencode.json`; no sobrescribe |
| `robo criar <carpeta> --le <proyecto>` | crea la carpeta del robot |
| `robo rodar <carpeta>` | escribe en `saidas/` y en `execucoes.jsonl` |
| `robo agenda <carpeta> --hora 08:00` | no: solo muestra la línea del programador de tareas |
| `plano <proyecto>` | crea el `MEU-PLANO.md` |

Programas aceptados: `claude` (Claude Code), `codex`, `agy` (Antigravity CLI) y `opencode`.

**Precauciones.** La copia separa los archivos, pero no es una jaula: la IA se ejecuta con tu usuario. Para aislar de verdad, usa [caixa-do-agente](https://github.com/linnoff88-dev/caixa-do-agente). El robot pide solo lectura a cada programa, y quien lo cumple es el programa. Lo que lee va a la empresa que responde: no lo apuntes a una carpeta con datos de clientes sin revisar el contrato.

## El proceso, de principio a fin

1. ⚙️ Diagnóstico: `python3 niveis.py diagnostico <proyecto>`.
2. 🧠 Tú completas la [FICHA.es.md](FICHA.es.md) con lo que está en la nube.
3. ⚙️ Carpeta lista: `python3 niveis.py pasta <proyecto> --simular`, después sin `--simular`.
4. 🤖 Prueba de cambio: `python3 niveis.py prova …`.
5. 🧠 Tú eliges un segundo modelo y ⚙️ lo configuras con `python3 niveis.py modelo …`.
6. 🤖 Robot: `robo criar`, edita la `TAREFA.md`, `robo rodar`, lee la respuesta.
7. 🧠 Solo después, agéndalo con la línea de `robo agenda`.

## Qué se probó

El 24/12/2026, en Linux: 17 de 17 pruebas automáticas pasaron. Usan **programas de IA falsos**, que imitan respuesta, falta de cuota y demora. El cambio entre IA reales, macOS, Windows, Open WebUI y la configuración de OpenCode con un modelo respondiendo todavía no se han probado.

## Lo que este kit no hace

- No evita, no deshace y no elude el bloqueo de una cuenta. Si ocurrió, entra a la cuenta y apela; [no crees otra](https://support.claude.com/en/articles/8241253-safeguards-warnings-and-appeals).
- No conecta la suscripción de Claude a aplicaciones de terceros: los [términos](https://code.claude.com/docs/en/legal-and-compliance) no lo permiten.
- No copia tus conversaciones. Para eso existe [plano-b-da-ia](https://github.com/linnoff88-dev/plano-b-da-ia).

## Combina con

- [plano-b-da-ia](https://github.com/linnoff88-dev/plano-b-da-ia): guardar conversaciones y skills (nivel 1).
- [opencode-distri](https://github.com/linnoff88-dev/opencode-distri): instalar OpenCode igual en todas las máquinas (niveles 2 y 3).
- [seu-time-no-openbot](https://github.com/linnoff88-dev/seu-time-no-openbot): un equipo de agentes en tu computadora (nivel 4).

Proyecto educativo y gratuito de [ARCKHÉ AI](https://arckhe). Licencia MIT en el archivo `LICENSE`.
