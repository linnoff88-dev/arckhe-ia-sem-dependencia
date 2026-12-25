# IA Sem Dependência

[![IA Sem Dependência: o seu trabalho com IA, sem depender de uma empresa só](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-ia-sem-dependencia/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Se a empresa da sua IA fechar a sua conta ou mudar as regras amanhã, o que continua funcionando? O IA Sem Dependência é um kit gratuito para montar o seu trabalho com IA em quatro níveis: os **arquivos**, o **programa** onde você pede, o **modelo** que responde e os **robôs** que trabalham sozinhos. Ele mostra o que falta em cada nível, prepara a pasta para mais de uma IA, compara programas na mesma tarefa e cria um robô seu, que tenta outra IA quando a primeira falha. Precisa de Python 3.9 ou mais novo e de pelo menos um programa de IA instalado.

## 📖 Guia de uso

Guia completo: **https://linnoff88-dev.github.io/arckhe-ia-sem-dependencia/guia/** · Construir do zero: **[PLAYBOOK.md](PLAYBOOK.md)** · Para preencher: **[FICHA.md](FICHA.md)**

## Peça para a sua IA fazer com você

```
Leia o repositório https://github.com/linnoff88-dev/arckhe-ia-sem-dependencia (README e niveis.py).
Me explique os 4 níveis em linguagem simples. Não mude nada ainda.
Depois do meu sim:
1. Baixe o kit e rode os testes.
2. Rode o diagnóstico na pasta do meu projeto e me diga o que falta em cada nível.
3. Me mostre o que o comando "pasta" faria (--simular). Só faça com o meu sim.
4. Me ajude a preencher a FICHA.md: o que está só na nuvem e quem roda cada modelo que eu uso.
5. Me ajude a criar um robô para uma tarefa minha. Rode uma vez e me mostre a resposta.
Não instale programa, não baixe modelo, não use chave paga e não agende nada sem eu pedir.
```

## Os 4 níveis

| Nível | A pergunta | O que o kit faz |
|---|---|---|
| 1. Arquivos | Onde está o meu trabalho? | Diagnóstico do que está no seu computador e lista do que só você consegue conferir na nuvem |
| 2. Programa (*harness*) | Consigo abrir a mesma pasta em outra IA? | `AGENTS.md` comum, `ESTADO.md` e a prova da mesma tarefa em cada programa |
| 3. Modelo (*inferência*) | Quem responde, e quem recebe o que eu envio? | Configuração do OpenCode para modelo local ou OpenRouter, sem chave no arquivo |
| 4. Robôs | O que trabalha sozinho é meu? | Robô com tarefa, memória e respostas em pasta sua, e uma fila de programas de reserva |

Pense num carro: o programa é o volante e o modelo é o motor. Na assinatura, os dois costumam vir da mesma empresa.

## O que vem no kit

Este kit serve para o seu trabalho com IA não depender de uma empresa só. Para isso, você recebe:

**Um programa (`niveis.py`):**

| Peça | Para que serve | Comando |
|---|---|---|
| Diagnóstico | Mostra o que está certo, o que falta e o que você precisa olhar em cada nível | `diagnostico` |
| Pasta pronta | Deixa as instruções e as skills do projeto num lugar que vários programas leem | `pasta` |
| Prova de troca | Dá a mesma tarefa a cada programa, em cópias, e roda o seu teste | `prova` |
| Troca de modelo | Escreve a configuração do OpenCode | `modelo` |
| Robô | Lê uma pasta, escreve a resposta no seu disco e tenta outra IA se a primeira falhar | `robo` |
| Plano | Escreve o `MEU-PLANO.md` com o que falta | `plano` |

**E o que vem junto:**

- **[Ficha dos 4 níveis](FICHA.md)**: as perguntas que nenhum programa responde por você.
- **[Playbook](PLAYBOOK.md)**: o passo a passo, da pasta vazia ao robô agendado.
- **[Para equipe](equipe/README.md)**: uma tela única para o time com o Open WebUI (não testado por nós).
- **[Exemplo](exemplo/)**: uma oficina de bicicletas fictícia para treinar a troca.
- **[17 testes](testes/)**: conferem se o programa funciona no seu computador.

## Quanto custa

O guia e o kit são gratuitos. O que pode custar é a IA que você escolher.

- **⚙️ Programa, sem IA:** `diagnostico`, `pasta`, `modelo`, `plano`, criar e agendar o robô, e os testes.
- **🧠 IA:** `prova` e `robo rodar` chamam os programas que você já instalou e gastam a cota do seu plano.
- **🔌 Serviço externo:** só se você escolher o perfil `openrouter`, que é pago por uso. Confira o preço no site oficial.
- **Modelo no seu computador:** sem cobrança por uso; exige máquina com memória e gasta energia.

---

## Instalação técnica

Um arquivo só, com a biblioteca padrão do Python 3.9+.

```bash
git clone https://github.com/linnoff88-dev/arckhe-ia-sem-dependencia
cd ia-sem-dependencia
python3 -m unittest discover -s testes -p 'teste_*.py'
python3 niveis.py diagnostico exemplo/oficina
```

Para o seu projeto, troque `exemplo/oficina` pela pasta dele.

| Comando | Muda algo? |
|---|---|
| `diagnostico <pasta>` | não |
| `pasta <projeto> --simular` e depois sem `--simular` | cria `AGENTS.md`, `CLAUDE.md`, `ESTADO.md` e copia as skills; o `CLAUDE.md` antigo fica em `CLAUDE.md.antes` |
| `prova <projeto> --tarefa T.md --teste "cmd" --motores claude,agy --proteger testar.py` | a IA trabalha em cópias, sem segredos nem atalhos |
| `modelo <projeto> --perfil local --modelo NOME` | cria `opencode.json`; não sobrescreve |
| `robo criar <pasta> --le <projeto>` | cria a pasta do robô |
| `robo rodar <pasta>` | escreve em `saidas/` e em `execucoes.jsonl` |
| `robo agenda <pasta> --hora 08:00` | não: só mostra a linha do agendador |
| `plano <projeto>` | cria o `MEU-PLANO.md` |

Programas aceitos: `claude` (Claude Code), `codex`, `agy` (Antigravity CLI) e `opencode`.

**Cuidados.** A cópia separa os arquivos, mas não é uma cela: a IA roda com o seu usuário. Para isolar de verdade, use o [caixa-do-agente](https://github.com/linnoff88-dev/arckhe-caixa-do-agente). O robô pede só leitura a cada programa, e quem cumpre é o programa. O que ele lê vai para a empresa que responde: não aponte para pasta com dado de cliente sem conferir o contrato.

## O processo, do início ao fim

1. ⚙️ Diagnóstico: `python3 niveis.py diagnostico <projeto>`.
2. 🧠 Você preenche a [FICHA.md](FICHA.md) com o que está na nuvem.
3. ⚙️ Pasta pronta: `python3 niveis.py pasta <projeto> --simular`, depois sem `--simular`.
4. 🤖 Prova de troca: `python3 niveis.py prova …`.
5. 🧠 Você escolhe um segundo modelo e ⚙️ configura com `python3 niveis.py modelo …`.
6. 🤖 Robô: `robo criar`, edite a `TAREFA.md`, `robo rodar`, leia a resposta.
7. 🧠 Só depois, agende com a linha de `robo agenda`.

## O que foi testado

Em 24/12/2026, em Linux: 17 de 17 testes automáticos passaram. Eles usam **programas de IA falsos**, que imitam resposta, falta de cota e demora. A troca entre IAs de verdade, o macOS, o Windows, o Open WebUI e a configuração do OpenCode com um modelo respondendo ainda não foram testados.

## O que este kit não faz

- Não evita, não desfaz e não contorna bloqueio de conta. Se aconteceu, entre na conta e recorra; [não crie outra](https://support.claude.com/en/articles/8241253-safeguards-warnings-and-appeals).
- Não liga a assinatura do Claude em aplicativo de terceiros: os [termos](https://code.claude.com/docs/en/legal-and-compliance) não permitem.
- Não copia as suas conversas. Para isso existe o [plano-b-da-ia](https://github.com/linnoff88-dev/arckhe-plano-b-da-ia).

## Combina com

- [plano-b-da-ia](https://github.com/linnoff88-dev/arckhe-plano-b-da-ia): guardar conversas e skills (nível 1).
- [opencode-distri](https://github.com/linnoff88-dev/arckhe-opencode-distri): instalar o OpenCode igual em todas as máquinas (níveis 2 e 3).
- [seu-time-no-openbot](https://github.com/linnoff88-dev/arckhe-seu-time-no-openbot): um time de agentes no seu computador (nível 4).

Projeto educacional e gratuito do [ARCKHÉ AI](https://github.com/linnoff88-dev/arckhe-ia-sem-dependencia). Licença MIT no arquivo `LICENSE`.
