if MES=='jan':
    EXP=.85;AMB=.6;persiana(5200,'#ffc87e',tam=.012);G(None);letreiro('JANEIRO','#ffd79a',1.1);G(0,'acende');modelo('potted_plant_02',(1.12,.62,0),alt=.95);G(.35,'cresce');academia()
    area((-1.2,-1.6,2.55),(-.2,.6,.9),(1.4,1),70,'#fff0dc');area((1.45,-1.2,2.2),(.4,.6,.9),(.5,1.4),34,'#ffd9a8');area((0,.6,2.68),(0,.5,0),(1.6,.12),26,'#ffe9cc');G(.05,'luz')
elif MES=='mar':
    EXP=1.1;AMB=.12;persiana(1500,'#8fb0ff',tam=.014);modelo('potted_plant_02',(1.12,.62,0),alt=.95);barra();G(None);letreiro('MARÇO','#9db8ea',.7);G(0,'acende')
    pano(-.28,BY,BZ+.012,.40,.62,.4,mat('toalha1',tex='terry_cloth',esc=2.5,tinta='#e6dcc8',sheen=.4,rel=1),1.3);G(.42,'voa',-1);pano(.26,BY,BZ+.012,.34,.46,.5,mat('toalha2',tex='terry_cloth',esc=2.5,tinta='#a43a46',sheen=.4,rel=1),4.1);G(.60,'voa',1)
    SO=modelo('sofa_02',(0,-.05,0),larg=1.95)
    for o in SO:
        while o.parent:o=o.parent
        o.matrix_world=Matrix.Diagonal((1,1,1.42,1))@o.matrix_world
        break
    C.view_layer.update()
    for o in SO:
        for sl in o.material_slots:
            t=sl.material.node_tree;b=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED');L=b.inputs['Base Color'].links;print('@mat',sl.material.name)
            if L:
                f=L[0].from_socket;x=t.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='ADD';x.inputs[0].default_value=1;x.inputs[7].default_value=srgb('#4a2712');t.links.new(f,x.inputs[6]);t.links.new(x.outputs[2],b.inputs['Base Color'])
    G(.08,'lado',1)
    modelo('throw_pillows_01',(-.60,-.02,.66),larg=.62,rz=.3);G(.72,'voa',-1)
    kr=mat('papelao','#b98d5a',.8);caixa((-.50,-.62,.022),(.36,.36,.042),kr,.003,.35);caixa((-.50,-.62,.045),(.365,.365,.006),kr,.002,.35);cil((-.50,-.62,.0485),.11,.0012,mat('selo','#a3262f',.6),'z',0);G(.86,'voa',-1)
    cil((.47,-.60,.061),.033,.122,mat('lata','#b8bcc4',.25,1),'z',.006);G(.84,'cai');cil((.58,-.55,.033),.033,.122,mat('lata','#b8bcc4',.25,1),'x',.006);G(1.0,'voa',1)
    area((-1.4,-2.2,1.0),(.1,.2,.9),(1.1,.7),30,'#8fb0ff');area((1.3,.1,2.3),(.8,.6,.8),(.5,.5),15,'#ffb46b');area((0,-1.6,2.6),(0,.3,.6),(1.6,1),10,'#b9c8ea');G(None)
else:
    EXP=.35;AMB=.09;modelo('potted_plant_02',(1.9,.62,0),alt=.95);barra();G(None);letreiro('DEZEMBRO','#ffcf86',.8);G(0,'acende')
    pinheiro(.70,.02,1.62,3,.06);pinheiro(-.74,.10,1.38,5,.18)
    varal((-1.55,.9,2.70),(-.35,.9,2.72),15,.10);varal((-.35,.9,2.72),(.45,.9,2.72),11,.08,4);varal((.45,.9,2.72),(1.55,.9,2.70),14,.10,2);G(.35,'pop',sep=.55,ordem='x')
    for k in range(34):
        u=k/33;a=u*math.pi*13;luzinha((-.55+1.1*u,BY+.03*math.cos(a)-.012,BZ+.03*math.sin(a)),k)
    G(.6,'pop',sep=.45,ordem='x')
    presente((-.62,-.42,0),(.30,.26,.22),'#7c1f2a','#d9b974',.3);G(0.75,'voa' if 0.75!=.87 else 'cai',-1);presente((-.36,-.30,0),(.20,.20,.30),'#e8e0cf','#7c1f2a',-.25);G(0.87,'voa' if 0.87!=.87 else 'cai',-1);presente((.60,-.46,0),(.32,.28,.20),'#22365f','#d9b974',-.3);G(0.81,'voa' if 0.81!=.87 else 'cai',1);presente((.36,-.34,0),(.19,.19,.15),'#C9A25C','#efe7d6',.4);G(0.95,'voa' if 0.95!=.87 else 'cai',1);presente((.64,-.44,.2),(.18,.17,.13),'#e8e0cf','#7c1f2a',.2);G(1.12,'cai')
    area((-1.3,-2.0,2.3),(0,.4,.8),(1,.8),26,'#ffcf9c');area((1.4,-1.8,1.6),(.3,.3,.9),(.5,1),12,'#9fb9ff');G(None)
