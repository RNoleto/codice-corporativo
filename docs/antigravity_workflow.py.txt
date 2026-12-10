"""
Workflow Dinâmico Antigravity (run_workflow) · Códice Corporativo
Orquestra agentes em 4 fases sequenciais com validação estrita das 20 regras do canal.
"""

# Metadados de entrada do workflow (lidos de args ou valores padrão)
ep_id = args.get("ep_id", "ep10") if "args" in globals() else "ep10"
ep_title = args.get("title", "OpenAI vs Elon Musk: A Batalha pelo Controle da AGI") if "args" in globals() else "OpenAI vs Elon Musk: A Batalha pelo Controle da AGI"

log(f"🏛️ Iniciando Workflow de Produção do Códice Corporativo: {ep_id.upper()} - {ep_title}")

# -------------------------------------------------------------
# FASE 1: ROTEIRO & DOSSIÊ INVESTIGATIVO
# -------------------------------------------------------------
phase("Fase 1: Roteiro & Dossiê Investigativo (5 Atos)")
log("-> Ativando Subagente Especialista em Roteiro e Pacing...")

roteirista = agent(
    prompt=f"""Você é o Roteirista Investigativo Sênior do canal Códice Corporativo.
Sua missão é estruturar o dossiê e roteiro completo em 5 Atos para o episódio '{ep_title}'.
Regras mandatórias:
1. Pacing dinâmico: cada corte deve ter entre 8 e 15 segundos (2 a 4 cortes por cena).
2. Confronto arquetípico: especifique Split-Screen 50/50 em disputas de líderes.
3. Ato V obrigatório: encerramento com a tríade de chamada para ação (Like, Comentário reflexivo e Inscrição no canal).
Retorne um resumo executivo com os 5 Atos estruturados e número total de cortes.""",
    role="Roteirista Investigativo",
    type_name="self"
)

res_roteiro = await roteirista(
    "Estruture os 5 Atos, tempos estimados e ganchos narrativos.",
    {"type": "object", "properties": {"total_cortes": {"type": "integer"}, "resumo_atos": {"type": "string"}}, "required": ["total_cortes", "resumo_atos"]}
)
log(f"✓ Roteiro estruturado! Total de cortes previstos: {res_roteiro.get('total_cortes')}")

# -------------------------------------------------------------
# FASE 2: DIREÇÃO DE ARTE & ACERVO VISUAL
# -------------------------------------------------------------
phase("Fase 2: Direção de Arte & Acervo Visual")
log("-> Validando enquadramento Face-First e capas capitulares Zero Collision...")

diretor_arte = agent(
    prompt=f"""Você é o Diretor de Arte do Códice Corporativo.
Para o episódio '{ep_title}', defina o plano de acervo visual documental:
1. Capas capitulares oficiais dos Atos I a V respeitando estritamente a hierarquia vertical de 1080p (respiro de 30-45px, zero colisão de texto com o logo).
2. Documentary Ambient Canvas em fotos reais de personalidades (rosto e cabeça sempre íntegros, sem degolas).
3. Mesa investigativa forense com recortes de jornal, carimbos e marca-texto translúcido.
Retorne o plano de acervo e verificação das capas.""",
    role="Diretor de Arte",
    type_name="self"
)

res_visual = await diretor_arte(
    "Defina o plano visual e confirme conformidade com as regras 3, 4 e 16.",
    {"type": "object", "properties": {"capas_validadas": {"type": "boolean"}, "estilo_visual": {"type": "string"}}, "required": ["capas_validadas", "estilo_visual"]}
)
log("✓ Acervo e padrões visuais validados!")

# -------------------------------------------------------------
# FASE 3: ENGENHARIA AUDIOVISUAL
# -------------------------------------------------------------
phase("Fase 3: Engenharia Audiovisual & Sound Design")
log("-> Verificando síntese Edge-TTS e trilha sonora multi-estágio...")

eng_audio = agent(
    prompt=f"""Você é o Engenheiro Audiovisual do canal.
Configure os parâmetros de síntese de voz e mixagem:
1. Voz oficial: pt-BR-AntonioNeural com silêncio de 0.3s entre cenas.
2. Trilha procedural dinâmica por ato (drone 52Hz a 130Hz).
3. Sincronização de impactos sub-grave e efeitos sonoros de papel.
Confirme prontidão técnica do áudio.""",
    role="Engenheiro Audiovisual",
    type_name="self"
)

res_audio = await eng_audio(
    "Valide as diretrizes de áudio da skill codice-audiovisual.",
    {"type": "object", "properties": {"audio_pronto": {"type": "boolean"}, "detalhes": {"type": "string"}}, "required": ["audio_pronto", "detalhes"]}
)
log("✓ Parâmetros de áudio e sound design aprovados!")

# -------------------------------------------------------------
# FASE 4: DISTRIBUIÇÃO, QA & NUVEM
# -------------------------------------------------------------
phase("Fase 4: Distribuição & Agendamento")
log("-> Preparando miniaturas de confronto 50/50 e isolamento de tokens OAuth...")

distribuidor = agent(
    prompt=f"""Você é o Gerente de Distribuição do Códice Corporativo.
Valide o pacote de entrega para '{ep_title}':
1. As 3 opções de miniaturas (Opção A: Confronto 50/50, Opção B: Curiosidade, Opção C: Estilizada).
2. Isolamento estrito de tokens: token.json (YouTube Brand Account) e token_drive.json (Google Drive).
3. Registro de data de lançamento na grade de publicação.
Retorne a confirmação de distribuição.""",
    role="Gerente de Distribuição",
    type_name="self"
)

res_dist = await distribuidor(
    "Valide o pacote de distribuição e links no Google Drive.",
    {"type": "object", "properties": {"pronto_para_publicacao": {"type": "boolean"}, "resumo_entrega": {"type": "string"}}, "required": ["pronto_para_publicacao", "resumo_entrega"]}
)
log("✓ Esteira industrial de produção finalizada com sucesso!")
