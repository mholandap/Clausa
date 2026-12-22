# monta: quarto escuro + luz (soma) + boneco no lugar do Pedro + cartões do app na frente
from PIL import Image,ImageDraw,ImageFilter,ImageFont,ImageChops
S='/tmp/claude-0/s/054413961467/scratchpad/academia/';W,H=1080,1920
def quarto():
    g=Image.new('L',(108,192));p=g.load()
    for y in range(192):
        for x in range(108):p[x,y]=int(34*max(0,1-(((x-54)/80)**2+((y-85)/120)**2)**.5)+8)
    g=g.resize((W,H),3);return Image.merge('RGB',(g.point(lambda v:v*.75),g.point(lambda v:v*.95),g.point(lambda v:int(v*1.45))))
def boneco():
    m=Image.new('L',(W,H));d=ImageDraw.Draw(m)
    d.ellipse((415,640,665,960),fill=255);d.rounded_rectangle((475,900,605,1120),50,fill=255);d.rounded_rectangle((225,1065,855,2100),190,fill=255)
    m=m.filter(ImageFilter.GaussianBlur(2));c=Image.new('RGB',(W,H),(70,80,99));q=ImageDraw.Draw(c)
    f=ImageFont.truetype('/root/luz-camera-prompt/clausa-academia/fontes/Inter-VF.ttf',46);q.text((540,1230),'você aqui',font=f,fill=(190,200,215),anchor='mm');return c,m
def cartao(n,h=440):
    a=Image.open(S+f'img/app-{n}.png').convert('RGB');a=a.crop((0,0,a.width,min(h,a.height)));k=900/a.width;a=a.resize((900,int(a.height*k)),1)
    m=Image.new('L',a.size);ImageDraw.Draw(m).rounded_rectangle((0,0,a.width-1,a.height-1),34,fill=255);return a,m
Q=quarto();B=boneco()
def cena(luz,card=None,h=440):
    o=ImageChops.screen(Q,luz.convert('RGB').resize((W,H)));o.paste(B[0],(0,0),B[1])
    if card:
        a,m=cartao(card,h);y=1500-a.height;s=Image.new('L',(W,H));s.paste(m,(90,y+16));o=Image.composite(Image.new('RGB',(W,H),(0,0,0)),o,s.filter(ImageFilter.GaussianBlur(24)).point(lambda v:int(v*.6)));o.paste(a,(90,y),m)
    return o
