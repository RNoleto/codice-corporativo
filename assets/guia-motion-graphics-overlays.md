# 🎬 GUIA DE MOTION GRAPHICS, OVERLAYS & COMPONENTES VISUAIS
## CÓDICE CORPORATIVO · *Catálogo Oficial de Elementos para Edição de Vídeo*

> **Finalidade:** Padronizar todos os elementos gráficos em movimento (Motion Graphics), camadas de sobreposição (Overlays), transições (Stingers) e telas de conversão (CTA / End Screen) para a esteira de produção do canal.  
> **Estética:** Investigação Forense, Alta Finança, Dossiê Confidencial e Documentário Premium.

---

## 🧭 MAPA GERAL DOS 6 ELEMENTOS DE TELA

```mermaid
flowchart TD
    subgraph Abertura_e_Estrutura ["1. Estrutura & Transições"]
        TC["<b>Title Cards</b><br>Títulos & Capítulos"]
        ST["<b>Stingers</b><br>Transições Rápidas"]
        OV["<b>Overlays</b><br>Granulação & Texturas"]
    end
    
    subgraph Em_Cena ["2. Elementos em Cena"]
        LT["<b>Lower Thirds</b><br>Dossiê & Personagens"]
        CTA["<b>Call to Action</b><br>Inscrição & Like Tático"]
    end
    
    subgraph Encerramento ["3. Conversão Final"]
        ES["<b>End Screens</b><br>Próximo Vídeo & Inscrição"]
    end

    TC --> ST --> LT --> CTA --> OV --> ES
```

---

## 1. 🏷️ LOWER THIRDS (TERÇOS INFERIORES)

Os Lower Thirds do canal não são barras genéricas de notícias; eles funcionam como **Cartões de Dossiê Confidencial** que identificam biografados, empresas ou explicam conceitos técnicos.

### 1.1. Modelos Padronizados

| Modelo | Função | Estrutura de Texto | Estilo Visual |
| :--- | :--- | :--- | :--- |
| **LT-01: Perfil Biográfico** | Identificar magnatas, fundadores ou operadores. | **Linha 1:** Nome Completo (26pt Bold, Branco)<br>**Linha 2:** Período de Vida / Cidade (16pt, Cinza)<br>**Linha 3:** Cargo / Legado da Marca (17pt Bold, Dourado) | Card em vidro fumê (alfa 88%) com barra vertical dourada de 5px à esquerda. |
| **LT-02: Citação / Fonte Jurídica** | Destacar testemunhos, depoimentos de tribunais ou auditorias. | **Linha 1:** Trecho da declaração em itálico<br>**Linha 2:** Fonte e ano (Ex: *"Auditoria Externa Enron, 2001"*) | Moldura com aspas douradas estilizadas e fundo escuro. |
| **LT-03: Glossário Financeiro** | Explicar termos complexos (ex: *Hostile Takeover*, *EBITDA*, *Short Selling*). | **Linha 1:** TERMO EM DESTAQUE (Dourado)<br>**Linha 2:** Definição em 1 frase simples | Card compacto no canto inferior direito para não cobrir o centro. |

### 1.2. Movimento & Animação
* **Entrada (0.4s):** A linha dourada lateral surge verticalmente (de 0% para 100% de altura) ➔ o retângulo de vidro desliza suavemente da esquerda com *ease-out* ➔ os textos surgem com máscara de opacidade.
* **Permanência:** 5 a 7 segundos em tela.
* **Saída (0.3s):** Fade-out suave com retração horizontal da linha dourada.
* **SFX (Áudio):** Som de deslize seco de papel de alta gramatura (*paper friction slide*) ou sutil clique mecânico de obturador.

---

## 2. 🎯 CALL TO ACTION (CTA - CHAMADAS PARA AÇÃO)

Diferente de canais comuns que usam botões vermelhos estridentes que quebram a imersão, o CTA do **Códice Corporativo** possui uma abordagem sofisticada: **"Desclassificar / Acessar o Arquivo"**.

### 2.1. Modelos de CTA

| Modelo | Momento Ideal | Mensagem / Ação | Gatilho Psicológico |
| :--- | :--- | :--- | :--- |
| **CTA-01: Acesso ao Arquivo (Inscreva-se)** | Transição entre Ato 1 (Hook) e Ato 2 (~01:30) | *"Inscreva-se no Códice Corporativo · Desclassifique Novos Dossiês Todas as Semanas"* | Curiosidade e exclusividade de "acessar arquivos secretos". |
| **CTA-02: Carimbo de Conflito (Interação / Comentário)** | Meio do vídeo (Ato 3 ou 4) durante um dilema moral ou traição | *"De que lado você ficaria? Registre seu veredito nos comentários."* | Polarização saudável e sentimento de júri popular. |
| **CTA-03: Sininho / Notificação** | Início do Ato 5 (Epílogo) | Ícone de sino em ouro polido que emite uma onda sonora concêntrica dourada. | Fidelização de público de alto valor. |

