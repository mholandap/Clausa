import numpy as np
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
def extra(n):
    global BASE,TILT
    v=mat('verm','#a3232f',.28,.1,verniz=.6)
    if n=='pino':
        esf((0,0,.22),.25,v,96);bpy.ops.mesh.primitive_cone_add(radius1=.0,radius2=.2284,depth=.513,location=(0,0,-.1385),vertices=96);poe(C.object,v);cil((0,-.235,.22),.10,.05,mar_,'y',.012,96);toro((0,0,-.40),.17,.014,our);TILT=-10
    if n=='chave':
        toro((0,0,.27),.15,.045,our,(math.pi/2,0,0));cil((0,0,-.10),.038,.50,our,'z',.006);cil((0,0,.10),.058,.05,our,'z',.008);caixa((.085,0,-.30),(.13,.05,.05),our,.008);caixa((.07,0,-.21),(.10,.05,.045),our,.008);toro((0,.02,.45),.07,.012,aco,(0,math.pi/2,.5))
        for o in list(S.collection.objects):o.matrix_world=Matrix.Rotation(math.radians(-32),4,'Y')@o.matrix_world
        BASE=18
def extra2(n):
    global BASE,TILT
    if n=='predio':
        pa=mat('parede','#e9dfca',.6);vi=mat('vidro','#1d3a66',.12,.2,verniz=.6);lu=mat('luzj','#ffd98a',.4,em=1.6);caixa((0,0,0),(.50,.42,1.0),pa,.015);caixa((0,0,.52),(.55,.47,.05),az,.012);caixa((0,0,-.53),(.60,.52,.06),az,.012);caixa((0,-.215,-.42),(.13,.02,.17),our,.006)
        for r in range(5):
            for c in range(3):
                z=.38-.17*r;x=-.155+.155*c
                if r==4 and c==1:continue
                m=lu if (r*3+c)%5==1 else vi;caixa((x,-.212,z),(.095,.016,.105),m,.004);caixa((x,-.225,z-.062),(.115,.035,.014),our,.003)
                if c<2:caixa((.252,-.09+.18*c,z),(.016,.095,.105),vi if (r+c)%3 else lu,.004)
        BASE=-24;TILT=-10
    if n=='caixa':modelo('cardboard_box_01',(0,0,0),larg=1);BASE=26;TILT=-20
def extra3(n):
    global BASE,TILT,AMPL
    if n in('tv','tvx'):
        ma=mat('madeira','#3a2214',.38,.0,verniz=.5);caixa((0,0,0),(1.24,.46,.90),ma,.05);caixa((0,-.225,0),(1.16,.03,.82),mat('frente','#2a2420',.5),.03);caixa((-.13,-.238,0),(.86,.03,.68),mat('bor','#c9b183',.25,1),.05)
        m=bpy.data.materials.new('tela');m.use_nodes=True;t=m.node_tree;b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED');i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(B+('ref/tv.png' if n=='tv' else 'ref/chuvisco.png'));t.links.new(i.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.95;b.inputs['Base Color'].default_value=(0,0,0,1);b.inputs['Roughness'].default_value=.22
        bpy.ops.mesh.primitive_plane_add(size=1,location=(-.13,-.2565,0),rotation=(math.pi/2,0,0));o=C.object;o.scale=(.80,.60,1);o.data.materials.append(m)
        for z in(.22,.02):cil((.42,-.262,z),.065,.05,mat('bot','#d8cfbb',.35),'y',.01);caixa((.42,-.29,z),(.014,.02,.09),our,.004)
        for k in range(6):caixa((.42,-.243,-.14-.035*k),(.16,.012,.012),mat('gr','#0e0c0b',.6),.003)
        for x in(-.45,.45):cil((x,0,-.50),.03,.12,ma,'z',.006)
        for d in(-1,1):tubo([Vector((0,.05,.45)),Vector((.16*d,.05,.66)),Vector((.32*d,.05,.87))],.009,aco);esf((.32*d,.05,.87),.022,aco)
        BASE=-10;TILT=-5;AMPL=10
