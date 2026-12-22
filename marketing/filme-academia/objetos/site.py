# blender -b -P site.py -- CENA PCT AMOSTRAS SAIDA A-B : cenas da página inicial, fundo transparente
exec(open(__import__('os').path.expanduser('~/b3d/kitobj.py')).read())
BL=0;TILT=-8;AMPL=24;BASE=0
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

MARCAS=[(2, 150, 778, 967.84375, 838), (2, 150, 844, 1268.796875, 904), (2, 150, 910, 605.015625, 970), (1, 150, 1356, 1267.546875, 1416), (1, 150, 1422, 979.59375, 1482), (3, 150, 1612, 1220.140625, 1672), (3, 150, 1678, 888.421875, 1738)]
N=24;PW,PH=1.0,1448;PH=1.0*2048/1448
suav=lambda x:max(0,min(1,x))**2*(3-2*max(0,min(1,x)))
def ptex(i):
    m=bpy.data.materials.get(f'pg{i}')
    if m:return m
    m=bpy.data.materials.new(f'pg{i}');m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];n=t.nodes.new('ShaderNodeTexImage');n.image=bpy.data.images.load(B+f'site/p{i}.png');t.links.new(n.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.62;b.inputs['Sheen Weight'].default_value=.12;return m
def folha(i,curva=.03,sem=0):
    nu,nv=20,28;V,F_,U=[],[],[]
    for a in range(nv+1):
        for c in range(nu+1):
            u,v=c/nu,a/nv;x=(u-.5)*PW;z=(v-.5)*PH;V.append((x,curva*(math.cos(math.pi*(u-.5)*1.3)-1)*(-1)+curva*.8*math.sin(v*3+sem)*(u-.5),z));U.append((u,v))
    for a in range(nv):
        for c in range(nu):k=a*(nu+1)+c;F_.append((k,k+1,k+nu+2,k+nu+1))
    me=bpy.data.meshes.new('f');me.from_pydata(V,[],F_);l=me.uv_layers.new()
    for p in me.polygons:
        for li in p.loop_indices:l.data[li].uv=U[me.loops[li].vertex_index]
    o=bpy.data.objects.new('f',me);S.collection.objects.link(o);poe(o,ptex(i));x=o.modifiers.new('s','SOLIDIFY');x.thickness=.0035;return o
eixo=bpy.data.objects.new('eixo',None);S.collection.objects.link(eixo)
def filho(o):o.parent=eixo;return o
R_=random.Random(4);an=None;C_=A[0];TAMC=2.1
if C_ in('capa','folhas'):
    n=16;fs=[filho(folha(1 if i==0 else 2+i%3,.02 if C_=='capa' else .06,i)) for i in range(n)]
    for i,o in enumerate(fs):o['g']=(R_.uniform(-1,1),R_.uniform(-1,1),R_.uniform(-1,1))
    def an(u):
        ab=suav(u) if C_=='folhas' else 0
        for i,o in enumerate(fs):
            g=o['g'];a=i/n*2*math.pi*1.62+u*1.1;r=1.02+.35*g[0];alvo=Vector((r*math.cos(a)*1.05,.7*math.sin(a),(i/(n-1)-.5)*2.5));p0=Vector((g[0]*.012,i*.011,g[1]*.012))
            e=suav(ab*1.5-.5*i/n);o.location=p0.lerp(alvo,e);o.scale=(1-.52*e,)*3;o.rotation_euler=(g[0]*.02*(1-e)+e*g[1]*.9,g[2]*.012*(1-e)+e*g[0]*1.0,e*(g[2]*1.5+u*1.2))
        eixo.rotation_euler=(math.radians(-7),math.radians(4 if C_=='capa' else 4*(1-ab)),math.radians((-46+30*suav(u)) if C_=='capa' else -16+26*u))
    TAMC=1.95 if C_=='capa' else 3.0
elif C_=='leitura':
    f=filho(folha(1,0));L=[]
    COR={1:'#ff5d50',2:'#ffbf4a',3:'#5fcf9a'}
    for k,x0,y0,x1,y1 in MARCAS:
        o=filho(caixa((0,0,0),(1,.002,(y1-y0)/1448),mat(f'hl{k}',COR[k],.5,em=.0),0));m=o.data.materials[0];b=m.node_tree.nodes['Principled BSDF'].inputs;b['Alpha'].default_value=.30;b['Emission Color'].default_value=srgb(COR[k]);b['Emission Strength'].default_value=.55;L.append((o,k,x0/1448-.5,x1/1448-.5,.5*PH-(y0+y1)/2/1448))
    ordem={2:.18,1:.42,3:.68};cont={}
    for q in L:cont.setdefault(q[1],[]).append(q)
    def an(u):
        for k,qs in cont.items():
            for j,(o,_,a,b,z) in enumerate(qs):
                e=suav((u-ordem[k]-.05*j)/.12);w=max(.001,(b-a)*e);o.scale=(w,1,1);o.location=(a+w/2,-.004,z);o.hide_render=e<=0
        eixo.rotation_euler=(math.radians(-6+4*u),math.radians(-2+2*u),math.radians(34-26*suav(u)))
    TAMC=1.62
elif C_=='sigilo':
    f=filho(folha(1,.03));f.location=(0,.34,0);f.scale=(.92,)*3;ant=set(S.objects);
    caixa((0,0,0),(.46,.17,.38),our,.05);caixa((0,-.088,0),(.36,.012,.28),mat('dour2','#b98f45',.35,1),.02);arco=tubo([Vector(p) for p in((-.145,0,-.02),(-.145,0,.33),(-.10,0,.44),(0,0,.485),(.10,0,.44),(.145,0,.33),(.145,0,.12))],.036,aco)
    cil((0,-.096,.035),.042,.012,preto,'y',.003);caixa((0,-.096,-.04),(.03,.012,.12),preto,.004);cad=bpy.data.objects.new('cad',None);S.collection.objects.link(cad)
    for o in set(S.objects)-ant-{cad}:o.parent=cad
    cad.parent=eixo;cad.location=(0,-.32,-.12);cad.scale=(1.35,)*3
    def an(u):
        e=suav((u-.35)/.3);q=1-e+(.10*math.sin((u-.65)*60)*math.exp(-(u-.65)*22) if u>.65 else 0);arco.location=(0,0,.13*max(0,q));cad.rotation_euler=(0,0,math.radians(-38+44*suav(u)));eixo.rotation_euler=(math.radians(-6),0,math.radians(20-26*suav(u)))
    TAMC=1.72
elif C_=='assina':
    f=filho(folha(1,0));T0=set(S.objects)
    pts=[Vector((160/1448-.5+.03+i*.0036,-.004,.5*PH-1850/1448+.045*math.sin(i*.36)*math.exp(-((i-34)/46)**2)+.016*math.sin(i*.93)+.016)) for i in range(96)]
    c=bpy.data.curves.new('ass','CURVE');c.dimensions='3D';c.bevel_depth=.0036;c.bevel_resolution=3;sp_=c.splines.new('POLY');sp_.points.add(95)
    for p,q in zip(sp_.points,pts):p.co=(*q,1)
    s_=bpy.data.objects.new('ass',c);S.collection.objects.link(s_);c.materials.append(mat('tinta','#16306e',.4));s_.parent=eixo;c.bevel_factor_mapping_end='SPLINE'
    a0=set(S.objects);cil((0,0,.31),.024,.50,az,'z',.005);cil((0,0,.575),.025,.04,our,'z',.003);cil((0,0,.40),.0253,.014,our,'z',.002);cil((0,0,.07),.024,.018,our,'z',.002);bpy.ops.mesh.primitive_cone_add(radius1=.003,radius2=.021,depth=.075,location=(0,0,.0375),vertices=48);C.object.rotation_euler=(0,0,0);poe(C.object,our);caixa((0,-.029,.47),(.010,.007,.20),our,.003)
    can=bpy.data.objects.new('can',None);S.collection.objects.link(can)
    for o in set(S.objects)-a0-{can}:o.parent=can
    can.parent=eixo;can.rotation_euler=(math.radians(52),math.radians(34),0);can.scale=(1.25,)*3
    def an(u):
        e=max(0.001,min(1,(u-.10)/.72));c.bevel_factor_end=e;p=pts[min(95,int(e*95))];sai=suav((u-.84)/.16);can.location=p+Vector((.10*sai,-.006-.16*sai,.05*sai));eixo.rotation_euler=(math.radians(-24),math.radians(3),math.radians(20-14*u))
        eixo.location=(.20-.06*u,0,.40)
    TAMC=1.12
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co;co.location=(0,-6.2,0);co.rotation_euler=(math.pi/2,0,0);cam.sensor_width=36;cam.lens=36*6.2/TAMC
area((-2.8,-2.6,2.6),(0,0,0),(1.6,2.2),230,'#ffe6c2');area((3.0,.9,1.0),(0,0,0),(.6,2.8),330,'#9db9ff');area((-2.4,2.0,1.6),(0,0,.2),(.8,2.4),240,'#ffc77a');area((.6,-7,1),(0,0,0),(4,3),110,'#fff3e2')
S.world=bpy.data.worlds.new('w');S.world.use_nodes=True;nt=S.world.node_tree;ev=nt.nodes.new('ShaderNodeTexEnvironment');ev.image=bpy.data.images.load(B+'t/studio_small_09.hdr');nt.links.new(ev.outputs[0],nt.nodes['Background'].inputs[0]);nt.nodes['Background'].inputs[1].default_value=.22
r=S.render;r.engine='CYCLES';r.resolution_x=r.resolution_y=1000;r.resolution_percentage=int(A[1]);r.film_transparent=True;r.use_persistent_data=True;y=S.cycles;y.samples=int(A[2]);y.use_denoising=True;y.denoiser='OPENIMAGEDENOISE';y.max_bounces=5;y.use_adaptive_sampling=True;y.adaptive_threshold=.04;y.sample_clamp_indirect=4
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.1;r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA'
for i in [int(x) for x in A[4].split(',')] if ',' in A[4] else range(int(A[4].split('-')[0]),int(A[4].split('-')[1])+1):
    an(i/(N-1));C.view_layer.update();r.filepath=A[3]+f'-{i:02d}.png';bpy.ops.render.render(write_still=True)
