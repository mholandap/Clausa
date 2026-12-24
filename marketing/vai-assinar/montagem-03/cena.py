# blender -b -P cena.py -- A|B quadros(ex 0,40,80 ou 0-120:2) amostras pct saida
import bpy,math,sys,numpy as np
from mathutils import Vector,Matrix
A=sys.argv[sys.argv.index('--')+1:];TK=A[0]
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
bpy.ops.import_scene.gltf(filepath='/home/user/khronosgroup/gltf-sample-assets/Models/CarConcept/glTF-Binary/CarConcept.glb')
D=bpy.data
for n in('License Plate','InteriorSteeringEmblem'):D.objects[n].hide_render=True     # sem logotipo
def bs(m):return next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
def solta(m,k,v):
    b=bs(m).inputs[k]
    for l in list(b.links):m.node_tree.links.remove(l)
    b.default_value=v
for n in('Tireside','Tiretread'):solta(D.materials[n],'Base Color',(.012,.012,.013,1));solta(D.materials[n],'Roughness',.62)
for n in('Dashboard',):solta(D.materials[n],'Base Color',(.01,.01,.01,1));solta(D.materials[n],'Emission Color',(0,0,0,1))
p=D.materials['Paint 1 Carmine'];solta(p,'Base Color',(.17,.006,.014,1));solta(p,'Metallic',.55);solta(p,'Roughness',.30);bs(p).inputs['Coat Weight'].default_value=1;bs(p).inputs['Coat Roughness'].default_value=.03
p=D.materials['Paint 2 Carmine'];solta(p,'Base Color',(.012,.012,.014,1));solta(p,'Metallic',.3);solta(p,'Roughness',.25);bs(p).inputs['Coat Weight'].default_value=1
for n in('Rim1','Rim2'):solta(D.materials[n],'Base Color',(.62,.44,.20,1) if n=='Rim1' else (.03,.03,.03,1));solta(D.materials[n],'Metallic',1.);solta(D.materials[n],'Roughness',.25)
def emis(m,c,f):b=bs(m);solta(m,'Emission Color',(*c,1));solta(m,'Emission Strength',f);return b.inputs['Emission Strength']
HL=emis(D.materials['Headlight'],(1,.80,.48),0);BL=emis(D.materials['Brakelight'],(1,.05,.03),6)
def novo(n,**k):
    m=D.materials.new(n);m.use_nodes=True;b=bs(m)
    for a,v in k.items():b.inputs[a.replace('_',' ')].default_value=v
    return m
# chão molhado com grade fina
m=novo('chao',Base_Color=(.006,.007,.010,1),Roughness=.16);bs(m).inputs['Specular IOR Level'].default_value=.16;t=m.node_tree;b=bs(m)
g=t.nodes.new('ShaderNodeNewGeometry');sx=t.nodes.new('ShaderNodeSeparateXYZ');t.links.new(g.outputs['Position'],sx.inputs[0]);L=[]
def nm(op,a,bb=None):
    x=t.nodes.new('ShaderNodeMath');x.operation=op
    for i,v in enumerate((a,bb)):
        if v is None:continue
        if isinstance(v,(int,float)):x.inputs[i].default_value=v
        else:t.links.new(v,x.inputs[i])
    return x.outputs[0]
for ax in(0,1):L.append(nm('LESS_THAN',nm('PINGPONG',sx.outputs[ax],.5),.006))
G=nm('MULTIPLY',nm('MAXIMUM',*L),.10);b.inputs['Emission Color'].default_value=(.85,.62,.30,1);t.links.new(G,b.inputs['Emission Strength'])
nz=t.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=1.3;nz.inputs['Detail'].default_value=5;r=nm('ADD',nm('MULTIPLY',nz.outputs[0],.30),.03);t.links.new(r,b.inputs['Roughness'])
bpy.ops.mesh.primitive_plane_add(size=120,location=(0,0,-.005));bpy.context.object.data.materials.append(m)
def luz(n,p,alvo,sx_,sy_,W,c):
    l=D.lights.new(n,'AREA');l.shape='RECTANGLE';l.size=sx_;l.size_y=sy_;l.energy=W;l.color=c;o=D.objects.new(n,l);S.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(alvo)-Vector(p)).to_track_quat('-Z','Y').to_euler();return o
