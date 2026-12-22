cd /tmp/claude-0/s/054413961467/scratchpad/bruto-academia
A=($(python3 -c "
from tl2 import *
c=[0];b=sorted(p[1] for p in PL)
for q in(.27,.52,.76):c.append(min(b,key=lambda x:abs(x-q*N)))
print(*c,N)"))
for i in 0 1 2 3; do python3 monta3.py ${A[$i]} ${A[$((i+1))]} w$i.mp4 & done; wait
printf "file '%s'\n" w0.mp4 w1.mp4 w2.mp4 w3.mp4 > l3.txt
ffmpeg -nostdin -v error -y -f concat -safe 0 -i l3.txt -i mix3.wav -map 0:v -map 1:a -c:v libx264 -preset ${PRE:-medium} -crf ${CRF:-15} -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart -shortest "$1"; ls -la "$1"
