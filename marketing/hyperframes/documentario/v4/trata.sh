#!/bin/bash
# uso: trata.sh N nome ini fim
V=/tmp/claude-0/-home-user-Clausa/1a0e3894-2974-5bc3-adc4-94d7fad48083/scratchpad/v4; n=$1; F=$V/brutos/$2.mp4; a=$3; b=$4; o=$V/seg/$n
ffmpeg -v error -ss $a -to $b -i $F -vn -af "highpass=f=95,equalizer=f=160:t=q:w=1:g=-3,equalizer=f=320:t=q:w=1.2:g=-5,equalizer=f=1500:t=q:w=1:g=3,equalizer=f=3200:t=q:w=1:g=8,equalizer=f=5500:t=q:w=1:g=6,highshelf=f=8000:g=6,afftdn=nf=-40:nr=6,deesser=i=0.3,acompressor=threshold=-20dB:ratio=3:attack=5:release=100:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=7" -ar 48000 -ac 1 -y $o.wav
ffmpeg -v error -ss $a -to $b -i $F -an -vf vidstabdetect=shakiness=8:accuracy=15:result=$o.trf -f null -
ffmpeg -v error -ss $a -to $b -i $F -an -vf "vidstabtransform=input=$o.trf:smoothing=45:optzoom=0:zoom=6:interpol=bicubic,scale=1080:2400:flags=lanczos,crop=1080:1920:0:200,hqdn3d=2:2:4:4,eq=contrast=1.06:brightness=0.035:saturation=0.92:gamma=1.08,curves=m='0/0 0.25/0.21 0.75/0.8 1/1',fps=30" -f rawvideo -pix_fmt bgr24 - | python3 $V/../cena1/pele.py run | ffmpeg -v error -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -i $o.wav -map 0:v -map 1:a -vf "unsharp=3:3:0.25" -c:v libx264 -crf 16 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -shortest -y $o.mp4
echo "feito $n $(ffprobe -v error -show_entries format=duration -of csv=p=0 $o.mp4)"
