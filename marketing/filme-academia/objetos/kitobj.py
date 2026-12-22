import bpy,sys,math,random,os
from mathutils import Vector,Matrix,Euler,noise
A=sys.argv[sys.argv.index('--')+1:];MES,PCT,AM,OUT=A[0],int(A[1]),int(A[2]),A[3]
R=random.Random(7);B=os.path.expanduser('~/b3d/')
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=bpy.context
def srgb(h):h=h.lstrip('#');return tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/255/12.92 for i in(0,2,4))+(1,)
def mat(n,cor='#888888',rug=.5,met=0,tex=None,esc=1,tinta=None,em=0,rel=.5,verniz=0,sheen=0,trans=0):
    m=bpy.data.materials.get(n)
    if m:return m
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];I=b.inputs
    I['Base Color'].default_value=srgb(cor);I['Roughness'].default_value=rug;I['Metallic'].default_value=met;I['Coat Weight'].default_value=verniz;I['Sheen Weight'].default_value=sheen;I['Transmission Weight'].default_value=trans
    if em:I['Emission Color'].default_value=srgb(cor);I['Emission Strength'].default_value=em
    if False:
        co=t.nodes.new('ShaderNodeTexCoord');g=t.nodes.new('ShaderNodeNewGeometry')
        def no(e,d,dist=0,al=None):
            n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=e;n.inputs['Detail'].default_value=d;n.inputs['Distortion'].default_value=dist
            if al:mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=al;t.links.new(g.outputs['Position'],mp.inputs[0]);t.links.new(mp.outputs[0],n.inputs[0])
            else:t.links.new(g.outputs['Position'],n.inputs[0])
            return n.outputs[0]
        def mr(x,a,b,c,d):
            m_=t.nodes.new('ShaderNodeMapRange');m_.inputs[1].default_value=a;m_.inputs[2].default_value=b;m_.inputs[3].default_value=c;m_.inputs[4].default_value=d;t.links.new(x,m_.inputs[0]);return m_.outputs[0]
        def soma(a,b,op='ADD'):
            m_=t.nodes.new('ShaderNodeMath');m_.operation=op;t.links.new(a,m_.inputs[0]);t.links.new(b,m_.inputs[1]);return m_.outputs[0]
        man=no(9,8,1.2);ris=no(60,3,0,(1,14,1));k_=.55 if met<.5 else 1
        ru=soma(mr(man,.35,.68,max(.05,rug-.10),min(1,rug+.20)),mr(ris,.62,.75,0,.16));t.links.new(ru,I['Roughness'])
        mu=t.nodes.new('ShaderNodeMix');mu.data_type='RGBA';mu.inputs[6].default_value=srgb(cor);c0=srgb(cor);mu.inputs[7].default_value=tuple(min(1,.72*c+.035) for c in c0[:3])+(1,);t.links.new(mr(no(14,9,.6),.48,.75,0,.28),mu.inputs[0]);t.links.new(mu.outputs[2],I['Base Color'])
        bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.10 if met<.5 else .04;bp.inputs['Distance'].default_value=.002;t.links.new(no(260 if met<.5 else 90,4),bp.inputs['Height']);t.links.new(bp.outputs[0],I['Normal']) if met<.5 else None
    if tex:
        co=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(esc,)*3;t.links.new(co.outputs['Object'],mp.inputs[0])
        def img(k,nc):
            p=B+f't/{tex}/{k}.jpg'
            if not os.path.exists(p):return
            n=t.nodes.new('ShaderNodeTexImage');n.image=bpy.data.images.load(p,check_existing=True);n.projection='BOX';n.projection_blend=.2
            if nc:n.image.colorspace_settings.name='Non-Color'
            t.links.new(mp.outputs[0],n.inputs[0]);return n
        d=img('Diffuse',0)
        if d:
            if tinta:
                bw=t.nodes.new('ShaderNodeRGBToBW');t.links.new(d.outputs[0],bw.inputs[0]);r=t.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=0;r.inputs[2].default_value=.8;r.inputs[3].default_value=.45;r.inputs[4].default_value=1.35;t.links.new(bw.outputs[0],r.inputs[0])
                x=t.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;x.inputs[6].default_value=srgb(tinta);t.links.new(r.outputs[0],x.inputs[7]);t.links.new(x.outputs[2],I['Base Color'])
            else:t.links.new(d.outputs[0],I['Base Color'])
        q=img('Rough',1)
        if q:t.links.new(q.outputs[0],I['Roughness'])
        q=img('nor_gl',1)
        if q:nm=t.nodes.new('ShaderNodeNormalMap');nm.inputs[0].default_value=rel;t.links.new(q.outputs[0],nm.inputs[1]);t.links.new(nm.outputs[0],I['Normal'])
    return m
