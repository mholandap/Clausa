# Cenário que se monta: cada grupo de objetos ganha hora e jeito de chegar. Tudo é função do quadro.
FPS=int(os.environ.get('QPS','30'));K=FPS//30;ini,fim_=map(int,os.environ['ANIM'].split('-'));JA=set();GR=[]
def G(t,mov='cai',lado=1,sep=0,ordem='z'):
    novos=[o for o in bpy.data.objects if o not in JA];JA.update(novos)
    if t is None:return
    if sep:
        novos=[o for o in novos if o.type in('MESH','CURVE','LIGHT')];C.view_layer.update();P={o:o.matrix_world.translation.copy() for o in novos};k={'z':lambda p:-p.z,'-z':lambda p:p.z,'x':lambda p:p.x}[ordem];v=[k(p) for p in P.values()] or [0];a,b=min(v),max(v)
        for o in novos:GR.append(([o],t+sep*(k(P[o])-a)/max(b-a,1e-6),mov,lado))
    elif novos:GR.append((novos,t,mov,lado))
def mola(u,f=2.6,z=5.5):return 1-math.exp(-z*u)*math.cos(2*math.pi*f*u) if u>0 else 0
def solta(u):return 1-(1-min(1,max(0,u)))**3
def pose(m,u,l):   # deslocamento, giro, escala
    if m=='cai':
        H,g=2.6,17;t1=math.sqrt(2*H/g)
        if u<t1:return (0,0,H-.5*g*u*u),(.25*l*(1-u/t1),0,.5*l*(1-u/t1)),1
        u-=t1;v=.42*g*t1*.45
        for _ in range(3):
            d=2*v/g
            if u<d:return (0,0,v*u-.5*g*u*u),(.05*l*math.sin(math.pi*u/d)*v,0,0),1
            u-=d;v*=.38
        return (0,0,0),(0,0,0),1
    if m=='voa':   # jogado de fora do quadro, em arco, e assenta
        D=.46;q=min(1,u/D);e=1-(1-q)**1.6;b=.035*math.exp(-9*(u-D))*abs(math.sin(16*(u-D))) if u>D else 0
        return (l*1.75*(1-e),-.15*(1-e),1.15*math.sin(math.pi*min(1,.5+q*.5))+b if q<1 else b),(0,l*2.2*(1-e),l*1.3*(1-e)),1
    if m=='lado':
        q=mola(u,1.5,6.5);return (l*2.3*(1-q),0,0),(0,l*.05*math.exp(-5*u)*math.sin(10*u),0),1
    if m=='enc':   # anilha encaixa na barra com batida seca
        q=min(1,u/.24);return (l*1.25*(1-q*q),0,0),(6*(1-q),0,0),1
    if m=='sobe':q=mola(u,1.7,7);return (0,0,-2.0*(1-q)),(0,0,0),1
    if m=='cresce':q=mola(u,1.5,5);return (0,0,0),(0,0,.9*(1-solta(u/.7))),max(.001,q)
    if m=='pop':return (0,0,0),(0,0,0),max(.001,mola(u,3.2,9))
    if m=='desce':q=mola(u,1.6,6);return (0,0,.7*(1-q)),(0,0,0),1
def anima():
    C.view_layer.update()
    for objs,t,m,l in GR:
        f0=K*round(t*30)
        for o in objs:
            if t>0:
                o.hide_render=True;o.keyframe_insert('hide_render',frame=-1);o.hide_render=False;o.keyframe_insert('hide_render',frame=max(f0,0))
        if m=='acende':
            for mt in {s.material for o in objs if hasattr(o,'material_slots') for s in o.material_slots}|{o.data.materials[0] for o in objs if o.type=='FONT'}:
                i=mt.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'];v=i.default_value
                for df,k in((0,.05),(1,1.1),(3,.12),(5,.9),(7,.25),(9,1)):i.default_value=v*k;i.keyframe_insert('default_value',frame=f0+df*K)
            continue
        if m=='luz':
            for o in objs:
                v=o.data.energy
                for df,k in((-1,.12),(4,.12),(12,1)):o.data.energy=v*k;o.data.keyframe_insert('energy',frame=f0+df*K)
                o.animation_data_clear();o.hide_render=False
            continue
        ls=[o for o in objs if o.type=='LIGHT']
        for o in ls:
            v=o.data.energy;o.data.energy=0;o.data.keyframe_insert('energy',frame=f0);o.data.energy=v;o.data.keyframe_insert('energy',frame=f0+3*K)
        vs=[o.matrix_world@Vector(c) for o in objs if o.type in('MESH','CURVE') for c in o.bound_box]
        if not vs:continue
        piv=Vector([(min(v[i] for v in vs)+max(v[i] for v in vs))/2 for i in(0,1)]+[min(v.z for v in vs)])
        if m in('pop','enc','voa'):piv.z=(min(v.z for v in vs)+max(v.z for v in vs))/2
        e=bpy.data.objects.new('g',None);S.collection.objects.link(e);e.location=piv;gs=set(objs)
        for o in objs:
            if o.parent is None or o.parent not in gs:
                w=o.matrix_world.copy();o.parent=e;o.matrix_parent_inverse=Matrix.Translation(-piv);o.matrix_basis=w
        for f in range(max(f0,0),fim_+2):
            d,r_,s=pose(m,f/FPS-t,l);e.location=piv+Vector(d);e.rotation_euler=r_;e.scale=(s,)*3
            for c in('location','rotation_euler','scale'):e.keyframe_insert(c,frame=f)
    for a in bpy.data.actions:
        for c in a.fcurves:
            for k in c.keyframe_points:k.interpolation='CONSTANT' if c.data_path=='hide_render' else 'LINEAR'
def filma():
    anima();r=S.render;r.use_persistent_data=True;r.use_motion_blur=True;r.motion_blur_shutter=.5*K;S.frame_start,S.frame_end=ini,fim_;S.frame_step=int(os.environ.get('PASSO','1'));r.filepath=OUT;S.cycles.seed=3;S.cycles.adaptive_threshold=.05;r.image_settings.file_format='PNG';bpy.ops.render.render(animation=True)
