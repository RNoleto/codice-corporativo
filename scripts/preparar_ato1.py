import os
import urllib.request
import asyncio
import edge_tts
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent / "producao" / "ato1"
AUDIO_DIR = BASE_DIR / "audio"
IMG_DIR = BASE_DIR / "imagens"
VIDEO_DIR = BASE_DIR / "video"

AUDIO_DIR.mkdir(parents=True, exist_ok=True)
IMG_DIR.mkdir(parents=True, exist_ok=True)
VIDEO_DIR.mkdir(parents=True, exist_ok=True)

# 1. Download de Imagens Históricas Reais
REAL_IMAGES = {
    "adolf_dassler_real.jpg": "https://upload.wikimedia.org/wikipedia/commons/b/bb/Adi_dassler_young.jpg",
    "rudolf_dassler_real.jpg": "https://upload.wikimedia.org/wikipedia/commons/e/ea/Rudolf-Dassler.jpg",
    "fabrica_dassler_real.jpg": "https://upload.wikimedia.org/wikipedia/commons/8/85/Dassler_shoe_factory.jpg",
    "herzogenaurach_aurach_real.jpg": "https://upload.wikimedia.org/wikipedia/commons/d/da/Herzogenaurach_Aurach.jpg",
    "herzogenaurach_cidade_real.jpg": "https://upload.wikimedia.org/wikipedia/commons/0/0e/Herzogenaurach_-_Mittlere_Aurach_-_01.jpg",
    "adi_dassler_casamento_real.jpg": "https://upload.wikimedia.org/wikipedia/commons/0/0c/Adi_dassler_and_wife_1934.jpg"
}

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}

for name, url in REAL_IMAGES.items():
    dest = IMG_DIR / name
    if not dest.exists():
        print(f"Baixando imagem real: {name}...")
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req) as resp, open(dest, 'wb') as f:
                f.write(resp.read())
            print(f"✓ Salvo: {name}")
        except Exception as e:
            print(f"Erro ao baixar {name}: {e}")

# 2. Geração dos Áudios de Narração do Ato 1 (Voz pt-BR-AntonioNeural com ritmo dramático)
SCENES = [
    {
        "id": "cena_01_hook",
        "text": "Existe uma pacata cidadezinha no coração da Alemanha onde, por mais de meio século, ninguém olhava nos olhos de ninguém antes de olhar para os pés."
    },
    {
        "id": "cena_02_cidade_dividida",
        "text": "Se você entrasse numa padaria com o calçado errado, o balconista fingia que você não existia. Se entrasse na taberna rival, arriscava-se a ser expulso a socos. Famílias inteiras foram despedaçadas. Namoros foram desfeitos por decreto familiar. E tudo isso por causa de um ódio doentio travado entre dois irmãos de sangue."
    },
    {
        "id": "cena_03_irmaos_fabrica",
        "text": "Adolf e Rudolf Dassler nasceram pobres, nos fundos da lavanderia de sua mãe. Juntos, eles transformaram restos de couro militar numa das maiores potências esportivas da história. Mas a ganância desmedida, as intrigas domésticas e o inferno da Segunda Guerra Mundial transformaram essa cumplicidade em uma guerra de aniquilação pessoal."
    },
    {
        "id": "cena_04_tumulos_cemiterio",
        "text": "Eles morreram jurando ódio eterno. Não trocaram uma única palavra em seus leitos de morte. E, para garantir que o rancor sobrevivesse à própria carne, foram sepultados nos cantos mais extremos possíveis do cemitério municipal: separados pela maior distância geográfica que aquele terreno permitia."
    },
    {
        "id": "cena_05_imperios_codice",
        "text": "Só que essa guerra insana não destruiu os dois. Ela forjou um império. Das cinzas dessa vingança fraterna nasceram duas das marcas mais poderosas do planeta: a Adidas e a Puma. Esta é a anatomia do ódio mais lucrativo da história do capitalismo moderno. Bem-vindo ao Códice Corporativo."
    }
]

async def gerar_audios():
    for sc in SCENES:
        mp3_path = AUDIO_DIR / f"{sc['id']}.mp3"
        print(f"Gerando áudio: {sc['id']}...")
        communicate = edge_tts.Communicate(sc['text'], voice="pt-BR-AntonioNeural", rate="-4%")
        await communicate.save(str(mp3_path))
        print(f"✓ Áudio salvo: {mp3_path.name}")

asyncio.run(gerar_audios())
print("Todos os áudios e imagens reais foram preparados com sucesso!")
