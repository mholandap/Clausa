import json,os,sys,urllib.request as u
from concurrent.futures import ThreadPoolExecutor as P
def g(x):return u.urlopen(u.Request(x,headers={'User-Agent':'Mozilla/5.0'}),timeout=90)
def baixa(url,dst):
    os.makedirs(os.path.dirname(dst),exist_ok=True)
    if not os.path.exists(dst):open(dst,'wb').write(g(url).read())
def modelo(n):
    d=json.load(g('https://api.polyhaven.com/files/'+n));r='2k' if '2k' in d['gltf'] else '1k';e=d['gltf'][r]['gltf'];b=f'm/{n}/'
    baixa(e['url'],b+n+'.gltf');[baixa(v['url'],b+k) for k,v in e['include'].items()];return n,r,sum(v['size'] for v in e['include'].values())//1000000
def tex(n):
    d=json.load(g('https://api.polyhaven.com/files/'+n))
    for k in('Diffuse','nor_gl','Rough'):
        if k in d:baixa(d[k]['2k']['jpg']['url'],f't/{n}/{k}.jpg')
    return n
def hdr(n):
    d=json.load(g('https://api.polyhaven.com/files/'+n));baixa(d['hdri']['1k']['hdr']['url'],f't/{n}.hdr');return n
J=[(modelo,x) for x in 'throw_pillows_01 potted_plant_02 cardboard_box_01 side_table_01 desk_lamp_arm_01 plastic_thermos'.split()]+[(tex,x) for x in 'brown_leather,plastered_wall_04,white_plaster_02,dirty_carpet,poly_wool_herringbone'.split(',')]+[(hdr,'lebombo'),(hdr,'comfy_cafe')]
def r(j):
    try:return j[0](j[1])
    except Exception as e:return j[1],repr(e)
for x in P(8).map(r,J):print(x)
