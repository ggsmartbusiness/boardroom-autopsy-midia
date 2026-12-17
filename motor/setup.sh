#!/bin/sh
# Boardroom Autopsy · dependências da produção (rodar uma vez por máquina nova)
set -e
pip install -q pocketsphinx soundfile librosa pillow numpy
pip install -q --no-deps num2words   # docopt quebra o build, por isso --no-deps
which ffmpeg >/dev/null || (apt-get update -qq && apt-get install -y -qq ffmpeg)
ffmpeg -hide_banner -filters 2>/dev/null | grep -q rubberband || echo "AVISO: ffmpeg sem rubberband (norm.py precisa)"
