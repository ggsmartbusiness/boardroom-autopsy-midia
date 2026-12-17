# finish.sh DIR : mixa narração+fogueira+efeitos e junta com o vídeo do HyperFrames -> DIR/final.mp4
set -e
D=$(realpath $1)
python3 /home/user/ep12/mix3.py $D/timing.json $D/audio $D/mix.wav
ffmpeg -y -v error -i $D/video.mp4 -i $D/mix.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 21 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart $D/final.mp4
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $D/final.mp4)
python3 -c "import sys;d=float('$DUR');print('duração',round(d,2),'s','OK' if d>61 else 'CURTO DEMAIS');sys.exit(0 if d>61 else 1)"
