set -e
cd /home/user/ep10
F=/mnt/project-files/biblia-em-mapas/ep10/final; mkdir -p $F
python3 ep10v3.py timing tm_long.json; python3 short10v.py timing tm_short.json
python3 ep10v3.py render frames; python3 short10v.py render frames_s
python3 mix3.py tm_long.json audio mix_long.wav; python3 mix3.py tm_short.json audio mix_short.wav
python3 caps3.py tm_long.json srt $F/ep10.srt; python3 caps3.py tm_short.json ass caps_short.ass
ffmpeg -y -v error -framerate 12 -i frames/f%05d.png -i mix_long.wav -vf "fps=24,hqdn3d=3:3:0:0,format=yuv420p" -c:v libx264 -preset slow -crf 30 -c:a aac -b:a 160k -shortest -movflags +faststart $F/ep10.mp4
ffmpeg -y -v error -framerate 12 -i frames_s/f%05d.png -i mix_short.wav -vf "fps=24,subtitles=caps_short.ass:fontsdir=/home/user/w/fonts,format=yuv420p" -c:v libx264 -preset slow -crf 25 -c:a aac -b:a 160k -shortest -movflags +faststart $F/curto-natal.mp4
ls -la $F; echo BUILD OK
