"""
Organização Estruturada do Acervo Completo do Roteiro & Upload no Google Drive
Episódio 02 · Ferrari vs. Lamborghini: A Vingança dos Tratores
Códice Corporativo
"""

import sys
import shutil
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(BASE_DIR / "tools"))
from google_drive_manager import GoogleDriveManager

ACERVO_BRUTO = BASE_DIR / "producao" / "ep02" / "acervo_bruto"
ACERVO_UNICO = BASE_DIR / "producao" / "ep02" / "acervo_novo_unico"
ACERVO_EXTRA = BASE_DIR / "producao" / "ep02" / "acervo_extra"
CAPAS_DIR = BASE_DIR / "assets" / "capas" / "ep02"

DEST_LOCAL = BASE_DIR / "producao" / "ep02" / "acervo_completo_roteiro"

# Mapeamento do Acervo por Atos e Categorias
ESTRUTURA_ACERVO = {
    "01_ato1_insulto_maranello": [
        ("01_estrada_emilia_romagna_ferrari_250gt.jpg", ACERVO_BRUTO / "ferrari_250gt_scene.jpg", "Cena 1: Ferrari 250 GT fumegando na estrada aberta da Emilia-Romagna"),
        ("02_motor_colombo_v12_detalhe.jpg", ACERVO_UNICO / "ferrari_colombo_v12.jpg", "Cena 1: Motor Colombo V12 3.0L com carburadores Weber"),
        ("03_ferruccio_ao_volante_1963.jpg", ACERVO_UNICO / "ferruccio_canestrini_350gtv.jpg", "Cena 1: Ferruccio Lamborghini inspecionando o carro com Gino Canestrini"),
        ("04_oficina_tratores_cento_1960.jpg", ACERVO_BRUTO / "trator_carioca_1948.jpg", "Cena 2: Mecânicos de tratores e oficina industrial em Cento"),
        ("05_disco_friccao_borg_beck.jpg", ACERVO_BRUTO / "clutch_friction_plate.jpg", "Cena 2: Disco de embreagem comercial Borg & Beck"),
        ("06_portao_historico_maranello.jpg", ACERVO_EXTRA / "maranello_factory_gate.jpg", "Cena 3: Portão histórico da fábrica da Ferrari em Maranello"),
        ("07_escritorio_enzo_ferrari_confronto.jpg", CAPAS_DIR / "capa_ato1_ia_raw.jpg", "Cena 3: Escritório de Maranello onde ocorreu o insulto de Enzo a Ferruccio"),
        ("08_duelo_enzo_vs_ferruccio_split.jpg", ACERVO_BRUTO / "split_duelo_enzo_ferruccio.jpg", "Cena 3: Split-Screen do confronto Enzo Ferrari vs Ferruccio Lamborghini"),
        ("09_capa_oficial_ato1.jpg", CAPAS_DIR / "capa_ato1_oficial.jpg", "Capa Capitular Oficial do Ato 1 com tipografia e cantoneiras"),
    ],
    "02_ato2_genese_tratores": [
        ("01_renazzo_di_cento_familia_tonino.jpg", ACERVO_UNICO / "ferruccio_tonino_1960s.jpg", "Cena 1: Ferruccio Lamborghini com seu filho Tonino nos anos 60"),
        ("02_oficina_militar_guerra_rodes_1943.jpg", ACERVO_UNICO / "ia_oficina_militar_rodes_1943_1795052195297.jpg", "Cena 1: Oficina militar em Rodes na Segunda Guerra Mundial"),
        ("03_sucata_militar_cento_1946.jpg", ACERVO_UNICO / "ia_sucata_militar_cento_1946_1795052244514.jpg", "Cena 1: Pátio de sucata bélica pós-guerra em Cento"),
        ("04_trator_carioca_1948_original.jpg", CAPAS_DIR / "capa_ato2_ia_raw.jpg", "Cena 2: O jovem Ferruccio forjando o primeiro Trator Carioca de 1948"),
        ("05_vaporizador_combustivel_patente.jpg", ACERVO_UNICO / "ia_vaporizador_patente_tecnica_1795052322854.jpg", "Cena 2: Diagrama de patente do vaporizador de combustível"),
        ("06_lamborghinetta_lavoura_1958.jpg", ACERVO_EXTRA / "lamborghinetta_vintage.jpg", "Cena 2: Trator Lamborghinetta clássico de 1958 na lavoura"),
        ("07_fabrica_bruciatori_caldeiras_1955.jpg", ACERVO_UNICO / "ia_fabrica_bruciatori_1955_1795052385471.jpg", "Cena 3: Fábrica da Lamborghini Bruciatori em Bolonha"),
        ("08_garagem_colecao_quatro_ferraris.jpg", ACERVO_BRUTO / "ferrari_250_gto.jpg", "Cena 3: A fortuna pessoal e a coleção de Ferraris de Ferruccio"),
        ("09_capa_oficial_ato2.jpg", CAPAS_DIR / "capa_ato2_oficial.jpg", "Capa Capitular Oficial do Ato 2 com tipografia e cantoneiras"),
    ],
    "03_ato3_vinganca_sant_agata": [
        ("01_fabrica_sant_agata_modernista_1963.jpg", ACERVO_BRUTO / "fabrica_sant_agata_1963.jpg", "Cena 1: Fachada e complexo industrial de Sant'Agata Bolognese"),
        ("02_piso_industrial_engenheiros_v12.jpg", CAPAS_DIR / "capa_ato3_ia_raw.jpg", "Cena 1: Piso industrial da fábrica com engenheiros e a planta do V12"),
        ("03_giotto_bizzarrini_engenheiro_v12.jpg", ACERVO_BRUTO / "giotto_bizzarrini.jpg", "Cena 2: Giotto Bizzarrini, ex-engenheiro-chefe da Ferrari"),
        ("04_gian_paolo_dallara_genio_chassis.jpg", ACERVO_BRUTO / "gian_paolo_dallara.jpg", "Cena 2: Gian Paolo Dallara aos 26 anos"),
        ("05_split_fuga_cerebros_bizzarrini_dallara.jpg", ACERVO_BRUTO / "split_bizzarrini_dallara.jpg", "Cena 2: Split-Screen da fuga de cérebros: Bizzarrini & Dallara"),
        ("06_escudo_touro_miura_bronze.jpg", ACERVO_BRUTO / "duelo_ferrari_vs_lamborghini.jpg", "Cena 3: O emblema do Touro Miura em escudo dourado"),
        ("07_lamborghini_350gtv_turim_1963.jpg", ACERVO_BRUTO / "lamborghini_350gtv.jpg", "Cena 3: O protótipo 350 GTV revelado no Salão de Turim"),
        ("08_lamborghini_350gt_producao_1964.jpg", ACERVO_UNICO / "lamborghini_350gt_1964_autentico.jpg", "Cena 3: O modelo de produção Lamborghini 350 GT de 1964"),
        ("09_capa_oficial_ato3.jpg", CAPAS_DIR / "capa_ato3_oficial.jpg", "Capa Capitular Oficial do Ato 3 com tipografia e cantoneiras"),
    ],
    "04_ato4_milagre_miura": [
        ("01_chassi_nu_p400_turim_1965.jpg", ACERVO_UNICO / "ia_chassi_p400_turim_1965_1795052444294.jpg", "Cena 1: O chassi tubular nu P400 com motor V12 central transversal"),
        ("02_marcello_gandini_designer_bertone.jpg", ACERVO_BRUTO / "marcello_gandini.jpg", "Cena 1: Marcello Gandini, jovem estilista da Carrozzeria Bertone"),
        ("03_nuccio_bertone_mestre_carroceiro.jpg", ACERVO_BRUTO / "miura_nuccio_bertone.jpg", "Cena 1: Nuccio Bertone e a silhueta do Miura"),
        ("04_salao_genebra_1966_revelacao_miura.jpg", CAPAS_DIR / "capa_ato4_ia_raw.jpg", "Cena 2: O Salão de Genebra 1966 e o nascimento do termo 'Supercarro'"),
        ("05_lamborghini_miura_p400_amarelo.jpg", ACERVO_BRUTO / "lamborghini_miura.jpg", "Cena 2: O lendário Lamborghini Miura P400 amarelo"),
        ("06_miura_traseira_aberta_motor_v12.jpg", ACERVO_UNICO / "ia_miura_traseira_motor_aberto_1795052505388.jpg", "Cena 2: A traseira aberta do Miura revelando o motor V12"),
        ("07_frank_sinatra_hollywood.jpg", ACERVO_BRUTO / "frank_sinatra.jpg", "Cena 3: Frank Sinatra e a frase definitiva sobre a Lamborghini"),
        ("08_split_frank_sinatra_vs_enzo_ferrari.jpg", ACERVO_BRUTO / "split_sinatra_enzo.jpg", "Cena 3: Split-Screen Sinatra vs Enzo Ferrari"),
        ("09_resposta_maranello_ferrari_dino_246gt.jpg", ACERVO_UNICO / "ferrari_dino_246.jpg", "Cena 3: O Ferrari Dino 246 GT de motor central"),
        ("10_resposta_maranello_berlinetta_boxer.jpg", ACERVO_EXTRA / "ferrari_berlinetta_boxer.jpg", "Cena 3: A Ferrari 365 GT4 BB Berlinetta Boxer"),
        ("11_capa_oficial_ato4.jpg", CAPAS_DIR / "capa_ato4_oficial.jpg", "Capa Capitular Oficial do Ato 4 com tipografia e cantoneiras"),
    ],
    "05_ato5_retiro_licao_moral": [
        ("01_crise_petroleo_1973_posto_fechado.jpg", ACERVO_UNICO / "ia_crise_petroleo_1973_posto_1795052569787.jpg", "Cena 1: A crise do petróleo de 1973 e filas de racionamento"),
        ("02_lamborghini_countach_lp400_periscopio.jpg", ACERVO_BRUTO / "lamborghini_countach_lp400.jpg", "Cena 1: O protótipo revolucionário do Lamborghini Countach LP400"),
        ("03_tenuta_la_fiorita_vinhedos_umbria.jpg", ACERVO_BRUTO / "umbria_vineyard.jpg", "Cena 2: As vinhas de Tenuta La Fiorita na Úmbria"),
        ("04_lago_trasimeno_paisagem_retiro.jpg", ACERVO_EXTRA / "lake_trasimeno_umbria.jpg", "Cena 2: O Lago Trasimeno onde Ferruccio estabeleceu sua vinícola"),
        ("05_ferruccio_idoso_vinho_sangue_di_miura.jpg", CAPAS_DIR / "capa_ato5_ia_raw.jpg", "Cena 2: Ferruccio Lamborghini idoso contemplando suas vinhas com vinho tinto"),
        ("06_museo_ferruccio_lamborghini_bologna.jpg", ACERVO_UNICO / "ferruccio_museum_bologna.jpg", "Cena 3: Acervo do Museo Ferruccio Lamborghini em Funo di Argelato"),
        ("07_veredito_moral_soberba_split.jpg", BASE_DIR / "producao" / "ep02" / "ato5" / "imagens" / "c4_a_licao_soberba_derrota.jpg", "Cena 4: Split-Screen do veredito final sobre a arrogância corporativa"),
        ("08_dossie_concluido_codice_corporativo.jpg", ACERVO_BRUTO / "thumbnail_oficial.jpg", "Cena 4: Selo e encerramento oficial do Dossiê Códice Corporativo"),
        ("09_capa_oficial_ato5.jpg", CAPAS_DIR / "capa_ato5_oficial.jpg", "Capa Capitular Oficial do Ato 5 com tipografia e cantoneiras"),
    ],
    "06_personagens_historicos": [
        ("enzo_ferrari_il_commendatore.jpg", ACERVO_BRUTO / "enzo_ferrari_portrait.jpg", "Enzo Ferrari (1898–1988), Il Commendatore"),
        ("ferruccio_lamborghini_o_patriarca.jpg", ACERVO_BRUTO / "ferruccio_portrait.jpg", "Ferruccio Lamborghini (1916–1993), fundador da Lamborghini"),
        ("giotto_bizzarrini_mestre_v12.jpg", ACERVO_BRUTO / "giotto_bizzarrini.jpg", "Giotto Bizzarrini, mestre do motor V12"),
        ("gian_paolo_dallara_chassis.jpg", ACERVO_BRUTO / "gian_paolo_dallara.jpg", "Gian Paolo Dallara, gênio dos chassis aos 26 anos"),
        ("marcello_gandini_estilo_bertone.jpg", ACERVO_BRUTO / "marcello_gandini.jpg", "Marcello Gandini, designer do Miura e Countach"),
        ("nuccio_bertone_carrozzeria.jpg", ACERVO_BRUTO / "miura_nuccio_bertone.jpg", "Nuccio Bertone, mestre carrozziere de Turim"),
        ("frank_sinatra_cliente_especial.jpg", ACERVO_BRUTO / "frank_sinatra.jpg", "Frank Sinatra, ícone mundial e proprietário do Miura"),
    ]
}

