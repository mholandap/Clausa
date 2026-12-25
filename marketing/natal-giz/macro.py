# a sala de verdade: canaleta de madeira, quadro, gizes, o giz dourado quebrado caindo e a câmera mergulhando nele. 1 unidade = 1 cm
import bpy,math,sys,random
from mathutils import Vector,Matrix,Euler
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;R=random.Random(4);MODO=sys.argv[sys.argv.index('--')+1]
def mat(n):
    m=bpy.data.materials.new(n);m.use_nodes=True;return m,m.node_tree,m.node_tree.nodes['Principled BSDF']
def rampa(n,a,b,p=.35,q=.65):
    r=n.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=p;r.color_ramp.elements[1].position=q;r.color_ramp.elements[0].color=(*a,1);r.color_ramp.elements[1].color=(*b,1);return r
def ruido(n,s,d=8,esc=None):
    N=n.nodes.new('ShaderNodeTexNoise');N.inputs['Scale'].default_value=s;N.inputs['Detail'].default_value=d;C=n.nodes.new('ShaderNodeTexCoord');M=n.nodes.new('ShaderNodeMapping');M.inputs['Scale'].default_value=esc or(1,1,1);n.links.new(C.outputs['Object'],M.inputs[0]);n.links.new(M.outputs[0],N.inputs['Vector']);return N
def gizmat(c,nome):
    m,n,b=mat(nome);b.inputs['Roughness'].default_value=1;b.inputs['Specular IOR Level'].default_value=.05;N=ruido(n,3.2);r=rampa(n,tuple(x*.70 for x in c),c);n.links.new(N.outputs['Fac'],r.inputs[0]);n.links.new(r.outputs[0],b.inputs['Base Color'])
    F=ruido(n,26,10);P=n.nodes.new('ShaderNodeTexVoronoi');P.inputs['Scale'].default_value=6;C=n.nodes.new('ShaderNodeTexCoord');n.links.new(C.outputs['Object'],P.inputs['Vector']);pr=rampa(n,(0,0,0),(1,1,1),.05,.17);n.links.new(P.outputs['Distance'],pr.inputs[0]);A=n.nodes.new('ShaderNodeMath');A.operation='MULTIPLY_ADD';A.inputs[1].default_value=.55;n.links.new(F.outputs['Fac'],A.inputs[0]);n.links.new(pr.outputs[0],A.inputs[2]);B=n.nodes.new('ShaderNodeBump');B.inputs['Strength'].default_value=.55;B.inputs['Distance'].default_value=.05;n.links.new(A.outputs[0],B.inputs['Height']);n.links.new(B.outputs[0],b.inputs['Normal']);return m
BR=gizmat((.84,.81,.74),'branco');OU=gizmat((.80,.44,.07),'ouro')
def giz(L,m,loc,rot,quebra=0,r=.5):
    bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=r,depth=L);o=bpy.context.object;bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.quads_convert_to_tris(quad_method='BEAUTY');bpy.ops.object.mode_set(mode='OBJECT')
    rm=o.modifiers.new('r','REMESH');rm.mode='VOXEL';rm.voxel_size=.045 if quebra else .075
    for sc,st in((.7,.07),(.16,.03)):
        t=bpy.data.textures.new('n','CLOUDS');t.noise_scale=sc;d=o.modifiers.new('d','DISPLACE');d.texture=t;d.strength=st;d.texture_coords='LOCAL'
    if quebra:                                   # ponta quebrada: puxa os vértices da ponta com ruído forte
        t=bpy.data.textures.new('q','CLOUDS');t.noise_scale=.33;g=o.vertex_groups.new(name='p');E=bpy.data.objects.new('e',None)
        d=o.modifiers.new('q','DISPLACE');d.texture=t;d.strength=.05;d.direction='Z';d.texture_coords='LOCAL';dg=bpy.context.evaluated_depsgraph_get();o.modifiers.remove(d);me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));o.modifiers.clear();o.data=me;from mathutils import noise
        for v in me.vertices:
            k=max(0,(v.co.z-L/2+.28)/.28);v.co.z+=k*(noise.noise(v.co*2.2)*.20+noise.noise(v.co*6)*.09+noise.noise(v.co*15)*.04+v.co.x*.42)
    o.data.materials.clear();o.data.materials.append(m)
    for p in o.data.polygons:p.use_smooth=True
    o.location=loc;o.rotation_euler=rot;return o
