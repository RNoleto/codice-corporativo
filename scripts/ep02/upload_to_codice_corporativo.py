import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR / "tools"))
from youtube_uploader import YouTubeUploader

master_video = BASE_DIR / "episodio02_master_completo.mp4"
thumbnail_path = BASE_DIR / "thumbnail_ep02_youtube.jpg"

title = "A VINGANÇA DO FABRICANTE DE TRATORES: Como o Insulto da Ferrari Criou a Lamborghini"
description = (
    "FERRARI VS. LAMBORGHINI: A Vingança dos Tratores que Mudou a História\n\n"
    "Em 1962, um homem foi até Maranello reclamar de um defeito crônico na embreagem de sua Ferrari esportiva. "
    "Ele não era um mecânico qualquer: era Ferruccio Lamborghini, um dos maiores fabricantes de tratores da Europa.\n\n"
    "Ao ouvir a reclamação, Enzo Ferrari disparou o insulto que ecoaria para sempre no capitalismo: "
    "'O problema não é o carro, Lamborghini. É você, que só sabe guiar tratores!'\n\n"
    "Naquele segundo exato, nascia a maior rivalidade do automobilismo mundial. Descubra os bastidores reais, "
    "a contratação secreta dos cérebros de Maranello e a criação do lendário Lamborghini Miura — o primeiro supercarro da história.\n\n"
    "📌 Capítulos do Documentário:\n"
    "00:00 - O Gancho Fatal & O Insulto de Maranello\n"
    "00:50 - A Embreagem de 10 Liras\n"
    "01:40 - O Confronto Frente a Frente com Enzo\n"
    "02:30 - As Origens na Lama & O Trator Carioca de 1948\n"
    "04:20 - O Império Bruciatori & As 4 Ferraris\n"
    "05:15 - A Fábrica a 30 km de Maranello\n"
    "06:15 - A Traição dos Cérebros: Bizzarrini & Dallara\n"
    "07:20 - O Nascimento do Touro Miura & O Choque de Turim\n"
    "08:20 - A Conspiração Secreta do Projeto P400\n"
    "09:15 - Salão de Genebra 1966: Nasce o Supercarro\n"
    "10:10 - Frank Sinatra e o Pânico em Maranello\n"
    "11:10 - A Crise do Petróleo de 1973 & O Countach\n"
    "12:00 - As Vinhas de La Fiorita & O Sangue di Miura\n"
    "12:45 - O Caso nas Telas & A Ironia dos Bilhões\n"
    "13:15 - A Lição Moral: A Soberba Financia sua Derrota\n\n"
    "🏛️ Códice Corporativo: Onde os bastidores dos maiores impérios do mundo são desvendados.\n"
    "Inscreva-se e ative as notificações para novos dossiês toda semana.\n\n"
    "#Ferrari #Lamborghini #CodiceCorporativo #Documentario #Empreendedorismo #Historia"
)

tags = [
    "Ferrari", "Lamborghini", "Enzo Ferrari", "Ferruccio Lamborghini",
    "Miura", "Supercarro", "Códice Corporativo", "História dos Negócios",
    "Documentário", "Empreendedorismo", "Carros Clássicos", "Maranello",
    "Sant'Agata Bolognese", "Giotto Bizzarrini", "Gian Paolo Dallara", "Frank Sinatra"
]

print("=======================================================")
print("🚀 ENVIANDO E PUBLICANDO NO CANAL CÓDICE CORPORATIVO")
print("=======================================================")

uploader = YouTubeUploader()
# privacy_status = "public" para publicação imediata!
res = uploader.upload_video(
    file_path=master_video,
    title=title,
    description=description,
    tags=tags,
    category_id="27",
    privacy_status="public",
    thumbnail_path=thumbnail_path if thumbnail_path.exists() else None,
    publish_at=None
)

print("\n🏆 SUCESSO ABSOLUTO!")
print(f"URL: {res['url']}")
print(f"Studio: {res['studio_url']}")
