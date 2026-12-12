"""World-local geometry. One unit is one block. Only writes a new staging directory."""
import sys, math, zlib, struct, uuid, json, io, gzip
from pathlib import Path
from collections import defaultdict
import numpy as np
from PIL import Image,ImageDraw
here=Path(__file__).resolve().parent
repo=here.parents[1]
sys.path[:0]=[str(here),str(here.parent/"golden-terraces"),str(here.parent/"shanhai-zoo")]
import nbt,encode_nbt,art
from math import sin,cos,pi,hypot,atan2,sqrt,degrees
from zipfile import ZipFile,ZIP_DEFLATED,ZipInfo
plan=json.loads((here/'park-plan.json').read_text())
X,Z,H=6880,4352,80
W,D=1280,1152
west,north=608,512
def world(x,y,z):
    return x+X+.5,y+H,z+Z+.5
def xyz(x,y,z):
    return ' '.join('%s'%round(v,4) for v in world(x,y,z))
palette=[]; table={}
def ID(s):
    if s not in table:
        table[s]=len(palette)
        palette.append(s)
    return table[s]
air='air';stone='stone';grass='grass_block';tile='smooth_sandstone';quartz='smooth_quartz'
gold='gold_block';lan='sea_lantern';dark='deepslate_tiles';plank='spruce_planks'
glass='light_blue_stained_glass';wood='stripped_dark_oak_log';leaves='azalea_leaves[persistent=true]'
clay='terracotta';blue='blue_terracotta';light='end_rod';iron='iron_bars'
water='water';brick='bricks';cream='cut_sandstone';teal='waxed_oxidized_copper'
ID(air)
A=np.zeros((144,D,W),dtype=np.uint16) # world Y 16..159
entities=defaultdict(list)
def place(x,y,z,s):
    A[y+64,z+north,x+west]=ID(s)
def get(x,y,z):return palette[A[y+64,z+north,x+west]]
def box(x,y,z,i,j,k,s):
    x,i=sorted((x,i));y,j=sorted((y,j));z,k=sorted((z,k))
    assert -west<=x<=i<W-west and -north<=z<=k<D-north and -64<=y<=j<80,(x,y,z,i,j,k)
    A[y+64:j+65,z+north:k+north+1,x+west:i+west+1]=ID(s)
def disc(x,z,y,r,s,ri=-1,h=1,ratio=1):
    b=math.ceil(r);d=math.ceil(r*ratio)
    m,l=np.ogrid[-d:d+1,-b:b+1]
    v=l*l+(m/ratio)**2
    mask=(v<=r*r)&(v>=ri*ri if ri>0 else True)
    A[64+y:64+y+h,north+z-d:north+z+d+1,west+x-b:west+x+b+1][:,mask]=ID(s)
def walls(x,z,y,a,b,h,block):
    for u in (-1,1):
        box(x-a,y,z+u*b,x+a,y+h-1,z+u*b,block)
        box(x+u*a,y,z-b,x+u*a,y+h-1,z+b,block)
def line(x,y,z,i,j,k,s):
    n=max(abs(i-x),abs(j-y),abs(k-z),1)
    for u in range(n+1):place(round(x+(i-x)*u/n),round(y+(j-y)*u/n),round(z+(k-z)*u/n),s)
def ent(typ,x,y,z,scale,yaw,tags,extra,dist):
    p=world(x,y,z);cx,cz=math.floor(p[0]/16),math.floor(p[2]/16)
    items=entities[cx,cz]
    uid=uuid.uuid5(uuid.NAMESPACE_DNS,f"east.bay/{cx}/{cz}/{len(items)}")
    vec=lambda *v:(9,(5,list(v)))
    items.append(dict(id=(8,'minecraft:'+typ),UUID=(11,struct.unpack('>4i',uid.bytes)),Tags=(9,(8,['ebay']+tags)),Pos=(9,(6,list(p))),Motion=(9,(6,[0.,0.,0.])),Rotation=vec(yaw,0),Invulnerable=(1,1),view_range=(5,dist),transformation=(10,dict(scale=vec(scale,scale,scale),translation=vec(0,0,0),left_rotation=vec(0,0,0,1),right_rotation=vec(0,0,0,1))),**extra))
def display(model,x,y,z,yaw=0,scale=1,dist=1.2):
    ent('item_display',x,y,z,scale*art.models[model].scale,180+yaw,[],dict(item_display=(8,'none'),item=(10,dict(id=(8,'minecraft:paper'),count=(3,1),components=(10,{'minecraft:item_model':(8,'eastbay:'+model)})))),dist)
def text(x,y,z,msg,sc=1.6,face=None,dist=.52):
    ent('text_display',x,y,z,sc,face or 0,['ebsign'],dict(text=(10,dict(text=(8,msg),color=(8,'#FFF0BD'),bold=(1,1))),background=(3,-15122638),brightness=(10,dict(sky=(3,15),block=(3,13))),billboard=(8,'vertical' if face==None else 'fixed'),line_width=(3,400)),dist)
def bare(k):
    t=k.split('[')[0]
    return t if ':' in t else 'minecraft:'+t
