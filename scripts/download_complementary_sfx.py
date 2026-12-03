import urllib.request
import re
import json
from pathlib import Path
import time

CODICE_SFX = Path(__file__).resolve().parent.parent / "assets" / "sfx"
CANAL_SFX = Path(__file__).resolve().parent.parent.parent / "assets" / "sfx"

COMPLEMENTARY_TRACKS = [
    {
        "uuid": "36d506f7-b031-4bf5-8b50-cad859dde276",
        "url": "https://www.epidemicsound.com/sound-effects/tracks/36d506f7-b031-4bf5-8b50-cad859dde276/",
        "slug": "sfx_whoosh_medium_transition",
        "category": "Transição de Cena (Cinematic Whoosh)",
        "use_case": "Cortes entre cenas, passagens de tempo, transições de Ken Burns e viradas de atos."
    },
    {
        "uuid": "d8dd8d3d-9d9f-480b-8067-3db6c5fd6a8c",
        "url": "https://www.epidemicsound.com/sound-effects/tracks/d8dd8d3d-9d9f-480b-8067-3db6c5fd6a8c/",
        "slug": "sfx_camera_shutter_click",
        "category": "Obturador Fotográfico (Press Camera Shutter)",
        "use_case": "Entrada de fotos históricas de arquivo, retratos de CEOs/fundadores e manchetes de coletivas de imprensa."
    },
    {
        "uuid": "1e7267ce-d31d-4e3c-a59e-2a6b60c8daad",
        "url": "https://www.epidemicsound.com/sound-effects/tracks/1e7267ce-d31d-4e3c-a59e-2a6b60c8daad/",
        "slug": "sfx_typewriter_vintage_typing",
        "category": "Datilografia Mecânica (Typewriter Clack)",
        "use_case": "Exibição de memorandos internos vazados, relatórios de auditoria da SEC, e-mails sigilosos e cotações de balanço."
    },
    {
        "uuid": "048c294d-7178-494b-bdf0-33a8d5f48924",
        "url": "https://www.epidemicsound.com/sound-effects/tracks/048c294d-7178-494b-bdf0-33a8d5f48924/",
        "slug": "sfx_paper_slide_handle_movement",
        "category": "Manuseio de Papel / Dossiê Físico",
        "use_case": "Deslizar de papéis na mesa investigativa, abertura de pastas de processos judiciais e contratos."
    },
    {
        "uuid": "d06de318-55b3-4d7a-b4ff-f85b1b45b60a",
        "url": "https://www.epidemicsound.com/sound-effects/tracks/d06de318-55b3-4d7a-b4ff-f85b1b45b60a/",
        "slug": "sfx_clock_tick_tension_pressure",
        "category": "Tique-Taque de Relógio (Clock Ticking)",
        "use_case": "Contagem regressiva de prazos fatais, corrida contra falência iminente e iminência de abertura de pregão em Wall Street."
    },
    {
        "uuid": "7bfb9248-a575-4c40-af00-72057b697340",
        "url": "https://www.epidemicsound.com/sound-effects/tracks/7bfb9248-a575-4c40-af00-72057b697340/",
        "slug": "sfx_heartbeat_muffled_tension",
        "category": "Batimento Cardíaco / Tensão Psicológica (Heartbeat)",
        "use_case": "Momentos de alta aflição, desespero dos fundadores, reuniões secretas de conselho e suspense pré-decisão."
    }
]

def download_one(item):
    url = item["url"]
    uuid = item["uuid"]
    time.sleep(1.0) # evitar rate limit
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}
    )
    with urllib.request.urlopen(req) as resp:
        html = resp.read().decode("utf-8")
        
    m_title = re.search(r"<title>(.*?)</title>", html)
    raw_title = m_title.group(1).replace(" | Epidemic Sound", "").strip() if m_title else item["slug"]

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
        print(f"❌ Áudio não encontrado: {item['slug']}")
        return None

    req_audio = urllib.request.Request(audio_url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req_audio) as a_resp:
        data = a_resp.read()
        
    out_codice = CODICE_SFX / f"{item['slug']}.mp3"
    out_canal = CANAL_SFX / f"{item['slug']}.mp3"
    out_codice.write_bytes(data)
    out_canal.write_bytes(data)
    
    size_kb = len(data) / 1024
    print(f"✓ Baixado: {item['slug']}.mp3 ({size_kb:.1f} KB) - {raw_title}")
    return {
        **item,
        "raw_title": raw_title,
        "audio_url": audio_url,
        "size_kb": size_kb
    }

def main():
    print("=======================================================")
    print("🎧 BAIXANDO O PACOTE COMPLEMENTAR DE SFX (EPIDEMIC SOUND)")
    print("=======================================================")
    
    downloaded = []
    for item in COMPLEMENTARY_TRACKS:
        try:
            res = download_one(item)
            if res:
                downloaded.append(res)
        except Exception as e:
            print(f"⚠️ Erro ao baixar {item['slug']}: {e}")

    # Atualizar o catálogo mestre JSON
    catalog_path = CODICE_SFX / "catalogo_sfx_codice.json"
    existing = []
    if catalog_path.exists():
        with open(catalog_path, "r", encoding="utf-8") as f:
            existing = json.load(f)
            
    # Mesclar sem duplicar por slug
    slugs = {x["slug"] for x in existing}
    for d in downloaded:
        if d["slug"] not in slugs:
            existing.append(d)
            slugs.add(d["slug"])
            
    with open(catalog_path, "w", encoding="utf-8") as f:
        json.dump(existing, f, indent=2, ensure_ascii=False)
        
    print(f"\n🎉 Catálogo Mestre Completo Atualizado com {len(existing)} SFX!")

if __name__ == "__main__":
    main()