def extra4(n):
    global BASE,TILT,AMPL
    if n=='maleta':
        co_=mat('couro','#4a2413',.42,.0,verniz=.35);cl=mat('couro2','#2c140a',.5)
        caixa((0,0,0),(1.24,.36,.82),co_,.06);caixa((0,-.005,.10),(1.262,.375,.022),cl,.006)
        for x in(-.36,.36):
            caixa((x,-.192,.10),(.17,.03,.15),our,.012);caixa((x,-.212,.075),(.09,.02,.06),aco,.008);caixa((x,-.005,-.18),(.075,.382,.46),cl,.01)
        for x in(-.62,.62):
            for z in(-.41,.41):
                for y_ in(-.18,.18):esf((x*.965,y_*.90,z*.955),.034,our)
        for x in(-.19,.19):caixa((x,0,.425),(.07,.09,.05),our,.01)
        tubo([Vector((-.19,0,.43)),Vector((-.18,0,.54)),Vector((-.10,0,.60)),Vector((.10,0,.60)),Vector((.18,0,.54)),Vector((.19,0,.43))],.034,cl)
        BASE=-24;TILT=-14
    if n=='balde':
        br=mat('lata','#c8ccd4',.25,1);ro=mat('rot','#16294d',.45);ti=mat('tinta','#c9a45c',.18,verniz=.9);ca=mat('cabo','#7a2230',.35,verniz=.5);la=mat('la','#d9bb7a',.85)
        cil((0,0,-.12),.43,.84,br,'z',.012);cil((0,0,-.14),.435,.52,ro,'z',.004);cil((0,0,.305),.445,.035,br,'z',.01);cil((0,0,.318),.40,.03,ti,'z',.004)
        for a_,q in((-1.95,.34),(-1.62,.20),(-1.35,.44),(-1.1,.16)):
            x,y_=.437*math.cos(a_),.437*math.sin(a_);tubo([Vector((x*.93,y_*.93,.325)),Vector((x*1.02,y_*1.02,.315)),Vector((x*1.02,y_*1.02,.30-q))],.030,ti);esf((x*1.02,y_*1.02,.30-q),.036,ti)
        tubo([Vector((-.44,0,.24)),Vector((-.42,.10,.0)),Vector((-.25,.42,-.16)),Vector((.25,.42,-.16)),Vector((.42,.10,0)),Vector((.44,0,.24))],.012,aco)
        cil((.02,-.02,.50),.115,.62,la,'x',.03);tubo([Vector((.33,-.02,.50)),Vector((.44,-.02,.50)),Vector((.44,-.02,.72)),Vector((.10,-.02,.76)),Vector((.10,-.02,.86))],.013,aco);cil((.10,-.02,1.02),.042,.34,ca,'z',.02)
        BASE=-12;TILT=-16
    if n=='furo':
        import random as rr;rr.seed(4);pa=mat('reboco','#e6dcc8',.85);ti=mat('tijolo','#a4553a',.9);es=mat('esc','#120c09',.95);rj=mat('massa','#b9ab93',.95)
        import bmesh
        def forma(r0,am,se,N_=60):
            rr.seed(se);h=[(rr.uniform(0,6.28),rr.uniform(.4,1)/k) for k in range(1,12)];o=[]
            for i in range(N_):
                q=2*math.pi*i/N_;r_=r0*(1+am*sum(c*math.sin((k+1)*q+f) for k,(f,c) in enumerate(h))+am*.22*(rr.random()-.5));o.append((r_*math.cos(q),r_*math.sin(q)*.92))
            return o
        def laje(y0,y1,L,m,pts):
            me=bpy.data.meshes.new('l');o=bpy.data.objects.new('l',me);S.collection.objects.link(o);N_=len(pts);V=[];F=[]
            def borda(q):c,s_=math.cos(q),math.sin(q);k=L/2/max(abs(c),abs(s_));return (c*k,s_*k)
            an=[math.atan2(z,x) for x,z in pts];ex=[borda(q) for q in an]
            for q in(math.pi/4,3*math.pi/4,-math.pi/4,-3*math.pi/4):
                j=min(range(N_),key=lambda i:abs(math.atan2(math.sin(an[i]-q),math.cos(an[i]-q))));ex[j]=(L/2*(1 if math.cos(q)>0 else -1),L/2*(1 if math.sin(q)>0 else -1))
            for y_ in(y0,y1):V+=[(x,y_,z) for x,z in pts]+[(x,y_,z) for x,z in ex]
            for i in range(N_):
                j=(i+1)%N_;F+=[[i,j,N_+j,N_+i],[2*N_+j,2*N_+i,3*N_+i,3*N_+j],[i,2*N_+i,2*N_+j,j],[N_+j,3*N_+j,3*N_+i,N_+i]]
            me.from_pydata(V,[],F);bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free();me.materials.append(m);return o
        tj=mat('tijolo2','#8f4630',.92);rjt=mat('junta','#a89a84',.95);bor=mat('borda','#cbbfa8',.95)
        laje(-.13,-.112,1.3,pa,forma(.36,.13,4));laje(-.112,-.05,1.299,bor,forma(.335,.13,4))
        laje(-.05,.05,1.29,tj,forma(.235,.17,11));caixa((0,.12,0),(1.28,.10,1.28),es,.004)
        for z in(-.24,-.10,.04,.18,.31):caixa((-.33,-.052,z),(.24,.006,.016),rjt,.001);caixa((.33,-.052,z),(.24,.006,.016),rjt,.001)
        for x,z in((-.29,-.03),(.30,.11),(.28,-.17),(-.26,.25),(-.02,-.31),(.04,.29)):caixa((x,-.052,z),(.016,.006,.13),rjt,.001)
        rr.seed(8)
        for a_,L in((.55,.28),(2.35,.34),(3.75,.24),(5.35,.38)):
            p=[];r_=.34;an=a_
            while r_<.34+L:p.append(Vector((r_*math.cos(an),-.1305,r_*math.sin(an))));r_+=.05;an+=(rr.random()-.5)*.22
            tubo(p,.0035,es)
        BASE=-18;TILT=-6;AMPL=12
