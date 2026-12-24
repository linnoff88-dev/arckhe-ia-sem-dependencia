# Para equipe: uma tela só para o time

**Não testado por nós.** Montado pela documentação oficial em 24/12/2026.

O [Open WebUI](https://github.com/open-webui/open-webui) é um servidor que você instala uma vez. O time entra pelo navegador, e você liga ali o modelo que quiser (Ollama, OpenRouter ou outro serviço compatível).

- **Pessoas:** papéis (administrador, usuário, pendente), grupos e permissões.
- **Trabalho comum:** prompts e skills nascem privados e podem ser compartilhados com pessoas ou grupos.
- **Licença:** própria, com regra de marca. Trocar o nome ou o logotipo só é permitido com até 50 usuários em 30 dias, com autorização por escrito ou com licença empresarial. [Leia a licença](https://github.com/open-webui/open-webui/blob/main/LICENSE).

## Subir

Precisa de Docker.

```bash
cd equipe
export WEBUI_SECRET_KEY="$(openssl rand -hex 32)"   # guarde este valor num cofre de senhas
docker compose up -d
```

Abra `http://127.0.0.1:3000`. A primeira conta criada deve ser a sua: confira no painel que ela é administradora.

O arquivo abre a porta **só neste computador**. Para o time entrar de fora, ponha antes uma conexão segura (HTTPS ou VPN). Não publique a porta direto na internet, e mantenha o programa atualizado: em maio de 2026 saiu um [aviso crítico no login por LDAP](https://github.com/advisories/GHSA-2r4p-jpmg-48f4).

## Parar

`docker compose down` para o servidor e mantém os dados. Não use `-v`: ele apaga tudo.