def poe(o,m,chanfro=0,seg=3,suave=True):
    o.data.materials.clear();o.data.materials.append(m)
    if chanfro:x=o.modifiers.new('b','BEVEL');x.width=chanfro;x.segments=seg;x.limit_method='ANGLE'
    if suave:
        for p in o.data.polygons:p.use_smooth=True
        if chanfro:x=o.modifiers.new('n','WEIGHTED_NORMAL')
    return o
def caixa(p,d,m,ch=.006,rz=0,rx=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=p,rotation=(rx,0,rz));o=C.object;o.scale=d;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);return poe(o,m,ch)
def cil(p,r,h,m,eixo='z',ch=.004,v=64):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=p,vertices=v,rotation={'z':(0,0,0),'x':(0,math.pi/2,0),'y':(math.pi/2,0,0)}[eixo]);return poe(C.object,m,ch)
def esf(p,r,m,seg=48,esc=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=p,segments=seg,ring_count=seg//2);C.object.scale=esc;return poe(C.object,m)
def toro(p,R_,r,m,rot=(0,0,0),esc=(1,1,1)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R_,minor_radius=r,location=p,rotation=rot,major_segments=64,minor_segments=20);C.object.scale=esc;return poe(C.object,m)
def tubo(pts,r,m,cic=False):
    c=bpy.data.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=4;s=c.splines.new('BEZIER');s.bezier_points.add(len(pts)-1);s.use_cyclic_u=cic
    for b,p in zip(s.bezier_points,pts):b.co=p;b.handle_left_type=b.handle_right_type='AUTO'
    o=bpy.data.objects.new('tubo',c);S.collection.objects.link(o);c.materials.append(m);return o
def area(p,alvo,tam,w,cor,grupo='',spread=180):
    l=bpy.data.lights.new('l','AREA');l.shape='RECTANGLE';l.size,l.size_y=tam;l.energy=w;l.color=srgb(cor)[:3];l.spread=math.radians(spread);o=bpy.data.objects.new('l',l);S.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(alvo)-Vector(p)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;o.lightgroup=grupo;return o
def ponto(p,w,cor,r=.02,grupo=''):
    l=bpy.data.lights.new('p','POINT');l.energy=w;l.color=srgb(cor)[:3];l.shadow_soft_size=r;o=bpy.data.objects.new('p',l);S.collection.objects.link(o);o.location=p;o.lightgroup=grupo;return o
def modelo(n,p,alt=None,larg=None,rz=0,filtro=None):
    a=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=B+f'm/{n}/{n}.gltf');N=[o for o in bpy.data.objects if o not in a]
    if filtro is not None:
        ms=sorted([o for o in N if o.type=='MESH'],key=lambda o:o.name);print('@',n,[(o.name,[round(x,2) for x in o.dimensions]) for o in ms]);k=ms[filtro%len(ms)]
        for o in ms:
            if o!=k:bpy.data.objects.remove(o)
        N=[k];k.parent=None
    C.view_layer.update();ms=[o for o in N if o.type=='MESH'];v=[o.matrix_world@Vector(c) for o in ms for c in o.bound_box];mn=Vector([min(q[i] for q in v) for i in range(3)]);mx=Vector([max(q[i] for q in v) for i in range(3)]);d=mx-mn;k=alt/d.z if alt else larg/d.x if larg else 1
    if filtro is None:print('@',n,[round(x,2) for x in d])
    M=Matrix.Translation(p)@Matrix.Rotation(rz,4,'Z')@Matrix.Scale(k,4)@Matrix.Translation(-Vector(((mn.x+mx.x)/2,(mn.y+mx.y)/2,mn.z)))
    for o in N:
        if o.parent is None:o.matrix_world=M@o.matrix_world
    C.view_layer.update();return ms