def montar_acervo_local():
    print("=======================================================")
    print("📁 ORGANIZANDO ACERVO COMPLETO DO ROTEIRO LOCALMENTE")
    print("=======================================================\n")
    DEST_LOCAL.mkdir(parents=True, exist_ok=True)
    
    total_copiados = 0
    catalogo_linhas = [
        "# 📚 Catálogo Oficial de Acervo Visual · Episódio 02",
        "## A Guerra do Cavalo e do Touro: Ferrari vs. Lamborghini",
        "",
        "> Este acervo reúne imagens de alta resolução rigorosamente selecionadas e geradas de acordo com cada cena, personagem e veículo citado no roteiro cinematográfico oficial.",
        "",
        "---",
        ""
    ]
    
    for pasta, arquivos in ESTRUTURA_ACERVO.items():
        pasta_dest = DEST_LOCAL / pasta
        pasta_dest.mkdir(parents=True, exist_ok=True)
        print(f"📂 Diretório: {pasta}")
        
        nome_amigavel = pasta.replace("_", " ").title()
        catalogo_linhas.append(f"### 📂 {nome_amigavel}")
        catalogo_linhas.append("| Arquivo | Descrição do Roteiro | Resolução / Origem |")
        catalogo_linhas.append("| :--- | :--- | :--- |")
        
        for nome_dest, src_path, desc in arquivos:
            if src_path and Path(src_path).exists():
                dst = pasta_dest / nome_dest
                shutil.copy2(src_path, dst)
                size_kb = dst.stat().st_size / 1024
                print(f"  ✓ {nome_dest} ({size_kb:.1f} KB)")
                total_copiados += 1
                catalogo_linhas.append(f"| `{nome_dest}` | {desc} | {size_kb:.1f} KB |")
            else:
                print(f"  ⚠️ Arquivo de origem não encontrado: {src_path}")
        catalogo_linhas.append("")
        
    # Salva o arquivo de catálogo
    cat_file = BASE_DIR / "CATALOGO_ACERVO_ROTEIRO_EP02.md"
    cat_file.write_text("\n".join(catalogo_linhas), encoding="utf-8")
    print(f"\n✓ Catálogo do Acervo salvo em: {cat_file.name}")
    print(f"✓ Total de {total_copiados} imagens organizadas com sucesso!")
    return total_copiados

