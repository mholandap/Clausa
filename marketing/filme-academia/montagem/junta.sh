# junta.sh SAIDA: monta em 4 partes e une com o som
cd /tmp/claude-0/s/054413961467/scratchpad/bruto-academia; O=$1; P=${PULA:-1}
# partes nas trocas de mês, para o cache das montagens não se perder
python3 monta.py 0 404 p0.mp4 & python3 monta.py 404 800 p1.mp4 & python3 monta.py 800 1240 p2.mp4 & python3 monta.py 1240 1671 p3.mp4 & wait
printf "file '%s'\n" p0.mp4 p1.mp4 p2.mp4 p3.mp4 > l.txt
ffmpeg -nostdin -v error -y -f concat -safe 0 -i l.txt -i mix.wav -map 0:v -map 1:a -c:v libx264 -preset ${PRE:-medium} -crf ${CRF:-15} -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart -shortest "$O"; ls -la "$O"
