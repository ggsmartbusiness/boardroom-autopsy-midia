# Boardroom Autopsy: guia de continuação (17/12/2026)

Leia isto primeiro. Este repositório leva para o projeto novo tudo o que foi decidido no projeto "Motor de Vídeos" (Bíblia em Mapas).

## O canal
- **Nome:** Boardroom Autopsy (@boardroomautopsy). Nicho: negócios e dinheiro, **em inglês** (público EUA/Europa, RPM maior). Cada episódio é um "Case #NNN".
- **Formato:** a história de uma empresa que morreu (ou quase): como cresceu, o que a matou e a lição. Contar a história, **nunca dar dica de investimento**.
- **Canal do YouTube:** o antigo "ShortsCast Brasil" (@brshortscast, conta de e-mail "gg") renomeado. Os 27 cortes de podcast devem ficar **privados** (risco de "conteúdo reutilizado" na revisão de monetização).
- **Converse com a pessoa em português do Brasil.** Os vídeos são em inglês americano.

## Regras da pessoa (valem aqui também)
- Todo **longo com mais de 10 min** e todo **curto com mais de 1 min**, sem exceção.
- Tudo é feito pensando em **monetização** (YPP). Evitar cara de template: a regra de "conteúdo inautêntico" do YouTube corta a monetização do canal inteiro quando os vídeos parecem feitos em série no mesmo molde. Variar cenas, ganchos e estrutura.
- Quer tudo grátis e o mínimo de trabalho manual. Antes de começar algo, avisar o que vai precisar dela.
- Prefere produção de madrugada e revisão de manhã.

## Isolamento do Bíblia em Mapas (decisão dela: nada aqui pode afetar o Bíblia)
Veja `canal/isolamento.md`. Em resumo:
- **Chave Gemini própria**, guardada como Network secret do ambiente "Boardroom Autopsy" (host generativelanguage.googleapis.com, header x-goog-api-key). Projeto Google próprio, cota própria.
- **Projeto Google Cloud próprio** para a API de envio do YouTube (não usar o do Bíblia).
- **Metricool:** o grátis do Bíblia está esgotado. Para o canal novo, conta grátis nova ou postagem manual.
- **Hospedagem dos vídeos:** este repositório, depois de público (raw.githubusercontent.com/ggsmartbusiness/boardroom-autopsy-midia/main/...). Limite de 100 MB por arquivo.
- **Visual e voz próprios:** nada de pergaminho, terracota, colagem de museu nem a voz Charon.

## Identidade (canal/identidade/)
- Cores: tinta #10131A com grade de livro-caixa, papel #F2EDE4, verde #1F9D6B (subida), vermelho #E0412F (queda), dourado #D9A441.
- Fontes (canal/fonts/): Archivo Black (títulos e números), DM Serif Display (capítulos e datas), IBM Plex Mono (dados e ticker).
- Elementos: gráficos de linha verde que viram vermelhos, contadores de dinheiro, carimbos (BANKRUPT, ano), faixa de cotações, "CASE #001 · KODAK".
- Logo: três versões (logo-v1-monitor, logo-v2-etiqueta, logo-v3-maleta). Recomendada a **maleta (v3)**; confirmar a escolha dela. Banner: banner-youtube.jpg (2560x1440).
- Scripts das imagens: canal/scripts/ (style.py, banner.py, logos.py; os caminhos de fonte apontam para /home/user/n2/fonts, ajustar para canal/fonts).

## Episódio 1 (canal/roteiros/ep01-kodak.md)
- "Kodak Invented the Digital Camera. Then It Went Bankrupt." ~1.680 palavras (~11 min) + curto de ~180 palavras. Aguardando aprovação dela.
- Antes de gravar: **conferir em fonte** cada número marcado [checar]. Se a voz sair rápida e o longo ficar com menos de 10 min, acrescentar um bloco.
- O final promete o próximo caso: Blockbuster (a chance de comprar a Netflix).

## O motor (motor-base/), copiado do Bíblia em Mapas
- `longos/`: motor v3 (eng.py, cenas ancoradas em palavras da narração) com o exemplo do especial de Natal (ep10v3.py, short10v.py). Fluxo: tts3.py → split3.py → norm3.py → render (`eng.py render dir`) → mix3.py → caps3.py → encode → concat com vinhetas.
- `vinheta/`: abertura e encerramento (intro.py). Fazer vinhetas novas no visual do canal.
- `curtos/`: motor v4 dos curtos verticais em HyperFrames (runtime.js, template.html, build.py; exemplo c1217). Em motor/: `npm i hyperframes@0.10.46 gsap d3`; render `npx hyperframes render -f 24 --quality delivery` (~15 min por curto). Zonas seguras 9:16: elementos entre y 250 e 1300, legenda no topo ~1190.
- `w/`: ferramentas comuns, mapas Natural Earth (geo/) e as fontes antigas do Bíblia (não usar no visual novo).
- O estilo de colagem/pergaminho precisa ser **trocado** pelo visual de dados (gráficos, contadores, carimbos). Reaproveitar a mecânica (timeline ancorada em palavras, transições, tremor de câmera), não o visual.
- Instalar: `pip install faster-whisper librosa pyrubberband soundfile "rembg[cpu]"` (ffmpeg já tem rubberband).

## Lições técnicas herdadas
- **Gemini TTS:** não colocar instrução de tom no texto (o modelo lê em voz alta). Cota grátis ~10 pedidos/dia por modelo. Consistência: temperatura 0.6 + seed fixa, 3 blocos por pedido. Às vezes dá finishReason SAFETY sem motivo: repetir. O modelo pode repetir o 1º bloco no fim, então cortar no silêncio (split3.py). Testar 2-3 vozes em inglês (ex.: Sadaltager, Iapetus, Orus) e escolher com ela.
- **Tempo por palavra:** faster-whisper 'small' int8 (passar numpy 16k, não o caminho). Whisper escreve números como dígitos e erra nomes, então ancorar em palavras não numéricas.
- **Imagens grátis:** Met Museum Open Access (/public/collection/v1.1/search?...&isPublicDomain=true), Library of Congress (www.loc.gov, tile.loc.gov), archive.org. Wikimedia quase sempre dá 429. Logos de empresas: usar com moderação, em contexto de comentário.
- **Render:** 4 processos em paralelo; longo de ~10 min leva ~10-15 min. Não rodar checagens pesadas ao mesmo tempo.
- **Upload no YouTube pela API:** OAuth Desktop num projeto Cloud próprio; upload custa ~1.600 de 10.000 unidades/dia. Funciona público/agendado sem auditoria. Credenciais nunca em memória ou mensagens.
- **Metricool:** TikTok exige tiktokData.title; aceita vídeo por URL raw do GitHub.

## Pendências
1. Ela escolher a logo (recomendada v3 maleta) e aprovar o roteiro do Case #001.
2. Confirmar que a chave Gemini está salva no ambiente "Boardroom Autopsy" (uma chamada simples sem header deve dar 200).
3. Deixar este repositório público (Settings → Change visibility) para servir de hospedagem.
4. Checar os números, testar vozes, adaptar o motor ao visual novo, renderizar o Case #001 e o curto.
5. Depois: projeto Cloud próprio + OAuth para o uploader, contas de Instagram/TikTok, calendário de postagem.
