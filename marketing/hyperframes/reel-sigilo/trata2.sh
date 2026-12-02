#!/bin/bash
B=/tmp/claude-0/-home-user-Clausa/1a0e3894-2974-5bc3-adc4-94d7fad48083/scratchpad/sigilo; n=$1; F=$B/brutos/$2.mp4; a=$3; b=$4; o=$B/seg2/$n
d=$(python3 -c "print(round($b-$a,3))")
ffmpeg -nostdin -v error -ss $a -i $F -t $d -an -vf vidstabdetect=shakiness=8:accuracy=15:result=$o.trf -f null -
ffmpeg -nostdin -v error -ss $a -t $d -i $F -filter_complex "[0:v]vidstabtransform=input=$o.trf:smoothing=45:optzoom=0:zoom=6:interpol=bicubic,scale=1080:2400:flags=lanczos,crop=1080:1920:0:110,setpts=PTS/0.92,fps=30[v];[0:a]highpass=f=70,afftdn=nr=8:nf=-45,atempo=0.92[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 16 -preset medium -pix_fmt yuv420p -c:a pcm_s16le -ar 48000 -ac 1 -y $o.mov
echo "feito $n"