def pano(cx,y,z,larg,frente,tras,m,sem=0,raio=.03,esp=.006):   # toalha dobrada sobre a barra
    nu,nv=46,90;V,F=[],[];L=frente+tras+math.pi*raio
    for j in range(nv+1):
        s=j/nv*L
        for i in range(nu+1):
            u=i/nu-.5
            if s<frente:h=frente-s;yy,zz=-raio,-h;q=h/frente
            elif s<frente+math.pi*raio:a=(s-frente)/raio;yy,zz=-raio*math.cos(a),raio*math.sin(a);q=0
            else:h=s-frente-math.pi*raio;yy,zz=raio,-h;q=h/tras
            d=.013*q**.7*(math.sin(u*13+sem+1.5*q)+.8*math.sin(u*29+2.3*sem-2*q+2*noise.noise(Vector((u*2,sem,0)))))+.03*q*noise.noise(Vector((u*3+sem,s*4,1)))
            V.append((cx+u*larg*(1-.10*q*math.sin(sem+2))+.012*noise.noise(Vector((s*5,sem,u))),y+yy*(1+.9*q)+d,z+zz))
    for j in range(nv):
        for i in range(nu):a=j*(nu+1)+i;F.append((a,a+1,a+nu+2,a+nu+1))
    me=bpy.data.meshes.new('p');me.from_pydata(V,[],F);o=bpy.data.objects.new('p',me);S.collection.objects.link(o);poe(o,m);x=o.modifiers.new('s','SOLIDIFY');x.thickness=esp;x=o.modifiers.new('u','SUBSURF');x.levels=x.render_levels=1;return o
# ---------- academia ----------
aco=mat('aco','#c9ccd2',.22,1);preto=mat('preto','#101216',.42);grafite=mat('grafite','#1d2027',.35,.6);borr=mat('borracha','#15161a',.55,tex=None);ouro=mat('ouro','#C9A25C',.28,1)
BY,BZ=.42,1.36
def barra():
    for s in(-1,1):
        caixa((s*.60,BY+.09,.90),(.07,.07,1.80),grafite,.006);caixa((s*.60,BY-.05,BZ-.045),(.075,.16,.035),grafite,.005);caixa((s*.60,BY-.125,BZ-.01),(.075,.02,.09),grafite,.005)
        caixa((s*.60,BY+.05,.035),(.09,.75,.07),grafite,.008)
        for k in range(14):cil((s*.60,BY+.052,.35+k*.1),.011,.004,preto,'y',0,24)
        x=.745
        for r,e,m in((.225,.062,mat('disco1','#17191f',.5)),(.225,.05,mat('disco2','#7c1f2a',.5)),(.17,.036,mat('disco3','#C9A25C',.45))):
            cil((s*(x+e/2),BY,BZ),r,e,m,'x',.012);cil((s*(x+e/2),BY,BZ),r*.62,e+.004,m,'x',.004);cil((s*(x+e/2),BY,BZ),.05,e+.012,aco,'x',.003);x+=e+.004
        cil((s*(x+.02),BY,BZ),.034,.03,aco,'x');cil((s*.92,BY,BZ),.025,.40,aco,'x');cil((s*.715,BY,BZ),.036,.03,aco,'x')
    cil((0,BY,BZ),.0145,1.5,aco,'x',.001);caixa((0,BY+.09,1.77),(1.27,.07,.07),grafite,.006)
def kettle(p,k,cor,rz=0):
    m=mat('k'+cor,cor,.45,.2);esf((p[0],p[1],p[2]+.098*k),.105*k,m,64,(1,1,.95));cil((p[0],p[1],p[2]+.008*k),.07*k,.016*k,m)
    pts=[Vector((-.062,0,.165)),Vector((-.078,0,.225)),Vector((-.045,0,.272)),Vector((.045,0,.272)),Vector((.078,0,.225)),Vector((.062,0,.165))];tubo([Vector(p)+Matrix.Rotation(rz,3,'Z')@(q*k) for q in pts],.0165*k,m)
def halter(p,rz,k=1):
    a=set(bpy.data.objects)
    for s in(-1,1):
        o=cil((s*.105,0,.062),.068,.085,borr,'x',.009,6);o.rotation_euler=(math.pi/6*0,math.pi/2,0);cil((s*.149,0,.062),.03,.004,aco,'x',.001)
    cil((0,0,.062),.016,.14,aco,'x')
    M=Matrix.Translation(p)@Matrix.Rotation(rz,4,'Z')@Matrix.Scale(k,4);C.view_layer.update()
    for o in set(bpy.data.objects)-a:o.matrix_world=M@o.matrix_world
def academia():
    barra();caixa((0,.05,.008),(1.9,1.5,.016),mat('tapete',tex='rubber_tiles',esc=.8,tinta='#2a2c33'),.004)
    kettle((-.66,-.12,.016),1.15,'#7c1f2a',.3);kettle((-.42,.10,.016),.95,'#22252d',-.4);halter((.60,-.16,.016),.45,1.1);halter((.50,.12,.016),-.2,1.1)
    esf((-.86,.55,.33),.31,mat('bola','#5d779f',.32,verniz=.3),96)
