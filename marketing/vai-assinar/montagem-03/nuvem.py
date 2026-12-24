import sys,os;sys.argv=['x','--','A','-','1','10','x'];exec(open(os.path.expanduser('~/b3d/carro/cena.py')).read())
rng=np.random.default_rng(3);P_=[];G_=[];W_=[]
bpy.context.view_layer.update()
for o in D.objects:
    if o.type!='MESH' or o.name in('License Plate','InteriorSteeringEmblem','Plane','InteriorFloor','InteriorFloormats','BodyWindshieldWipers'):continue
    me=o.data;me.calc_loop_triangles();n=len(me.loop_triangles);v=np.zeros(len(me.vertices)*3);me.vertices.foreach_get('co',v);v=v.reshape(-1,3);M=np.array(o.matrix_world);v=v@M[:3,:3].T+M[:3,3];t=np.zeros(n*3,int);me.loop_triangles.foreach_get('vertices',t);T=v[t.reshape(-1,3)];ar=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1)
    g=0 if o.name.startswith('Body') else 1 if ('Wheel' in o.name or 'Mesh_' in o.name) else 2;P_.append(T);W_.append(ar*(1 if g==0 else .8 if g==1 else .35));G_.append(np.full(n,g))
T=np.concatenate(P_);w=np.concatenate(W_);G=np.concatenate(G_);i=rng.choice(len(T),120000,p=w/w.sum());a,b=rng.random((2,120000));s=np.sqrt(a);X=T[i,0]*(1-s)[:,None]+T[i,1]*(s*(1-b))[:,None]+T[i,2]*(s*b)[:,None];N_=np.cross(T[i,1]-T[i,0],T[i,2]-T[i,0]);N_/=np.linalg.norm(N_,axis=1)[:,None]+1e-9
np.savez(os.path.expanduser('~/b3d/carro/nuvem.npz'),x=X.astype('f4'),n=N_.astype('f4'),g=G[i].astype('u1'))
C=[]
for q in range(0,300):
    estado(q/60);bpy.context.view_layer.update();C.append(np.array(cam.matrix_world.inverted()))
np.save(os.path.expanduser('~/b3d/carro/camA.npy'),np.array(C));print('NUVEM',X.shape,c.lens)
