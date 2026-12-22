import sys,os
from PIL import Image
D='/home/user/Clausa/img/cenas/'
for n in sys.argv[2:]:
    for k in range(24):
        p=f'/root/b3d/site/{n}-{k:02d}.png'
        if not os.path.exists(p):
            if sys.argv[1]!='prov':print('falta',p);continue
            p=f'/root/b3d/site/t_{n}-{(0,12,23)[min(2,round(k/11.5))]:02d}.png'
        im=Image.open(p).convert('RGBA');im.resize((1000,1000),1).save(f'{D}{n}-{k:02d}.webp',quality=80,alpha_quality=85,method=5);im.resize((640,640),1).save(f'{D}p/{n}-{k:02d}.webp',quality=78,alpha_quality=80,method=5)