### 2.2. Design do Componente
* Botão em formato de pílula preta com borda dourada (`#D4AF37`).
* Ícone: Um cadeado de pasta confidencial que se destranca ou um carimbo com o texto `"DESCLASSIFICADO"`.
* **SFX (Áudio):** Batida de carimbo de madeira sobre mesa de carvalho (*wooden stamp thump*) seguido de um clique metálico fino.

---

## 3. 📜 TITLE CARDS & MOTION TITLES (TÍTULOS DE IMPACTO)

Os Motion Titles demarcam a narrativa e estabelecem o ritmo da história, dividindo os atos como capítulos de um romance policial.

### 3.1. Hierarquia de Títulos

1. **Title Card Master (Abertura do Episódio):**
   - Fundo Ônix `#090C10`.
   - Eyebrow: `"SISTEMA EDITORIAL APRESENTA"` (Cinza `#94A3B8`).
   - Título Maior: `"CÓDICE CORPORATIVO"` em fonte clássica romana (70pt), enquadrado por duas linhas de ouro nobre de 2px.
   - Subtítulo do Caso: `"EPISÓDIO 01 · A GUERRA DE ADIDAS E PUMA"`.
2. **Divisores de Capítulos / Atos (Chapter Cards):**
   - Aparece na virada de cada ato (Ex: *"ATO 02 · A AUDÁCIA DE BERLIM"*).
   - Linha fina horizontal corta a tela da esquerda para a direita.
   - Tipografia com *tracking* largo (+150) que expande sutilmente durante 3 segundos.
3. **Punchline Titles (Frases de Efeito Centralizadas):**
   - Utilizadas quando a narração solta uma estatística estarrecedora ou frase de impacto:
     > *"O ÓDIO FRATERNAL MAIS LUCRATIVO DA HISTÓRIA MODERNA"*
   - O texto surge em escala 0.95x para 1.00x com um choque de sub-bass.

* **SFX (Áudio):** Sub-bass boom seco (55Hz) com reverb fúnebre de 3 segundos.

---

## 4. 🌫️ OVERLAYS (SOBREPOSIÇÕES TEXTURAIS & ATMOSFÉRICAS)

As sobreposições garantem que imagens estáticas ou materiais de arquivo ganhem profundidade, textura e ar cinematográfico.

### 4.1. As 7 Camadas de Overlay Oficiais

```
[ Camada 7: Estática Analógica & Glitch de Fita (Tape Glitch / Static) ]
[ Camada 6: Overlay de Gravação Secreta (● REC & Viewfinder de Espionagem) ]
[ Camada 5: HUDs & Lower Thirds (Gráficos Vetoriais & Telemetria)        ]
[ Camada 4: Letterbox / Vinhetagem Escura Suave                          ]
[ Camada 3: Efeito Tarja Confidencial (Redacted)                         ]
[ Camada 2: Partículas de Poeira / Névoa de Arquivo                      ]
[ Camada 1: Granulação de Película (Film Grain 16mm)                     ]
[ Camada 0: Imagem / Foto Histórica / B-Roll                             ]
```

1. **Film Grain 16mm (Granulação de Película):**
   - Elimina o aspecto de "vídeo digital limpo demais".
   - Opacidade: 12% a 16% em modo de mesclagem *Overlay* ou *Soft Light*.
2. **Letterbox & Vinheta Cinemática:**
   - Gradientes pretos transparentes no topo (110px) e no rodapé (75px) para focar a visão no terço central e acomodar os HUDs com legibilidade perfeita.
3. **Poeira Volumétrica de Arquivo (Dust Particles):**
   - Partículas finas de poeira e feixes de luz que flutuam lentamente, simulando uma sala escura de arquivos históricos ou museu.
4. **Tarja Confidencial Animada (*Redacted Ink*):**
   - Uma tarja preta que se desenha rapidamente por cima de números de contas bancárias, contratos ou nomes em documentos desclassificados.
5. **Efeito CRT / Linhas de Escaneamento (*Scanlines*):**
   - Aplicado exclusivamente em cenas dos anos 1970 a 1990 (transmissões analógicas de TV ou relatórios em microfilme).
6. **Tela de Gravação Secreta (`● REC` & Viewfinder de Vigilância):**
   - Ponto vermelho carmim pulsante (`#DC2626`) acompanhado do texto `● REC` no canto superior esquerdo da tela.
   - Timecode militar/forense em verde fosforescente ou branco tático (`00:14:22:18`) no canto superior direito.
   - Moldura de câmera de espionagem com colchetes de foco nos quatro cantos (`[  ]`) e retícula central de mira (`+`).
   - **Quando usar:** Reprodução de escutas telefônicas clandestinas (ex: fitas de Paolo Gucci gravando o pai), áudios vazados, vigilância policial e reuniões secretas.
