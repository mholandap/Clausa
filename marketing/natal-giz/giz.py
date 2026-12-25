import bpy,math,sys
from mathutils import Vector
S=bpy.context.scene;bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
cor=sys.argv[-2];OUT=sys.argv[-1]
bpy.ops.mesh.primitive_cylinder_add(vertices=96,radius=.115,depth=1.5,location=(0,0,.75));o=bpy.context.object
m=o.modifiers.new('b','BEVEL');m.width=.045;m.segments=5;m.limit_method='ANGLE'
s=o.modifiers.new('s','SUBSURF');s.subdivision_type='SIMPLE';s.levels=s.render_levels=4
for sc,st in((.35,.03),(.05,.012)):
    t=bpy.data.textures.new('n%s'%sc,'CLOUDS');t.noise_scale=sc;d=o.modifiers.new('d','DISPLACE');d.texture=t;d.strength=st;d.texture_coords='GLOBAL'
bpy.ops.object.shade_smooth()
M=bpy.data.materials.new('g');M.use_nodes=True;n=M.node_tree;b=n.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=1;b.inputs['Specular IOR Level'].default_value=.1
c={'b':(.86,.84,.79),'o':(.85,.52,.10)}[cor];N=n.nodes.new('ShaderNodeTexNoise');N.inputs['Scale'].default_value=9;N.inputs['Detail'].default_value=9
R=n.nodes.new('ShaderNodeValToRGB');R.color_ramp.elements[0].position=.35;R.color_ramp.elements[1].position=.65;R.color_ramp.elements[0].color=tuple(x*.72 for x in c)+(1,);R.color_ramp.elements[1].color=c+(1,)
n.links.new(N.outputs['Fac'],R.inputs[0]);n.links.new(R.outputs[0],b.inputs['Base Color']);B=n.nodes.new('ShaderNodeBump');B.inputs['Strength'].default_value=.35;B.inputs['Distance'].default_value=.02;n.links.new(N.outputs['Fac'],B.inputs['Height']);n.links.new(B.outputs[0],b.inputs['Normal']);o.data.materials.append(M)
# ponta na origem; corpo sobe para cima-direita e para a câmera (+Z = câmera)
cam=bpy.data.cameras.new('c');cam.type='ORTHO';cam.ortho_scale=2.6;C=bpy.data.objects.new('c',cam);C.location=(0,0,8);S.collection.objects.link(C);S.camera=C
def luz(p,e,t,k):
    L=bpy.data.lights.new('l','AREA');L.energy=e;L.size=t;L.color=k;O=bpy.data.objects.new('l',L);O.location=p;O.rotation_euler=(-Vector(p)).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(O)
luz((-4,4,3.5),620,1.0,(1,.86,.66));luz((4,-2,3),70,4,(.5,.65,1))
S.render.engine='CYCLES';S.cycles.samples=48;S.cycles.use_denoising=True;S.render.film_transparent=True;S.render.resolution_x=S.render.resolution_y=900;S.view_settings.view_transform='Standard'
o.rotation_mode='QUATERNION';A=(38,46,54,62,70)
for i,g in enumerate(A):
    a=math.radians(g);v=Vector((math.cos(a)*.86,math.sin(a)*.86,.62)).normalized();o.location=(0,0,0)
    q=v.to_track_quat('Z','Y');o.rotation_quaternion=q;o.location=q@Vector((0,0,.75));S.render.filepath=f'{OUT}{cor}{i}.png';bpy.ops.render.render(write_still=True)
