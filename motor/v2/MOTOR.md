# Motor v2 do Boardroom Autopsy
Camada por cima do motor atual (`motor/*.py`), que continua igual e funcionando. Tudo passa por um comando: `python3 motor/v2/motor.py`.

## Antes de tudo
`sh motor/v2/setup.sh`: instala o que faltar e testa animação, FFmpeg e Python. As instalações não ficam guardadas entre conversas.

## Fluxo: o que cada etapa usa e entrega
| Etapa | Comando ou ferramenta | Entrega para a próxima |
|---|---|---|
| 1. Ideia | `canal/casos.md` | caso e quadro |
| 2. Roteiro | `novo`, escrever `roteiro/roteiro.md`, `roteiro` (nota mínima 70) | `roteiro/blocks.json` |
| **Parada 1** | longo: esperar a pessoa e rodar `aprovar PASTA roteiro "palavras dela"` | `aprovacoes.json` |
| 3. Storyboard | `fotos PASTA busca/baixa` (Commons), `storyboard/storyboard.json`, `checar --formato ambos`, `storyboard` | `storyboard/storyboard_N.jpg` |
| **Parada 2** | longo: esperar a pessoa e rodar `aprovar PASTA storyboard "palavras dela"` | `aprovacoes.json` |
| 4. Voz | `voz` (Gemini TTS, corte, pausas, conferência) | `audios/<bloco>.wav` e tempo de cada palavra |
| 5. Cenas, edição, legendas, áudio e renderização | `render --formato 9x16`, `16x9` ou `ambos` | `renders/*.mp4`, `legendas/*.srt`, `audios/mix_*.wav` |
| 6. Conferência | automática no fim do `render`; **olhar** `renders/quadros_*.jpg` | MP4 aprovado |
| 7. Publicação | `creditos` para a descrição e `motor/yt.py` como em `canal/ROTINA.md` | agenda |

- As paradas valem para `tipo: longo` (decisão de 22/12/2026). Shorts seguem direto. O motor recusa seguir sem a aprovação, ou se o arquivo mudou depois dela.
- Nunca registrar uma aprovação que a pessoa não deu com as próprias palavras.
- Voz vem depois do storyboard para não gastar a cota do Gemini com um roteiro que ainda pode mudar. Até lá os tempos são estimados.
- Depois da voz, rode `checar` de novo: os tempos agora são reais e uma cena pode ter ficado longa.

## Pasta de cada vídeo
`videos/AAAA-MM-DD-tema/` com `roteiro`, `storyboard`, `imagens`, `videos`, `audios`, `legendas`, `renders`. Modelos comuns: `motor/v2/templates/`.
Fotos, áudios e MP4 não vão para o git; copie o MP4 final para `/mnt/project-files/boardroom-autopsy/`.

## Regras do roteiro
1ª frase com até 12 palavras, com conflito, número ou pergunta. Nada de saudação. Contradição ou pergunta central em até 15 s. Uma virada a cada 30 s.
Short: 190 palavras ou mais. Longo: 1.900 ou mais (o semanal pede ~3.800). A nota é um filtro mecânico, não substitui ler em voz alta.

## storyboard.json
Campos gerais: `titulo`, `tipo`, `trilha` (nomes em `motor/musica`), `viradas` (frases em que a música some e volta mais forte; no longo use `{"bloco": "c3", "em": "frase"}`), `respiro` (segundos depois da fala).
Cada item de `cenas`:
- `em`: palavras exatas do roteiro em que a cena entra (`"inicio"` na primeira). No longo, `bloco` muda o bloco e vale até a próxima troca.
- `tipo`: `foto`, `retrato` (moldura), `anima`, `filme` (`video` em `videos/`, `ss` = segundo inicial).
- `imagem`, `cor: true` (mantém a cor), `foco: [x, y]` de 0 a 1, `foco_vertical` e `foco_horizontal` quando os formatos pedem recortes diferentes.
- `quadro`: geral, medio, close, detalhe. `camera`: aproxima, afasta, esquerda, direita, sobe, desce, soco, parada.
- `transicao` (entrada da cena): corte, dissolver, zoom, deslizar, flash, cortina. A maioria deve ser corte; efeito só em mudança de assunto.
- `gancho`: texto grande desde o 1º quadro (`*palavra*` fica dourada). `legenda: ["1975", "Rochester"]`: tarja de data e lugar. Não use os dois na mesma cena.
- `som: "impacto"`.
- `anima`: `modelo`, `dados`, `fundo` (foto escurecida) e `nitido`. Dentro de `dados`, `"em": "frase"` faz o item entrar quando a frase é dita.

| modelo | dados |
|---|---|
| numero | valor, de, prefixo, sufixo, casas, olho, rotulo, cor; ou `texto` no lugar de valor |
| titulo | olho, titulo |
| impacto | texto (`*destaque*`), rotulo |
| comparacao | a e b: rotulo, valor, nota |
| barras | titulo, itens (rotulo, valor, cor), fonte |
| linha | titulo, pontos [[ano, valor]], prefixo, fonte |
| tempo | itens (ano, texto) |
| lista | titulo, itens (texto, `risca_em`: frase em que é riscado) |
| citacao | texto, destaque, fonte, `literal: true` só quando for a frase exata |
| selo | texto, rotulo |

Cenas de 2 a 3 s (máximo 4,5 s; animação até 6 s). **Os modelos são ponto de partida:** mude ordem, cenas, transições e trilha a cada vídeo (regra de conteúdo inautêntico do YouTube).

## O que o verificador pega
Antes: texto fora da área segura, sobreposição, texto que encosta na legenda ou não termina de entrar, foto ou crédito faltando, frase inexistente, cena longa ou curta.
Depois: tela preta, imagem parada, silêncio, volume, duração, tamanho e legenda contra a fala ouvida no MP4.
Não pega: recorte ruim de foto, foto errada para o assunto, número errado. Isso é no olho.

## Ferramentas e licenças
FFmpeg, Pillow e Playwright com Chromium (Apache 2.0). As animações são código próprio em `cenas.html`; não usam Remotion, HyperFrames nem GSAP.
Serviço externo com cota grátis: Gemini TTS. Avise a pessoa antes de usar qualquer coisa paga.
