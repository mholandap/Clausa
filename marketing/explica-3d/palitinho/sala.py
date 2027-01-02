import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from base import *
# modos: tarde (vazia, parede desbotada) | quebrada (porta no chão) | manha (mudança chegando, sol)
modo,sai,pct,am=args[0],args[1],int(args[2]),int(args[3]);M=modo=='manha';Q=modo=='quebrada'

def pint(c):
    m=tex('white_plaster_02',.45,c);m=m.copy();N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];z=N.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=1.3;z.inputs['Detail'].default_value=5;x=N.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[6].default_value=(*c,1);x.inputs[7].default_value=(*[v*.80 for v in c],1);tc=N.new('ShaderNodeTexCoord');L.new(tc.outputs['Object'],z.inputs[0]);r=N.new('ShaderNodeMapRange');r.inputs[1].default_value=.42;r.inputs[2].default_value=.68;L.new(z.outputs[0],r.inputs[0]);L.new(r.outputs[0],x.inputs[0]);L.new(x.outputs[2],b.inputs['Base Color'])
    for n in N:
        if n.type=='NORMAL_MAP':n.inputs[0].default_value=.45
    return m
Y=3.3;chao=tex('laminate_floor_02',.55,(1,.82,.62));cor=(.98,.80,.50);par=pint((.86,.70,.40));nova=pint((.93,.42,.06));dan=tex('damaged_plaster',.5,(1,.85,.62));mad=tex('wood_planks',.8,(.62,.36,.2));rod=liso((.72,.66,.56),.5);met=liso((.75,.6,.3),.25,1);lon=liso((.02,.02,.03),.5)
cubo((7,9,.1),(0,-.2,-.05),chao,bis=0)
# parede do fundo com vão de porta (x .55..1.55) e janela (x -1.75..-.55)
def pf(x0,x1,z0,z1,m=par):cubo((x1-x0,.16,z1-z0),((x0+x1)/2,Y+.08,(z0+z1)/2),m,bis=0)
pf(-3.5,-1.85,0,3.1);pf(-1.85,-.65,0,.95);pf(-1.85,-.65,2.2,3.1);pf(-.65,.62,0,3.1);pf(.62,1.52,2.12,3.1);pf(1.52,3.5,0,3.1)
for s in(-1,1):cubo((.14,9,3.1),(s*2.35,-.2,1.55),par,bis=0)
cubo((7,9,.1),(0,-.2,3.12),liso((.86,.82,.74),.8),bis=0)
cubo((1.3,.025,.13),(-.03,Y-.012,.065),rod);cubo((1.2,.025,.13),(-1.3,Y-.012,.065),rod);cubo((.85,.025,.13),(1.95,Y-.012,.065),rod)
# marca do quadro: retângulo com a cor original, e a parede em volta desbotada
cubo((.62,.012,.80),(0,Y-.004,1.72),nova,bis=0);tubo((0,Y-.05,2.2),(0,Y+.02,2.2),.008,met)
if not M:
    for o in(cubo((.66,.04,.84),(-.02,Y-.16,.43),tex('wood_planks',.82,(.45,.26,.14)),(R(-9),0,0),.012),cubo((.54,.03,.72),(-.02,Y-.176,.428),liso((.95,.93,.86),.7),(R(-9),0,0),0),cubo((.44,.03,.60),(-.02,Y-.182,.427),liso((.22,.52,.62),.6),(R(-9),0,0),0)):pass
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.13,location=(-.02,Y-.19,.44),scale=(.8,.12,1),rotation=(R(-9),R(25),0));bpy.context.object.data.materials.append(liso((.95,.55,.06),.5))
# janela
for x in(-1.85,-1.25,-.65):cubo((.06,.1,1.25),(x,Y+.05,1.575),rod)
for z in(.95,1.57,2.2):cubo((1.24,.1,.06),(-1.25,Y+.05,z),rod)
cubo((1.4,.22,.05),(-1.25,Y-.05,.92),rod)
tubo((-2.1,Y-.09,2.36),(-.4,Y-.09,2.36),.016,met)
pan=liso((.55,.16,.10) if not M else (.93,.88,.78),.9)
for x0,n in((-2.05,7),(-.68,5)):
    for i in range(n):tubo((x0+i*.05,Y-.09+(i%2)*.035,2.36),(x0+i*.05+(rn()-.5)*.02,Y-.09+(i%2)*.035,.55),.034,pan,10)
