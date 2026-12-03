import os
from pathlib import Path

HTML_CONTENT = r'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Códice Corporativo · Manual de Identidade Visual, Sistema Cênico & Sound Design</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800;900&family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet">
  <style>
    :root {
      --bg-void: #05070A;
      --bg-onyx: #07090E;
      --bg-card: rgba(14, 19, 27, 0.94);
      --bg-card-hover: rgba(20, 27, 38, 0.98);
      --bg-fume: rgba(14, 19, 27, 0.88);
      
      --carmine-primary: #DC2626;
      --carmine-glow: rgba(220, 38, 38, 0.35);
      --carmine-dim: rgba(220, 38, 38, 0.15);
      --carmine-border: rgba(220, 38, 38, 0.38);

      --gold-primary: #D4AF37;
      --gold-light: #F3E5AB;
      --gold-dim: rgba(212, 175, 55, 0.15);
      --gold-border: rgba(212, 175, 55, 0.40);
      --gold-glow: rgba(212, 175, 55, 0.25);

      --amber-accent: #E5A93C;
      --success-green: #10B981;
      --info-blue: #38BDF8;

      --text-white: #F8FAFC;
      --text-secondary: #94A3B8;
      --text-muted: #64748B;
      --border-subtle: rgba(255, 255, 255, 0.08);

      --font-display: 'Cinzel', Georgia, serif;
      --font-body: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      --font-mono: 'JetBrains Mono', monospace;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      background-color: var(--bg-void);
      color: var(--text-white);
      font-family: var(--font-body);
      line-height: 1.6;
      padding: 24px 16px;
      background-image: 
        radial-gradient(circle at 10% 8%, rgba(220, 38, 38, 0.08) 0%, transparent 45%),
        radial-gradient(circle at 90% 92%, rgba(212, 175, 55, 0.07) 0%, transparent 45%),
        linear-gradient(180deg, #05070A 0%, #07090E 100%);
      background-attachment: fixed;
      min-height: 100vh;
    }

    .container {
      max-width: 1360px;
      margin: 0 auto;
    }

    /* HEADER EXECUTIVO */
    header {
      border-bottom: 1px solid var(--gold-border);
      padding-bottom: 24px;
      margin-bottom: 24px;
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: flex-end;
      gap: 16px;
      position: relative;
    }

    .header-left {
      max-width: 820px;
    }

    .brand-badge {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      background: var(--carmine-dim);
      border: 1px solid var(--carmine-primary);
      color: #FCA5A5;
      font-family: var(--font-mono);
      font-size: 11px;
      font-weight: 700;
      letter-spacing: 2px;
      text-transform: uppercase;
      padding: 5px 14px;
      border-radius: 4px;
      margin-bottom: 12px;
    }

    .brand-badge::before {
      content: "●";
      color: var(--carmine-primary);
      animation: pulse 1.8s infinite;
    }

    @keyframes pulse {
      0%, 100% { opacity: 1; transform: scale(1); }
      50% { opacity: 0.4; transform: scale(0.85); }
    }

    h1 {
      font-family: var(--font-display);
      font-size: clamp(26px, 4vw, 38px);
      font-weight: 900;
      letter-spacing: -0.5px;
      line-height: 1.15;
      margin-bottom: 8px;
    }

    h1 span.gold { color: var(--gold-primary); text-shadow: 0 0 20px var(--gold-glow); }
    h1 span.carmine { color: var(--carmine-primary); text-shadow: 0 0 20px var(--carmine-glow); }

    .header-sub {
      color: var(--text-secondary);
      font-size: 15px;
      font-weight: 400;
    }

    .metric-pills-row {
      display: flex;
      gap: 10px;
      flex-wrap: wrap;
    }

    .metric-pill {
      background: var(--bg-card);
      border: 1px solid var(--border-subtle);
      border-top: 2px solid var(--gold-primary);
      padding: 10px 16px;
      border-radius: 6px;
      display: flex;
      flex-direction: column;
      box-shadow: 0 6px 16px rgba(0, 0, 0, 0.4);
    }

    .metric-pill span:first-child {
      color: var(--text-muted);
      font-size: 10px;
      font-family: var(--font-mono);
      text-transform: uppercase;
      letter-spacing: 1px;
    }

    .metric-pill span:last-child {
      color: var(--gold-light);
      font-family: var(--font-mono);
      font-weight: 700;
      font-size: 13.5px;
    }

    /* BARRA DE NAVEGAÇÃO STICKY */
    .tabs-wrapper {
      position: sticky;
      top: 12px;
      z-index: 200;
      background: rgba(7, 9, 14, 0.95);
      backdrop-filter: blur(12px);
      padding: 6px;
      border-radius: 8px;
      border: 1px solid var(--border-subtle);
      margin-bottom: 28px;
      box-shadow: 0 8px 30px rgba(0, 0, 0, 0.6);
    }

    .tabs-nav {
      display: flex;
      gap: 6px;
      overflow-x: auto;
      scrollbar-width: none;
    }

    .tabs-nav::-webkit-scrollbar { display: none; }

    .tab-btn {
      flex: 1;
      min-width: 170px;
      background: rgba(20, 26, 36, 0.6);
      border: 1px solid rgba(255, 255, 255, 0.05);
      color: var(--text-secondary);
      font-family: var(--font-body);
      font-size: 13px;
      font-weight: 600;
      padding: 12px 14px;
      border-radius: 6px;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      white-space: nowrap;
      transition: all 0.25s ease;
      user-select: none;
    }

    .tab-btn:hover {
      background: rgba(30, 41, 59, 0.8);
      color: var(--text-white);
      border-color: rgba(212, 175, 55, 0.3);
    }

    .tab-btn.active {
      background: linear-gradient(135deg, rgba(220, 38, 38, 0.25) 0%, rgba(212, 175, 55, 0.25) 100%);
      color: #FFF;
      border: 1px solid var(--gold-primary);
      box-shadow: 0 0 14px rgba(212, 175, 55, 0.2);
    }

    /* CONTEÚDO DAS ABAS */
    .tab-content {
      display: none;
      animation: fadeIn 0.3s ease;
    }

    .tab-content.active {
      display: block;
    }

    @keyframes fadeIn {
      from { opacity: 0; transform: translateY(6px); }
      to { opacity: 1; transform: translateY(0); }
    }

    /* CARDS & GRIDS */
    .section-card {
      background: var(--bg-card);
      border: 1px solid var(--border-subtle);
      border-radius: 10px;
      padding: 24px;
      margin-bottom: 24px;
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.4);
      position: relative;
    }

    .card-title {
      font-family: var(--font-display);
      font-size: 20px;
      font-weight: 700;
      color: var(--gold-primary);
      margin-bottom: 16px;
      display: flex;
      align-items: center;
      gap: 10px;
      border-bottom: 1px solid rgba(212, 175, 55, 0.2);
      padding-bottom: 10px;
    }

    .grid-2 {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(360px, 1fr));
      gap: 20px;
    }

    .grid-3 {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
      gap: 18px;
    }

    .grid-4 {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 16px;
    }

    /* PALETA DE CORES */
    .color-swatch-card {
      background: #0B0E14;
      border: 1px solid rgba(255, 255, 255, 0.08);
      border-radius: 8px;
      overflow: hidden;
      transition: transform 0.2s, border-color 0.2s;
      cursor: pointer;
    }

    .color-swatch-card:hover {
      transform: translateY(-3px);
      border-color: var(--gold-primary);
    }

    .color-preview {
      height: 90px;
      width: 100%;
      position: relative;
      display: flex;
      align-items: flex-end;
      padding: 10px;
    }

    .color-preview-badge {
      background: rgba(0, 0, 0, 0.65);
      backdrop-filter: blur(4px);
      color: #FFF;
      font-family: var(--font-mono);
      font-size: 11px;
      padding: 3px 8px;
      border-radius: 4px;
    }

    .color-meta {
      padding: 12px;
    }

    .color-name {
      font-family: var(--font-display);
      font-size: 15px;
      font-weight: 700;
      color: #FFF;
      margin-bottom: 4px;
    }

    .color-role {
      font-size: 12px;
      color: var(--text-secondary);
      margin-bottom: 8px;
      min-height: 34px;
    }

    .color-code-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      background: rgba(255, 255, 255, 0.04);
      padding: 6px 10px;
      border-radius: 4px;
      font-family: var(--font-mono);
      font-size: 12px;
      color: var(--gold-light);
    }

    .copy-icon-btn {
      background: transparent;
      border: none;
      color: var(--text-muted);
      cursor: pointer;
      font-size: 11px;
      padding: 2px 4px;
      border-radius: 3px;
    }

    .copy-icon-btn:hover {
      color: var(--gold-primary);
    }

    /* TIPOGRAFIA SHOWCASE */
    .typo-spec-card {
      background: rgba(14, 19, 27, 0.8);
      border: 1px solid var(--border-subtle);
      border-radius: 8px;
      padding: 20px;
    }

    .typo-sample-display {
      font-family: var(--font-display);
      font-size: 32px;
      font-weight: 800;
      color: var(--gold-primary);
      margin-bottom: 8px;
      line-height: 1.2;
    }

    .typo-sample-body {
      font-family: var(--font-body);
      font-size: 18px;
      color: var(--text-white);
      margin-bottom: 8px;
      line-height: 1.5;
    }

    .typo-sample-mono {
      font-family: var(--font-mono);
      font-size: 16px;
      color: #38BDF8;
      margin-bottom: 8px;
    }

    /* ELEMENTOS VISUAIS: HUDS E SPLIT-SCREEN */
    .hud-simulator-box {
      background: #000;
      border: 1px solid var(--gold-border);
      border-radius: 8px;
      position: relative;
      overflow: hidden;
      min-height: 360px;
      background-image: 
        radial-gradient(circle at 50% 50%, rgba(20, 26, 36, 0.4) 0%, #030407 100%),
        repeating-linear-gradient(0deg, rgba(255,255,255,0.015) 0px, rgba(255,255,255,0.015) 1px, transparent 1px, transparent 2px);
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      padding: 24px;
    }

    .hud-sample-corner {
      position: absolute;
      width: 24px;
      height: 24px;
      border: 2px solid var(--gold-primary);
      pointer-events: none;
    }

    .hud-corner-tl { top: 12px; left: 12px; border-right: none; border-bottom: none; }
    .hud-corner-tr { top: 12px; right: 12px; border-left: none; border-bottom: none; }
    .hud-corner-bl { bottom: 12px; left: 12px; border-right: none; border-top: none; }
    .hud-corner-br { bottom: 12px; right: 12px; border-left: none; border-top: none; }

    /* LOWER THIRD OFICIAL: VIDRO FUMÊ COM BORDA OURO */
    .official-lower-third {
      align-self: flex-start;
      margin-top: auto;
      background: var(--bg-fume);
      border: 1px solid var(--gold-border);
      border-left: 4px solid var(--gold-primary);
      box-shadow: 0 8px 32px rgba(0, 0, 0, 0.7), inset 0 0 12px rgba(212, 175, 55, 0.08);
      backdrop-filter: blur(16px);
      -webkit-backdrop-filter: blur(16px);
      padding: 14px 22px;
      border-radius: 4px;
      max-width: 480px;
      position: relative;
      animation: slideInHud 0.6s cubic-bezier(0.16, 1, 0.3, 1);
    }

    @keyframes slideInHud {
      from { opacity: 0; transform: translateX(-30px); }
      to { opacity: 1; transform: translateX(0); }
    }

    .l3-tag {
      font-family: var(--font-mono);
      font-size: 10px;
      font-weight: 700;
      color: var(--gold-primary);
      letter-spacing: 1.5px;
      text-transform: uppercase;
      display: flex;
      align-items: center;
      gap: 6px;
      margin-bottom: 4px;
    }

    .l3-title {
      font-family: var(--font-display);
      font-size: 18px;
      font-weight: 800;
      color: #FFF;
      letter-spacing: 0.5px;
      line-height: 1.2;
    }

    .l3-subtitle {
      font-size: 12.5px;
      color: var(--text-secondary);
      font-weight: 500;
      margin-top: 3px;
    }

    .l3-timestamp {
      margin-top: 6px;
      font-family: var(--font-mono);
      font-size: 11px;
      color: var(--amber-accent);
      border-top: 1px dashed rgba(212, 175, 55, 0.25);
      padding-top: 5px;
      display: flex;
      justify-content: space-between;
    }

    /* SPLIT-SCREEN 50/50 SIMULATOR */
    .split-simulator-container {
      position: relative;
      width: 100%;
      height: 280px;
      border: 1px solid var(--gold-border);
      border-radius: 8px;
      overflow: hidden;
      background: #000;
    }

    .split-half {
      position: absolute;
      top: 0;
      height: 100%;
      display: flex;
      flex-direction: column;
      justify-content: flex-end;
      padding: 16px;
      background-size: cover;
      background-position: center;
    }

    .split-left {
      left: 0;
      width: 50%;
      background: linear-gradient(180deg, rgba(220, 38, 38, 0.15) 0%, rgba(7, 9, 14, 0.95) 100%), #140808;
      border-right: 2px solid var(--gold-primary);
    }

    .split-right {
      right: 0;
      width: 50%;
      background: linear-gradient(180deg, rgba(212, 175, 55, 0.15) 0%, rgba(7, 9, 14, 0.95) 100%), #110F07;
    }

    /* SOUND DESIGN CONSOLE */
    .sfx-card {
      background: rgba(14, 19, 27, 0.9);
      border: 1px solid var(--border-subtle);
      border-radius: 8px;
      padding: 16px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      transition: all 0.2s ease;
      position: relative;
    }

    .sfx-card:hover {
      border-color: var(--carmine-primary);
      background: rgba(22, 28, 38, 0.95);
      transform: translateY(-2px);
    }

    .sfx-header {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      margin-bottom: 8px;
    }

    .sfx-name {
      font-family: var(--font-mono);
      font-size: 13.5px;
      font-weight: 700;
      color: var(--text-white);
    }

    .sfx-category {
      font-size: 10px;
      font-family: var(--font-mono);
      color: var(--gold-primary);
      background: var(--gold-dim);
      border: 1px solid var(--gold-border);
      padding: 2px 6px;
      border-radius: 3px;
      text-transform: uppercase;
    }

    .sfx-desc {
      font-size: 12px;
      color: var(--text-secondary);
      line-height: 1.4;
      margin-bottom: 12px;
      min-height: 36px;
    }

    .sfx-controls {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      border-top: 1px solid rgba(255, 255, 255, 0.05);
      padding-top: 10px;
    }

    .btn-play-sfx {
      background: linear-gradient(135deg, #DC2626 0%, #991B1B 100%);
      color: #FFF;
      border: none;
      padding: 7px 14px;
      border-radius: 4px;
      font-family: var(--font-mono);
      font-size: 11.5px;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: all 0.15s ease;
      box-shadow: 0 4px 10px rgba(220, 38, 38, 0.3);
    }

    .btn-play-sfx:hover {
      background: #EF4444;
      transform: scale(1.03);
    }

    .sfx-timing {
      font-family: var(--font-mono);
      font-size: 11px;
      color: var(--text-muted);
    }

    /* REGRAS DE ARTE DO CENA */
    .rule-card {
      background: rgba(18, 23, 33, 0.9);
      border-left: 4px solid var(--carmine-primary);
      border-radius: 0 8px 8px 0;
      padding: 18px 20px;
      margin-bottom: 14px;
      border-top: 1px solid var(--border-subtle);
      border-right: 1px solid var(--border-subtle);
      border-bottom: 1px solid var(--border-subtle);
    }

    .rule-card.gold {
      border-left-color: var(--gold-primary);
    }

    .rule-title {
      font-family: var(--font-display);
      font-size: 16px;
      font-weight: 700;
      color: #FFF;
      margin-bottom: 6px;
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .rule-card p {
      font-size: 13.5px;
      color: var(--text-secondary);
      line-height: 1.5;
    }

    /* BANNER & SAFE AREA */
    .banner-preview-frame {
      width: 100%;
      border-radius: 8px;
      border: 1px solid var(--gold-border);
      position: relative;
      overflow: hidden;
      background: #000;
    }

    .banner-preview-frame img {
      width: 100%;
      height: auto;
      display: block;
      transition: filter 0.3s;
    }

    /* COPY BLOCK COM BOTÃO */
    .copy-block {
      background: #05070A;
      border: 1px solid var(--border-subtle);
      border-radius: 6px;
      padding: 16px;
      font-family: var(--font-mono);
      font-size: 12.5px;
      color: #E2E8F0;
      white-space: pre-wrap;
      word-break: break-word;
      line-height: 1.6;
      max-height: 380px;
      overflow-y: auto;
      position: relative;
    }

    .btn-copy-action {
      position: absolute;
      top: 12px;
      right: 12px;
      background: var(--gold-dim);
      border: 1px solid var(--gold-primary);
      color: var(--gold-light);
      padding: 6px 12px;
      border-radius: 4px;
      font-family: var(--font-mono);
      font-size: 11px;
      font-weight: 700;
      cursor: pointer;
      transition: all 0.2s;
    }

    .btn-copy-action:hover {
      background: var(--gold-primary);
      color: #000;
    }

    /* FOOTER */
    footer {
      border-top: 1px solid var(--border-subtle);
      padding-top: 24px;
      margin-top: 40px;
      text-align: center;
      color: var(--text-muted);
      font-size: 12px;
      font-family: var(--font-mono);
      letter-spacing: 1px;
    }

    /* TOAST FEEDBACK */
    #toast-msg {
      position: fixed;
      bottom: 24px;
      right: 24px;
      background: var(--gold-primary);
      color: #000;
      font-family: var(--font-mono);
      font-weight: 700;
      font-size: 12px;
      padding: 10px 18px;
      border-radius: 6px;
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.6);
      transform: translateY(100px);
      opacity: 0;
      transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
      z-index: 9999;
    }

    #toast-msg.show {
      transform: translateY(0);
      opacity: 1;
    }
  </style>
