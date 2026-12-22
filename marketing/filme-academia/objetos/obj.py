# blender -b -P obj.py -- NOME PCT AMOSTRAS SAIDA [n] : objeto sozinho, fundo transparente, n ângulos
exec(open(__import__('os').path.expanduser('~/b3d/kitobj.py')).read())
BL=0;NV=int(A[4]) if len(A)>4 else 1;TILT=-8;AMPL=24;BASE=0
az=mat('azul','#16294d',.35,.1,verniz=.5);mar_=mat('marfim','#efe8d8',.5);our=mat('dour','#cfa65a',.2,1)
def texto(t,tam,p,m,ex=.004,rot=(math.pi/2,0,0),fonte=None,bev=.0008):
    c=bpy.data.curves.new('t','FONT');c.body=t;c.font=bpy.data.fonts.load(fonte or B+'cg.ttf');c.align_x='CENTER';c.align_y='CENTER';c.size=tam;c.extrude=ex;c.bevel_depth=bev;c.resolution_u=16;o=bpy.data.objects.new('t',c);S.collection.objects.link(o);o.location=p;o.rotation_euler=rot;c.materials.append(m);return o
def calend(t,cor):
    caixa((0,.02,.0),(.62,.05,.66),mar_,.03);caixa((0,-.012,.0),(.60,.02,.64),mat('pap','#f7f2e7',.6),.025);caixa((0,-.014,.225),(.61,.03,.20),mat('cab'+cor,cor,.35,.1,verniz=.4),.022)
    for x in(-.18,.18):toro((x,-.01,.335),.045,.011,aco,(0,math.pi/2,0));
    texto(t,.17,(0,-.032,.222),mat('br','#fff8ea',.4),.003,fonte=B+'inter.otf');
    for i in range(20):
        x,z=-.2+.1*(i%5),.05-.09*(i//5);k=i==4
        caixa((x,-.024,z),(.058,.008,.05),our if k else mat('dia','#d9d1bf',.6),.008)
def obj(n):
    global BASE,TILT,AMPL
    if n=='halter':halter((0,0,0),0,1.6);BASE=38;TILT=-14
    elif n=='kettle':kettle((0,0,0),1.5,'#7c1f2a',0);BASE=12;TILT=-10
    elif n=='bola':esf((0,0,0),.31,mat('bola','#5d779f',.32,verniz=.3),96)
    elif n in('jan','mar','dez'):calend(n.upper(),{'jan':'#16294d','mar':'#7c1f2a','dez':'#1f5a3c'}[n]);BASE=-14;TILT=-8
    elif n=='sofa':
        for o in modelo('sofa_02',(0,0,0),larg=1):
            for sl in o.material_slots:
                t=sl.material.node_tree;b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED');L=b.inputs['Base Color'].links
                if L:f=L[0].from_socket;x=t.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='ADD';x.inputs[0].default_value=1;x.inputs[7].default_value=srgb('#5a3218');t.links.new(f,x.inputs[6]);t.links.new(x.outputs[2],b.inputs['Base Color'])
        BASE=20;TILT=-14;AMPL=18
    elif n=='arvore':
        pinheiro(0,0,1.15,3)
        AMPL=14
    elif n=='presente':presente((0,0,0),(.30,.28,.24),'#7c1f2a','#d9b974',.0);BASE=28;TILT=-18
    elif n=='tenis':
        bpy.ops.import_scene.gltf(filepath=B+'m/tenis/tenis.glb');BASE=-20;TILT=-16
    elif n=='lupa':
        modelo('magnifying_glass_01',(0,0,0),larg=1);TILT=-10;BASE=22;AMPL=16
    elif n=='caneta':
        cil((0,0,0),.03,.62,az,'z',.006);cil((0,0,.33),.031,.05,our,'z',.004);cil((0,0,.10),.0315,.018,our,'z',.003);cil((0,0,-.31),.030,.02,our,'z',.003)
        bpy.ops.mesh.primitive_cone_add(radius1=.004,radius2=.026,depth=.12,location=(0,0,-.375),vertices=48);poe(C.object,our);caixa((0,-.036,.20),(.012,.008,.26),our,.003)
        for o in list(S.collection.objects):o.matrix_world=Matrix.Rotation(math.radians(38),4,'Y')@o.matrix_world
    elif n=='cadeado':
        caixa((0,0,0),(.46,.17,.38),our,.05);caixa((0,-.088,0),(.36,.012,.28),mat('dour2','#b98f45',.35,1),.02);tubo([Vector(p) for p in((-.145,0,.12),(-.145,0,.33),(-.10,0,.44),(0,0,.485),(.10,0,.44),(.145,0,.33),(.145,0,.12))],.036,aco)
        cil((0,-.096,.035),.042,.012,preto,'y',.003);caixa((0,-.096,-.04),(.03,.012,.12),preto,.004);BASE=16
    elif n=='moeda':
        for i,(x,z,r) in enumerate(((-.17,-.12,.24),(.17,-.02,.24),(0,.20,.24))):
            y=-.05*i;cil((x,y,z),r,.045,our,'y',.01,96);toro((x,y-.024,z),r*.86,.009,our,(math.pi/2,0,0));texto('R$',r*1.0,(x,y-.026,z-.01),mar_,.012,fonte=B+'inter.otf',bev=.002)
        BASE=14
    elif n=='ciclo':
        m=our
        for k in(0,math.pi):
            tubo([Vector((.30*math.cos(k+a),0,.30*math.sin(k+a))) for a in np_(.30,2.62,14)],.045,m);a=k+2.62
            bpy.ops.mesh.primitive_cone_add(radius1=.12,radius2=.0,depth=.20,vertices=64);o=poe(C.object,m,.01);d=Vector((-math.sin(a),0,math.cos(a)));o.matrix_world=Matrix.Translation(Vector((.30*math.cos(a),0,.30*math.sin(a)))+d*.07)@d.to_track_quat('Z','Y').to_matrix().to_4x4()
        BASE=10
    elif n=='cartao':
        caixa((0,0,0),(.86,.016,.54),az,.008);caixa((-.27,-.011,.06),(.12,.004,.09),our,.01)
        for i in range(4):texto('0000',.062,(-.28+.185*i,-.010,-.09),mar_,.002,fonte=B+'inter.otf',bev=.0004)
        texto('EXEMPLO',.042,(-.24,-.010,-.19),mar_,.002,fonte=B+'inter.otf',bev=.0003);cil((.27,-.010,-.17),.07,.004,mat('v1','#7c1f2a',.35,.4),'y',.001);cil((.34,-.013,-.17),.07,.004,our,'y',.001);BASE=-24;TILT=-10
def np_(a,b,n):return[a+(b-a)*i/(n-1) for i in range(n)]
obj(A[0]);C.view_layer.update()
ms=[o for o in S.objects if o.type in('MESH','CURVE','FONT')];v=[o.matrix_world@Vector(c) for o in ms for c in o.bound_box];ce=Vector([(min(q[i] for q in v)+max(q[i] for q in v))/2 for i in range(3)]);ra=max((q-ce).length for q in v)
e=bpy.data.objects.new('eixo',None);S.collection.objects.link(e)
for o in list(S.objects):
    if o.parent is None and o!=e:o.matrix_world=Matrix.Scale(1/ra,4)@Matrix.Translation(-ce)@o.matrix_world;w=o.matrix_world.copy();o.parent=e;o.matrix_parent_inverse=Matrix.Identity(4);o.matrix_world=w
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co;co.location=(0,-6.2,0);co.rotation_euler=(math.pi/2,0,0);cam.sensor_width=36;cam.lens=36*6.2/2.08
area((-2.6,-3.2,3.2),(0,0,0),(2.2,2.2),330,'#fff1dc');area((3.2,-1.2,1.2),(0,0,0),(.8,2.6),170,'#cfdcff');area((0,2.6,2.6),(0,0,.2),(2.4,.8),240,'#ffe2b0');area((0,-4,-2.6),(0,0,0),(3,1),40,'#ffffff');area((.6,-7.5,1.4),(0,0,0),(5,3.4),420,'#fff3e2')
S.world=bpy.data.worlds.new('w');S.world.use_nodes=True;nt=S.world.node_tree;ev=nt.nodes.new('ShaderNodeTexEnvironment');ev.image=bpy.data.images.load(B+'t/studio_small_09.hdr');nt.links.new(ev.outputs[0],nt.nodes['Background'].inputs[0]);nt.nodes['Background'].inputs[1].default_value=.7
r=S.render;r.engine='CYCLES';r.resolution_x=r.resolution_y=640;r.resolution_percentage=int(A[1]);r.film_transparent=True;r.use_persistent_data=True;y=S.cycles;y.samples=int(A[2]);y.use_denoising=True;y.denoiser='OPENIMAGEDENOISE';y.max_bounces=5;y.use_adaptive_sampling=True;y.adaptive_threshold=.04;y.sample_clamp_indirect=4
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.2;r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA'
for i in range(NV):
    u=0 if NV==1 else 2*i/(NV-1)-1;e.rotation_euler=(math.radians(-TILT),0,math.radians(BASE+AMPL*u));r.filepath=A[3]+(f'-{i:02d}.png' if NV>1 else '.png');bpy.ops.render.render(write_still=True)