def extra5(n):
    global BASE,TILT,AMPL
    if n!='estatua':return
    import bmesh
    m=bpy.data.materials.new('bronze');m.use_nodes=True;t=m.node_tree;b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED');b.inputs['Metallic'].default_value=.92
    no=t.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=5;no.inputs['Detail'].default_value=8;ge=t.nodes.new('ShaderNodeNewGeometry');ra=t.nodes.new('ShaderNodeValToRGB');ra.color_ramp.elements[0].position=.40;ra.color_ramp.elements[0].color=(.022,.032,.026,1);ra.color_ramp.elements[1].position=.66;ra.color_ramp.elements[1].color=(.125,.070,.032,1);t.links.new(no.outputs[0],ra.inputs[0]);mx=t.nodes.new('ShaderNodeMix');mx.data_type='RGBA';r2=t.nodes.new('ShaderNodeValToRGB');r2.color_ramp.elements[0].position=.50;r2.color_ramp.elements[1].position=.60;t.links.new(ge.outputs['Pointiness'],r2.inputs[0]);t.links.new(r2.outputs[0],mx.inputs[0]);t.links.new(ra.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(.42,.26,.11,1);t.links.new(mx.outputs[2],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=.36;n2=t.nodes.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=38;bu=t.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.10;bu.inputs['Distance'].default_value=.02;t.links.new(n2.outputs[0],bu.inputs['Height']);t.links.new(bu.outputs[0],b.inputs['Normal'])
    def boneco(fn,pos,gi,vox=.0115,liso=6):
        EF=[]
        for sb in(3,5):t0=bmesh.new();bmesh.ops.create_icosphere(t0,subdivisions=sb,radius=1);EF.append((np.array([v.co[:] for v in t0.verts]),np.array([[v.index for v in f.verts] for f in t0.faces])));t0.free()
        VV=[];FF=[];nv=[0]
        def junta_(P_,F_):VV.append(P_);FF.extend((F_+nv[0]).tolist());nv[0]+=len(P_)
        def el(c,r,rot=None):
            r=(r,)*3 if not isinstance(r,tuple) else r;TV_,TF_=EF[max(r)>.125];P_=TV_*np.array(r)
            if rot is not None:P_=P_@np.array(rot.to_3x3()).T
            junta_(P_+np.array(c),TF_)
        def cap(a,b_,r1,r2,ach=1):
            a,b_=Vector(a),Vector(b_);k=max(2,int((b_-a).length/(min(r1,r2)*.28)))
            for i in range(k+1):
                u=i/k;r_=r1+(r2-r1)*u;el(a.lerp(b_,u),(r_,r_*ach,r_))
        def bloco(c,s_,rot=None):junta_(np.array([(x,y,z) for x in(-.5,.5) for y in(-.5,.5) for z in(-.5,.5)])*np.array(s_)+np.array(c),np.array([[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]]))
        def mao(c,d,lado):   # palma para cima, dedos na direção d
            c=Vector(c);d=Vector(d).normalized();l=Vector((-d.y,d.x,0)).normalized();ro=d.to_track_quat('X','Z').to_matrix().to_4x4();el(c,(.075,.06,.028),ro)
            for i in range(4):cap(c+d*.055+l*(.040-.027*i),c+d*(.150-.012*abs(i-1.3))+l*(.052-.034*i)+Vector((0,0,.022)),.0155,.0125)
            cap(c+l*.045*lado,c+l*.095*lado+d*.055+Vector((0,0,.03)),.018,.014)
        fn(el,cap,bloco,mao);me=bpy.data.meshes.new('e');me.from_pydata(np.concatenate(VV).tolist(),[],FF);me.update();o=bpy.data.objects.new('e',me);S.collection.objects.link(o);o.data.materials.append(m)
        k=o.modifiers.new('r','REMESH');k.mode='VOXEL';k.voxel_size=vox;k.use_smooth_shade=True;z=o.modifiers.new('s','SMOOTH');z.factor=.5;z.iterations=liso
        o.location=pos;o.rotation_euler=(0,0,gi);C.view_layer.update();me2=bpy.data.meshes.new_from_object(o.evaluated_get(C.evaluated_depsgraph_get()));o.modifiers.clear();o.data=me2;print('malha',len(me2.vertices),flush=True);return o
    R_=lambda x=0,y=0,z=0:Matrix.Rotation(z,4,'Z')@Matrix.Rotation(y,4,'Y')@Matrix.Rotation(x,4,'X')
    def gordo(el,cap,bloco,mao):
        for q in(-1,1):
            el((.15*q,-.07,.05),(.085,.165,.06));cap((.15*q,0,.10),(.15*q,0,.78),.105,.155)
            for z in(.16,.22):el((.15*q,-.01,z),(.118,.122,.018))
        el((0,-.02,.90),(.375,.34,.20));el((0,-.10,1.05),(.36,.36,.33));el((0,0,1.27),(.31,.25,.24));cap((-.25,0,1.41),(.25,0,1.41),.12,.12)
        # paletó aberto: abas e lapelas
        for q in(-1,1):
            # borda do paletó aberto e lapela, contínuas
            for i in range(70):
                u=i/69;z=1.46-.70*u;x=q*(.045+.17*np.sin(min(1,u*1.25)*1.57));y_=-.10-(.36**2*max(0,1-((z-1.05)/.345)**2)*max(0,1-(x/.37)**2)/1)**.5 if abs(z-1.05)<.34 else -.235;y_=min(y_,-.215);el((x,y_,z),(.020,.026,.018))
                if u<.42:w=.058*np.sin(u/.42*3.1);el((x+q*w*.6,y_+.012,z),(.018+w*.75,.020,.016),R_(z=q*.55))
        for i in range(70):
            u=i/69;z=1.45-.40*u;y_=min(-.225,-.10-.36*max(0,1-((z-1.05)/.345)**2)**.5 if abs(z-1.05)<.34 else -.225);el((0,y_-.012,z),((.020+.034*u) if u<.88 else .054*(1-u)/.12+.004,.016,.012))
        el((0,-.250,1.465),(.036,.03,.03))
        for z in(1.02,.92):el((.0,-.452+.02*(1.02-z)*10*.3,z-.07),.017)
        el((0,.0,1.55),(.125,.12,.10));el((0,-.02,1.76),(.172,.185,.205));el((0,-.05,1.67),(.175,.165,.125));el((0,-.03,1.60),(.14,.13,.07))
        el((0,.03,1.85),(.178,.18,.135));
        for q in(-1,1):
            el((q*.178,.0,1.75),(.022,.04,.052));el((q*.165,.045,1.80),(.035,.10,.11));cap((q*.012,-.232,1.690),(q*.082,-.205,1.672),.021,.012);el((q*.066,-.186,1.775),(.030,.022,.022));cap((q*.03,-.205,1.835),(q*.105,-.175,1.838),.012,.010);el((q*.10,-.165,1.70),(.055,.045,.05))
        el((0,-.215,1.728),(.036,.045,.035));cap((-.035,-.205,1.638),(.035,-.205,1.638),.013,.013)
        # braço que cobra
        cap((.31,0,1.40),(.44,-.20,1.17),.105,.085);cap((.44,-.20,1.17),(.36,-.56,1.24),.082,.062);el((.355,-.575,1.243),(.075,.05,.075));mao((.345,-.665,1.255),(-.05,-1,.06),1)
        # braço da maleta
        cap((-.31,0,1.40),(-.47,.02,1.12),.105,.085);cap((-.47,.02,1.12),(-.48,-.05,.86),.082,.064);el((-.48,-.06,.80),(.05,.07,.055))
        bloco((-.49,-.06,.52),(.13,.56,.36));bloco((-.49,-.06,.60),(.142,.57,.014))
        for y_ in(-.12,.12):bloco((-.49,-.06+y_,.725),(.03,.025,.07))
        cap((-.49,-.18,.765),(-.49,.06,.765),.018,.018)
        for y_ in(-.17,.17):bloco((-.565,-.06+y_,.60),(.02,.06,.07))
    def magro(el,cap,bloco,mao):
        for q in(-1,1):
            el((.105*q,-.06,.045),(.065,.145,.05));cap((.105*q,.0,.10),(.10*q,-.02,.52),.066,.072);cap((.10*q,-.02,.52),(.075*q,0,.95),.074,.092)
            for z in(.14,.19,.55):el((.105*q,-.012,z),(.080,.082,.014))
            # bolso para fora
            for i in range(7):u=i/6;el((q*(.175+.055*u),-.045,.93-.15*u),(.030+.022*np.sin(u*2.6),.045+.030*np.sin(u*2.6),.024))
        el((0,0,.97),(.165,.125,.09));cap((0,0,1.0),(0,.01,1.36),.140,.165,.78);cap((-.17,.01,1.43),(.17,.01,1.43),.085,.085)
        for i in range(6):el((0,-.118-.01*np.sin(i),1.04+.07*i),(.012,.012,.010))
        for q in(-1,1):cap((q*.03,-.115,1.47),(q*.10,-.105,1.42),.028,.018)
        el((0,0,1.02),(.172,.135,.022));cap((0,.0,1.45),(0,-.02,1.60),.062,.060)
        el((0,-.03,1.755),(.118,.140,.165));el((0,-.06,1.665),(.095,.10,.075))
        for q in(-1,1):
            el((q*.120,-.01,1.75),(.018,.034,.045));cap((q*.010,-.172,1.700),(q*.085,-.140,1.678),.018,.010);el((q*.048,-.152,1.785),(.024,.018,.017));cap((q*.020,-.165,1.822),(q*.085,-.135,1.838),.010,.009);el((q*.118,.03,1.70),(.022,.06,.07))
        el((0,-.182,1.742),(.024,.048,.036));el((0,-.158,1.648),(.026,.014,.012));el((0,.07,1.70),(.10,.07,.11))
        # chapéu
        for i in range(9):u=i/8;el((0,-.01,1.855+.115*u),(.140-.020*u,.155-.02*u,.022))
        for i in range(28):
            q=2*math.pi*i/28;
            for k_ in range(3):el((np.cos(q)*(.150+.028*k_),-.01+np.sin(q)*(.165+.028*k_),1.850-.014*k_),(.026,.026,.011))
        for q in(-1,1):
            cap((q*.20,.01,1.42),(q*.31,-.02,1.17),.072,.058);cap((q*.31,-.02,1.17),(q*.42,-.22,1.31),.054,.040);el((q*.422,-.225,1.312),(.050,.046,.04));mao((q*.455,-.285,1.325),(q*.62,-.70,.12),-q)
    import mathutils
    boneco(gordo,(-.56,.0,0),math.radians(48));boneco(magro,(.70,-.02,0),math.radians(-30),.0095,3)
    # óculos redondos (grupo do cobrador)
    e_=Matrix.Translation((-.56,0,0))@Matrix.Rotation(math.radians(48),4,'Z')
    def arame(p,r_):tubo([e_@Vector(v_) for v_ in p],r_,our)
    for q in(-1,1):arame([(q*.068+.047*math.cos(a_),-.222+.02*abs(math.cos(a_))*(1 if q*math.cos(a_)>0 else 0),1.775+.047*math.sin(a_)) for a_ in[2*math.pi*i/20 for i in range(22)]],.0065);arame([(q*.115,-.205,1.78),(q*.165,-.12,1.785),(q*.185,.0,1.775)],.005)
    arame([(-.022,-.224,1.785),(0,-.232,1.792),(.022,-.224,1.785)],.0055)
    pe=mat('pedra','#23262b',.32,.0,verniz=.5);caixa((0,-.05,-.055),(2.30,1.15,.11),m,.02);caixa((0,-.05,-.27),(2.44,1.28,.34),pe,.025);caixa((0,-.698,-.265),(1.15,.02,.21),our,.008);texto('14 MESES DE ALUGUEL',.098,(0,-.712,-.265),mat('grav','#20160a',.5),.003,fonte=B+'inter.otf')
    BASE=-3;TILT=4;AMPL=8
def np_(a,b,n):return[a+(b-a)*i/(n-1) for i in range(n)]
obj(A[0]);extra(A[0]);extra2(A[0]);extra3(A[0]);extra4(A[0]);extra5(A[0]);C.view_layer.update()
dg=C.evaluated_depsgraph_get()
ms=[o for o in S.objects if o.type in('MESH','CURVE','FONT')];v=[o.matrix_world@Vector(c) for o in ms for c in o.bound_box];ce=Vector([(min(q[i] for q in v)+max(q[i] for q in v))/2 for i in range(3)]);ra=max((q-ce).length for q in v)
e=bpy.data.objects.new('eixo',None);S.collection.objects.link(e)
for o in list(S.objects):
    if o.parent is None and o!=e:o.matrix_world=Matrix.Scale(1/ra,4)@Matrix.Translation(-ce)@o.matrix_world;w=o.matrix_world.copy();o.parent=e;o.matrix_parent_inverse=Matrix.Identity(4);o.matrix_world=w
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co;co.location=(0,-6.2,0);co.rotation_euler=(math.pi/2,0,0);cam.sensor_width=36;cam.lens=36*6.2/2.08*(1.33 if A[0]=='estatua' else 1)
area((-2.6,-3.2,3.2),(0,0,0),(2.2,2.2),330,'#fff1dc');area((3.2,-1.2,1.2),(0,0,0),(.8,2.6),170,'#cfdcff');area((0,2.6,2.6),(0,0,.2),(2.4,.8),240,'#ffe2b0');area((0,-4,-2.6),(0,0,0),(3,1),40,'#ffffff');area((.6,-7.5,1.4),(0,0,0),(5,3.4),420,'#fff3e2')
S.world=bpy.data.worlds.new('w');S.world.use_nodes=True;nt=S.world.node_tree;ev=nt.nodes.new('ShaderNodeTexEnvironment');ev.image=bpy.data.images.load(B+'t/studio_small_09.hdr');nt.links.new(ev.outputs[0],nt.nodes['Background'].inputs[0]);nt.nodes['Background'].inputs[1].default_value=.7
r=S.render;r.engine='CYCLES';r.resolution_x=r.resolution_y=640;r.resolution_percentage=int(A[1]);r.film_transparent=True;r.use_persistent_data=True;y=S.cycles;y.samples=int(A[2]);y.use_denoising=True;y.denoiser='OPENIMAGEDENOISE';y.max_bounces=5;y.use_adaptive_sampling=True;y.adaptive_threshold=.04;y.sample_clamp_indirect=4
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=(-.15 if A[0]=='estatua' else .2);r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA'
for i in range(NV):
    u=0 if NV==1 else 2*i/(NV-1)-1;e.rotation_euler=(math.radians(-TILT),0,math.radians(BASE+AMPL*u));r.filepath=A[3]+(f'-{i:02d}.png' if NV>1 else '.png');bpy.ops.render.render(write_still=True)
