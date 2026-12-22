#!/bin/sh
# Motor v2 · preparação de uma máquina nova. Rode no começo de cada conversa; se já estiver tudo instalado, leva segundos.
set -e
D=$(cd "$(dirname "$0")" && pwd)
python3 -c "import onnxruntime, soundfile, librosa, scipy, PIL, numpy, num2words" 2>/dev/null || { sh "$D/../setup.sh"; pip install -q scipy; }
which ffmpeg >/dev/null || sh "$D/../setup.sh"
node -e "require('playwright')" 2>/dev/null || { echo "FALTA: Playwright. Rode: npm install -g playwright && npx playwright install chromium (Apache 2.0)"; exit 1; }
M="$HOME/.cache/boardroom/wav2vec2-base-960h.onnx"   # modelo da sincronia das legendas (~380 MB, Hugging Face)
[ -s "$M" ] || { mkdir -p "$(dirname "$M")"; curl -fsSL --retry 3 -o "$M.tmp" https://huggingface.co/Xenova/wav2vec2-base-960h/resolve/main/onnx/model.onnx && mv "$M.tmp" "$M"; }
# prova real: filma 1 quadro animado e confere os filtros do FFmpeg
T=$(mktemp -d); echo "{\"W\":1080,\"H\":1920,\"fps\":24,\"safe\":[80,250,1000,1290],\"cenas\":[{\"modelo\":\"numero\",\"dados\":{\"valor\":100,\"rotulo\":\"test\"},\"dur\":2,\"out\":\"$T/q\",\"quadros\":[30]}]}" > "$T/j.json"
node "$D/anima.js" "$T/j.json" && [ -s "$T/q/00030.jpg" ] && echo "animação ok"; rm -r "$T"
for f in ass loudnorm sidechaincompress ebur128 blackdetect freezedetect hqdn3d; do ffmpeg -hide_banner -filters 2>/dev/null | grep -q " $f " || { echo "FALTA o filtro $f no FFmpeg"; exit 1; }; done; echo "ffmpeg ok"
python3 -c "import sys; sys.path[:0]=['$D','$D/..']; import cenas, som, legendas, qa, storyboard, gancho, align; print('python ok')"
