# Rotina noturna de produção (um caso por noite)

Objetivo: produzir e agendar no YouTube o próximo caso de `canal/casos.md` para a primeira data livre de `canal/agenda.md`
(1 longo com mais de 10 min + 3 shorts com mais de 1 min). Tudo sobe **privado com publishAt**; a pessoa revisa de manhã.

## Regras do canal (não negociáveis)
- Vídeos em inglês americano; conversa com a pessoa em pt-BR.
- Contar a história da empresa. **Nunca** dar dica de investimento. Descrição termina com "Narration voice is AI-generated. Not financial advice."
- Monetização primeiro: **variar** gancho, ordem dos capítulos, cenas, gráficos e transições a cada caso (regra de conteúdo inautêntico). Não copiar a estrutura do caso anterior. Casos "recentes" da fila: confirmar na web a situação atual da empresa.
- Shorts = 3 quadros ligados ao longo do dia: s1 The Fatal Decision, s2 By the Numbers, s3 Myth vs Fact. Cada um com 1 min ou mais (~185 palavras).
- Longo ~2.100 palavras (fica ~13-14 min com RATE 155–160). Fim promete o próximo caso da fila.
  Motivo (estudo de 17/12): os vídeos do nicho que mais cresceram em 2026 têm 13 a 20 min, e duração maior rende mais horas assistidas para o YPP.
- Títulos curtos de curiosidade, no padrão dos vídeos que mais performaram no nicho:
  "What Happened to X?", "Why Everyone Stopped Buying X", "How X Lost $N Billion", "The Collapse of X", "X's Fatal Mistake".
  Até ~60 caracteres, nome da empresa no começo ou no meio, sem caixa alta excessiva. A capa diz outra coisa que o título (não repetir o texto).
- Os primeiros 30 s do longo mostram a contradição central (o auge contra a queda) e prometem a resposta; nada de introdução do canal antes do gancho.
- Todo número checado em fonte (busca na web) e registrado em `canal/roteiros/epNN-<caso>-fontes.md`. Sem fonte, reescrever sem o número.
- Credenciais nunca em arquivo, memória, log ou mensagem.

## Passo a passo (copiar a estrutura de casos/c002-blockbuster)
1. `sh motor/setup.sh`.
2. Roteiro: `canal/roteiros/epNN-<caso>.md` (longo + 3 shorts) e o arquivo de fontes.
3. Pasta `casos/cNNN-<caso>/`: `blocks.json` (blocos do texto), `titles.json` (capítulos), `tts_items.json` (um item por capítulo é o mais seguro).
4. Voz: `python3 ../../motor/tts.py tts_items.json audio/raw` (Iapetus, temp 0.6, seed 7; a chave vem do Network secret do ambiente).
   O gemini-3.8-flash-tts esgota após ~12 pedidos/dia; o script alterna os modelos.
5. `python3 ../../motor/split.py`. Se der "sub-word alignment", regravar só aquele capítulo.
6. `RATE=158 python3 ../../motor/norm.py <blocos>` (shorts lentos: `TMAX=1.15`).
7. Cenas: escrever `longo.py` e `shorts.py` novos (motor `motor/bae.py`), ancorando cada cena numa frase exata da narração.
   `python3 longo.py timing` deve listar zero frases faltando. Conferir alguns quadros com `python3 longo.py still 5 60 300`.
   Render: `python3 longo.py render` (~10 min, 4 processos) e `python3 shorts.py render s1|s2|s3`.
8. `python3 ../../motor/mix.py tm_longo.json audio mix_longo.wav` (idem shorts).
9. Legendas: `python3 ../../motor/caps.py tm_longo.json srt longo.srt`; `... ass caps_sN.ass` para os shorts.
10. Encode (nunca dois ffmpeg no mesmo arquivo de saída; crf gera arquivos enormes por causa do grão):
    - Longo: `ffmpeg -y -framerate 24 -i frames_longo/f%05d.jpg -i mix_longo.wav -vf hqdn3d -c:v libx264 -preset medium -b:v 4M -maxrate 5M -bufsize 8M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart /tmp/out/<caso>_longo.mp4`
    - Shorts (1080x1920, legenda queimada): `-vf "hqdn3d,ass=caps_s1.ass:fontsdir=../../canal/fonts" -b:v 5M`.
    - Conferir duração com ffprobe: longo > 600 s, shorts > 60 s.
11. Capa do longo: `capa.py` -> `capa_longo.jpg` (1280x720, menos de 2 MB).
12. Metas `meta_longo.json`, `meta_s1..3.json` (título, descrição com capítulos no longo, tags, `"privacy": "private"`, `publishAt` em UTC conforme `canal/agenda.md`).
13. Upload: `python3 ../../motor/yt.py upload <mp4> meta_X.json [capa] [srt]` (usa YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN do ambiente).
    Cota: ~1.600 de 10.000 unidades por vídeo, então 4 vídeos por dia cabem.
14. Atualizar `canal/agenda.md` com os IDs, commitar (sem mp4, wav ou frames) e dar push.

## Se algo falhar
Não subir caso pela metade. Registrar o motivo em `canal/agenda.md` (linha da data com "FALHOU: ...") e no resumo final.