7. **Estática Analógica & Ruído de Fita Magnética (Tape Static Glitch):**
   - Interferência de estática analógica e chiado de fita magnética (opacidade 12% a 20% em modo *Screen*).
   - Flutuação sutil de tracking de vídeo sincronizada com o efeito sonoro `sfx_analog_static_noise.wav` e `sfx_cassette_tape_insert.ogg`.
   - **Quando usar:** Transições para áudios de época, gravações de fita cassete e exibição de dossiês sigilosos.

---

## 5. ⚡ STINGERS OU TRANSITIONS (TRANSIÇÕES RÁPIDAS)

Transições mantêm o espectador preso, marcando a passagem de tempo, mudanças drásticas de cenário ou saltos cronológicos.

### 5.1. Modelos de Transição

| Stinger | Duração | Visual | Quando Usar |
| :--- | :--- | :--- | :--- |
| **ST-01: Lâmina Dourada (Gold Slash)** | 10 a 14 frames (~0.5s) | Um feixe de luz dourada diagonal corta a tela em velocidade ultra-rápida, revelando a próxima cena. | Transição entre cenas de confronto direto ou viradas de estratégia. |
| **ST-02: Flash de Arquivo (Folder Flip)** | 8 frames (~0.3s) | Efeito de pasta manilha se abrindo ou flash de cópia xerox rápida. | Transição entre investigação factual e análise documental. |
| **ST-03: Dip to Black Dramático** | 18 frames (~0.7s) | Fade rápido para o preto absoluto seguido de 0.2s de silêncio e corte para a cena seguinte. | Transição entre Atos (viradas de capítulos maiores). |

* **SFX (Áudio):** *Sub-whoosh* grave e rápido (sem chiados agudos) ou corte seco no som de um estalo elétrico/obturador.

---

## 6. 🏁 END SCREENS (TELAS FINAIS / OUTRO)

Os últimos 15 a 20 segundos de cada episódio são dedicados à conversão máxima: conduzir o espectador para o próximo vídeo da grade e transformar visualizadores em inscritos fiéis.

### 6.1. Layout Técnico do End Screen (1920x1080)

```
+-------------------------------------------------------------------------+
|  CÓDICE CORPORATIVO · ARQUIVO GERAL                                      |
|                                                                         |
|  +----------------------------+       +------------------------------+  |
|  |                            |       |                              |  |
|  |     PRÓXIMO DOSSIÊ         |       |      EPISÓDIO RECOMENDADO    |  |
|  |     (Espaço Vídeo 1)       |       |      (Espaço Vídeo 2)        |  |
|  |     16:9 [YouTube Card]    |       |      16:9 [YouTube Card]     |  |
|  |                            |       |                              |  |
|  +----------------------------+       +------------------------------+  |
|                                                                         |
|                 ( O )  INSCREVA-SE NO CÓDICE                             |
|                                                                         |
|  "Obrigado por decifrar o Códice. Novos dossiês todas as semanas."      |
+-------------------------------------------------------------------------+
```

### 6.2. Elementos Gráficos da Tela Final
1. **Fundo:** Vídeo em câmera lenta com partículas douradas suspensas e a marca d'água 3D do Códice girando lentamente no escuro.
2. **Molduras Douradas com Vidro Fumê:** Dois retângulos com cantos vivos e bordas douradas sutis marcando a área onde os elementos nativos do YouTube serão inseridos.
3. **Círculo Central:** Área de clique do canal com contorno pulsante dourado.
4. **Trilha Sonora:** A música do episódio transita para um arranjo de cordas solene que decresce suavemente (*fade-out de 4 segundos*) terminando com o badalo suave de um gongo ou sino antigo.

---

## 🛠️ TABELA DE BUSCA EM BANCOS DE ASSETS (TERMOS EM INGLÊS)

Para quando a equipe for baixar assets complementares em bancos como Envato Elements, Motion Array, Storyblocks ou Freepik:

| Elemento | Termos de Busca Recomendados |
| :--- | :--- |
| **Lower Thirds** | `Corporate Lower Thirds dark`, `Minimal Gold Lower Third`, `Documentary Lower Third glassmorphism` |
| **Call to Action** | `Luxury Subscribe button`, `Gold YouTube CTA animation`, `Minimalist Notification Bell` |
| **Title Cards** | `Cinematic Motion Titles`, `Documentary Chapter Opener`, `Gold Luxury Title Premiere` |
| **Overlays** | `16mm Film Grain 4K`, `Vintage Dust and Scratches overlay`, `Cinematic Light Leaks dark`, `Confidential Stamp PNG` |
| **Stingers** | `Gold Whip Transition`, `Cinematic Flash Transition`, `Documentary Glitch Stinger` |
| **End Screens** | `YouTube Outro dark gold`, `Cinematic End Screen template 4k`, `Minimal Corporate Outro` |
| **Sound Effects (SFX)** | `Cassette tape insert click`, `Tape rewind fast forward`, `Paper shuffle rustle`, `Pencil scratch writing on paper`, `Analog static noise tape hiss` |