</head>
<body>

<div class="container">

  <!-- HEADER EXECUTIVO -->
  <header>
    <div class="header-left">
      <div class="brand-badge">CONFIDENCIAL // DIRETORIA DE ARTE CÓDICE</div>
      <h1><span class="carmine">CÓDICE</span> <span class="gold">CORPORATIVO</span></h1>
      <p class="header-sub">Manual Oficial de Identidade de Marca, Sistema Cênico & Engenharia Sonora · @codicecorporativo</p>
    </div>
    <div class="metric-pills-row">
      <div class="metric-pill">
        <span>ESTADO DA MARCA</span>
        <span>HOMOLOGADO 100%</span>
      </div>
      <div class="metric-pill">
        <span>PACING DE RETENÇÃO</span>
        <span>8 a 10s / CORTE</span>
      </div>
      <div class="metric-pill">
        <span>VOZ DO CANAL</span>
        <span>ANTONIO NEURAL (-4%)</span>
      </div>
      <div class="metric-pill">
        <span>PADRÃO MASTER</span>
        <span>1080P · 16:9 NATIVO</span>
      </div>
    </div>
  </header>

  <!-- NAVEGAÇÃO STICKY POR ABAS -->
  <div class="tabs-wrapper">
    <nav class="tabs-nav">
      <button class="tab-btn active" onclick="switchTab(0)">
        <span>🏛️</span> Manifesto & Tese
      </button>
      <button class="tab-btn" onclick="switchTab(1)">
        <span>🎨</span> Cores, Logo & Tipografia
      </button>
      <button class="tab-btn" onclick="switchTab(2)">
        <span>📐</span> Sistema Cênico & HUDs
      </button>
      <button class="tab-btn" onclick="switchTab(3)">
        <span>🔊</span> Sound Design & SFX
      </button>
      <button class="tab-btn" onclick="switchTab(4)">
        <span>📦</span> Packaging & CTR
      </button>
      <button class="tab-btn" onclick="switchTab(5)">
        <span>🎬</span> Banner & Safe Area
      </button>
    </nav>
  </div>

  <!-- ABA 1: MANIFESTO & TESE -->
  <div class="tab-content active" id="tab-0">
    <div class="section-card">
      <div class="card-title"><span>🏛️</span> Manifesto Editorial & Tese de Negócios</div>
      <div class="grid-2">
        <div>
          <h3 style="font-family: var(--font-display); color: #FFF; font-size: 18px; margin-bottom: 10px;">A Proposta Única de Valor (UVP)</h3>
          <p style="color: var(--text-secondary); font-size: 14px; margin-bottom: 14px;">
            O <strong>Códice Corporativo</strong> não é um canal genérico de curiosidades ou notícias de negócios. É uma <strong>sala pericial de investigação corporativa</strong>. Analisamos impérios industriais, fraudes contábeis, traições familiares e guerras de mercado sob a ótica de um dossiê criminal confidencial.
          </p>
          <div class="rule-card">
            <div class="rule-title">🩸 O Tom Narrativo: Chiaroscuro Forense</div>
            <p>Narrador solene, ritmo de revelação pericial, sem enrolação. A cadência oscila entre 145 e 155 palavras por minuto com pausas calculadas para absorção do impacto financeiro ou moral.</p>
          </div>
          <div class="rule-card gold">
            <div class="rule-title">⚖️ A Estrutura Dramática em 5 Atos</div>
            <p><strong>Ato 1: O Gancho Fatal & O Erro de Soberba</strong> (00:00 - 02:30)<br>
            <strong>Ato 2: As Origens & O Nascimento da Obsessão</strong> (02:30 - 05:00)<br>
            <strong>Ato 3: A Ruptura, Conspiração & O Primeiro Golpe</strong> (05:00 - 08:00)<br>
            <strong>Ato 4: O Clímax & A Maior Batalha de Mercado</strong> (08:00 - 11:30)<br>
            <strong>Ato 5: A Queda, O Legado & A Lição Moral</strong> (11:30 - 15:00)</p>
          </div>
        </div>

        <div>
          <h3 style="font-family: var(--font-display); color: #FFF; font-size: 18px; margin-bottom: 10px;">Descrição Oficial do Canal (YouTube Studio)</h3>
          <div class="copy-block" style="position: relative;">
            <button class="btn-copy-action" onclick="copyText('yt-desc-content')">COPIAR TEXTO</button>
            <div id="yt-desc-content">🏛️ CÓDICE CORPORATIVO (@codicecorporativo)