# porta
for x in(.60,1.54):cubo((.09,.2,2.16),(x,Y+.05,1.08),rod)
cubo((1.03,.2,.09),(1.07,Y+.05,2.16),rod)
def porta(p,r,meia=0):
    e=bpy.data.objects.new('p',None);S.collection.objects.link(e);k=[]
    k.append(cubo((.86,.045,2.08),(0,0,1.04),mad));
    for z,h in((.5,.72),(1.42,.86)):
        for x in(-.2,.2):k.append(cubo((.3,.02,h),(x,-.03,z),tex('wood_planks',.81,(.5,.28,.15)),bis=.01))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.035,location=(-.35,-.08,1.02));o=bpy.context.object;o.data.materials.append(met);k.append(o)
    for o in k:o.parent=e
    e.location=p;e.rotation_euler=r
if Q:
    porta((.98,Y-.62,.10),(R(-76),R(4),R(-16)));
    for i in range(14):cubo((.03+rn()*.05,.02,.1+rn()*.25),(.5+rn()*1.2,Y-.1-rn()*1.5,.03+rn()*.03),mad,(R(90)*(rn()>.3),rn(),rn()*6),.003)
    for i in range(7):cubo((.02,.03,.09+rn()*.12),(.645,Y-.03,.3+i*.27),mad,(rn()*.8,rn()*.8,0),.002)
    cubo((.75,.02,.9),(1.9,Y-.02,1.1),dan,bis=0)
else:porta((1.07,Y+.03,0),(0,0,0))
# atrás da porta e da janela: rua
cubo((6,.1,4),(2.5,Y+3.2,2),tex('brick_wall_006',.5,(.8,.7,.7)),bis=0);cubo((9,7,.1),(0,Y+3.8,-.08),tex('cobblestone_pavement',.5),bis=0)
# objetos
cx=lambda x,y,z,r,e:traz('cardboard_box_01',(x,y,z),r,e)
if M:
    cx(-1.55,2.55,0,.2,1.0);cx(-1.5,2.6,.40,-.15,.85);cx(-1.0,2.75,0,-.4,.8);traz('sofa_02',(1.55,1.9,0),R(-62),.95);traz('potted_plant_02',(-1.95,1.7,0),.5,1.1);traz('hanging_picture_frame_01',(.02,Y-.05,1.52),0,1.15)
else:
    cx(-1.42,2.55,0,.3,1.05);cx(-1.38,2.6,.42,-.25,.9);cx(-.84,2.85,0,-.5,.75);traz('vintage_suitcase',(1.85,2.45,0),-.5,1.1);traz('wooden_broom',(2.1,3.05,0),.3,1,ry=R(7))
traz('modern_ceiling_lamp_01',(0,1.6,3.06),0,1)
if M:
    ceu('qwantani_mid_morning_puresky',.9,60);luz('SUN',(-4,8,5),4.2,(1,.88,.68),1.2,(.4,1.2,0));luz('AREA',(-1.25,Y+.6,1.6),90,(1,.93,.8),1.2,(0,0,.6));luz('AREA',(0,-3.2,2.4),62,(1,.94,.86),2,(0,2,1))
else:
    ceu('qwantani_moonrise_puresky',.55,40,(.55,.65,1.1));luz('POINT',(0,1.6,2.5),62,(1,.66,.34),.16);luz('AREA',(-1.25,Y+.5,1.6),46,(.4,.55,1),1.1,(0,0,.6));luz('AREA',(-.6,-3.2,2.2),22,(.62,.68,1),1.8,(0,2,1));luz('SPOT',(1.07,Y+2.2,2.6),260,(1,.6,.3),.1,(1.0,Y-1,0),55)
camera((0,-3.75,1.55),(0,3.3,1.30),50,5.6,6.5)
render(os.path.abspath(sai),1296,2304,am,pct,exp=.75 if M else 1.0)
