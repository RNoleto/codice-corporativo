# 🎩 Como Abrir o Ambiente do Maestri em Casa

Este pacote contém toda a configuração do **Maestri** do projeto **Códice Corporativo**, incluindo a disposição espacial exata na tela, as conexões (*ropes*), os 5 agentes com seus devidos papéis, as 4 notas e os 4 portais de navegação.

---

## ⚡ Passo a Passo Rápido (Menos de 1 minuto)

### 1. No computador da sua casa:
Abra o terminal na pasta onde você clonou ou baixou o repositório do GitHub e execute:

```powershell
python config/maestri/setup_maestri.py
```
*(ou se preferir no PowerShell: `.\config\maestri\setup_maestri.ps1`)*

### 2. O que o script faz automaticamente:
1. **Detecta o caminho local da sua pasta** (caso o nome do usuário ou disco no computador de casa seja diferente).
2. **Instala a Partitura oficial** em `~/.maestri/partituras/` com o layout completo.
3. **Instala o arquivo de backup** `.maestribak` em `~/.maestri/backups/`.
4. **Configura o Workspace** em `~/.maestri/workspaces/` com todas as notas de produção.

### 3. Abrindo no aplicativo Maestri:
- Abra o aplicativo **Maestri**.
- O workspace **"Códice Corporativo"** já aparecerá no menu lateral. Basta clicar nele!
- **Alternativa via Partituras:** Se você já tiver outro workspace aberto, basta abrir a paleta de Partituras e clicar em **"Codice Corporativo"** (ou rodar no terminal `maestri partitura insert "Codice Corporativo"`).

---

## 🖥️ O que você verá no seu Canvas:

### 👥 5 Terminais de Agentes:
1. **Boss (Maestro):** O orquestrador central e coordenador da esteira.
2. **Radar (Pesquisa & Fact-Check):** Auditoria de dados históricos.
3. **Cronista (Roteiro):** Engenharia de retenção e roteiro em 5 atos.
4. **Vitrine (CTR & Embalagem):** Títulos, testes A/B/C e miniaturas.
5. **Cena (Direção de Arte & B-Rolls):** Curadoria visual e prompts de IA.

### 📝 4 Notas Adesivas (*Sticky Notes*):
1. **Status da Produção dos Atos:** Minutagens, links do vídeo no YouTube e agendamento.
2. **Brief & Anotações:** Linha editorial e premissa do canal.
3. **Equipe de Subagents:** Matriz de papéis e responsabilidades.
4. **Sugestões de Piloto:** Temas futuros e pesquisas de RPM.

### 🌐 4 Portais de Navegação (*Browser Portals*):
1. **Guia Operacional YouTube:** `assets/identidade-visual-showcase.html`
2. **Preview Vídeo Ato 1:** `player_ato1.html`
3. **Roteiro Adidas vs Puma:** `a-guerra-dos-irmaos-dassler-adidas-vs-puma.html`
4. **Login YouTube:** `https://accounts.google.com`

---

> 💡 **Nota de Segurança:** Nenhum token de acesso privado ou chave de API está exposto neste arquivo. O `.gitignore` protege todos os arquivos sensíveis (`token.json`, `client_secrets.json`, etc.).
