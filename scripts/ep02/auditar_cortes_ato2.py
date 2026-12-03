"""
Auditoria de Unicidade e Fidelidade Visual dos 18 Cortes do Ato 2
Episódio 02: Ferrari vs Lamborghini · Códice Corporativo
"""

import hashlib, os
from PIL import Image
import numpy as np

cuts = {
    'A2_C1_C1': 'codice-corporativo/producao/ep02/ato2/imagens/c1_a_ferruccio_oculos_16x9.jpg',
    'A2_C1_C2': 'codice-corporativo/producao/ep02/ato2/imagens/c1_b_renazzo_viticultura_1916.jpg',
    'A2_C1_C3': 'codice-corporativo/producao/ep02/ato2/imagens/c1_b_oficina_guerra.jpg',
    'A2_C1_C4': 'codice-corporativo/producao/ep02/ato2/imagens/c1_d_hangar_militar_rodes.jpg',
    'A2_C1_C5': 'codice-corporativo/producao/ep02/ato2/imagens/c1_c_mestria_sucata.jpg',
    'A2_C1_C6': 'codice-corporativo/producao/ep02/ato2/imagens/c1_f_ferruccio_soldando_sucata.jpg',
    'A2_C2_C1': 'codice-corporativo/producao/ep02/ato2/imagens/c2_a_ferruccio_patio_tratores.jpg',
    'A2_C2_C2': 'codice-corporativo/producao/ep02/ato2/imagens/c2_b_camponeses_arado_1946.jpg',
    'A2_C2_C3': 'codice-corporativo/producao/ep02/ato2/imagens/c2_b_vaporizador_patente.jpg',
    'A2_C2_C4': 'codice-corporativo/producao/ep02/ato2/imagens/c2_d_motor_vaporizador_mecanico.jpg',
    'A2_C2_C5': 'codice-corporativo/producao/ep02/ato2/imagens/c2_e_trator_carioca_historico.jpg',
    'A2_C2_C6': 'codice-corporativo/producao/ep02/ato2/imagens/c2_f_trator_lamborghinetta_1958.jpg',
    'A2_C3_C1': 'codice-corporativo/producao/ep02/ato2/imagens/c3_a_imperio_bruciatori.jpg',
    'A2_C3_C2': 'codice-corporativo/producao/ep02/ato2/imagens/c3_b_queimador_caldeira_1955.jpg',
    'A2_C3_C3': 'codice-corporativo/producao/ep02/acervo_completo_roteiro/02_ato2_genese_tratores/09_capa_oficial_ato2.jpg',
    'A2_C3_C4': 'codice-corporativo/producao/ep02/ato2/imagens/c3_d_ferrari_250gt_garagem.jpg',
    'A2_C3_C5': 'codice-corporativo/producao/ep02/ato2/imagens/c3_e_ferrari_250_california.jpg',
    'A2_C3_C6': 'codice-corporativo/producao/ep02/ato2/imagens/c3_f_enzo_ferrari_maranello_16x9.jpg',
}

hashes = {}
arrays = {}
print(f"{'CORTE':10} | {'RESOLUÇÃO':12} | {'MD5 (8)':8} | ARQUIVO")
print("-" * 75)
for k, p in cuts.items():
    data = open(p, 'rb').read()
    h = hashlib.md5(data).hexdigest()
    im = Image.open(p).convert('RGB')
    arrays[k] = np.array(im.resize((100, 100)), dtype=float)
    if h in hashes:
        print(f"ERRO CRÍTICO: DUPLICATA EXATA DE HASH: {k} e {hashes[h]}")
    else:
        hashes[h] = k
    print(f"{k:10} | {str(im.size):12} | {h[:8]} | {os.path.basename(p)}")

print("\n--- MATRIZ DE SIMILARIDADE VISUAL (Limiar de Alerta: diff < 15.0) ---")
min_diff = 999.0
min_pair = None
warnings_count = 0
keys = list(cuts.keys())
for i in range(len(keys)):
    for j in range(i+1, len(keys)):
        k1, k2 = keys[i], keys[j]
        diff = np.mean(np.abs(arrays[k1] - arrays[k2]))
        if diff < min_diff:
            min_diff = diff
            min_pair = (k1, k2)
        if diff < 15.0:
            print(f"ALERTA: Similaridade entre {k1} e {k2}: diff={diff:.2f}")
            warnings_count += 1

print(f"\nDiferença visual mínima entre os 18 cortes: {min_pair[0]} e {min_pair[1]} -> diff = {min_diff:.2f}")
if warnings_count == 0 and min_diff >= 15.0:
    print(">>> SUCESSO ABSOLUTO: 100% DOS 18 CORTES SÃO VISUALMENTE ÚNICOS E SEM REPETIÇÃO! <<<")
else:
    print(f">>> ATENÇÃO: {warnings_count} alertas encontrados. Revise antes de prosseguir. <<<")
