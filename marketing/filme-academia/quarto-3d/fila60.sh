cd ~/b3d; mkdir -p an60
while pgrep -f 'bash /root/b3d/fila.sh' >/dev/null; do sleep 5; done
um(){ QPS=60 ANIM=1-$2 PASSO=2 bl/blender -b --python-exit-code 1 -P sala_60.py -- $1 50 12 ~/b3d/an60/$1- > an60_$1.log 2>&1 && echo "ok60 $1" || echo "FALHOU60 $1"; }
um jan 111; um mar 111; um dez 119
ls an60 | wc -l
