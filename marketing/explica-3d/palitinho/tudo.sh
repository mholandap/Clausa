# depois de baixa.py, dos cenários (rua.py, sala.py, coisas.py) e de voz.py
set -e; cd "$(dirname "$0")"
python3 prep.py; python3 meio.py; python3 som.py
ffmpeg -v error -y -i mix0.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 mix.wav
for m in 0 1 2 3; do node foto.js r 4 $m & done; wait
ffmpeg -v error -y -framerate 60 -i q/%05d.jpg -i mix.wav -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset slow -crf 17 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart -shortest final.mp4