def state(k):
    if '[' not in k:return {'':(8,bare(k))}
    props=dict(v.split('=')for v in k.split('[')[1][:-1].split(','))
    return {'id':(8,bare(k)),'properties':(10,{n:(8,v)for n,v in props.items()})}
def section(a,y):
    if type(a)==str or a.min()==a.max():
        k=a if type(a)==str else palette[a.flat[0]]
        st={'palette':(9,(10,[state(k)]))if '[' in k else (9,(8,[bare(k)]))}
    else:
        p,inv=np.unique(a,return_inverse=True)
        bits=max(4,(len(p)-1).bit_length());n=64//bits
        raw=np.zeros(math.ceil(4096/n)*n,dtype=np.uint64);raw[:4096]=inv.ravel()
        packed=np.bitwise_or.reduce(raw.reshape(-1,n)<<(np.arange(n,dtype=np.uint64)*bits),axis=1)
        keys=[palette[i]for i in p]
        st={'palette':(9,(10,[state(k) for k in keys]))if any('[' in k for k in keys) else (9,(8,[bare(k) for k in keys])),'data':(12,packed.view(np.int64).tolist())}
    return {'Y':(1,y),'biomes':(10,{'palette':(9,(8,['minecraft:plains']))}),'block_states':(10,st)}
bottom=np.full((16,16,16),ID('deepslate'),dtype=np.uint16);bottom[0]=ID('bedrock')
fixed={y:section(bottom if y==-4 else 'deepslate' if y<0 else 'stone' if y==0 else air,y) for y in range(-4,20)}
def terrain_chunk(cx,cz,special):
    x=cx*16-X+west;z=cz*16-Z+north
    sl=A[:,z:z+16,x:x+16]
    sections=[section(sl[16*y-16:16*y],y)if 1<=y<=9 else fixed[y] for y in range(-4,20)]
    d=dict(DataVersion=(3,5023),Status=(8,'minecraft:full'),xPos=(3,cx),yPos=(3,-4),zPos=(3,cz),isLightOn=(1,0),InhabitedTime=(4,0),LastUpdate=(4,0),sections=(9,(10,sections)),structures=(10,{'References':(10,{}),'starts':(10,{})}))
    for k in ('fluid_ticks','block_ticks'):d[k]=(9,(0,[]))
    records=[]
    for idx in sorted(special.intersection(np.unique(sl))):
        kind=bare(palette[idx]).split(':')[1]
        for y,j,i in np.argwhere(sl==idx):
            record=dict(id=(8,'minecraft:'+kind),x=(3,cx*16+int(i)),y=(3,int(y)+16),z=(3,cz*16+int(j)))
            if kind=='barrel':record['Items']=(9,(10,[]))
            records.append(record)
    d['block_entities']=(9,(10,records))
    return d
def save(dst):
    out=dst/'dimensions/minecraft/overworld'
    data=defaultdict(lambda:bytearray(8192))
    def chunk(kind,cx,cz,d):
        key=f'{kind}/r.{cx//32}.{cz//32}.mca'
        buf=data[key];off=4*(cx%32+cz%32*32)
        block=zlib.compress(encode_nbt.write('',d),6)
        sectors=(len(block)+4100)//4096
        buf[off:off+4]=struct.pack('>I',(len(buf)//4096)*256+sectors)
        buf.extend((struct.pack('>IB',len(block)+1,2)+block).ljust(4096*sectors,b'\0'))
    special={i for i,k in enumerate(palette) if bare(k) in
             ('minecraft:barrel','minecraft:jukebox')}
    for cx in range(392,472):
        for cz in range(240,312):chunk('region',cx,cz,terrain_chunk(cx,cz,special))
    for (cx,cz),items in entities.items():
        chunk('entities',cx,cz,dict(DataVersion=(3,5023),Position=(11,[cx,cz]),Entities=(9,(10,items))))
    for k,b in data.items():
        p=out/k;p.parent.mkdir(parents=True,exist_ok=True)
        with p.open('xb')as f:f.write(b)
    print('chunks 5760, entities',sum(map(len,entities.values())),'states',len(palette))
def zipped(z,n,v):
    if type(v)not in (str,bytes):v=json.dumps(v,ensure_ascii=False,separators=(',',':'))
    z.writestr(ZipInfo(n),v,compress_type=ZIP_DEFLATED)
def resources(out,src):
    target=out/'resourcepacks/resources.zip';target.parent.mkdir(parents=True,exist_ok=True)
    with ZipFile(src)as old,ZipFile(target,'x')as new:
        for k in old.namelist():
            if not k.startswith('assets/eastbay/'):zipped(new,k,old.read(k))
        root='assets/eastbay/'
        zipped(new,root+'textures/item/enamel.png',art.paint())
        for name,m in sorted(art.models.items()):
            zipped(new,root+'items/'+name+'.json',{'model':{'type':'minecraft:model','model':'eastbay:item/'+name}})
            zipped(new,root+'models/item/'+name+'.json',{'textures':{'coat':'eastbay:item/enamel','particle':'#coat'},'elements':m.parts})