# madeira
W,n,b=mat('madeira');N=ruido(n,1.0,9,(.10,2.2,2.2));r=rampa(n,(.20,.085,.03),(.50,.26,.10),.3,.72);n.links.new(N.outputs['Fac'],r.inputs[0]);D=ruido(n,.5,8);dr=rampa(n,(0,0,0),(.75,.75,.75),.50,.70);n.links.new(D.outputs['Fac'],dr.inputs[0]);mx=n.nodes.new('ShaderNodeMix');mx.data_type='RGBA';n.links.new(dr.outputs[0],mx.inputs[0]);n.links.new(r.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(.62,.58,.52,1);n.links.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.62;B=n.nodes.new('ShaderNodeBump');B.inputs['Strength'].default_value=.25;B.inputs['Distance'].default_value=.05;n.links.new(N.outputs['Fac'],B.inputs['Height']);n.links.new(B.outputs[0],b.inputs['Normal'])
LW=110
def caixa(sx,sy,sz,loc,m,bv=.18):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.scale=(sx,sy,sz);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);k=o.modifiers.new('b','BEVEL');k.width=bv;k.segments=3;o.data.materials.append(m);return o
caixa(LW,5.2,.9,(0,-2.6,-.45),W);caixa(LW,.55,1.25,(0,-5.2,-.12),W,.22)     # fundo e beirada
Pm,_,pb=mat('parede');pb.inputs['Base Color'].default_value=(.62,.50,.30,1);pb.inputs['Roughness'].default_value=.95;caixa(LW*2,.5,80,(0,.35,-40.5),Pm)
if MODO!='faixa':                               # quadro com o texto riscado de verdade
    Q,n,b=mat('quadro');I=n.nodes.new('ShaderNodeTexImage');I.image=bpy.data.images.load(bpy.path.abspath(sys.argv[-1]+'/mac/quadro.png') if 0 else sys.argv[-1]);n.links.new(I.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.85
    bpy.ops.mesh.primitive_plane_add(size=1,location=(0,0,18),rotation=(math.pi/2,0,0));o=bpy.context.object;o.scale=(48,36,1);o.data.materials.append(Q)
# gizes parados
if MODO=='faixa':
    x=-52
    while x<52:
        x+=R.uniform(1.5,9);giz(R.uniform(2.2,7),OU if R.random()<.2 else BR,(x,-2.7+R.uniform(-1,1.1),.5),(0,math.pi/2,R.uniform(-.8,.8)));x+=3
else:
    for x,y,a,L,m in((-9,-1.6,.5,6.5,BR),(-5.6,-3.6,-.25,5,BR),(7.6,-1.5,-.35,7,BR),(11.5,-3.4,.7,5,BR),(4.9,-3.9,.12,2.4,BR),(-13,-3,-.7,6,BR),(15,-2,.2,6,BR),(-2.7,-.9,.1,3.2,BR)):giz(L,m,(x,y,.5),(0,math.pi/2,a))
Dm=gizmat((.80,.76,.68),'po')
def graos(k,cx,cy,sx,sy,m,s=(.02,.10)):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1);g=bpy.context.object;g.data.materials.append(m)
    for i in range(k):
        c=g.copy();c.location=(R.gauss(cx,sx),min(-.1,max(-4.8,R.gauss(cy,sy))),.02);e=R.uniform(*s)*R.random()+.015;c.scale=(e,e*R.uniform(.6,1),e*.8);c.rotation_euler=(R.random()*6,R.random()*6,0);S.collection.objects.link(c)
    g.location=(0,0,-200)
def luz(p,alvo,e,t,k,tipo='AREA'):
    L=bpy.data.lights.new('l',tipo);L.energy=e;L.color=k
    if tipo=='AREA':L.size=t
    else:L.angle=t
    O=bpy.data.objects.new('l',L);O.location=p;O.rotation_euler=(Vector(alvo)-Vector(p)).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(O)
S.render.engine='CYCLES';S.cycles.use_denoising=True;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';wd=bpy.data.worlds.new('w');S.world=wd;wd.use_nodes=True;wd.node_tree.nodes['Background'].inputs[0].default_value=(.35,.5,.8,1);wd.node_tree.nodes['Background'].inputs[1].default_value=.22;S.cycles.max_bounces=4;S.render.use_persistent_data=True
luz((-30,-45,40),(0,0,0),4.2,.012,(1,.80,.55),'SUN')
cam=bpy.data.cameras.new('c');C=bpy.data.objects.new('c',cam);S.collection.objects.link(C);S.camera=C
if MODO=='faixa':
    graos(900,0,-3,30,1.2,Dm);cam.type='ORTHO';cam.ortho_scale=100;C.location=(0,-60,22);C.rotation_euler=(Vector((0,-2.6,-2))-C.location).to_track_quat('-Z','Y').to_euler();S.render.resolution_x=4000;S.render.resolution_y=520;S.render.film_transparent=True;S.cycles.samples=24;S.render.filepath=sys.argv[-1];bpy.ops.render.render(write_still=True);sys.exit()
