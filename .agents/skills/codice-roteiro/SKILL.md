---
name: codice-roteiro
description: >-
  Criação, revisão e estruturação de dossiês investigativos e roteiros cinematográficos em 5 Atos para o canal Códice Corporativo.
  Use quando o usuário pedir para redigir novos roteiros, pesquisar enredos de conflito corporativo, estruturar atos narrativos,
  calibrar pacing de retenção ou redigir a chamada para ação (CTA).
---

# 📜 Skill: Criação e Estruturação de Roteiros · Códice Corporativo

Esta skill documenta o padrão editorial exclusivo do **Códice Corporativo**, estabelecendo as regras para transformar disputas industriais e fraudes em documentários de alta tensão psicológica e retenção brutal no YouTube.

---

## 1. 🏛️ Estrutura Canônica de 5 Atos (Arco Narrativo Investigativo)

Todo roteiro longo do canal DEVE seguir a divisão clássica em 5 Atos bem definidos, estruturados para retenção máxima:

| Ato | Função Dramática | Pacing / Atmosfera | Gancho Principal |
| :--- | :--- | :--- | :--- |
| **Ato I: A Intriga & O Segredo** | Gancho inicial imediato (primeiros 10s), quebra de status quo e apresentação do mistério bilionário. | Rápido, tenso, cinematográfico. | *"O que aconteceu a portas fechadas naquela terça-feira mudaria a indústria para sempre..."* |
| **Ato II: A Origem do Conflito** | Contextualização histórica, motivações pessoais dos líderes e o primeiro ponto de atrito. | Detalhado, investigativo, rico em dados de época. | O atrito de egos ou a recusa humilhante que acendeu a guerra. |
| **Ato III: A Guerra Aberta & O Não Retorno** | Aceleração extrema, manobras de bastidores, espionagem industrial ou investimentos temerários. | Tensão crescente, ritmo implacável. | A jogada arriscada que colocou a sobrevivência da empresa em jogo. |
| **Ato IV: O Cerco & A Capitulação** | Desmascaramento, investigações federais (SEC/FDA/FTC/FBI), delações ou derrocada financeira. | Soturno, dramático, forense. | A revelação documental que desmontou a farsa ou selou a derrota. |
| **Ato V: O Veredito, Legado & CTA** | Desfecho judicial, destino dos fundadores, lição do conselho editorial e chamada para ação obrigatória. | Solene, reflexivo, conclusivo. | Julgamento moral da história + Tríade completa de CTA. |

---

## 2. ⏱️ Regras Inegociáveis de Pacing e Retenção (Regra 1)

1. **Ritmo de Corte Dinâmico (8 a 15 segundos no máximo):**
   * **NUNCA manter uma imagem estática na tela por mais de 15 segundos.** É proibido estender uma única imagem por 30 ou 60 segundos de narração.
   * Cada cena narrada DEVE ser subdividida em **2 a 4 cortes visuais distintos** (alternância de planos gerais, detalhes de motores/chips/peças, retratos dos envolvidos, documentos forenses e B-rolls de época).
2. **Hook Obrigatório nos Primeiros 10 Segundos:**
   * O vídeo deve abrir imediatamente no meio da ação ou no momento de maior tensão (In Media Res), sem introduções burocráticas ou saudações amenas.

---

## 3. 👥 Regra de Confronto & Split-Screen (Regra 2)

* Quando a narração citar, comparar ou narrar um confronto entre duas personalidades (ex: *Enzo Ferrari vs. Ferruccio Lamborghini*, *Steve Jobs vs. Elizabeth Holmes*, *Ken Kutaragi vs. Norio Ohga*):
  * **É expressamente proibido mostrar apenas uma das pessoas.**
  * O roteiro deve especificar a exibição em **Split-Screen Oficial 50%/50%**, identificando os dois lados, seus papéis e o contraste de decisões.

---

## 4. 🎬 Referências Cinematográficas Obrigatórias (Regra 14)

* Sempre que o tema investigado possuir filmes, séries ou documentários de grande repercussão (*The Dropout*, *Lamborghini: O Homem por Trás da Lenda*, *Ford vs Ferrari*, *A Rede Social*, etc.):
  * O roteiro deve dedicar uma cena ou corte contextualizando a obra como referência documental.
  * O texto do corte deve instruir a exibição do **pôster/capa oficial da produção em alta definição** com o HUD de referência (`FILME: TÍTULO (ANO) · REFERÊNCIA CINEMATOGRÁFICA`).

---

## 5. 📢 Tríade Mandatória de Chamada para Ação no Ato V (Regra 15)

O encerramento do Ato V DEVE conter verbalmente e visualmente a tríade completa de retenção e engajamento:
1. **👍 Deixar o Like:** Convidar formalmente o espectador a curtir o vídeo caso a investigação tenha revelado novos bastidores.
2. **💬 Comentar no Vídeo Dizendo o Que Achou:** Convocar explicitamente o público a **comentar no vídeo dizendo o que achou** da decisão dos líderes ou do dilema investigado.
3. **🔔 Inscrever-se com Notificações:** Convidar a se inscrever no canal Códice Corporativo para acompanhar os próximos dossiês semanais.

> **Exemplo Canônico de Locução Final:**
> *"Curta este vídeo se ele trouxe novos fatos, comente abaixo o que você achou desta história e inscreva-se no Códice Corporativo para acompanhar os próximos dossiês do poder. O próximo caso já está na mesa do conselho. Até o próximo dossiê."*

---

## 6. 📁 Estrutura de Arquivos e Entregáveis do Roteiro

Todo roteiro desenvolvido deve ser salvo na pasta oficial do episódio:
* `episodios/epXX_<slug>/roteiros/03_Roteiro_Tecnico_EpXX.md` (Arquivo mestre em Markdown com minutagem, Atos, Cenas, Cortes, falas integrais e descrições visuais/sonoras).
* `episodios/epXX_<slug>/roteiros/embalagem_epXX.md` (Títulos de alto clique, gancho, descrição forense para o YouTube com minutagem e tags).
* `producao/epXX/roteiro_cortes_completo.json` (Matriz estruturada de cortes para automação de renderização).
