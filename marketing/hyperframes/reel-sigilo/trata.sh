#!/bin/bash
B=/tmp/claude-0/-home-user-Clausa/1a0e3894-2974-5bc3-adc4-94d7fad48083/scratchpad/sigilo; n=$1; F=$B/brutos/$2.mp4; a=$3; b=$4; o=$B/seg/$n
d=$(python3 -c "print(round($b-$a,3))")
ffmpeg -nostdin -v error -ss $a -i $F -t $d -vn -af "highpass=f=90,lowpass=f=15000,afftdn=nr=14:nf=-44:tn=1,equalizer=f=170:t=q:w=1:g=-2,equalizer=f=330:t=q:w=1.2:g=-4,equalizer=f=1800:t=q:w=1:g=2,equalizer=f=3300:t=q:w=1:g=6,equalizer=f=5600:t=q:w=1:g=4,highshelf=f=9000:g=4,deesser=i=0.45:m=0.5,acompressor=threshold=-22dB:ratio=3:attack=4:release=90:makeup=2,apad,atrim=0:$d" -ar 48000 -ac 1 -y $o.wav
ffmpeg -nostdin -v error -ss $a -i $F -t $d -an -vf vidstabdetect=shakiness=8:accuracy=15:result=$o.trf -f null -
ffmpeg -nostdin -v error -ss $a -i $F -t $d -an -vf "vidstabtransform=input=$o.trf:smoothing=45:optzoom=0:zoom=6:interpol=bicubic,scale=1080:2400:flags=lanczos,crop=1080:1920:0:110,hqdn3d=2:2:4:4,eq=contrast=1.06:brightness=0.03:saturation=0.95:gamma=1.06,curves=m='0/0 0.25/0.21 0.75/0.8 1/1',fps=30" -f rawvideo -pix_fmt bgr24 - | python3 $B/../cena1/pele.py run | ffmpeg -nostdin -v error -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -i $o.wav -map 0:v -map 1:a -vf "unsharp=3:3:0.25" -c:v libx264 -crf 16 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -shortest -y $o.mp4
echo "feito $n"
