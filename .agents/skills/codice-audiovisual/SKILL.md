---
name: codice-audiovisual
description: >-
  Engenharia sonora, síntese neural de voz e esteira de renderização de vídeo cinematográfico para o Códice Corporativo.
  Use para síntese de áudio com Edge-TTS pt-BR-AntonioNeural, sound design procedural (SFX de impacto, texturas físicas e trilha drone multi-estágio) e renderização de vídeo long-form 1080p24 e Shorts 9:16.
---

# 🎬 Skill: Engenharia Audiovisual & Renderização · Códice Corporativo

Esta skill documenta o pipeline de síntese de voz, sound design e renderização em alta performance do **Códice Corporativo**.

---

## 1. 🎙️ Síntese Neural de Voz (Edge-TTS)

* **Voz Oficial:** `pt-BR-AntonioNeural` (tom investigativo, firme, cinematográfico e solene).
* **Parâmetros de Áudio:**
  * Taxa de amostragem: 44.100 Hz ou 48.000 Hz estéreo.
  * Micropausa de cadência: Inserir silêncio pad de **0.3 segundos** entre frases e cortes para respiração natural do locutor e transições limpas.
  * Criação segura de pastas com `.mkdir(parents=True, exist_ok=True)`.

---

## 2. 🎧 Sound Design & Trilha Dinâmica Multi-Estágio (Regra 17)

É expressamente proibido usar uma trilha sonora única e monótona durante todo o documentário. A música deve evoluir em 5 estágios dramáticos conforme o arco dos Atos:

### A. Trilha Sonora Harmônica Procedural (Cinematic Drone):
1. **Ato I (Intriga & Suspense):** Drone 52Hz/78Hz misterioso, sub-graves densos e atmosfera de conspiração a portas fechadas.
2. **Ato II (Origem & Caos Criativo):** Modulação harmônica com pulso rítmico sutil (LFO 1.2Hz), transmitindo atrito, ambição e criação.
3. **Ato III (Aceleração, Guerra & Clímax):** Tensão máxima com batida rítmica acelerada (2.4Hz) e frequências agudas pulsantes (o ataque hostil / a crise no mercado).
4. **Ato IV (Capitulação & Derrota):** Tom menor soturno (48Hz/72Hz), desaceleração e peso de derrota / cerco governamental.
5. **Ato V (Triunfo, Magnitude & Julgamento):** Resolução harmônica grandiosa (65Hz/98Hz/130Hz), sensação de magnitude e veredito final.

### B. Efeitos Sonoros Pontuais (SFX Sincronizados):
* **Impactos Sub-Grave (*Sub-Bass Hits*):** Explosão de sub-grave (80Hz a 35Hz com decaimento exponencial) sincronizada no aparecimento de grandes números de faturamento, quantias bilionárias e no surgimento dos Lower Thirds.
* **Transições Cinematográficas (*Whooshes/Swooshes*):** Efeito de vento e passagem em cortes de cena e entradas de títulos.
* **Texturas Físicas (*Paper & Typewriter*):** Som de papel batendo na mesa ao projetar recortes de imprensa e documentos confidenciais.

### C. Calibração de Mixagem:
* Locução neural: **Volume 1.0 (0 dB)** — clareza total em primeiro plano.
* Trilha ambiente: **Volume 0.16 a 0.18 (-15 dB)** — presença contínua sem cobrir a fala.
* SFX pontuais: **Volume 0.25 a 0.35 (-10 dB)** — impacto nítido sem saturação (*zero clipping*).

---

## 3. 🎥 Renderização Ken Burns 1080p24 (Regra 17, 19 e 20)

* **Resolução e Framerate:** 1920x1080 a 24 fps (estética de cinema). Codec: `libx264` (CRF 18, preset `slow`) e áudio `aac` a 192 kbps.
* **Movimento Ken Burns Sutil:**
  * Zoom lento e contínuo (escala de 1.00 para 1.06 ou 1.08).
  * Parallax 2.5D: em fotos recortadas com Documentary Canvas, a camada de fundo desfocada move-se em velocidade diferencial em relação ao primeiro plano.
* **Marca D'água Tática (Regra 16 & 20):**
  * Presente no canto superior direito de cada corte.
  * Dimensões: **48x48px** (`assets/logo/logo_wm_48.png`) com opacidade de 85%.
  * Alinhamento milimétrico ao lado da tag textual do canal e episódio (`CÓDICE CORPORATIVO · EP XX`).
* **HUDs e Lower Thirds Exclusivamente Animados no Topo (Regra 19):**
  * **PROIBIDO QUEIMAR HUD ESTÁTICO NA BASE DAS IMAGENS BASE.**
  * O HUD entra suavemente a partir de `t = 0.5s` com animação slide-in, permanece durante o corte e sai com fade-out nos últimos 0.4s.

---

## 4. 📱 Renderização de Shorts Verticais (9:16)

* **Resolução:** 1080x1920 a 24 fps.
* **Duração Rígida:** Entre **50 e 59 segundos** (topo de funil com retenção acelerada).
* **Estrutura:** Gancho brutal nos primeiros 3 segundos, dinamismo com cortes a cada 3 a 5 segundos, legendas cinéticas em amarelo/branco e gancho final remetendo ao documentário completo no canal.
