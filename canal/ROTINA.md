# Rotina noturna de produção

Roda todo dia às 05:17 (Brasília), logo depois da cota grátis do Gemini TTS renovar. Cada rodada faz **um trabalho** (veja "Qual trabalho fazer hoje").
Tudo sobe **privado com publishAt**; a pessoa revisa de manhã. Datas e IDs ficam em `canal/agenda.md`.

## Calendário (decidido em 17/12/2026)
- **Fase diária, até 24/12/2026:** 1 longo (~13-14 min, ~2.100 palavras) + 3 shorts por dia, os 3 sobre o longo do dia.
- **Fase semanal, a partir de 26/12/2026:** 1 longo por semana, **sábado às 13:00**, com **20 a 25 min (~3.300 palavras)**, mais caprichado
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

## Qual trabalho fazer hoje (uma rodada = um trabalho, nesta ordem de prioridade)
1. **Fase diária** (datas até 24/12/2026): se a próxima data livre da agenda for até 24/12 e houver menos de 3 dias agendados à frente, produzir o caso inteiro dessa data (longo + 3 shorts).
2. **Longo semanal:** se o próximo sábado (ou o seguinte, se o próximo já estiver feito) ainda não tiver longo e faltarem 7 dias ou menos, produzir esse longo (só o longo, sem shorts).
3. **Shorts:** se houver menos de 3 dias com shorts agendados à frente, produzir os 3 shorts da próxima data sem shorts.
4. Se nada disso faltar, não produzir nada e dizer isso no resumo.
Se sobrar tempo e cota depois do trabalho, pode fazer o próximo da lista.

## Regras do canal (não negociáveis)
- Vídeos em inglês americano; conversa com a pessoa em pt-BR.
- Contar a história da empresa. **Nunca** dar dica de investimento. Descrição termina com "Narration voice is AI-generated. Not financial advice."
- Monetização primeiro: **variar** gancho, ordem dos capítulos, cenas, gráficos e transições a cada caso (regra de conteúdo inautêntico). Não copiar a estrutura do caso anterior. Casos "recentes" da fila: confirmar na web a situação atual da empresa.
- Shorts com 1 min ou mais (~185 palavras), quadros conforme o calendário acima.
- Longo da fase diária ~2.100 palavras (~13-14 min com RATE 155–160); longo semanal ~3.300 palavras (20-25 min). Fim promete o próximo caso da fila.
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
   O gemini-3.8-flash-tts esgota após ~10-12 pedidos/dia; o script alterna para 3.1-flash-tts-preview e 3.8-flash-lite-tts (o 2.5-flash-preview-tts gerou gravações quebradas em 20/12: não usar).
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
