# giz visto de todos os lados (para girar no ar): cor, giro (az) e inclinação (el)
import bpy,math,sys
from mathutils import Vector
cor,OUT,QUEM=sys.argv[-3],sys.argv[-2],int(sys.argv[-1])
sys.argv=['x','--',cor,'NADA']
src=open('giz.py').read().split("o.rotation_mode=")[0]
_O=OUT;exec(src);OUT=_O
S.cycles.samples=20;S.render.resolution_x=S.render.resolution_y=360;o.rotation_mode='QUATERNION';S.render.use_persistent_data=True
n=-1
for e in(5,20,35,50,65):
    for z in range(0,360,15):
        n+=1
        import os
        if n%2!=QUEM or os.path.exists(f'{OUT}{cor}_{e}_{z}.png'):continue
        a,b=math.radians(z),math.radians(e);v=Vector((math.cos(a)*math.cos(b),math.sin(a)*math.cos(b),math.sin(b)));q=v.to_track_quat('Z','Y');o.rotation_quaternion=q;o.location=q@Vector((0,0,-.75))+Vector((0,0,0));o.location=-(q@Vector((0,0,.75)))+q@Vector((0,0,.75));S.render.filepath=f'{OUT}{cor}_{e}_{z}.png';bpy.ops.render.render(write_still=True)
