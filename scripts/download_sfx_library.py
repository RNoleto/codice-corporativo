"""
Pipeline de Download e Catalogação de SFX (Epidemic Sound) · Códice Corporativo
Baixa os efeitos sonoros indicados pelo usuário e analisa o acervo para o formato investigativo.
"""

import os
import sys
import re
import json
import urllib.request
from pathlib import Path

CODICE_SFX = Path(__file__).resolve().parent.parent / "assets" / "sfx"
CANAL_SFX = Path(__file__).resolve().parent.parent.parent / "assets" / "sfx"

CODICE_SFX.mkdir(parents=True, exist_ok=True)
CANAL_SFX.mkdir(parents=True, exist_ok=True)

USER_TRACKS = [
    {
        "uuid": "6d82b75c-2d2f-40b3-9e1b-4d822c1173d5",
        "url": "https://www.epidemicsound.com/sound-effects/tracks/6d82b75c-2d2f-40b3-9e1b-4d822c1173d5/",
        "slug": "sfx_boom_low_hit_sub",
        "category": "Impacto Sub-Grave (Sub-Bass Hit)",
        "use_case": "Revelação de grandes números, faturamento bilionário, quedas bruscas de ações e cortes de impacto no Ato 1 e clímax."
    },
    {
        "uuid": "03557098-1363-4bf2-933e-8a40e9efd66b",
        "url": "https://www.epidemicsound.com/sound-effects/tracks/03557098-1363-4bf2-933e-8a40e9efd66b/",
        "slug": "sfx_boom_washy_attack",
        "category": "Impacto com Cauda Atmosférica (Washy Boom)",
        "use_case": "Entrada das Capas Capitulares Oficiais de transição dos Atos e revelação do título principal."
    },
    {
        "uuid": "e2b2e819-5682-4de2-a1ca-e4951017f12e",
        "url": "https://www.epidemicsound.com/sound-effects/tracks/e2b2e819-5682-4de2-a1ca-e4951017f12e/",
        "slug": "sfx_riser_reversed_no_hit",
        "category": "Crescendo Reverso / Riser de Suspense",
        "use_case": "Transição suave de suspense entre cenas investigativas, prenunciando uma revelação sem corte abrupto."
    },
    {
        "uuid": "7aa69876-60e5-4d60-a1c6-dd48ce5edcc7",
        "url": "https://www.epidemicsound.com/sound-effects/tracks/7aa69876-60e5-4d60-a1c6-dd48ce5edcc7/",
        "slug": "sfx_riser_cinematic_reverse_impact",
        "category": "Construção de Tensão Máxima (Tension Build)",
        "use_case": "Momentos que antecedem o estouro da crise, batidas policiais/federais (FDA/SEC), o estouro da bolha pontocom e reuniões a portas fechadas."
    },
    {
        "uuid": "c6e54f57-7077-498e-9fbd-f431582b69c3",
        "url": "https://www.epidemicsound.com/sound-effects/tracks/c6e54f57-7077-498e-9fbd-f431582b69c3/",
        "slug": "sfx_ui_alert_button_musical",
        "category": "Interface Tática & Lower Third (HUD Alert)",
        "use_case": "Surgimento dos cards táticos de Lower Third (HUDs), badges de identificação de personagens e dados na tela."
    },
    {
        "uuid": "94b33f4d-8b03-49c3-8f28-ac3485d70e1a",
        "url": "https://www.epidemicsound.com/sound-effects/tracks/94b33f4d-8b03-49c3-8f28-ac3485d70e1a/",
        "slug": "sfx_writing_ballpoint_pen_paper",
        "category": "Caneta Escrevendo em Papel (Assinatura)",
        "use_case": "Assinatura de contratos milionários, cheques de investimento de risco e despachos confidenciais."
    },
    {
        "uuid": "f26907ce-119c-4de5-b8c1-4c8171f800e2",
        "url": "https://www.epidemicsound.com/sound-effects/tracks/f26907ce-119c-4de5-b8c1-4c8171f800e2/",
        "slug": "sfx_marker_highlighter_drag",
        "category": "Marcador de Texto Animado (Highlighter Drag)",
        "use_case": "Efeito de marca-texto amarelo/vermelho animado sobre recortes de jornais (WSJ, FT), laudos médicos e cláusulas contratuais."
    },
    {
        "uuid": "87fddb71-8128-45ce-bd48-2809b5486f1d",
        "url": "https://www.epidemicsound.com/sound-effects/tracks/87fddb71-8128-45ce-bd48-2809b5486f1d/",
        "slug": "sfx_stamp_press_marking_document",
        "category": "Carimbo Documental (Stamp Press)",
        "use_case": "Carimbos de 'CONFIDENCIAL', 'CHAPTER 11 FILED', 'FRAUDE DETECTADA' e selos de autenticidade documental nas pastas de arquivo."
    }
]

