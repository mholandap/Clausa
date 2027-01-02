import bpy,math,random,sys,os,mathutils
from math import radians as R
A=os.path.dirname(os.path.abspath(__file__))+'/a/'
random.seed(7);rn=random.random
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
def tex(n,esc=1,cor=None,mol=0,rug=None,bump=.0,mix=1,det=0):
    k=f'{n}{esc}{cor}{mol}{rug}'
    if k in bpy.data.materials:return bpy.data.materials[k]
    m=bpy.data.materials.new(k);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF']
    tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(esc,)*3;L.new(tc.outputs['Object'],mp.inputs[0])
    def im(s,nc):
        p=A+f't/{n}_{s}.jpg'
        if not os.path.exists(p):return None
        i=N.new('ShaderNodeTexImage');i.image=bpy.data.images.load(p,check_existing=True);i.projection='BOX';i.projection_blend=.15
        if nc:i.image.colorspace_settings.name='Non-Color'
        L.new(mp.outputs[0],i.inputs[0]);return i
    d=im('d',0);o=d.outputs[0]
    if cor:
        x=N.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;L.new(o,x.inputs[6]);x.inputs[7].default_value=(*cor,1);o=x.outputs[2]
    nz=None
    if mol:
        nz=N.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=.55;nz.inputs['Detail'].default_value=3;L.new(tc.outputs['Object'],nz.inputs[0]);rp=N.new('ShaderNodeMapRange');rp.inputs[1].default_value=.52-mol*.1;rp.inputs[2].default_value=.58;L.new(nz.outputs[0],rp.inputs[0])
        y=N.new('ShaderNodeMix');y.data_type='RGBA';y.blend_type='MULTIPLY';L.new(rp.outputs[0],y.inputs[0]);L.new(o,y.inputs[6]);y.inputs[7].default_value=(.32,.3,.3,1);o=y.outputs[2]
    L.new(o,b.inputs['Base Color']);r=im('r',1)
    if r:
        if 'arm' in '':pass
        s=N.new('ShaderNodeSeparateColor');L.new(r.outputs[0],s.inputs[0]);ro=s.outputs[1]
        if mol:
            q=N.new('ShaderNodeMix');L.new(rp.outputs[0],q.inputs[0]);L.new(ro,q.inputs[2]);q.inputs[3].default_value=.06;ro=q.outputs[0]
        if rug is None:L.new(ro,b.inputs['Roughness'])
    if rug is not None:b.inputs['Roughness'].default_value=rug
    nn=im('n',1)
    if nn:
        nm=N.new('ShaderNodeNormalMap');L.new(nn.outputs[0],nm.inputs[1]);nm.inputs[0].default_value=1.0
        if mol:
            q=N.new('ShaderNodeMapRange');L.new(rp.outputs[0],q.inputs[0]);q.inputs[3].default_value=1;q.inputs[4].default_value=.05;L.new(q.outputs[0],nm.inputs[0])
        L.new(nm.outputs[0],b.inputs['Normal'])
    return m
def liso(c,rug=.5,met=0,em=0,nome=None,alfa=1,trans=0):
    m=bpy.data.materials.new(nome or 'liso');m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=rug;b.inputs['Metallic'].default_value=met
    if em:b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=em
    b.inputs['Transmission Weight'].default_value=trans;b.inputs['Alpha'].default_value=alfa;return m
def cubo(t,p,m,r=(0,0,0),bis=.012,col=None):
    bpy.ops.mesh.primitive_cube_add(size=1,location=p,rotation=r);o=bpy.context.object;o.scale=t;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(m)
    if bis:
        b=o.modifiers.new('b','BEVEL');b.width=bis;b.segments=2;b.limit_method='ANGLE'
        for f in o.data.polygons:f.use_smooth=True
        o.modifiers.new('w','WEIGHTED_NORMAL')
    return o
def tubo(a,b,r,m,v=12):
    a,b=mathutils.Vector(a),mathutils.Vector(b);d=b-a;bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d.length,vertices=v,location=(a+b)/2,rotation=d.to_track_quat('Z','Y').to_euler());o=bpy.context.object;o.data.materials.append(m);bpy.ops.object.shade_smooth_by_angle();return o