# ---------- presentes, pinheiro ----------
def presente(p,d,cor,fita,rz):
    a=set(bpy.data.objects);m=mat('pr'+cor,cor,.38,verniz=.25);f=mat('ft'+fita,fita,.3,.35)
    caixa((0,0,d[2]/2),d,m,.004);caixa((0,0,d[2]-.02),(d[0]+.012,d[1]+.012,.05),m,.004);caixa((0,0,d[2]/2+.002),(.032,d[1]+.016,d[2]+.007),f,.001);caixa((0,0,d[2]/2+.002),(d[0]+.016,.032,d[2]+.007),f,.001)
    for g in(.5,2.2,3.7,5.4):
        c,s=math.cos(g),math.sin(g);toro((c*.045,s*.045,d[2]+.035),.04,.0085,f,(math.pi/2,0,g),(1,.62,1.6))
    esf((0,0,d[2]+.018),.014,f)
    M=Matrix.Translation(p)@Matrix.Rotation(rz,4,'Z');C.view_layer.update()
    for o in set(bpy.data.objects)-a:o.matrix_world=M@o.matrix_world
CORES=['#ffb45e','#ffbe70','#ffb45e','#ffc67e','#ffb866','#ffad55']
def luzinha(p,i,k=1):
    g='abc'[i%3];F=1.25 if (i//2+int(BL))%2==0 else .22;n=f'led{i%6}{F}';o=esf(p,.0062*k,mat(n,CORES[i%6],.4,em=16*F),12);o.lightgroup=g
    if i%4==0:ponto(p,.30*F,CORES[i%6],.015,g)
def pinheiro(x,y,alt,sem):
    r=random.Random(sem);ms=modelo('fir_sapling_medium',(x,y,.10),alt=alt,rz=sem,filtro=sem);[modelo('fir_sapling_medium',(x+.01*q,y+.02,.10),alt=alt*(.93-.05*q),rz=sem+1.3+1.9*q,filtro=sem+q) for q in(0,1,2)]
    cil((x,y,.09),.11,.18,mat('vaso','#C9A25C',.35,.8),'z',.008);dg=C.evaluated_depsgraph_get()
    o=ms[0];me=o.data;P=[o.matrix_world@v.co for v in me.vertices];cam=Vector((0,-3,1.2));ext=[]
    bins={}
    for p in P:
        z=(p.z-.1)/alt
        if .12<z<.95:
            rr=math.hypot(p.x-x,p.y-y);a=math.atan2(p.y-y,p.x-x)
            if math.sin(a)<.45:
                k=(int(z*15),int((a+math.pi)/(2*math.pi)*16));
                if k not in bins or rr>bins[k][0]:bins[k]=(rr,p)
    E_=sorted((v[1] for v in bins.values()),key=lambda p:(round(p.z*7),p.x));bol=[mat('b1','#8e1c2a',.12,.7,verniz=.6),mat('b2','#d2a85a',.16,1),mat('b3','#e9e2d2',.2,.3,verniz=.6),mat('b4','#27406f',.14,.7,verniz=.6)]
    for i,p in enumerate(E_):
        if i%3==0:
            R_=.030+.012*r.random();q=p+Vector((0,-.012,-R_));esf(q,R_,bol[r.randrange(4)],32);cil(q+Vector((0,0,R_+.004)),.007,.012,ouro,'z',.001,16)
        else:luzinha(p+Vector((r.uniform(-.02,.02),-.02,r.uniform(-.02,.02))),i+sem)
    top=max(P,key=lambda p:p.z);V=[];n=5
    for i in range(10):
        q=.078 if i%2==0 else .034;a=math.pi/2+i*math.pi/5;V.append((q*math.cos(a),0,q*math.sin(a)))
    V+=[(0,-.03,0),(0,.03,0)];F=[(i,(i+1)%10,10) for i in range(10)]+[((i+1)%10,i,11) for i in range(10)];me=bpy.data.meshes.new('e');me.from_pydata(V,[],F);e=bpy.data.objects.new('e',me);S.collection.objects.link(e);e.location=top+Vector((0,-.01,.05));me.materials.append(mat('estrela','#ffb04a',.25,.6,em=.9));e.lightgroup='a';ponto(top+Vector((0,-.1,.06)),2.2,'#ffc873',.05,'a')
def varal(a,b,n,cai,sem=0,k=1):
    a,b=Vector(a),Vector(b);P=[a.lerp(b,i/40)+Vector((0,0,-cai*math.sin(math.pi*i/40))) for i in range(41)];tubo(P,.0028,mat('fio','#12301f',.5))
    for i in range(n):
        u=(i+.5)/n;p=a.lerp(b,u)+Vector((0,0,-cai*math.sin(math.pi*u)-.014));luzinha(p,i+sem,1.25*k)