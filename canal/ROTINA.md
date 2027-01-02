# Rotina noturna de produção

Roda todo dia às 05:17 (Brasília), logo depois da cota grátis do Gemini TTS renovar. Cada rodada faz **um trabalho** (veja "Qual trabalho fazer hoje").
Tudo sobe **privado com publishAt**; a pessoa revisa de manhã. Datas e IDs ficam em `canal/agenda.md`.

## TESTE DE SHORTS EM VIGOR (aprovado pela pessoa em 28/12/2026; vale para datas a partir de 31/12)
**Ler `/mnt/project-files/boardroom-autopsy/teste-shorts/plano.md` antes de tudo.** Ele substitui as regras de shorts, de temas e de capas deste arquivo. Resumo, caso o arquivo não abra:
- 1 short por dia, só às 22:00 de Brasília (01:00 UTC do dia seguinte). Empresa diferente por dia, sempre uma marca que o público usa hoje. Não produzir 3 por dia.
- **Dois formatos, a partir de 02/01:** nos dias pares, uma lista (números, mitos ou comparação); nos dias ímpares, a história de uma pessoa. Os quadros Fatal Decision, Who Killed It? e What Would You Do? ficam parados.
- Duração conforme o calendário do plano: curto (30 a 40 s, 95 a 125 palavras) ou longo (mais de 60 s, 205 a 225 palavras). Cada formato tem 3 curtos e 3 longos de 02 a 13/01.
- Meta: 4 dias de shorts prontos à frente. O longo semanal continua igual, com aprovação do roteiro e do storyboard.
- Temas dos longos a partir de 16/01: marcas que as pessoas usam hoje. 16/01 é Wendy's (#011); a Spirit (09/01) promete Wendy's no final.
- Capas novas dos longos: produto ou placa real enorme, fundo preto com fumaça vermelha, 2 a 4 palavras. Modelos em `teste-shorts/capas/longos-publicados/`.
- **Aprendido em 28/12 (McDonald's):** (1) no curto, `motor.py roteiro` também bloqueia por "mínimo 190 palavras", além do aviso de 60 s no fim; os dois são esperados. O `blocks.json` já foi gravado, então `voz` e `render` seguem normalmente, sem mexer no motor. (2) 115 palavras deram 39,6 s: para folga, escrever 100 a 110. (3) Gerar os desenhos com 0.25 s primeiro para olhar um quadro de cada e só depois com a duração cheia. (4) `ilustracoes.py` de cada caso fica em `videos/<pasta>/desenhos/`.
- **Aprendido em 01/01:** (1) no curto, mirar 100 a 110 palavras e conferir a duração logo depois da voz: a primeira tomada do Starbucks deu 40,3 s e foi preciso encurtar e regravar. (2) Buscas no Commons em paralelo falham: fazer uma por vez, com nova tentativa. (3) Boneco com óculos, calvo ou de terno pronto em `videos/2027-01-05-burger-king-historia/desenhos/ilustracoes.py`. (4) Conferir um quadro por cena antes de subir. (5) Dois vídeos com cenas `filme` na mesma rodada se misturavam (o Burger King saiu com três desenhos da Toys R Us, e o verificador não acusou). Corrigido no mesmo dia em `motor/v2/cenas.py`, função `clip`; o `motor/doc.py` não mudou.
- **Aprendido em 02/01 (Krispy Kreme):** (1) 220 palavras deram 69 s; 249 deram 81 s. (2) `anima` `numero` com `valor` ainda está contando se a cena dura menos de ~1,5 s: usar `texto` no lugar de `valor`. (3) Com ~24 fotos, os créditos quase enchem os 5.000 bytes da descrição: fontes em poucas linhas. (4) Não pôr tarja de data que não é a da foto, nem foto de loja aberta quando a fala diz que outra loja fechou.

## Calendário (decidido em 17/12/2026)
- **Fase diária, até 24/12/2026:** 1 longo (~13-14 min, ~2.100 palavras) + 3 shorts por dia, os 3 sobre o longo do dia.
- **Fase semanal, a partir de 26/12/2026:** 1 longo por semana, **sábado às 13:00**, com **20 a 25 min (~3.800 palavras na voz nova)**, mais caprichado
  (mais capítulos, mais variedade de cenas, mais imagens de arquivo). Shorts continuam **3 por dia, todos os dias**.
  - Os shorts de cada dia levam para um longo já publicado: de preferência o longo semanal mais recente; entre 25/12 e 1/1, os longos da fase diária.
  - No máximo 9 shorts por longo, e nunca dois shorts do mesmo quadro sobre o mesmo longo.
  - Na descrição de cada short: "Full case on Boardroom Autopsy: Case #NNN · <Empresa>" e o link do longo (https://youtu.be/<id>).
- **Quadros dos shorts (6, em rodízio; 3 diferentes por dia):**
  1. The Fatal Decision: a decisão que matou a empresa.
  2. By the Numbers: a queda contada em números.
  3. Myth vs Fact: um mito popular sobre o caso e o que aconteceu de fato.
  4. Who Killed It?: quem é o culpado, em 60 segundos (sem acusar de crime quem não foi condenado).
  5. What Would You Do?: a decisão real vira pergunta para quem assiste; a resposta vem no fim.
  6. Then vs Now: a empresa no auge comparada com hoje.
  Dias pares do mês: quadros 1, 2, 3. Dias ímpares: 4, 5, 6. Horários: 15:00, 19:00 e 22:00 (Brasília), na ordem dos quadros.

## Qual trabalho fazer hoje (atualizado em 22/12/2026: meta de folga para não haver atrasos)
Meta: **sempre 3 dias de shorts prontos à frente** e **o longo do próximo sábado pronto até a terça anterior**.
Cada rodada faz os trabalhos abaixo **em sequência**, até a meta estar cumprida ou acabar a cota de voz/upload:
1. **Pendências primeiro:** qualquer data dos próximos 3 dias com "FALHOU" ou "pendente" na agenda, ou mp4 parado em /mnt/project-files/boardroom-autopsy/ de uma data que ainda não tem ID na agenda: terminar e subir. (Muitos mp4 ali são só cópias para revisão de vídeos já agendados: se a agenda já tem o ID, não subir de novo.)
2. **Longo semanal:** se o próximo sábado (ou o seguinte, se o próximo já estiver feito) não tiver longo e faltarem 10 dias ou menos, produzir esse longo.
3. **Shorts:** enquanto houver menos de 3 dias com shorts agendados à frente (contando a partir de amanhã), produzir os 3 shorts da próxima data sem shorts.
4. Se nada faltar, não produzir nada e dizer isso no resumo.
Limites: o canal aceita ~10 uploads em 24 h; a voz do Gemini tem ~10-12 pedidos/dia no modelo principal (o script troca de modelo sozinho).
Existe também a **rodada de reforço da tarde** (tarefa agendada "Boardroom Autopsy: reforço da tarde"): segue esta mesma seção e só trabalha se faltar algo.
Modelo de código no estilo novo: `casos/c001-kodak/shorts-2512/shorts.py` (3 shorts verticais num arquivo) e `casos/c003-nokia/teste/v4/v4.py` (ritmo do longo).
**Não usar mais `casos/c002-blockbuster` como modelo** (é do estilo antigo), mesmo que o pedido da tarefa agendada cite essa pasta.

## Motor v2 (LIGADO pela pessoa em 22/12/2026)
Produzir tudo que é novo com `python3 motor/v2/motor.py`, seguindo `motor/v2/MOTOR.md`; ele substitui os passos 1 a 11 abaixo. Upload, metas, capa e agenda continuam como nos passos 12 a 15.
Vídeos já agendados não são refeitos.
- **Longo semanal:** para duas vezes, no roteiro e no storyboard, até a pessoa aprovar com as próprias palavras. Ao parar, mandar o roteiro (ou as folhas do storyboard) na resposta, dizer até quando precisa do ok para não atrasar o sábado às 13:00 e, enquanto espera, adiantar os shorts. Não refazer do zero numa rodada seguinte um roteiro que já está esperando aprovação: ver `videos/*/aprovacoes.json` e `roteiro.md`, lembrar a pessoa e seguir com os shorts. Gravar e enviar ao repositório tudo o que estiver esperando.
- **Shorts:** seguem sem parar (regra da pessoa).
- **Se o motor v2 falhar** num short e não der para corrigir na rodada, produzir aquele vídeo pelo passo a passo antigo (abaixo) e contar isso no resumo. A agenda não pode atrasar.
- Render do longo passa de 10 min: rodar em segundo plano e acompanhar. O que já foi filmado é reaproveitado se precisar repetir.
- **Aprendido em 23/12:** (1) se o verificador reclamar só do pico do som (o AAC a 192k passa de -0,5 dB), não refazer o vídeo: trocar só o áudio, com
  `ffmpeg -i VIDEO.mp4 -i audios/mix_9x16.wav -map 0:v -map 1:a -c:v copy -af "aresample=192000,alimiter=limit=0.7:level=false:attack=3:release=80,aresample=48000" -c:a aac -b:a 320k -shortest -movflags +faststart NOVO.mp4`, e rodar `qa.depois` de novo.
  Desde 23/12 à noite o motor v2 já limita em 0.7 e grava a 320k (testado nos 3 áudios do Red Lobster: pico de -2,6 dB ou menos); a receita acima fica só para emergência. No longo o AAC ainda estalou em 5 pontos (+0,6 dB com o mix limpo): resolvido com `-aac_pns 0 -aac_tns 0`, já no motor; na emergência, usar também essas duas opções. O longo de 21 min levou ~45 min da voz pronta até o MP4.
  (2) A 1ª cena do short deve ser `foto` com `gancho`: uma `anima` abre com o texto ainda invisível no 1º quadro.

- **Aprendido em 24/12:** (1) só subir o short depois de olhar `renders/quadros_*.jpg`; rosto em `geral` no 9x16 pede `foco` no centro do rosto. (2) Deixar em `imagens/credits.json` só as fotos usadas: com todas, a descrição passa do limite de 5.000 bytes do YouTube.

- **Aprendido em 25/12:** (1) antes de `voz` numa cópia nova do repositório, criar as pastas que o git não guarda: `mkdir -p PASTA/audios/raw PASTA/videos PASTA/legendas PASTA/renders`. (2) Depois da voz, `checar` pode pedir ajuste de tempo; isso muda o storyboard e pede novo ok da pessoa. Mandar os ajustes num card só. (3) Copiar os áudios do longo para `/mnt/project-files/boardroom-autopsy/<caso>/audios`, para não gastar a cota de novo. (4) Nunca usar foto que mostre nome ou remédio de pessoa comum.

- **Aprendido em 26/12:** quadros já usados por longo: #001, #002, #004 e #006 estão com os 6 quadros completos; #003 Nokia também, com os de 29/12. Para dias pares (quadros 1, 2, 3) só resta o #008 Builder.ai; para dias ímpares (4, 5, 6) restam #005 Enron, #007 BlackBerry e #008. Plano: 30/12 Builder.ai, 31/12 Enron, 01/01 BlackBerry.

- **Aprendido em 27/12:** (1) o texto do `gancho` fica no alto da tela: não abrir com foto que tenha letreiro ali (ex.: a parede "What will you Build?"). (2) Visitante ou funcionário de estande nunca aparece quando a fala é "former staff said" ou apresenta a Natasha: parece que é a pessoa. (3) Logo depois de `unschedule`, o YouTube ainda pode mostrar o `publishAt` antigo: consultar de novo antes de concluir que falhou. (4) Builder.ai (#008) já usou os quadros 1, 2 e 3; sobram 4, 5 e 6.

## Regras do canal (não negociáveis)
- **Só entra o que dá para provar** (pedido da pessoa, 23/12): todo fato com fonte, acusação sempre atribuída e com a negativa, nada de suposição sobre intenção; aspas na tela só com o texto literal confirmado (senão, "summary"); rosto de pessoa comum nunca em cena de acusação.
- Vídeos em inglês americano; conversa com a pessoa em pt-BR.
- Contar a história da empresa. **Nunca** dar dica de investimento. Descrição termina com "Narration voice is AI-generated. Not financial advice."
- Monetização primeiro: **variar** gancho, ordem dos capítulos, cenas, gráficos e transições a cada caso (regra de conteúdo inautêntico). Não copiar a estrutura do caso anterior. Casos "recentes" da fila: confirmar na web a situação atual da empresa.
- Shorts com 1 min ou mais (**~205 palavras** na voz nova; conferir com ffprobe > 60 s), quadros conforme o calendário acima.
- Longo da fase diária ~2.100 palavras (~13-14 min com RATE 155–160). **Longo semanal ~3.800 palavras (~22 min na voz nova, ~175 palavras/min, sem esticar)**. Fim promete o próximo caso da fila.
  Motivo (estudo de 17/12): os vídeos do nicho que mais cresceram em 2026 têm 13 a 20 min, e duração maior rende mais horas assistidas para o YPP.
- Títulos curtos de curiosidade, no padrão dos vídeos que mais performaram no nicho:
  "What Happened to X?", "Why Everyone Stopped Buying X", "How X Lost $N Billion", "The Collapse of X", "X's Fatal Mistake".
  Até ~60 caracteres, nome da empresa no começo ou no meio, sem caixa alta excessiva. A capa diz outra coisa que o título (não repetir o texto).
- Os primeiros 30 s do longo mostram a contradição central (o auge contra a queda) e prometem a resposta; nada de introdução do canal antes do gancho.
- Todo número checado em fonte (busca na web) e registrado em `canal/roteiros/epNN-<caso>-fontes.md`. Sem fonte, reescrever sem o número.
- Credenciais nunca em arquivo, memória, log ou mensagem.

## Estilo visual (aprovado pela pessoa em 22/12/2026; vale para tudo produzido a partir de 23/12)
Referência: `casos/c003-nokia/teste/v4/` (o "teste v4 do Nokia"). Motor: `motor/doc.py`. O motor antigo (`bae.py` com cenas vetoriais e `norm.py`) fica só para consulta.
- **Fotos reais do próprio assunto**, só com licença livre (domínio público, CC0, CC BY, CC BY-SA) do Wikimedia Commons: pessoas, prédios, produtos,
  eventos e lugares de verdade. Nada de foto genérica de banco de imagens quando existir foto real. Crédito aparece na tela (o motor faz) e na descrição.
- **Gancho nos primeiros 10-15 s** com a contradição (auge contra queda) e uma foto/cartão forte; só depois a volta ao começo da história.
- **Ritmo:** uma cena a cada 2-3 s (máximo 4,5 s; o `check` avisa). Variar: foto inteira com movimento, close dentro da mesma foto (parâmetro `c`),
  retrato emoldurado, cartão de número (`card_number`), citação/documento real em papel (`card_quote`), gráfico desenhado com `bae.py` dentro de um `card`,
  título de capítulo (`title`) e, se baixar, filme de arquivo em domínio público (`clip`). Uma foto boa pode voltar 2-3 vezes com closes diferentes.
- **Legenda de lugar/data datilografada** na primeira aparição de cada pessoa, lugar e data importante (linha 1 curta, linha 2 em dourado).
- **Voz:** narrador firme e envolvente, ~175 palavras/min, **sem esticar** (não usar `norm.py`). Prefixo do `tts_items.json` (não vai no `blocks.json`):
  "Read the following as a confident, engaging YouTube documentary narrator. Keep a brisk, steady pace with energy and only short pauses between sentences: "
- **Som:** trilha real do Kevin MacLeod (CC BY 4.0) em `motor/musica/` (covert-affair, investigations, rising-tide-faster, immersed), abaixando sob a voz,
  mais efeitos sintetizados pelo motor (whoosh nos cortes, obturador nas fotos, máquina de escrever nas legendas, impacto nos títulos e em cenas com `boom`).
  Variar a ordem das faixas de um caso para o outro. Crédito da música na descrição.
- **Monetização (conteúdo inautêntico):** continuar variando gancho, estrutura, cartões e trilha a cada caso; o motor é o mesmo, o roteiro de cenas não.

## Passo a passo (estilo novo; exemplo de ritmo em casos/c003-nokia/teste/v4/v4.py)
1. `sh motor/setup.sh`.
2. Roteiro: `canal/roteiros/epNN-<caso>.md` (longo e/ou shorts) e o arquivo de fontes. Frases mais curtas e diretas; sem tiques de IA ("Here's the thing", "But here's where it gets interesting").
3. Pasta `casos/cNNN-<caso>/`: `blocks.json` (blocos do texto), `titles.json` (capítulos do longo), `tts_items.json` (um item por capítulo, com o prefixo de voz acima).
4. Voz: `python3 ../../motor/tts.py tts_items.json audio/raw` (Iapetus, temp 0.6, seed 7; a chave vem do Network secret do ambiente).
   O gemini-3.8-flash-tts esgota após ~10-12 pedidos/dia; o script alterna para 3.1-flash-tts-preview e 3.8-flash-lite-tts (o 2.5-flash-preview-tts gerou gravações quebradas em 20/12: não usar).
5. `python3 ../../motor/split.py` (gera `audio/<bloco>.wav` e os tempos por palavra). Se der "sub-word alignment", regravar só aquele capítulo. **Não rodar norm.py.**
   O `split.py` corta sozinho a instrução de narração quando o gemini-3.8-flash-tts a lê em voz alta (aconteceu nos 3 shorts de 25/12).
   Depois: `python3 ../../motor/tighten.py <blocos>` encurta só silêncio real (máx. 0,30 s no meio da frase, 0,55 s no fim) e realinha.
   **Obrigatório antes do render:** `python3 ../../motor/confere.py <blocos>` tem de dar OK em todos (compara a fala com o roteiro e a sincronia das legendas).
   Se der PROBLEMA, regravar o bloco (apagar `audio/raw/<nome>.wav`, `audio/<bloco>.*`) e repetir. Se o áudio mudar depois do render, apagar `frames_<nome>/`.
   Trocar vídeo já agendado: `python3 ../../motor/yt.py unschedule <id antigo>`, subir o novo e atualizar a agenda.
6. Fotos: `python3 ../../motor/commons.py busca "<empresa>" "<fundador>" "<produto>" "<sede>" ...` (em inglês e na língua do país).
   Escolher as de licença [ok] e baixar: `python3 ../../motor/commons.py baixa chave="Título exato.jpg" ...` -> `img/<chave>.jpg` + `img/credits.json`.
   Meta para o longo semanal: 40+ fotos reais; para 3 shorts: 10-20. As fotos não vão para o git (só o `credits.json`). Se o Commons der 429, esperar e tentar de novo.
7. Cenas: `longo.py` (e `shorts.py` ou `s1.py`..`s3.py`) com `from doc import *`, `Timeline(...)`, `D = Doc(HERE, TL, "longo")` (shorts: `Doc(HERE, TL, "s1", vertical=True)`),
   `D.shots = [(A("c1", "frase exata"), tipo, fonte, parâmetros, legenda), ...]` e `D.main()`. Tipos e parâmetros estão no topo de `motor/doc.py`.
   `python3 longo.py check` deve mostrar zero frases faltando, zero fotos faltando e nenhuma cena longa. Conferir quadros com `python3 longo.py still 5 60 300` e olhar as imagens.
8. Render: `python3 longo.py render` (~1 min de render por min de vídeo em 4 processos). Shorts: `python3 s1.py render` etc.
9. Som: `python3 longo.py mix ../../motor/musica/<faixa1>.mp3 ../../motor/musica/<faixa2>.mp3` -> `mix_longo.wav` (idem `mix_s1.wav`...).
10. Legendas: `python3 longo.py tm` e `python3 ../../motor/caps.py tm_longo.json srt longo.srt`; shorts: `python3 s1.py tm` e `python3 ../../motor/caps.py tm_s1.json ass caps_s1.ass`.
11. Encode (nunca dois ffmpeg no mesmo arquivo de saída):
    - Longo: `ffmpeg -y -framerate 24 -i frames_longo/f%05d.jpg -i mix_longo.wav -vf hqdn3d -c:v libx264 -preset medium -b:v 4M -maxrate 5M -bufsize 8M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart /tmp/out/<caso>_longo.mp4`
    - Shorts (1080x1920, legenda queimada): `ffmpeg -y -framerate 24 -i frames_s1/f%05d.jpg -i mix_s1.wav -vf "hqdn3d,ass=caps_s1.ass:fontsdir=../../canal/fonts" -c:v libx264 -b:v 5M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart /tmp/out/<caso>_s1.mp4`
    - Conferir duração com ffprobe: longo semanal > 1.200 s, shorts > 60 s.
12. Capa do longo: `capa.py` -> `capa_longo.jpg` (1280x720, menos de 2 MB). Pode usar uma foto real do caso como fundo (com licença livre).
13. Metas `meta_longo.json`, `meta_s1..3.json` (título, descrição com capítulos no longo, tags, `"privacy": "private"`, `publishAt` em UTC conforme `canal/agenda.md`).
    A descrição termina com os créditos (`python3 longo.py credits ../../motor/musica/<faixas usadas>`) e depois "Narration voice is AI-generated. Not financial advice."
14. Upload: `python3 ../../motor/yt.py upload <mp4> meta_X.json [capa] [srt]` (usa YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN do ambiente).
    O canal recusa uploads depois de ~10 em 24 h (uploadLimitExceeded): se acontecer, guardar o mp4 em /mnt/project-files/boardroom-autopsy/<caso>/ e registrar na agenda.
15. Atualizar `canal/agenda.md` com os IDs, commitar (sem mp4, wav, frames ou fotos) e dar push.

## Se algo falhar
Não subir caso pela metade. Registrar o motivo em `canal/agenda.md` (linha da data com "FALHOU: ...") e no resumo final.
