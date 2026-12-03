import subprocess

content = """# 🎬 Status da Produção · Episódio 01 (Adidas vs Puma) - ESTREIA HOJE ÀS 19H00! 🚀

- **Status YouTube:** 📅 **AGENDADO / PROGRAMADO PARA HOJE**
- **Data & Hora de Estreia:** 🗓️ **Hoje, 18/11/2026 às 19:00 BRT** (22:00 UTC)
- **Link Direto do Vídeo:** https://youtu.be/_QXRHMA6U5I
- **Painel YouTube Studio:** https://studio.youtube.com/video/_QXRHMA6U5I/edit
- **Título Oficial:** "O Ódio Entre 2 Irmãos que Criou um Império de 50 Bilhões"
- **Duração do Episódio:** 14m54s (Master Aprovado)

🎨 **Novas Artes Criadas (Passo 2):**
- **Imagem de Capa (Documentário):** `assets/capa_documentario_completo.jpg` (Pôster Cinematográfico 1920x1080)
- **Imagem de Miniatura (YouTube CTR):** `thumbnail_youtube.jpg` / `assets/miniatura_youtube_v2.jpg` (1920x1080)

⏱️ **Capítulos & Minutagens Sincronizadas:**
- 00:00 - Ato 1: O Gancho Fatal & Herzogenaurach
- 01:30 - Ato 2: A Gênese & A Audácia de Berlim
- 04:41 - Ato 3: A Fratura da Guerra & O Bunker
- 08:10 - Ato 4: Guerras Globais & O Milagre de Berna
- 12:12 - Ato 5: O Desfecho & A Lição Moral
"""

res = subprocess.run(["maestri", "note", "write", "Status da Produção dos Atos", content], capture_output=True, text=True, encoding="utf-8")
print("STDOUT:", res.stdout)
print("STDERR:", res.stderr)


