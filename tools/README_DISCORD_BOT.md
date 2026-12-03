# 🤖 Guia de Configuração: Boss Discord Bot

Este bot permite que você converse com o **Boss (Antigravity)** em tempo real pelo **Discord**, com acesso total aos projetos `Codice-Corporativo` e `Canal Dark`.

---

## 🚀 Passo a Passo Rápido (Menos de 3 minutos)

### 1. Criar a Aplicação no Discord Developer Portal
1. Acesse: [Discord Developer Portal](https://discord.com/developers/applications) e faça login.
2. Clique no botão **"New Application"** no canto superior direito.
3. Dê um nome (ex: `Boss Antigravity` ou `Maestro`).

### 2. Configurar o Bot & Copiar o Token
1. No menu lateral esquerdo, clique em **Bot**.
2. Clique em **Reset Token** (ou *Copy Token*) e copie a chave gerada.
   > ⚠️ **Guarde esse token!** Ele é a senha do seu bot.
3. Role a página até a seção **Privileged Gateway Intents** e ATIVE:
   * [x] **MESSAGE CONTENT INTENT** *(Obrigatório para o bot ler suas mensagens)*.
4. Clique em **Save Changes** na barra verde que aparecer.

### 3. Convidar o Bot para o seu Servidor Discord
1. No menu lateral esquerdo, clique em **OAuth2** ➔ **URL Generator**.
2. Na caixa **Scopes**, marque:
   * [x] `bot`
3. Na caixa **Bot Permissions** que abrirá abaixo, marque:
   * [x] `Send Messages`
   * [x] `Read Messages/View Channels`
   * [x] `Read Message History`
4. Copie a URL gerada no final da página, cole no seu navegador e selecione o seu servidor do Discord para autorizar.

### 4. Iniciar o Bot no seu Computador
Você pode iniciar de duas formas:

#### Opção A (Via Variável de Ambiente no Terminal):
```powershell
$env:DISCORD_BOT_TOKEN="SEU_TOKEN_AQUI"
python D:\Documents\Codice-Corporativo\tools\discord_boss_bot.py
```

#### Opção B (Colocando o Token direto no script):
Abra `D:\Documents\Codice-Corporativo\tools\discord_boss_bot.py` e substitua `"SEU_TOKEN_AQUI"` pelo seu token na linha 23:
```python
DISCORD_TOKEN = os.getenv("DISCORD_BOT_TOKEN", "COLE_SEU_TOKEN_AQUI")
```
E execute:
```powershell
python D:\Documents\Codice-Corporativo\tools\discord_boss_bot.py
```

---

## 💬 Como Usar no Discord

* **No Servidor:** Basta marcar o bot em qualquer canal:  
  `@Boss qual é o status do episódio piloto da Theranos?`
* **Na Mensagem Direta (DM):** Você pode abrir a DM do bot e conversar diretamente com ele sem precisar marcar `@Boss`!
* **O que ele pode fazer:** Criar arquivos, verificar roteiros, acionar os agentes do canal, debugar códigos e tirar dúvidas de qualquer lugar pelo celular ou computador.
