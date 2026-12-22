from PIL import Image,ImageDraw,ImageFont
import numpy as np
S='/usr/share/fonts/opentype/inter/Inter-';F=lambda n,t:ImageFont.truetype(S+n+'.otf',t);cg=lambda t:ImageFont.truetype('/root/b3d/cg.ttf',t)
w,h=1448,2048
def base(im):
    r=np.random.default_rng(2);a=np.asarray(im).astype('f4');a+=r.normal(0,1.6,(h,w,1));return Image.fromarray(np.clip(a,0,255).astype('u1'))
im=Image.new('RGB',(w,h),(243,238,226));d=ImageDraw.Draw(im);d.text((w/2,170),'CONTRATO',font=cg(110),fill=(22,28,44),anchor='mm');d.text((w/2,262),'Prestação de serviços  ·  exemplo fictício',font=F('Medium',34),fill=(120,112,98),anchor='mm');d.line((150,322,w-150,322),fill=(170,158,134),width=3);y=390;marcas=[]
for t,c,k in(('1. Objeto','A CONTRATADA prestará os serviços descritos no Anexo I, com os prazos e as entregas combinados entre as partes.',0),('2. Prazo','O contrato vale por 36 meses, renovado automaticamente por igual período, salvo aviso com 90 dias de antecedência.',2),('3. Valor','O valor mensal será pago até o dia 10 de cada mês e reajustado uma vez por ano.',0),('4. Rescisão','A rescisão antecipada sujeita a parte que lhe der causa a multa de 100% do valor remanescente.',1),('5. Foro','Fica eleito o foro da comarca do domicílio das partes para resolver qualquer controvérsia.',3)):
    d.text((160,y),t,font=F('Bold',42),fill=(22,28,44));y+=70;ln='';out=[]
    for p in c.split():
        if d.textlength(ln+p,font=F('Regular',42))>w-330:out.append(ln);ln=''
        ln+=p+' '
    out.append(ln)
    for o in out:
        if k:marcas.append((k,150,y-4,170+d.textlength(o.strip(),font=F('Regular',42)),y+56))
        d.text((160,y),o,font=F('Regular',42),fill=(52,54,62));y+=66
    y+=54
d.line((160,1870,760,1870),fill=(60,60,66),width=3);d.text((160,1886),'Assinatura',font=F('Regular',32),fill=(120,112,98))
base(im).save('site/p1.png');print(marcas)
r=np.random.default_rng(5)
for q in(2,3,4):
    im=Image.new('RGB',(w,h),(240,235,223));d=ImageDraw.Draw(im);y=190
    for b in range(9):
        d.rectangle([160,y,160+int(r.integers(180,420)),y+22],fill=(70,74,88));y+=52
        for l in range(int(r.integers(2,4))):d.rectangle([160,y,w-160-(int(r.integers(80,500)) if l>1 else int(r.integers(0,60))),y+14],fill=(168,162,150));y+=40
        y+=44
        if y>h-240:break
    d.text((w-160,h-110),str(q*7),font=F('Medium',34),fill=(120,112,98),anchor='rm');base(im).save(f'site/p{q}.png')
