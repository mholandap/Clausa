import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from base import *
# rua de vila ao anoitecer, em laço: a câmera corre para a frente. args: ini fim pct amostras
ini,fim,pct,am=map(int,args[:4]);NQ=54;P=11.0
pav=tex('cobblestone_pavement',.45,(.9,.85,.95),mol=.6);cal=tex('concrete_floor_02',.5);tel=tex('clay_roof_tiles_02',.45,(1,.7,.55));cs=[tex('white_plaster_02',.3,c) for c in((1,.62,.30),(.45,.72,.85),(.98,.82,.45),(.85,.42,.36))]+[tex('blue_plaster_weathered',.3)];jan=liso((1,.66,.28),em=6);pt=tex('wood_planks',.8,(.55,.3,.18));br=liso((.8,.76,.68),.5);esc=liso((.06,.06,.07),.5)
cubo((6.4,P*9,.1),(0,P*3,-.05),pav,bis=0)
for s in(-1,1):cubo((1.5,P*9,.2),(s*3.95,P*3,.0),cal,bis=.02)
def casa(s,y,L,h,c,v):
    x=s*(4.7+2.5);f=s*4.7;cubo((5,L-.15,h),(x,y+L/2,h/2),cs[c],bis=.02)
    if v%2:
        cubo((5.5,L*.58,.1),(x,y+L*.26,h+.55),tel,(R(26),0,0),0);cubo((5.5,L*.58,.1),(x,y+L*.74,h+.55),tel,(R(-26),0,0),0)
    else:cubo((5.2,L,.22),(x,y+L/2,h+.1),br);
    for k in range(int(h//2.9)):
        for q in((.24,.72) if k or v%3 else (.72,)):
            yy=y+L*q;z=1.6+k*2.9;a=(v+k+int(q*9))%3;cubo((.08,1.05,1.15),(f,yy,z),br);cubo((.1,.9,1.0),(f-s*.01,yy,z),jan if a else esc,bis=0);cubo((.12,.05,1.0),(f-s*.02,yy,z),br)
            if k:cubo((.5,1.4,.07),(f-s*.25,yy,z-.68),br);[tubo((f-s*.48,yy-.65+i*.13,z-.65),(f-s*.48,yy-.65+i*.13,z-.1),.012,esc,6) for i in range(11)];tubo((f-s*.48,yy-.68,z-.1),(f-s*.48,yy+.68,z-.1),.018,esc,8)
    if v%3:cubo((.1,1.0,2.1),(f,y+L*.24,1.15),pt);cubo((.1,1.16,.1),(f,y+L*.24,2.25),br)
BL=bpy.data.collections.new('bl');ant=set(bpy.data.objects)
for k in(0,):
    o=0
    casa(-1,o,5.6,5.9,0,1);casa(-1,o+5.6,5.4,3.3,1,2);casa(1,o-1.5,4.8,3.4,2,4);casa(1,o+3.3,6.2,6.1,3,5)
    traz('street_lamp_02',(-3.45,o+4.6,.08),0,1);traz('street_lamp_02',(3.45,o+9.4,.08),R(180),1)
    traz('potted_plant_02',(-4.35,o+8.2,.1),k,1.1);traz('utility_box_01',(4.35,o+2.2,.1),R(-90),.8);traz('trashbag',(4.1,o+6.8,.1),1+k,1)
    traz('covered_car',(2.35,o+5.2,0),0,.92)
for o in [o for o in bpy.data.objects if o not in ant]:
    if o.name in S.collection.objects:S.collection.objects.unlink(o);BL.objects.link(o)
for k in range(-1,8):
    e=bpy.data.objects.new('b',None);e.instance_type='COLLECTION';e.instance_collection=BL;e.location=(0,k*P,0);S.collection.objects.link(e)
    if k<4:luz('POINT',(-3.1,k*P+4.6,4.1),420,(1,.56,.24),.12);luz('POINT',(3.1,k*P+9.4,4.1),420,(1,.56,.24),.12)
ceu('qwantani_moonrise_puresky',.8,200,(.45,.5,1.05))
c=camera((-.25,-2.0,1.45),(-.1,12,1.9),58)
l=luz('AREA',(-.3,-2.6,2.6),60,(.55,.65,1),1.5,(0,4,.6));l.parent=c;l.matrix_parent_inverse=c.matrix_world.inverted()
y0=c.location.y
for f in(-1,NQ+1):c.location.y=y0+P*f/NQ;c.keyframe_insert('location',frame=f+1)
for fc in c.animation_data.action.fcurves:
    for k in fc.keyframe_points:k.interpolation='LINEAR'
S.render.use_motion_blur=True;S.render.motion_blur_shutter=.6
for f in range(ini,fim,int(os.environ.get('PASSO','1'))):
    p=(sys.argv[-1] if sys.argv[-1].endswith('.png') else f'pl/e/{f:03d}.png')
    if os.path.exists(p) and not sys.argv[-1].endswith('.png'):continue
    S.frame_set(f+1);render(os.path.abspath(p),1296,2304,am,pct,prof=False,exp=1.1)
