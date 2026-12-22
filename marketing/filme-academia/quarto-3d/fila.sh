cd ~/b3d; mkdir -p an
while pgrep -f 'sala_a.py -- dez 22' >/dev/null; do sleep 2; done
um(){ ANIM=$2-$3 bl/blender -b --python-exit-code 1 -P sala_a.py -- $1 50 12 ~/b3d/an/$1- > an_$1.log 2>&1 && echo "ok $1" || echo "FALHOU $1"; }
um jan 0 56; um mar 0 56
bash um.sh 'dez|0|dez0'
um dez 0 60
bash um.sh 'dez|1|dez1'
for x in 'TAVA ESCRITO|0|escrito' 'FIDELIDADE|0|fidelidade' 'MULTA|0|multa' 'RENOVAÇÃO|0|renovacao' 'QUANTO EU PAGO?|0|quanto' 'ALUGUEL|0|aluguel'; do bash um.sh "dez:$x"; done