graos(500,0,-2.8,9,1.2,Dm);graos(260,.6,-2.6,1.6,.9,OU,(.02,.11))
# barras da janela fazendo sombra
Km,_,kb=mat('k');kb.inputs['Base Color'].default_value=(0,0,0,1);dv=Vector((-30,-45,40)).normalized()
for k,(ox,ho) in enumerate(((-10.5,0),(13,0),(0,1))):
    o=caixa(3.0 if not ho else 90,.2,90 if not ho else 2.6,(0,0,0),Km,.01);o.location=dv*60+Vector((ox,0,0 if not ho else 9));o.rotation_euler=(.0,.10,0);o.visible_camera=False
# o giz dourado quebrado: cai, quica e rola (contas simples, sem simulação)
G1=giz(4.6,OU,(0,0,0),(0,0,0),1);G2=giz(2.0,OU,(0,0,0),(0,0,0),1);FPS=30;NF=54;S.render.fps=FPS;S.frame_start=0;S.frame_end=NF-1
def queda(t,z0,ti,vb):                         # altura do centro
    if t<ti:return .5+z0*(1-(t/ti)**2)
    u=t-ti;T=2*vb/981*1.0
    for i in range(3):
        if u<T:return .5+vb*u-490*u*u
        u-=T;vb*=.38;T=2*vb/981
    return .5
for f in range(-1,NF+1):
    t=f/FPS;s=max(0,t);a1=max(0,1-s/.62);k=1-math.exp(-max(0,s-.24)*5.2);G1.location=(-.2+1.1*k,-2.7-.5*k,queda(s,16,.24,58));G1.rotation_euler=(-1.6*(1-k)*1,math.pi/2+1.1*max(0,1-s/.24)+.30*math.exp(-s*7)*math.sin(s*42)*(s>.24),2.75+.35*k)
    G2.location=(-1.6-1.9*k,-2.3+.7*k,queda(s,19,.29,75));G2.rotation_euler=(2.6*k,math.pi/2+1.6*max(0,1-s/.29)+.4*math.exp(-s*6)*math.sin(s*37)*(s>.29),.5-1.3*k)
    for o in(G1,G2):o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_euler',frame=f)
    u=min(1,s/1.75);e=u*u*(3-2*u);e2=max(0,(s-.55)/1.2);e2=min(1,e2);e2=e2*e2*(3-2*e2)
    p0=Vector((9.5,-19,9.5));p1=Vector((2.0,-11.5,4.2));p2=Vector((-2.55,-5.5,1.35));q0=Vector((-.5,-1.2,5.2));q1=Vector((0,-2.6,.9));q2=Vector((-1.35,-2.35,.55));P=p0.lerp(p1,min(1,s/.8)**.8)*(1-e2)+p2*e2;T=q0.lerp(q1,min(1,s/.5)**.7)*(1-e2)+q2*e2
    C.location=P;C.rotation_euler=((T-P).to_track_quat('-Z','Y').to_matrix()@Matrix.Rotation(math.radians(-14+20*e),3,'Z')).to_euler();C.keyframe_insert('location',frame=f);C.keyframe_insert('rotation_euler',frame=f)
    cam.dof.focus_distance=(Vector((-.6,-2.8,.6)).lerp(Vector((-1.35,-2.5,.6)),e2)-P).length;cam.dof.keyframe_insert('focus_distance',frame=f)
cam.lens=38;cam.sensor_width=36;cam.sensor_fit='VERTICAL';cam.dof.use_dof=True;cam.dof.aperture_fstop=.9
cam.sensor_height=36;S.render.use_motion_blur=True;S.render.motion_blur_shutter=.45;S.render.resolution_x=1080;S.render.resolution_y=1920
OUT=sys.argv[sys.argv.index('--')+2]
if MODO=='foto':
    S.render.resolution_percentage=34;S.cycles.samples=20
    for f in(2,8,16,28,40,53):S.frame_set(f);S.render.filepath=f'{OUT}p{f:02d}.png';bpy.ops.render.render(write_still=True)
else:
    a,b,p=[int(x) for x in MODO.split(',')];S.render.resolution_percentage=60;S.cycles.samples=14
    for f in range(a,b,p):S.frame_set(f);S.render.filepath=f'{OUT}m{f:03d}.png';bpy.ops.render.render(write_still=True)
