# cria os quadros ímpares da rua a partir dos pares (fluxo óptico do ffmpeg), fechando o laço
import subprocess,os,glob,shutil,sys
NQ=54;T='i/_m';shutil.rmtree(T,ignore_errors=True);os.makedirs(T+'/o')
par=[f for f in range(0,NQ,2) if os.path.exists(f'i/e/{f:03d}.jpg')];seq=[*par,0,2] if len(par)==NQ//2 else par
for i,f in enumerate(seq):shutil.copy(f'i/e/{f:03d}.jpg',f'{T}/{i:03d}.jpg')
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',T+'/%03d.jpg','-vf','minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none','-q:v','2',T+'/o/%03d.jpg'],check=True)
o=sorted(glob.glob(T+'/o/*.jpg'));print(len(seq),len(o))
for f in range(1,NQ,2):
    p=f'{T}/o/{f+1:03d}.jpg'
    if os.path.exists(p):shutil.copy(p,f'i/e/{f:03d}.jpg')