Onde os bastidores dos maiores impérios do mundo são desvendados.

Bem-vindo ao Códice Corporativo.

Aqui, nós não contamos a versão higienizada que as grandes corporações colocam nos seus relatórios para investidores. Nós abrimos os dossiês classificados: as traições na calada da noite, a espionagem industrial, as rivalidades sangrentas entre fundadores e os erros monumentais de soberba que ergueram — e destruíram — impérios de dezenas de bilhões de dólares.

De guerras familiares que dividiram cidades (como Adidas vs. Puma) a confrontos viscerais que geraram lendas do automobilismo (como Ferrari vs. Lamborghini); das fraudes contábeis mais audaciosas de Wall Street à espionagem de semicondutores que quase colapsou gigantes da tecnologia.

Cada documentário é estruturado como uma investigação forense em 5 Atos, fundamentado em atas originais, patentes históricas, biografias e auditorias de mercado.

📌 Mini-documentários investigativos todas as semanas.
🔔 Inscreva-se e ative as notificações para acessar cada novo dossiê.

Contato institucional & Dossiês: contato@codicecorporativo.com</div>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- ABA 2: CORES, LOGO & TIPOGRAFIA -->
  <div class="tab-content" id="tab-1">
    
    <!-- CORES -->
    <div class="section-card">
      <div class="card-title"><span>🎨</span> Sistema Cromático Oficial (Dark Luxury & Dossiê Forense)</div>
      <p style="color: var(--text-secondary); font-size: 13.5px; margin-bottom: 18px;">
        Clique em qualquer cartão de cor para copiar instantaneamente o código hexadecimal para a sua área de transferência.
      </p>

      <div class="grid-4">
        <!-- 01 -->
        <div class="color-swatch-card" onclick="copyColor('#07090E', 'Onyx Profundo')">
          <div class="color-preview" style="background: #07090E;">
            <span class="color-preview-badge">BACKGROUND</span>
          </div>
          <div class="color-meta">
            <div class="color-name">Onyx Profundo</div>
            <div class="color-role">Fundo absoluto de tela, ausência total de poluição visual.</div>
            <div class="color-code-row">
              <span>#07090E</span>
              <button class="copy-icon-btn">COPIAR</button>
            </div>
          </div>
        </div>

        <!-- 02 -->
        <div class="color-swatch-card" onclick="copyColor('#DC2626', 'Vermelho Carmim')">
          <div class="color-preview" style="background: #DC2626;">
            <span class="color-preview-badge">SELO / CARIMBO</span>
          </div>
          <div class="color-meta">
            <div class="color-name">Vermelho Carmim</div>
            <div class="color-role">Carimbos de 'CONFIDENCIAL', alertas de fraude, sangue e rupturas.</div>
            <div class="color-code-row">
              <span>#DC2626</span>
              <button class="copy-icon-btn">COPIAR</button>
            </div>
          </div>
        </div>

        <!-- 03 -->
        <div class="color-swatch-card" onclick="copyColor('#D4AF37', 'Dourado Nobre')">
          <div class="color-preview" style="background: #D4AF37; color: #000;">
            <span class="color-preview-badge" style="background: rgba(0,0,0,0.85);">IMPÉRIO / HUDS</span>
          </div>
          <div class="color-meta">
            <div class="color-name">Dourado Nobre</div>
            <div class="color-role">Bordas de vidro fumê, cantoneiras de dossiê, cifras de fortuna.</div>
            <div class="color-code-row">
              <span>#D4AF37</span>
              <button class="copy-icon-btn">COPIAR</button>
            </div>
          </div>
        </div>

        <!-- 04 -->
        <div class="color-swatch-card" onclick="copyColor('#0E131B', 'Vidro Fumê')">
          <div class="color-preview" style="background: rgba(14, 19, 27, 0.95);">
            <span class="color-preview-badge">PAINEL / HUD</span>
          </div>
          <div class="color-meta">
            <div class="color-name">Vidro Fumê (94%)</div>
            <div class="color-role">Cards de cena, caixas de citação e fundo dos Lower Thirds.</div>
            <div class="color-code-row">
              <span>#0E131B</span>
              <button class="copy-icon-btn">COPIAR</button>
            </div>
          </div>
        </div>

        <!-- 05 -->
        <div class="color-swatch-card" onclick="copyColor('#E5A93C', 'Âmbar Atenção')">
          <div class="color-preview" style="background: #E5A93C; color: #000;">
            <span class="color-preview-badge" style="background: rgba(0,0,0,0.85);">TIMECODE</span>
          </div>
          <div class="color-meta">
            <div class="color-name">Âmbar Arquivo</div>
            <div class="color-role">Timestamps, datas de patentes, realces periciais e documentos.</div>
            <div class="color-code-row">
              <span>#E5A93C</span>
              <button class="copy-icon-btn">COPIAR</button>
            </div>
          </div>
        </div>

        <!-- 06 -->
        <div class="color-swatch-card" onclick="copyColor('#10B981', 'Verde Triunfo')">
          <div class="color-preview" style="background: #10B981; color: #000;">
            <span class="color-preview-badge" style="background: rgba(0,0,0,0.85);">STATUS / GANHOS</span>
          </div>
          <div class="color-meta">
            <div class="color-name">Verde Status</div>
            <div class="color-role">Vitórias judiciais, balanços positivos e esteira sincronizada.</div>
            <div class="color-code-row">
              <span>#10B981</span>
              <button class="copy-icon-btn">COPIAR</button>
            </div>
          </div>
        </div>

        <!-- 07 -->
        <div class="color-swatch-card" onclick="copyColor('#94A3B8', 'Cinza Arquivo')">
          <div class="color-preview" style="background: #94A3B8; color: #000;">
            <span class="color-preview-badge" style="background: rgba(0,0,0,0.85);">TEXTO SECUNDÁRIO</span>
          </div>
          <div class="color-meta">
            <div class="color-name">Cinza Arquivo</div>
            <div class="color-role">Sublegendas, transcrições de depoimentos e metadados.</div>
            <div class="color-code-row">
              <span>#94A3B8</span>
              <button class="copy-icon-btn">COPIAR</button>
            </div>
          </div>
        </div>

        <!-- 08 -->
        <div class="color-swatch-card" onclick="copyColor('#F8FAFC', 'Branco Puro')">
          <div class="color-preview" style="background: #F8FAFC; color: #000;">
            <span class="color-preview-badge" style="background: rgba(0,0,0,0.85);">LEITURA MÁXIMA</span>
          </div>
          <div class="color-meta">
            <div class="color-name">Branco Tipográfico</div>
            <div class="color-role">Títulos principais de cena e nomes de entidades nos HUDs.</div>
            <div class="color-code-row">
              <span>#F8FAFC</span>
              <button class="copy-icon-btn">COPIAR</button>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- LOGO & SELO OFICIAL -->
    <div class="section-card">
      <div class="card-title"><span>🛡️</span> Logomarca, Carimbo & Selo de Autenticidade</div>
      <div class="grid-2">
        <div>
          <h3 style="font-family: var(--font-display); color: #FFF; font-size: 16px; margin-bottom: 12px;">Foto de Perfil Oficial (Avatar 800x800)</h3>
          <div style="display: flex; align-items: center; gap: 20px; background: rgba(0,0,0,0.4); padding: 20px; border-radius: 8px; border: 1px solid var(--border-subtle);">
            <div style="position: relative; width: 140px; height: 140px; border-radius: 50%; overflow: hidden; border: 3px solid var(--carmine-primary); box-shadow: 0 0 20px var(--carmine-glow);">
              <img src="assets/identidade/foto_perfil_800x800.jpg" alt="Logo Códice Corporativo" style="width: 100%; height: 100%; object-fit: cover;" onerror="this.onerror=null; this.src='assets/identidade/foto_perfil_carimbo_800x800.jpg';">
            </div>
            <div>
              <div style="font-family: var(--font-display); font-size: 18px; color: var(--gold-primary); font-weight: 700;">Carimbo Dossiê Secreto</div>
              <div style="font-size: 13px; color: var(--text-secondary); margin: 4px 0 10px;">Tinta carmim desgastada sobre textura de papel de arquivo pericial envelhecido.</div>
              <span class="brand-badge" style="margin: 0;">RECONHECIMENTO ALTO NO FEED</span>
            </div>
          </div>
        </div>

        <div>
          <h3 style="font-family: var(--font-display); color: #FFF; font-size: 16px; margin-bottom: 12px;">Marca d'Água do Player (150x150 PNG Transparente)</h3>
          <div style="display: flex; align-items: center; gap: 20px; background: rgba(0,0,0,0.4); padding: 20px; border-radius: 8px; border: 1px solid var(--border-subtle);">
            <div style="width: 100px; height: 100px; display: flex; align-items: center; justify-content: center; background: rgba(255,255,255,0.03); border: 1px dashed var(--gold-border); border-radius: 6px;">
              <img src="assets/identidade/marca_dagua_video_150x150.png" alt="Marca d'Água Códice Corporativo" style="max-width: 80px; max-height: 80px;" onerror="this.onerror=null; this.src='assets/identidade/marca_dagua_carimbo_150x150.png';">
            </div>
            <div>
              <div style="font-family: var(--font-mono); font-size: 14px; color: #FFF; font-weight: 700;">Selo Inscrição YouTube</div>
              <div style="font-size: 13px; color: var(--text-secondary); margin: 4px 0 10px;">Posicionada no canto inferior direito de todos os vídeos (1080p).</div>
              <span style="font-family: var(--font-mono); font-size: 11px; color: var(--gold-light);">Dimensão: 150x150px · Canal Alpha</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- TIPOGRAFIA -->
    <div class="section-card">
      <div class="card-title"><span>✍️</span> Hierarquia Tipográfica Oficial</div>
      <div class="grid-3">
        <div class="typo-spec-card">
          <div style="font-family: var(--font-mono); font-size: 11px; color: var(--gold-primary); text-transform: uppercase; margin-bottom: 6px;">TÍTULOS & CAPAS CAPITULARES</div>
          <div class="typo-sample-display">Cinzel</div>
          <p style="font-size: 13px; color: var(--text-secondary); line-height: 1.5;">
            Tipografia romana solene, clássica e monumental. Utilizada para os nomes dos Atos, títulos dramáticos e aberturas capitulares.
          </p>
          <div style="margin-top: 12px; font-family: var(--font-mono); font-size: 11.5px; color: var(--gold-light);">
            Pesos: Bold (700), Black (900)<br>
            Tracking: +1.5px (Imponência)
          </div>
        </div>

        <div class="typo-spec-card">
          <div style="font-family: var(--font-mono); font-size: 11px; color: var(--carmine-primary); text-transform: uppercase; margin-bottom: 6px;">CORPO, LOCUÇÃO & HUDS</div>
          <div class="typo-sample-body" style="font-size: 26px; font-weight: 700;">Inter</div>
          <p style="font-size: 13px; color: var(--text-secondary); line-height: 1.5;">
            Máxima legibilidade em telas móveis e desktop. Sem serifa, geométrica, perfeita para leitura rápida dos HUDs e legendas técnicas.
          </p>
          <div style="margin-top: 12px; font-family: var(--font-mono); font-size: 11.5px; color: #FFF;">
            Pesos: Regular (400), SemiBold (600), Bold (700)<br>
            Tracking: -0.2px (Coesão)
          </div>
        </div>

        <div class="typo-spec-card">
          <div style="font-family: var(--font-mono); font-size: 11px; color: #38BDF8; text-transform: uppercase; margin-bottom: 6px;">TIMESTAMPS, CÓDIGOS & PATENTES</div>
          <div class="typo-sample-mono" style="font-size: 24px; font-weight: 700;">JetBrains Mono</div>
          <p style="font-size: 13px; color: var(--text-secondary); line-height: 1.5;">
            Fonte monoespaçada pericial. Traz a estética autêntica de relatórios confidenciais, relógios digitais, coordenadas e patentes industriais.
          </p>
          <div style="margin-top: 12px; font-family: var(--font-mono); font-size: 11.5px; color: #38BDF8;">
            Pesos: Medium (500), Bold (700)<br>
            Caracteres numéricos perfeitamente alinhados
          </div>
        </div>
      </div>
    </div>

  </div>

  <!-- ABA 3: SISTEMA CÊNICO & HUDS -->
  <div class="tab-content" id="tab-2">
    
    <!-- DIRETRIZES DO CENA -->
    <div class="section-card">
      <div class="card-title"><span>🎬</span> As Quatro Leis Inegociáveis da Direção de Arte (Cena)</div>
      <div class="grid-2">
        <div class="rule-card">
          <div class="rule-title">1. Zero Repetição por Corte (100% Únicos)</div>
          <p>
            É estritamente proibido repetir a mesma imagem ou corte dentro de uma cena ou entre atos. Variações superficiais de zoom/crop não contam: a matriz pericial exige <strong>divergência visual autêntica (diff >= 15.0)</strong>. Cada segundo de atenção do espectador é protegido.
          </p>
        </div>

        <div class="rule-card gold">
          <div class="rule-title">2. Fidelidade Semântica Estrita</div>
          <p>
            A imagem DEVE retratar exatamente o sujeito, máquina ou documento citado. Se a narração fala de trator clássico, exibe-se o trator clássico (nunca um supercarro esportivo). Se fala do <em>Vaporizador Mecânico</em> ou do <em>Queimador Serie L</em>, exibe-se a peça técnica autêntica, e não fachadas de fábrica.
          </p>
        </div>

        <div class="rule-card gold">
          <div class="rule-title">3. Pacing de Retenção Extrema (8 a 10s)</div>
          <p>
            Nenhuma imagem estática permanece em tela por mais de 10 segundos. O ritmo documental é garantido por movimentos suaves de câmera (Ken Burns protetivo de rostos) e transições calculadas de 8 a 10 segundos por corte.
          </p>
        </div>

        <div class="rule-card">
          <div class="rule-title">4. HUDs em Vidro Fumê com Borda Ouro (Zero Navbar)</div>
          <p>
            Proibidas barras horizontais contínuas de ponta a ponta que pareçam menus de site. O HUD do Códice é um cartão autônomo e nobre de vidro fumê (94% de opacidade) com filete dourado fino, transmitindo sofisticação e precisão técnica.
          </p>
        </div>
      </div>
    </div>

    <!-- SIMULADOR INTERATIVO DE HUD -->
    <div class="section-card">
      <div class="card-title"><span>📐</span> Simulador Interativo de Lower Third Oficial (HUD)</div>
      <p style="color: var(--text-secondary); font-size: 13.5px; margin-bottom: 16px;">
        Altere os campos abaixo para testar em tempo real a renderização do HUD oficial cinematográfico sobre o frame do vídeo:
      </p>

      <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 12px; margin-bottom: 20px;">
        <div>
          <label style="font-family: var(--font-mono); font-size: 11px; color: var(--gold-primary);">CLASSIFICAÇÃO DO ARQUIVO</label>
          <input type="text" id="hud-input-tag" value="EVIDÊNCIA Nº 04 · DOCUMENTO CONFIDENCIAL" style="width: 100%; background: #0B0E14; border: 1px solid var(--border-subtle); color: #FFF; padding: 8px 12px; border-radius: 4px; font-family: var(--font-mono); font-size: 12px; margin-top: 4px;" oninput="updateHudPreview()">
        </div>
        <div>
          <label style="font-family: var(--font-mono); font-size: 11px; color: var(--gold-primary);">NOME DO PERSONAGEM / ENTIDADE</label>
          <input type="text" id="hud-input-name" value="Ferruccio Elio Arturo Lamborghini" style="width: 100%; background: #0B0E14; border: 1px solid var(--border-subtle); color: #FFF; padding: 8px 12px; border-radius: 4px; font-family: var(--font-body); font-size: 12px; margin-top: 4px;" oninput="updateHudPreview()">
        </div>
        <div>
          <label style="font-family: var(--font-mono); font-size: 11px; color: var(--gold-primary);">CARGO, PAPEL OU TÍTULO</label>
          <input type="text" id="hud-input-role" value="Fundador da Lamborghini Trattori & Bruciatori" style="width: 100%; background: #0B0E14; border: 1px solid var(--border-subtle); color: #FFF; padding: 8px 12px; border-radius: 4px; font-family: var(--font-body); font-size: 12px; margin-top: 4px;" oninput="updateHudPreview()">
        </div>
        <div>
          <label style="font-family: var(--font-mono); font-size: 11px; color: var(--gold-primary);">ANO HISTÓRICO & LOCALIDADE</label>
          <input type="text" id="hud-input-time" value="1962 · Sant'Agata Bolognese, Itália" style="width: 100%; background: #0B0E14; border: 1px solid var(--border-subtle); color: #FFF; padding: 8px 12px; border-radius: 4px; font-family: var(--font-mono); font-size: 12px; margin-top: 4px;" oninput="updateHudPreview()">
        </div>
      </div>

      <!-- FRAME SIMULADOR -->
      <div class="hud-simulator-box">
        <div class="hud-sample-corner hud-corner-tl"></div>
        <div class="hud-sample-corner hud-corner-tr"></div>
        <div class="hud-sample-corner hud-corner-bl"></div>
        <div class="hud-sample-corner hud-corner-br"></div>

        <div style="display: flex; justify-content: space-between; align-items: center; width: 100%;">
          <div style="font-family: var(--font-mono); font-size: 11px; color: rgba(255,255,255,0.4); display: flex; align-items: center; gap: 8px;">
            <span style="color: var(--carmine-primary);">REC [●]</span> 1080P 24FPS · PRORES 422HQ
          </div>
          <div style="font-family: var(--font-mono); font-size: 11px; color: var(--gold-primary); background: rgba(0,0,0,0.5); padding: 4px 10px; border-radius: 4px; border: 1px solid var(--gold-border);">
            SISTEMA DE SEGURANÇA CÓDICE · DOSSIÊ 02
          </div>
        </div>

        <!-- LOWER THIRD REAL -->
        <div class="official-lower-third" id="hud-preview-card">
          <div class="l3-tag" id="hud-render-tag">
            <span>●</span> EVIDÊNCIA Nº 04 · DOCUMENTO CONFIDENCIAL
          </div>
          <div class="l3-title" id="hud-render-name">Ferruccio Elio Arturo Lamborghini</div>
          <div class="l3-subtitle" id="hud-render-role">Fundador da Lamborghini Trattori & Bruciatori</div>
          <div class="l3-timestamp">
            <span id="hud-render-time">1962 · Sant'Agata Bolognese, Itália</span>
            <span style="color: var(--text-muted);">ARQUIVO DESCLASSIFICADO</span>
          </div>
        </div>
      </div>
    </div>

    <!-- SPLIT SCREEN 50/50 -->
    <div class="section-card">
      <div class="card-title"><span>⚔️</span> Divisor Cênico: Split-Screen 50/50 (Duelo Frente a Frente)</div>
      <p style="color: var(--text-secondary); font-size: 13.5px; margin-bottom: 16px;">
        Utilizado no confronto de visões opostas (ex: Enzo Ferrari vs. Ferruccio Lamborghini / Adolf vs. Rudolf Dassler). A linha divisória vertical é banhada a ouro, com iluminação cruzada fria/quente.
      </p>

      <div class="split-simulator-container">
        <div class="split-half split-left">
          <div style="font-family: var(--font-mono); font-size: 10px; color: var(--carmine-primary); font-weight: 700; letter-spacing: 1px;">ALVO DA INVESTIGAÇÃO A</div>
          <div style="font-family: var(--font-display); font-size: 20px; font-weight: 800; color: #FFF;">ENZO FERRARI</div>
          <div style="font-size: 12px; color: var(--text-secondary);">O Patriarca Implacável de Maranello · Soberba Tradicionalista</div>
        </div>

        <div class="split-half split-right">
          <div style="font-family: var(--font-mono); font-size: 10px; color: var(--gold-primary); font-weight: 700; letter-spacing: 1px;">ALVO DA INVESTIGAÇÃO B</div>
          <div style="font-family: var(--font-display); font-size: 20px; font-weight: 800; color: #FFF;">FERRUCCIO LAMBORGHINI</div>
          <div style="font-size: 12px; color: var(--text-secondary);">O Rebelde dos Tratores · Engenharia Biomecânica da Vingança</div>
        </div>
      </div>
    </div>

  </div>

  <!-- ABA 4: SOUND DESIGN & SFX -->
  <div class="tab-content" id="tab-3">
    <div class="section-card">
      <div class="card-title"><span>🔊</span> Engenharia Sonora Oficial & Console de SFX Interativo</div>
      <p style="color: var(--text-secondary); font-size: 13.5px; margin-bottom: 20px;">
        Cada efeito sonoro do Códice Corporativo tem função psicológica deliberada. Clique no botão <strong>TOCAR SFX</strong> para ouvir a síntese pericial em tempo real através do sintetizador de áudio Web Audio API integrado:
      </p>

      <div class="grid-3">
        <!-- SFX 01 -->
        <div class="sfx-card">
          <div>
            <div class="sfx-header">
              <span class="sfx-name">Carimbo Pericial</span>
              <span class="sfx-category">Impacto</span>
            </div>
            <p class="sfx-desc">Batida seca de carimbo de borracha e metal contra papel pesado. Usado quando o selo 'CONFIDENCIAL' surge em tela.</p>
          </div>
          <div class="sfx-controls">
            <button class="btn-play-sfx" onclick="playProceduralSound('stamp')">
              <span>▶</span> TOCAR SFX
            </button>
            <span class="sfx-timing">0.4s · Ataque Seco</span>
          </div>
        </div>

        <!-- SFX 02 -->
        <div class="sfx-card">
          <div>
            <div class="sfx-header">
              <span class="sfx-name">Folhear de Dossiê</span>
              <span class="sfx-category">Foley</span>
            </div>
            <p class="sfx-desc">Atrito suave de papel kraft e descarte de pasta. Marca a virada de atos e revelação de nova evidência documental.</p>
          </div>
          <div class="sfx-controls">
            <button class="btn-play-sfx" onclick="playProceduralSound('paper')">
              <span>▶</span> TOCAR SFX
            </button>
            <span class="sfx-timing">0.7s · Textura</span>
          </div>
        </div>

        <!-- SFX 03 -->
        <div class="sfx-card">
          <div>
            <div class="sfx-header">
              <span class="sfx-name">Máquina de Escrever</span>
              <span class="sfx-category">Mecânico</span>
            </div>
            <p class="sfx-desc">Teclas metálicas vintage de máquina pericial. Acompanha a digitação mecânica dos Lower Thirds e datas históricas.</p>
          </div>
          <div class="sfx-controls">
            <button class="btn-play-sfx" onclick="playProceduralSound('typewriter')">
              <span>▶</span> TOCAR SFX
            </button>
            <span class="sfx-timing">0.5s · Transiente</span>
          </div>
        </div>

        <!-- SFX 04 -->
        <div class="sfx-card">
          <div>
            <div class="sfx-header">
              <span class="sfx-name">Obturador 35mm</span>
              <span class="sfx-category">Fórum</span>
            </div>
            <p class="sfx-desc">Disparo mecânico duplo de câmera analógica Leica. Congela o frame ao apresentar a foto histórica comprovada do acervo.</p>
          </div>
          <div class="sfx-controls">
            <button class="btn-play-sfx" onclick="playProceduralSound('shutter')">
              <span>▶</span> TOCAR SFX
            </button>
            <span class="sfx-timing">0.2s · Flash/Freeze</span>
          </div>
        </div>

        <!-- SFX 05 -->
        <div class="sfx-card">
          <div>
            <div class="sfx-header">
              <span class="sfx-name">Sub-Bass Boom</span>
              <span class="sfx-category">Cinema</span>
            </div>
            <p class="sfx-desc">Impacto subgrave profundo (30Hz). Usado no momento da revelação da traição ou do insulto fulminante.</p>
          </div>
          <div class="sfx-controls">
            <button class="btn-play-sfx" onclick="playProceduralSound('sub_boom')">
              <span>▶</span> TOCAR SFX
            </button>
            <span class="sfx-timing">2.2s · Sub-Bass</span>
          </div>
        </div>

        <!-- SFX 06 -->
        <div class="sfx-card">
          <div>
            <div class="sfx-header">
              <span class="sfx-name">Whoosh de Transição</span>
              <span class="sfx-category">Movimento</span>
            </div>
            <p class="sfx-desc">Passagem de ar com corte de frequências médias. Acompanha cortes rápidos de Ken Burns ou saltos cronológicos.</p>
          </div>
          <div class="sfx-controls">
            <button class="btn-play-sfx" onclick="playProceduralSound('whoosh')">
              <span>▶</span> TOCAR SFX
            </button>
            <span class="sfx-timing">0.6s · Fade Cruzado</span>
          </div>
        </div>

        <!-- SFX 07 -->
        <div class="sfx-card">
          <div>
            <div class="sfx-header">
              <span class="sfx-name">Relógio de Pressão</span>
              <span class="sfx-category">Tensão</span>
            </div>
            <p class="sfx-desc">Tique-taque pesado de relógio analógico suíço. Cria expectativa imediata de contagem regressiva para a falência.</p>
          </div>
          <div class="sfx-controls">
            <button class="btn-play-sfx" onclick="playProceduralSound('clock')">
              <span>▶</span> TOCAR SFX
            </button>
            <span class="sfx-timing">Loop · Pressão</span>
          </div>
        </div>

        <!-- SFX 08 -->
        <div class="sfx-card">
          <div>
            <div class="sfx-header">
              <span class="sfx-name">Batimento Cardíaco</span>
              <span class="sfx-category">Orgânico</span>
            </div>
            <p class="sfx-desc">Pulso cardíaco abafado, simulando a adrenalina do fundador no momento da decisão que colocou a empresa em risco.</p>
          </div>
          <div class="sfx-controls">
            <button class="btn-play-sfx" onclick="playProceduralSound('heartbeat')">
              <span>▶</span> TOCAR SFX
            </button>
            <span class="sfx-timing">55Hz · Psicológico</span>
          </div>
        </div>

        <!-- SFX 09 -->
        <div class="sfx-card">
          <div>
            <div class="sfx-header">
              <span class="sfx-name">Marcador Pericial</span>
              <span class="sfx-category">Foley</span>
            </div>
            <p class="sfx-desc">Atrito de ponta de feltro marcando linhas confidenciais de balanços ou contratos fraudulentos em tempo real.</p>
          </div>
          <div class="sfx-controls">
            <button class="btn-play-sfx" onclick="playProceduralSound('marker')">
              <span>▶</span> TOCAR SFX
            </button>
            <span class="sfx-timing">0.8s · Grifado</span>
          </div>
        </div>

        <!-- SFX 10 -->
        <div class="sfx-card">
          <div>
            <div class="sfx-header">
              <span class="sfx-name">Estática de Gravação</span>
              <span class="sfx-category">Arquivo</span>
            </div>
            <p class="sfx-desc">Ruído branco de fita magnética de grampo telefônico dos anos 70/80. Introduz citações textuais confidenciais.</p>
          </div>
          <div class="sfx-controls">
            <button class="btn-play-sfx" onclick="playProceduralSound('static')">
              <span>▶</span> TOCAR SFX
            </button>
            <span class="sfx-timing">1.0s · Analógico</span>
          </div>
        </div>

        <!-- SFX 11 -->
        <div class="sfx-card">
          <div>
            <div class="sfx-header">
              <span class="sfx-name">Riser de Impacto</span>
              <span class="sfx-category">Orquestral</span>
            </div>
            <p class="sfx-desc">Subida de tensão harmônica reversa culminando no drop exato do corte capitular.</p>
          </div>
          <div class="sfx-controls">
            <button class="btn-play-sfx" onclick="playProceduralSound('riser')">
              <span>▶</span> TOCAR SFX
            </button>
            <span class="sfx-timing">1.8s · Crescendo</span>
          </div>
        </div>

        <!-- SFX 12 -->
        <div class="sfx-card">
          <div>
            <div class="sfx-header">
              <span class="sfx-name">Caneta no Contrato</span>
              <span class="sfx-category">Foley</span>
            </div>
            <p class="sfx-desc">Riscos rápidos de pena ou esferográfica assinando o termo de cessão, venda forçada ou demissão em massa.</p>
          </div>
          <div class="sfx-controls">
            <button class="btn-play-sfx" onclick="playProceduralSound('pen')">
              <span>▶</span> TOCAR SFX
            </button>
            <span class="sfx-timing">0.9s · Assinatura</span>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- ABA 5: PACKAGING & CTR -->
  <div class="tab-content" id="tab-4">
    <div class="section-card">
      <div class="card-title"><span>📦</span> Embalagem Magnética, CTR & Telas Finais (Vitrine)</div>
      
      <div class="grid-2">
        <div>
          <h3 style="font-family: var(--font-display); color: #FFF; font-size: 16px; margin-bottom: 12px;">Anatomia das Thumbnails Vencedoras</h3>
          <p style="color: var(--text-secondary); font-size: 13.5px; margin-bottom: 14px;">
            A taxa de cliques (CTR) depende do contraste dramático de iluminação e tensão emocional. Não usamos poluição de setas ou círculos vermelhos amadores:
          </p>
          <div class="rule-card">
            <div class="rule-title">1. Chiaroscuro & Iluminação Direcionada</div>
            <p>Rostos recortados em 3/4 com contraste extremo de sombra. Luz azul/fria de um lado e luz âmbar/quente do outro para demarcar polos de rivalidade.</p>
          </div>
          <div class="rule-card gold">
            <div class="rule-title">2. Microcopy de Choque (< 3 Palavras)</div>
            <p>Se houver texto na capa, nunca repete o título: sintetiza o conflito humano em até 3 palavras em amarelo ou branco puro com contorno preto (ex: <em>"IRMÃOS INIMIGOS"</em>, <em>"O INSULTO"</em>).</p>
          </div>
          <div class="rule-card">
            <div class="rule-title">3. Títulos < 60 Caracteres (Mobile-First)</div>
            <p>O algoritmo e o feed de celular truncam títulos longos. O gancho dramático deve ficar visível nas primeiras 5 palavras.</p>
          </div>
        </div>

        <div>
          <h3 style="font-family: var(--font-display); color: #FFF; font-size: 16px; margin-bottom: 12px;">Layout Oficial de Tela Final (End Screen · Últimos 20s)</h3>
          <div style="border: 1px solid var(--gold-border); border-radius: 8px; overflow: hidden; background: #000; position: relative;">
            <img src="assets/identidade/tela_final_outro_oficial_youtube_1080p.jpg" alt="Tela Final Códice Corporativo" style="width: 100%; height: auto; display: block;" onerror="this.onerror=null; this.src='assets/capas/capa_dossie_mesa_forense_master.jpg';">
            <div style="position: absolute; bottom: 10px; left: 12px; font-family: var(--font-mono); font-size: 11px; color: var(--gold-primary); background: rgba(0,0,0,0.7); padding: 4px 8px; border-radius: 4px;">
              GABARITO: VÍDEO MELHOR PARA O ESPECTADOR + BOTÃO INSCREVER
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- ABA 6: BANNER & SAFE AREA -->
  <div class="tab-content" id="tab-5">
    <div class="section-card">
      <div class="card-title"><span>🎬</span> Banner Oficial do Canal (2560x1440) & Safe Area YouTube</div>
      <p style="color: var(--text-secondary); font-size: 13.5px; margin-bottom: 16px;">
        O banner da mesa forense é otimizado para que a identidade central fique 100% visível em celulares (Safe Area: 1546x423px) enquanto expande textura e atmosfera noir em TVs 4K e Desktops.
      </p>

      <div style="display: flex; gap: 10px; margin-bottom: 16px; flex-wrap: wrap;">
        <button class="btn-play-sfx" onclick="setBannerMode('clean')">BANNER LIMPO</button>
        <button class="btn-play-sfx" style="background: #3B82F6;" onclick="setBannerMode('safe')">MOSTRAR GABARITO SAFE AREA</button>
      </div>

      <div class="banner-preview-frame">
        <img id="banner-main-img" src="assets/identidade/banner_canal_2560x1440.jpg" alt="Banner Oficial Códice Corporativo">
      </div>

      <div style="margin-top: 16px; font-family: var(--font-mono); font-size: 12px; color: var(--text-secondary); display: flex; justify-content: space-between; flex-wrap: wrap; gap: 8px;">
        <span>DIMENSÃO TOTAL: 2560 x 1440 px (TVs)</span>
        <span style="color: var(--gold-primary);">SAFE AREA MOBILE & DESKTOP: 1546 x 423 px CENTRALIZADO</span>
      </div>
    </div>
  </div>

  <!-- FOOTER -->
  <footer>
    CÓDICE CORPORATIVO · DOSSIÊ DE IDENTIDADE DE MARCA & ARQUITETURA MULTIMÍDIA · ESTÚDIO DE PRODUÇÃO YOUTUBE
  </footer>