MODS={}
def traz(n,p=(0,0,0),r=0,e=1,rx=0,ry=0,filtro=None):
    if n not in MODS:
        a=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=A+f'{n}/{n}.gltf');novos=[o for o in bpy.data.objects if o not in a]
        c=bpy.data.collections.new(n)
        for o in novos:
            for k in list(o.users_collection):k.objects.unlink(o)
            if filtro is None or o.type!='MESH' or filtro(o):c.objects.link(o)
        MODS[n]=c
    e2=bpy.data.objects.new(n,None);e2.instance_type='COLLECTION';e2.instance_collection=MODS[n];e2.location=p;e2.rotation_euler=(rx,ry,r);e2.scale=(e,)*3;S.collection.objects.link(e2);return e2
def luz(tipo,p,e,cor,tam=.1,alvo=None,ang=60,mist=.5):
    l=bpy.data.lights.new('l',tipo);l.energy=e;l.color=cor
    if tipo=='SUN':l.angle=R(tam)
    elif tipo=='AREA':l.size=tam
    else:l.shadow_soft_size=tam
    if tipo=='SPOT':l.spot_size=R(ang);l.spot_blend=mist
    o=bpy.data.objects.new('l',l);o.location=p
    if alvo:o.rotation_euler=(mathutils.Vector(alvo)-mathutils.Vector(p)).to_track_quat('-Z','Y').to_euler()
    S.collection.objects.link(o);return o
def ceu(n,f=1,rot=0,cor=(1,1,1),fundo=None):
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;N=w.node_tree.nodes;L=w.node_tree.links;e=N.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(A+f'h/{n}.hdr');m=N.new('ShaderNodeMapping');m.inputs['Rotation'].default_value=(0,0,R(rot));t=N.new('ShaderNodeTexCoord');L.new(t.outputs['Generated'],m.inputs[0]);L.new(m.outputs[0],e.inputs[0])
    x=N.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;x.inputs[7].default_value=(*cor,1);L.new(e.outputs[0],x.inputs[6]);b=N['Background'];L.new(x.outputs[2],b.inputs[0]);b.inputs[1].default_value=f
def camera(p,alvo,fov,fst=None,foco=5):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);o.location=p;o.rotation_euler=(mathutils.Vector(alvo)-mathutils.Vector(p)).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o);S.camera=o;c.sensor_fit='VERTICAL';c.angle=R(fov)
    if fst:c.dof.use_dof=True;c.dof.aperture_fstop=fst;c.dof.focus_distance=foco
    return o
def render(sai,w,h,am=48,pct=100,prof=True,alfa=False,exp=0,look='AgX - Punchy'):
    r=S.render;r.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=am;S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.03;S.cycles.use_denoising=True;S.cycles.denoiser='OPENIMAGEDENOISE';S.cycles.max_bounces=5;S.cycles.caustics_reflective=S.cycles.caustics_refractive=False;S.cycles.sample_clamp_indirect=4
    r.resolution_x,r.resolution_y,r.resolution_percentage=w,h,pct;r.film_transparent=alfa;r.threads_mode='FIXED';r.threads=int(os.environ.get('TH','4'));r.use_persistent_data=True
    S.view_settings.view_transform='AgX';S.view_settings.exposure=exp
    try:S.view_settings.look=look
    except Exception as e:print(e)
    r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA' if alfa else 'RGB';r.filepath=sai
    if prof:
        v=S.view_layers[0];v.use_pass_z=v.use_pass_normal=True;v.cycles.denoising_store_passes=True;S.use_nodes=True;t=S.node_tree;t.nodes.clear();rl=t.nodes.new('CompositorNodeRLayers');co=t.nodes.new('CompositorNodeComposite');t.links.new(rl.outputs[0],co.inputs[0]);None
        f=t.nodes.new('CompositorNodeOutputFile');f.format.file_format='OPEN_EXR';f.format.color_depth='32';f.base_path=os.path.dirname(sai);
        base=os.path.basename(sai)[:-4]
        for k,q in(('Depth','z'),('Normal','n'),('Denoising Albedo','a')):f.file_slots.new(base+'_'+q+'_')
        sl=list(f.inputs)[-3:]
        for k,i in zip(('Depth','Normal','Denoising Albedo'),sl):t.links.new(rl.outputs[k],i)
    bpy.ops.render.render(write_still=True)
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
