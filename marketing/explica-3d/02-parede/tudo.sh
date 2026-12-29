cd "$(dirname "$0")"; mkdir -p q; for k in 0 1 2 3; do node r.js video q 30 63.4 $k 4 > r$k.log 2>&1 & done; wait; ls q/*.jpg | wc -l
ffmpeg -v error -y -framerate 30 -i q/%05d.jpg -i mix.wav -c:v libx264 -crf 14 -preset medium -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart parede-no-vizinho.mp4; ls -la parede-no-vizinho.mp4; cat r*.log