def upload_acervo_drive():
    print("\n=======================================================")
    print("☁️ ENVIANDO ACERVO DO ROTEIRO PARA O GOOGLE DRIVE")
    print("=======================================================")
    manager = GoogleDriveManager()
    manager.authenticate()
    
    root_id, _ = manager.get_root_folder()
    ep_name = "Episódio 02 - Ferrari vs Lamborghini"
    ep_id, ep_link = manager.get_or_create_folder(ep_name, parent_id=root_id)
    
    # Cria a subpasta "Acervo Completo - Imagens do Roteiro"
    acervo_id, acervo_link = manager.get_or_create_folder("Acervo Completo - Imagens do Roteiro", parent_id=ep_id)
    print(f"📁 Pasta de Acervo no Drive: {acervo_link}\n")
    
    # Upload do Catálogo em Markdown
    cat_file = BASE_DIR / "CATALOGO_ACERVO_ROTEIRO_EP02.md"
    if cat_file.exists():
        manager.upload_file(cat_file, acervo_id, custom_name="CATALOGO_ACERVO_ROTEIRO_EP02.md")
        
    for subpasta in DEST_LOCAL.iterdir():
        if subpasta.is_dir():
            print(f"\n📁 Criando subpasta no Drive: {subpasta.name}...")
            sub_id, _ = manager.get_or_create_folder(subpasta.name, parent_id=acervo_id)
            for img in subpasta.glob("*.jpg"):
                print(f"  ⬆️ {img.name} ({img.stat().st_size / 1024:.1f} KB)...")
                manager.upload_file(img, sub_id, custom_name=img.name)
                
    print("\n🎉 TODO O ACERVO DO ROTEIRO FOI SINCRONIZADO NO GOOGLE DRIVE COM SUCESSO!")
    print(f"🔗 Link da Pasta no Drive: {acervo_link}")

if __name__ == "__main__":
    montar_acervo_local()
    upload_acervo_drive()