def fetch_and_download_track(item):
    url = item["url"]
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}
    )
    with urllib.request.urlopen(req) as resp:
        html = resp.read().decode("utf-8")
        
    m_title = re.search(r"<title>(.*?)</title>", html)
    raw_title = m_title.group(1).replace(" | Epidemic Sound", "").strip() if m_title else item["slug"]

    # Encontrar áudio MP3 no stream de dados
    uuid = item["uuid"]
    audio_url = ""
    chunks = re.findall(r'self\.__next_f\.push\(\[1,"(.*?)"\]\)', html, re.DOTALL)
    for c in chunks:
        c_unesc = c.replace('\\"', '"').replace('\\/', '/')
        if uuid in c_unesc:
            m_mp3 = re.findall(r'https://audiocdn\.epidemicsound\.com/lqmp3/[A-Za-z0-9]+\.mp3', c_unesc)
            if m_mp3:
                audio_url = m_mp3[0]
                break
                
    if not audio_url:
        all_mp3 = re.findall(r'https://audiocdn\.epidemicsound\.com/lqmp3/[A-Za-z0-9]+\.mp3', html)
        if all_mp3:
            audio_url = all_mp3[0]
            
    if not audio_url:
        print(f"❌ Não foi possível encontrar a URL de áudio para {item['slug']}")
        return None

    # Baixar arquivo MP3
    req_audio = urllib.request.Request(
        audio_url,
        headers={"User-Agent": "Mozilla/5.0"}
    )
    
    out_file_codice = CODICE_SFX / f"{item['slug']}.mp3"
    out_file_canal = CANAL_SFX / f"{item['slug']}.mp3"
    
    with urllib.request.urlopen(req_audio) as a_resp:
        data = a_resp.read()
        out_file_codice.write_bytes(data)
        out_file_canal.write_bytes(data)
        
    size_kb = len(data) / 1024
    print(f"✓ Baixado: {item['slug']}.mp3 ({size_kb:.1f} KB) - {raw_title}")
    
    # Também coletar outros tracks recomendados na página
    related_tracks = []
    rel_matches = re.findall(r'\"id\":\"([a-f0-9\-]{36})\"[^\}]*\"title\":\"([^\"]+)\"', html)
    for r_id, r_title in rel_matches:
        if r_id != uuid and len(r_id) == 36:
            related_tracks.append({"id": r_id, "title": r_title, "url": f"https://www.epidemicsound.com/sound-effects/tracks/{r_id}/"})

    return {
        **item,
        "raw_title": raw_title,
        "audio_url": audio_url,
        "size_kb": size_kb,
        "file_path": str(out_file_codice),
        "related": related_tracks
    }

def main():
    print("=======================================================")
    print("🎧 BAIXANDO E CATALOGANDO EFEITOS SONOROS (EPIDEMIC SOUND)")
    print("=======================================================")
    
    results = []
    all_related = {}
    
    for item in USER_TRACKS:
        res = fetch_and_download_track(item)
        if res:
            results.append(res)
            for rel in res.get("related", []):
                if rel["id"] not in all_related:
                    all_related[rel["id"]] = rel

    print(f"\n✅ Total de {len(results)} efeitos sonoros oficiais baixados e salvos em:")
    print(f"   ▸ {CODICE_SFX}")
    print(f"   ▸ {CANAL_SFX}")
    
    # Salvar catálogo estruturado em JSON
    catalog_path = CODICE_SFX / "catalogo_sfx_codice.json"
    with open(catalog_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
        
    print(f"\n📁 Catálogo de SFX salvo em: {catalog_path}")
    print(f"🔍 Encontrados {len(all_related)} efeitos sonoros relacionados no acervo da Epidemic Sound.")
    
    # Listar os principais relacionados filtrando por palavras-chave investigativas
    keywords = ["whoosh", "transition", "camera", "typewriter", "paper", "shutter", "heartbeat", "clock", "gavel", "tape", "film"]
    curated_extras = []
    for rel_id, rel in all_related.items():
        title_lower = rel["title"].lower()
        if any(k in title_lower for k in keywords):
            curated_extras.append(rel)
            
    print(f"\n🎯 Sugestões complementares encontradas na Epidemic Sound ({len(curated_extras)} selecionadas):")
    for extra in curated_extras[:15]:
        print(f"   • [{extra['title']}] -> {extra['url']}")

if __name__ == "__main__":
    main()
