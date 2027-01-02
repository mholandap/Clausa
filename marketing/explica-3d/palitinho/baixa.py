import json,urllib.request,os,sys
from concurrent.futures import ThreadPoolExecutor as X
def g(u):return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'asset-fetch/1.0'}),timeout=60).read()
def sv(u,p):
    os.makedirs(os.path.dirname(p),exist_ok=True)
    if not os.path.exists(p):open(p,'wb').write(g(u))
def mod(n):
    try:
        f=json.loads(g(f'https://api.polyhaven.com/files/{n}'))['gltf']['1k']['gltf'];b=f'a/{n}/';sv(f['url'],b+n+'.gltf')
        for k,v in f.get('include',{}).items():sv(v['url'],b+k)
        return n,'ok'
    except Exception as e:return n,repr(e)
def tex(n):
    try:
        f=json.loads(g(f'https://api.polyhaven.com/files/{n}'));r=[]
        for k,a in(('Diffuse','d'),('nor_gl','n'),('Rough','r'),('arm','r'),('Displacement','h')):
            if k in f and not os.path.exists(f'a/t/{n}_{a}.jpg'):sv(f[k]['2k' if a!='h' else '1k']['jpg']['url'],f'a/t/{n}_{a}.jpg')
        return n,'ok'
    except Exception as e:return n,repr(e)
def hdr(n):
    try:sv(json.loads(g(f'https://api.polyhaven.com/files/{n}'))['hdri']['2k']['hdr']['url'],f'a/h/{n}.hdr');return n,'ok'
    except Exception as e:return n,repr(e)
with X(8) as x:
    a=[x.submit(mod,n) for n in 'cement_bag concrete_road_barrier_02 Barrel_01 wooden_crate_02 wooden_ladder industrial_wall_lamp modular_chainlink_fence flood_lights old_tyre flower_gazania dandelion_01 grass_medium_01 tree_small_02 vintage_crutches_01 standing_chalkboard_01 wheelchair_01 portable_generator rusted_spade_01 wooden_bucket_01 street_lamp_01 shrub_02 caged_hanging_light potted_plant_04 planter_box_01 clipboard fir_sapling_medium trashbag'.split()]
    a+=[x.submit(tex,n) for n in 'brown_mud_02 red_brick_03 rough_plaster_brick_02 concrete_wall_003 brushed_concrete plywood rusty_metal_02 rusty_metal_sheet wood_planks weathered_planks grass_ground asphalt_02 white_plaster_02 brick_wall_006 gravel_concrete blue_metal_plate fabric_leather_02 rocky_gravel'.split()]
    a+=[x.submit(hdr,n) for n in 'qwantani_moonrise_puresky rogland_moonlit_night kloofendal_48d_partly_cloudy_puresky qwantani_mid_morning_puresky satara_night_no_lamps'.split()]
    print([r.result() for r in a if r.result()[1]!='ok'])