</div>

<!-- TOAST NOTIFICATION -->
<div id="toast-msg">COPIADO!</div>

<script>
  // SISTEMA DE ABAS
  function switchTab(index) {
    const btns = document.querySelectorAll('.tab-btn');
    const tabs = document.querySelectorAll('.tab-content');

    btns.forEach((b, i) => b.classList.toggle('active', i === index));
    tabs.forEach((t, i) => t.classList.toggle('active', i === index));
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  // ATUALIZADOR DO SIMULADOR DE HUD
  function updateHudPreview() {
    document.getElementById('hud-render-tag').innerHTML = '<span>●</span> ' + document.getElementById('hud-input-tag').value;
    document.getElementById('hud-render-name').textContent = document.getElementById('hud-input-name').value;
    document.getElementById('hud-render-role').textContent = document.getElementById('hud-input-role').value;
    document.getElementById('hud-render-time').textContent = document.getElementById('hud-input-time').value;
  }

  // CONTROLE DO BANNER E SAFE AREA
  function setBannerMode(mode) {
    const img = document.getElementById('banner-main-img');
    if (mode === 'safe') {
      img.src = 'assets/identidade/banner_safe_area_preview.jpg';
      showToast('GABARITO DE SAFE AREA ATIVADO');
    } else {
      img.src = 'assets/identidade/banner_canal_2560x1440.jpg';
      showToast('BANNER LIMPO RESTAURADO');
    }
  }

  // COPIAR COR
  function copyColor(hex, name) {
    navigator.clipboard.writeText(hex).then(() => {
      showToast(`COR ${name} (${hex}) COPIADA!`);
    }).catch(() => {
      showToast(`COR: ${hex}`);
    });
  }

  // COPIAR TEXTO GENÉRICO
  function copyText(elemId) {
    const text = document.getElementById(elemId).innerText;
    navigator.clipboard.writeText(text).then(() => {
      showToast('DESCRIÇÃO COPIADA PARA O YOUTUBE!');
    });
  }

  // EXIBIR TOAST
  function showToast(msg) {
    const toast = document.getElementById('toast-msg');
    toast.textContent = msg;
    toast.classList.add('show');
    setTimeout(() => {
      toast.classList.remove('show');
    }, 2400);
  }

  // ==========================================
  // WEB AUDIO API - SINTETIZADOR PROCEDURAL DE SFX
  // ==========================================
  let audioCtx = null;

  function getAudioContext() {
    if (!audioCtx) {
      audioCtx = new (window.AudioContext || window.webkitAudioContext)();
    }
    if (audioCtx.state === 'suspended') {
      audioCtx.resume();
    }
    return audioCtx;
  }

  function playProceduralSound(type) {
    try {
      const ctx = getAudioContext();
      const now = ctx.currentTime;

      if (type === 'stamp') {
        // Carimbo Pericial: transiente ruidoso + impacto ressonante grave
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.type = 'triangle';
        osc.frequency.setValueAtTime(140, now);
        osc.frequency.exponentialRampToValueAtTime(32, now + 0.15);

        gain.gain.setValueAtTime(1, now);
        gain.gain.exponentialRampToValueAtTime(0.001, now + 0.25);

        osc.connect(gain);
        gain.connect(ctx.destination);
        osc.start(now);
        osc.stop(now + 0.25);

      } else if (type === 'paper') {
        // Folhear de Dossiê: ruído branco filtrado com envelope suave
        const bufferSize = ctx.sampleRate * 0.4;
        const buffer = ctx.createBuffer(1, bufferSize, ctx.sampleRate);
        const data = buffer.getChannelData(0);
        for (let i = 0; i < bufferSize; i++) {
          data[i] = (Math.random() * 2 - 1) * Math.exp(-i / (ctx.sampleRate * 0.12));
        }
        const noise = ctx.createBufferSource();
        noise.buffer = buffer;
        const filter = ctx.createBiquadFilter();
        filter.type = 'bandpass';
        filter.frequency.setValueAtTime(1200, now);
        filter.Q.value = 1.5;

        const gain = ctx.createGain();
        gain.gain.setValueAtTime(0.4, now);
        gain.gain.exponentialRampToValueAtTime(0.01, now + 0.38);

        noise.connect(filter);
        filter.connect(gain);
        gain.connect(ctx.destination);
        noise.start(now);

      } else if (type === 'typewriter') {
        // Tecla de Máquina: clique mecânico afiado com ressonância metálica
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.type = 'square';
        osc.frequency.setValueAtTime(1800, now);
        osc.frequency.exponentialRampToValueAtTime(300, now + 0.04);

        gain.gain.setValueAtTime(0.6, now);
        gain.gain.exponentialRampToValueAtTime(0.001, now + 0.06);

        osc.connect(gain);
        gain.connect(ctx.destination);
        osc.start(now);
        osc.stop(now + 0.07);

      } else if (type === 'shutter') {
        // Obturador 35mm: duplo clique rápido
        [0, 0.07].forEach(delay => {
          const osc = ctx.createOscillator();
          const gain = ctx.createGain();
          osc.type = 'triangle';
          osc.frequency.setValueAtTime(2400, now + delay);
          osc.frequency.exponentialRampToValueAtTime(400, now + delay + 0.03);
          gain.gain.setValueAtTime(0.5, now + delay);
          gain.gain.exponentialRampToValueAtTime(0.001, now + delay + 0.04);
          osc.connect(gain);
          gain.connect(ctx.destination);
          osc.start(now + delay);
          osc.stop(now + delay + 0.05);
        });

      } else if (type === 'sub_boom') {
        // Sub-Bass Boom: queda exponencial de 110Hz para 24Hz
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.type = 'sine';
        osc.frequency.setValueAtTime(110, now);
        osc.frequency.exponentialRampToValueAtTime(26, now + 1.2);

        gain.gain.setValueAtTime(1.2, now);
        gain.gain.exponentialRampToValueAtTime(0.001, now + 1.8);

        osc.connect(gain);
        gain.connect(ctx.destination);
        osc.start(now);
        osc.stop(now + 1.85);

      } else if (type === 'whoosh') {
        // Whoosh de Transição
        const bufferSize = ctx.sampleRate * 0.5;
        const buffer = ctx.createBuffer(1, bufferSize, ctx.sampleRate);
        const data = buffer.getChannelData(0);
        for (let i = 0; i < bufferSize; i++) {
          data[i] = (Math.random() * 2 - 1);
        }
        const noise = ctx.createBufferSource();
        noise.buffer = buffer;
        const filter = ctx.createBiquadFilter();
        filter.type = 'bandpass';
        filter.frequency.setValueAtTime(250, now);
        filter.frequency.exponentialRampToValueAtTime(2800, now + 0.22);
        filter.frequency.exponentialRampToValueAtTime(200, now + 0.48);
        filter.Q.value = 2.0;

        const gain = ctx.createGain();
        gain.gain.setValueAtTime(0.05, now);
        gain.gain.linearRampToValueAtTime(0.8, now + 0.22);
        gain.gain.exponentialRampToValueAtTime(0.001, now + 0.5);

        noise.connect(filter);
        filter.connect(gain);
        gain.connect(ctx.destination);
        noise.start(now);

      } else if (type === 'clock') {
        // Relógio de Tensão: click agudo de alta precisão
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.type = 'sine';
        osc.frequency.setValueAtTime(1200, now);
        gain.gain.setValueAtTime(0.8, now);
        gain.gain.exponentialRampToValueAtTime(0.001, now + 0.03);
        osc.connect(gain);
        gain.connect(ctx.destination);
        osc.start(now);
        osc.stop(now + 0.04);

      } else if (type === 'heartbeat') {
        // Batimento Cardíaco: duplo thump abafado
        [0, 0.16].forEach((delay, idx) => {
          const osc = ctx.createOscillator();
          const gain = ctx.createGain();
          osc.type = 'sine';
          osc.frequency.setValueAtTime(idx === 0 ? 65 : 50, now + delay);
          gain.gain.setValueAtTime(idx === 0 ? 1.0 : 0.7, now + delay);
          gain.gain.exponentialRampToValueAtTime(0.001, now + delay + 0.14);
          osc.connect(gain);
          gain.connect(ctx.destination);
          osc.start(now + delay);
          osc.stop(now + delay + 0.15);
        });

      } else if (type === 'marker') {
        // Marcador Pericial
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.type = 'triangle';
        osc.frequency.setValueAtTime(450, now);
        osc.frequency.linearRampToValueAtTime(620, now + 0.25);
        gain.gain.setValueAtTime(0.15, now);
        gain.gain.exponentialRampToValueAtTime(0.001, now + 0.28);
        osc.connect(gain);
        gain.connect(ctx.destination);
        osc.start(now);
        osc.stop(now + 0.3);

      } else if (type === 'static') {
        // Ruído de Gravação Grampeada
        const bufferSize = ctx.sampleRate * 0.4;
        const buffer = ctx.createBuffer(1, bufferSize, ctx.sampleRate);
        const data = buffer.getChannelData(0);
        for (let i = 0; i < bufferSize; i++) {
          data[i] = (Math.random() * 2 - 1) * 0.15;
        }
        const noise = ctx.createBufferSource();
        noise.buffer = buffer;
        const gain = ctx.createGain();
        gain.gain.setValueAtTime(0.2, now);
        gain.gain.exponentialRampToValueAtTime(0.01, now + 0.38);
        noise.connect(gain);
        gain.connect(ctx.destination);
        noise.start(now);

      } else if (type === 'riser') {
        // Riser de Tensão
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.type = 'sawtooth';
        osc.frequency.setValueAtTime(100, now);
        osc.frequency.exponentialRampToValueAtTime(800, now + 0.8);
        gain.gain.setValueAtTime(0.02, now);
        gain.gain.linearRampToValueAtTime(0.3, now + 0.75);
        gain.gain.exponentialRampToValueAtTime(0.001, now + 0.85);
        osc.connect(gain);
        gain.connect(ctx.destination);
        osc.start(now);
        osc.stop(now + 0.88);

      } else if (type === 'pen') {
        // Caneta no Contrato
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.type = 'triangle';
        osc.frequency.setValueAtTime(900, now);
        osc.frequency.linearRampToValueAtTime(1400, now + 0.1);
        gain.gain.setValueAtTime(0.15, now);
        gain.gain.exponentialRampToValueAtTime(0.001, now + 0.12);
        osc.connect(gain);
        gain.connect(ctx.destination);
        osc.start(now);
        osc.stop(now + 0.13);
      }

      showToast(`REPRODUZINDO SFX: ${type.toUpperCase()}`);
    } catch (e) {
      console.warn("Áudio procedural bloqueado ou não suportado:", e);
    }
  }
</script>

</body>
</html>
'''

target_paths = [
    str(Path(__file__).resolve().parent / "identidade-canal.html"),
    str(Path(__file__).resolve().parent / "docs" / "manual-identidade-canal.html")
]

for p in target_paths:
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(HTML_CONTENT)
    print(f"Gerado com sucesso em: {p} ({len(HTML_CONTENT)} bytes)")
