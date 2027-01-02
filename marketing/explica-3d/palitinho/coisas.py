import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from base import *
modo,sai,pct,am=args[0],args[1],int(args[2]),int(args[3])
def esf(r,p,e,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=p,scale=e,rotation=rot,segments=64,ring_count=40);o=bpy.context.object;o.data.materials.append(m);bpy.ops.object.shade_smooth();return o
def texto(s,t,p,m,rz=0):
    c=bpy.data.curves.new('t','FONT');c.body=s;c.size=t;c.align_x='CENTER';c.align_y='CENTER';c.extrude=.006;c.bevel_depth=.003;c.font=bpy.data.fonts.load(os.path.abspath('I9.otf'));o=bpy.data.objects.new('t',c);o.location=p;o.rotation_euler=(R(90),0,rz);o.data.materials.append(m);S.collection.objects.link(o)
if modo=='porco':
    r=liso((.92,.33,.38),.16);b=r.node_tree.nodes['Principled BSDF'];b.inputs['Coat Weight'].default_value=.7;r2=liso((.80,.22,.28),.2);pr=liso((.02,.015,.02),.08);ou=liso((1,.66,.2),.22,1)
    e=esf(.5,(0,0,.56),(1.16,.95,.92),r);esf(.17,(0,-.50,.56),(1.05,.5,.8),r2)
    for s in(-1,1):
        esf(.032,(s*.055,-.585,.57),(1,.5,1.3),pr);esf(.055,(s*.2,-.425,.72),(1,.6,1),pr);esf(.016,(s*.2+.02,-.46,.745),(1,.6,1),liso((1,1,1),.2,0,2))
        bpy.ops.mesh.primitive_cone_add(radius1=.13,radius2=.02,depth=.24,location=(s*.33,-.13,1.02),rotation=(R(18),R(s*24),0),vertices=40);o=bpy.context.object;o.scale=(1,.45,1);o.data.materials.append(r);bpy.ops.object.shade_smooth();o.modifiers.new('b','BEVEL').width=.02
        for y in(-.2,.26):tubo((s*.28,y,.0),(s*.25,y,.25),.10,r,32)
    cubo((.24,.05,.012),(0,0,1.02),pr)
    bpy.ops.mesh.primitive_cylinder_add(radius=.15,depth=.03,location=(0,0,1.15),rotation=(R(90),0,R(8)),vertices=64);o=bpy.context.object;o.data.materials.append(ou);o.modifiers.new('b','BEVEL').width=.008;texto('R$',.15,(0,-.022,1.15),liso((.75,.42,.08),.3,1))
    cam=((.25,-3.3,1.05),(0,0,.62),27)
else:
    t=liso((.10,.42,.17),.75);n=esf(.36,(0,0,.36),(1,.9,1),t)
    for v in n.data.vertices:
        z=v.co.z/.36;a=math.atan2(v.co.y,v.co.x);k=1+.05*math.sin(a*9)*max(0,z)**1.5
        if z>.55:k*=1-(z-.55)*1.05
        if z<-.6:k*=1.1
        v.co.x*=k;v.co.y*=k;v.co.z=max(v.co.z,-.30)*(1+.30*max(0,z))
    tubo((0,0,.76),(0,0,.80),.095,liso((.75,.55,.2),.6),40)
    for i in range(22):
        a=i*.2856;tubo((math.cos(a)*.07,math.sin(a)*.07,.79),(math.cos(a)*.20,math.sin(a)*.18,.95+.02*(i%3)),.03,t,10)
    bpy.ops.mesh.primitive_circle_add(vertices=64,radius=.2,fill_type='NGON',location=(0,-.345,.36),rotation=(R(90),0,0));o=bpy.context.object;o.data.materials.append(liso((.96,.88,.62),.7));texto('R$',.24,(0,-.35,.36),liso((.05,.30,.12),.6));cam=((0,-2.6,.75),(0,0,.47),26)
ceu('kloofendal_48d_partly_cloudy_puresky',.25);luz('AREA',(-1.6,-2,2.4),110,(1,.9,.75),.8,(0,0,.4));luz('AREA',(2,1.2,1.5),90,(.5,.7,1),.5,(0,0,.5))
camera(*cam);render(os.path.abspath(sai),1000,1000,am,pct,prof=False,alfa=True,exp=.3,look='AgX - Medium High Contrast')