MF=(1,.93,.82);DO=(1,.66,.28)
topo=[luz(f't{i}',(x,-.2,3.4),(x*.6,-.2,0),.16,5.2,150,MF) for i,x in enumerate((-1.5,0,1.5))]
ld=luz('ld',(4.2,1.5,1.3),(0,0,.5),.3,4.5,260,DO);le=luz('le',(-4.4,-1.0,1.2),(0,-.5,.5),.3,4,120,(.55,.70,1))
fr=luz('fr',(.8,-6.5,1.6),(0,-2,.5),3,.25,60,MF)
for l_ in(le,fr):l_.visible_glossy=True
re=luz('re',(-1.2,6.2,3.0),(0,1.6,.6),3.4,.22,150 if TK=='B' else 0,MF)
fa=[]
for x in(-.72,.72):
    l=D.lights.new('farol','SPOT');l.energy=0;l.color=(1,.82,.55);l.spot_size=1.1;l.spot_blend=.9;l.shadow_soft_size=.06;o=D.objects.new('farol',l);S.collection.objects.link(o);o.location=(x,-2.45,.64);o.rotation_euler=(Vector((x*1.3,-9,-.3))-o.location).to_track_quat('-Z','Y').to_euler();fa.append(l)
for l_ in D.objects:
    if l_.type=='LIGHT':l_.visible_camera=False
S.world=D.worlds.new('w');S.world.use_nodes=True;S.world.node_tree.nodes['Background'].inputs[0].default_value=(.0025,.003,.0045,1)
c=D.cameras.new('c');cam=D.objects.new('c',c);S.collection.objects.link(cam);S.camera=cam;c.sensor_fit='VERTICAL';c.sensor_height=36
ld.data.energy=260 if TK=='A' else 90
s_=lambda x:(lambda u:u*u*(3-2*u))(min(1,max(0,x)))
def mira(p,a,lente,roll=0):
    cam.location=p;q=(Vector(a)-Vector(p)).to_track_quat('-Z','Y');cam.rotation_euler=(q.to_matrix()@Matrix.Rotation(roll,3,'Z')).to_euler();c.lens=lente
RD=[D.objects[n] for n in('WheelFrontL','WheelFrontR','WheelRearL','WheelRearR')];corpo=D.objects['BodyUnderside'];raiz=[o for o in D.objects if o.parent is None and o.type in('MESH','EMPTY')]
base={o.name:o.location.copy() for o in raiz};rb={o.name:o.matrix_basis.copy() for o in RD}
def estado(t):            # t em segundos dentro da tomada
    if TK=='A':
        on=0 if t<.10 else (.9 if t<.15 else (.15 if t<.20 else 1));HL.default_value=34*on
        for l in fa:l.energy=250*on
        for i,o in enumerate(topo):o.data.energy=170*s_((t-.05-.10*i)/.25)
        ld.data.energy=260*s_(t/.5);le.data.energy=120*s_(t/.5);fr.data.energy=60*s_(t/.5)
        az=math.radians(-52+20*t+3*math.sin(t));R=9.0-.42*t;mira((R*math.sin(az),-R*math.cos(az),1.15+.22*t),(.27-.03*t,-.30+.05*t,1.02),42,math.radians(-3))
    else:                   # arrancada: visto de trás
        HL.default_value=30;BL.default_value=16+22*(t<.42)
        d=0 if t<.42 else 13*(t-.42)**2.1
        for o in raiz:o.location=base[o.name]+Vector((0,-d,0))
        for l in D.objects:
            if l.name.startswith('farol'):l.location.y=-2.45-d;l.data.energy=700
        tr=.012*math.sin(60*t)*(t<.9);cam_=(3.0-.6*t,7.6-1.2*s_((t-.4)/.8),1.5+tr);mira(cam_,(.0,-.2-d*.35,1.0),42,math.radians(3))
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=int(A[2]);S.cycles.use_denoising=True;S.cycles.denoiser='OPENIMAGEDENOISE';S.cycles.max_bounces=5;S.cycles.glossy_bounces=4;S.cycles.transmission_bounces=4;S.cycles.transparent_max_bounces=6;S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.03;S.cycles.sample_clamp_indirect=4;S.cycles.caustics_reflective=False;S.cycles.caustics_refractive=False
S.render.use_persistent_data=True;S.render.resolution_x=1080;S.render.resolution_y=1920;S.render.resolution_percentage=int(A[3]);S.view_settings.view_transform='AgX';S.view_settings.look='AgX - High Contrast';S.view_settings.exposure=.35
S.render.image_settings.file_format='PNG';S.render.image_settings.compression=30
if __name__=='__main__' and A[1]!='-':
    Q=A[1]
    if '-' in Q:a,z=Q.split('-');z,*p=z.split(':');Q=range(int(a),int(z),int(p[0]) if p else 1)
    else:Q=map(int,Q.split(','))
    import os,time
    for q in Q:
        f=f'{A[4]}{q:04d}.png'
        if os.path.exists(f):continue
        estado(q/60);bpy.context.view_layer.update();S.render.filepath=f;t0=time.time();bpy.ops.render.render(write_still=True);print('FEITO',q,round(time.time()-t0,1),flush=True)
