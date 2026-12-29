cd "$(dirname "$0")"; for k in 0 1 2 3; do node r.js video q 30 66.5 $k 4 & done; wait; ls q/*.jpg | wc -l
ffmpeg -v error -y -framerate 30 -i q/%05d.jpg -i som.wav -c:v libx264 -crf 14 -preset slow -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart lote-errado.mp4; ls -la lote-errado.mp4
