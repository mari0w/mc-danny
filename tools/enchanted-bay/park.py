"""East Bay. Ground at Y80. Locals refer to the castle center."""
from world import *
import random
rng=random.Random(5023)
def path(a,b,r=5,s=tile):
    x,z=a;i,k=b;n=max(abs(x-i),abs(z-k),1)
    for t in range(n+1):
        u=x+round((i-x)*t/n);v=z+round((k-z)*t/n)
        disc(u,v,-1,r,s)
def tree(x,z,f=0):
    h=rng.randrange(4,8)
    c=['oak_leaves','cherry_leaves','flowering_azalea_leaves','birch_leaves','azalea_leaves'][f%5]+'[persistent=true]'
    for i,r in enumerate((2.05,3.04,3.28,2.52,1.65)):disc(x,z,h-2+i,r,c)
    box(x,0,z,x,h,z,'oak_log')
def terrain():
    yy,xx=np.ogrid[-north:D-north,-west:W-west]
    edge=np.minimum(np.minimum(xx+west,W-west-1-xx),np.minimum(yy+north,D-north-1-yy))
    base=np.minimum(0,np.rint((edge-10)/5)-15).astype(int)
    A[:45]=ID(stone)
    for i in range(-19,0):
        layer=A[64+i]
        layer[base>i+3]=ID(stone);layer[(base>i)&(base<=i+3)]=ID('dirt');layer[base==i+1]=ID(grass)
    A[63,base==0]=ID(grass)
    def paint(v):
        im=Image.new('1',(W,D));d=ImageDraw.Draw(im)
        for row in plan['roads']:
            if row['kind'] in ('future','rail'):continue
            p=[(x-X+west,z-Z+north)for x,z in row['pointsXZ']]
            d.line(p,fill=1,width=row['typicalWidthBlocks']+v,joint='curve')
        return np.array(im)
    pools=[(294,104,98,.57),(-104,104,31,1.85),(116,98,37,1.6),(0,0,56,.75),(-83,-74,42,.69),(0,59,31,.39),(-341,164,55,.43),(6,522,200,.18),(255,329,64,.44)]
    for u,v,r,ratio in pools:
        disc(u,v,-4,r+2,'sand',h=4,ratio=ratio)
        disc(u,v,-3,r,water,h=2,ratio=ratio);disc(u,v,-1,r,air,ratio=ratio)
    outer=paint(4);street=paint(0);core=paint(-3)
    for mask,c in [(outer,'polished_andesite'),(street,cream),(core,tile)]:A[63,mask]=ID(c)
    for row in plan['roads']:
        if row['kind'] in ('future','rail'):continue
        for (x,z),(i,j) in zip(row['pointsXZ'],row['pointsXZ'][1:]):
            for t in range(0,round(hypot(i-x,j-z)),18):
                f=t/max(hypot(i-x,j-z),1)
                a,b=round(x-X+(i-x)*f),round(z-Z+(j-z)*f)
                place(a,-1,b,lan)
    # Dense planted perimeter and open groves on the pedestrian side.
    from scipy.ndimage import maximum_filter
    clear=outer|(A[63]!=ID(grass))|(base!=0)
    for m in plan['landmarks']:
        x,z=m['dx']+west,m['dz']+north
        r=25
        clear[z-r:z+r+1,x-r:x+r+1]=True
    clear[north-100:north+410,west-78:west+79]=True
    clear=maximum_filter(clear,size=11)
    for _ in range(12630):
        x=rng.randrange(-555,616);z=rng.randrange(-456,586)
        i=x+west;j=z+north
        if clear[j,i]:continue
        if abs(x)<450 and -314<z<380 and rng.random()<.69:continue
        clear[j-5:j+6,i-5:i+6]=True
        tree(x,z,rng.choice([0,0,2,3,4,1]))
    for _ in range(16800):
        x=rng.randrange(-528,578);z=rng.randrange(-418,491)
        if get(x,-1,z)==grass and get(x,0,z)==air and abs(x)>82:
            place(x,0,z,rng.choice(['azure_bluet','poppy','cornflower','allium','short_grass','short_grass']))
def prepare(x,z,a,b,floor=tile):
    box(x-a,0,z-b,x+a,20,z+b,air)
    box(x-a,-3,z-b,x+a,-1,z+b,'sandstone')
    box(x-a,-1,z-b,x+a,-1,z+b,floor)
def flower(x,z,r=4):
    disc(x,z,-1,r+1,'moss_block');disc(x,z,0,r+1,leaves,ri=r)
    for i in range(-r,r+1):
        for j in range(-r,r+1):
            if hypot(i,j)<r:place(x+i,0,z+j,rng.choice(['red_tulip','white_tulip','pink_tulip','orange_tulip']))
    place(x,0,z,lan)
def table(x,z,y=0):
    place(x,y,z,'dark_oak_fence')
    place(x,y+1,z,'spruce_pressure_plate')
    for i,facing in [(-1,'west'),(1,'east')]:
        place(x+i,y,z,'spruce_stairs[facing='+facing+']')
def turret(x,z,r,h,top,wall='pink_terracotta',roof='blue_terracotta',base=0):
    disc(x,z,base,r,wall,h=h-base)
    for j in range(base+3,h-1,5):
        for a,b in [(0,r),(0,-r),(r,0),(-r,0)]:
            box(x+a,j-1,z+b,x+a,j+1,z+b,'blue_stained_glass')
            box(x+a-int(np.sign(a)),j-1,z+b-int(np.sign(b)),x+a-int(np.sign(a)),j+1,z+b-int(np.sign(b)),lan)
        disc(x,z,j+2,r+.46,quartz,ri=max(1,r-.35))
    for j,dr,c in [(-2,.46,cream),(-1,1,quartz),(0,.92,gold)]:
        disc(x,z,h+j,r+dr,c)
    for y in range(h+1,top-2):
        k=(top-2-y)/(top-3-h)
        disc(x,z,y,max(.58,(r+.72)*k**1.28),roof if y!=h+2 else 'lapis_block')
    box(x,top-3,z,x,top-1,z,gold);place(x,top-2,z,lan)
def clockgate():
    prepare(0,368,59,15,'smooth_sandstone')
    for u in [-1,1]:
        a=u*29
        walls(a,368,0,22,6,7,'red_terracotta')
        box(a-22,6,362,a+22,6,374,quartz)
        for x in range(a-20,a+21,5):
            for z in [361,375]:
                box(x,0,z,x,6,z,cream)
                box(x-1,2,z-u*0+(1 if z==361 else -1),x-1,4,z+(1 if z==361 else -1),glass)
                place(x,4,z+(1 if z==375 else -1),lan)
        for j in range(6):
            box(a-23+j,7+j,360+j,a+23-j,7+j,376-j,'red_terracotta'if j else 'dark_prismarine')
        for x in [u*14,u*32,u*43]:
            box(x-1,0,361,x+1,4,375,air)
            for k in [-2,2]:
                box(x+k,0,362,x+k,5,374,quartz)
            place(x,5,368,lan)
        for x in (u*9,u*51):turret(x,368,4,13,22,brick,teal)
    box(-8,7,361,8,14,375,brick)
    for i in range(4):
        for j in [-1,1]:box(j*(6-i),4+i,361,j*(6-i),7,375,cream)
    box(-8,11,360,8,11,376,quartz);walls(0,368,12,5,5,6,'cut_sandstone')
    for j in range(5):box(-6+j,17+j,362+j,6-j,17+j,374-j,teal)
    box(0,21,368,0,23,368,gold);box(1,22,368,3,23,368,'red_wool')
    for z,yaw in [(376.35,0),(359.65,180)]:
        display('clock',0,14.46,z,yaw,1.42)
    text(0,8.2,376.6,'SHANGHAI DISNEYLAND',2.8,0,1.7)
    text(0,8.2,359.4,'LAKE EXIT',3,180,1.3)
    for i in range(-5,6,2):place(i,6,368,lan)
    for i in [-1,1]:
        for j in range(5):flower(i*(13+8*j),395,3)
        for j in range(3):display('lantern',i*9,0,383+13*j)
    path((-80,472),(0,400),5)
    for x,z,t in [(-80,472,'乐园站  /  东行至钟楼'),(0,420,'迎宾广场  ↑ 入园')]:
        text(x,3,z,t,2.3)
    for i in range(6):
        box(-90+i,5+i,467+i,-70-i,5+i,477-i,teal)
    for x in [-89,-71]:
        for z in [468,476]:box(x,0,z,x,4,z,wood)
    text(-80,3.5,477.6,'EAST BAY STATION',2,0)
def shops():
    cafes=['Flour & Butter','Petal Post','Gelato','Clockworks','Arcade','Tea Room',
           'Lockers','Photo Studio','Candy House','Travel Goods','Records','Lake Dining']
    for j in (-1,1):
        for n in range(6):
            k=n+(6 if j==1 else 0);z=244+n*18;x=j*26
            col=['yellow_terracotta',brick,'white_terracotta','light_blue_terracotta','orange_terracotta','red_terracotta'][k%6 if j==1 else (k+3)%6]
            accent=['red_concrete',teal,'green_terracotta','blue_terracotta'][k%4]
            h=[10,12,9,11,12,10][(k+j)%6]
            prepare(x,z,11,8,'birch_planks')
            walls(x,z,0,10,8,h,col)
            for y in [4,h-1]:
                box(x-10,y,z-8,x+10,y,z+8,quartz)
                box(x-11,y,z-8,x+11,y,z+8,quartz)if y==h-1 else None
            for l in range(4):
                box(x-11+l,h+l,z-8+l,x+11-l,h+l,z+8-l,dark if l else accent)
            for u in [-5,0,5]:
                for v in [-4,0,4]:
                    for yy in [4,h-1]:place(x+u,yy,z+v,lan)
            # Stairwell occupies only the outer wall.
            for t in range(10):
                yy=t//2
                box(x+j*7,yy,z-5+t,x+j*9,yy,z-5+t,'spruce_slab' if t%2==0 else plank)
            box(x+j*7,4,z-2,x+j*9,4,z+2,air)
            box(x+j*6,5,z-3,x+j*6,6,z+3,'glass')
            box(x+j*7,5,z-3,x+j*9,6,z-3,'glass')
            # No head-height blocks at the staircase entry.
            box(x+j*7,2,z-5,x+j*9,3,z-3,air)
            for u in [-1,1]:
                for v in [-5,0,5]:
                    for y in [1,6]:
                        box(x+u*10,y,z+v-1,x+u*10,y+1,z+v+1,glass)
                        box(x+u*11,y+2,z+v-1,x+u*11,y+2,z+v+1,quartz+'_slab')
                for i in [-7,-3,3,7]:
                    box(x-11*j,0,z+i,x-11*j,h-1,z+i,cream)
                for i in [-5,5]:
                    box(x+u*6,3,z+i,x+u*6,3,z+i,'bookshelf')
                    place(x+u*6,4,z+i,lan);place(x+u*6,h-1,z+i,lan)
            for i in range(-7,8):
                box(x-13*j,3,z+i,x-11*j,3,z+i,accent if i%3 else quartz)
                if abs(i)>2:place(x-13*j,2,z+i,'smooth_quartz_slab[type=top]' if i%3==0 else accent)
            box(x-10*j,0,z-1,x-9*j,2,z+1,air)
            for a in [-1,1]:
                box(x+3*j,0,z+a*3,x+3*j,0,z+a*6,'smooth_quartz')
                box(x+5*j,0,z+a*3,x+5*j,2,z+a*6,'bookshelf' if n%2 else 'chiseled_sandstone')
                if k==0:display('pastry',x+3*j,.94,z+a*4.4,90)
                if n%2:table(x-4*j,z+a*4)
                else:box(x-6*j,0,z+a*6,x-3*j,0,z+a*6,'red_carpet')
                table(x-2*j,z+a*5,5)
                place(x-j*10,4,z+a*4,lan)
            display(['shell_medallion','clock','rose'][n%3],x-11.12*j,h+.39,z,90*j,.57)
            text(x-11.68*j,4.75,z,cafes[k],1.85,90*j,.82)
            display('arcade_arch',x-10.62*j,0,z,90*j,.89)
            if n%2==0:tree(j*12,z+8,1)
            display('lantern',10*j,0,z-5)
            display('bench',11*j,0,z+4,90*j)
        box(13*j,-1,232,13*j,-1,350,brick)
        box(8*j,-1,233,8*j,-1,350,'polished_granite')
    for i in range(236,351,6):place(0,-1,i,'chiseled_sandstone')
    for x in [-7,7]:
        disc(x,233,0,2,quartz);display('compass',x,2,233,0)
def palace():
    # Rose-sandstone curtain wall, vaulted arcade and a second-floor gallery.
    disc(0,0,-3,35,cream,h=3)
    for k in [-1,1]:
        path((k*31,0),(k*44,16),5,quartz)
        path((k*44,16),(k*72,36),5,quartz)
        path((0,k*13),(0,k*56),7,quartz)
    walls(0,0,0,22,14,17,'white_terracotta')
    box(-22,7,-14,22,7,14,'chiseled_quartz_block')
    box(-22,16,-14,22,17,14,quartz)
    for s in [-1,1]:
        for x in [-18,-13,-8,8,13,18]:
            box(x,0,15*s,x,17,15*s,'quartz_pillar')
            box(x-1,6,s*15,x+1,7,s*15,cream)
            for y in (2,10):box(x+1,y,14*s,x+3,y+3,14*s,'purple_stained_glass')
        for y in [0,7,15,17]:box(-22,y,15*s,22,y,15*s,quartz)
        for x in [-15,-9,9,15]:
            turret(x,s*14,3,17+(abs(x)==9)*4,29+(abs(x)==9)*6,'white_terracotta',blue,8)
        for v in [-14,14]:
            turret(22*s,v,5,19,34,'pink_terracotta',blue)
        turret(22*s,0,4,23,40,'white_terracotta','dark_prismarine')
        for z in [-9,0,9]:
            box(8*s,0,z,8*s,15,z,'quartz_pillar')
            for h in (6,15):disc(s*8,z,h,2,lan)
        # Both stairs have 16 half rises and 4+ blocks of headroom.
        box(17*s,0,-9,19*s,12,6,air)
        box(15*s,8,-12,19*s,12,-10,air)
        box(15*s,7,-12,19*s,7,-10,quartz)
        for z in [-10,-3,3]:place(18*s,15,z,lan)
        for t in range(16):
            box(17*s,t//2,6-t,19*s,t//2,6-t,'smooth_quartz_slab' if t%2==0 else quartz)
        box(16*s,8,-9,16*s,9,6,'glass')
        box(20*s,8,-9,20*s,9,6,'glass')
        box(16*s,8,7,20*s,9,7,'glass')
        # Leave the approach to the upper landing free of tower masonry.
        box(15*s,8,-12,19*s,11,-10,air)
        for y in [0,8]:
            for z in [-6,0,6]:
                table(12*s,z,y)
                box(14*s,y,z-1,14*s,y+2,z+1,'bookshelf')
        box(-3,0,s*14,3,6,s*16,air)
        box(-4,0,s*14,4,4,s*16,air)
        for x in [-5,5]:box(x,0,s*16,x,9,s*16,'quartz_pillar')
        box(-4,8,s*15,4,15,s*15,'light_blue_stained_glass')
        display('rose',0,12.1,s*15.65,0 if s==1 else 180,1.74,2.4)
    for j in range(7):box(-20,18+j,-13+j,20,18+j,13-j,blue)
    for x,z,r,h,t in [(0,-2,6,38,60),(-10,1,4,28,48),(10,2,4,30,50),(0,8,4,26,43),(-7,-7,3,32,51),(8,-7,3,31,49)]:
        turret(x,z,r,h,t,'white_terracotta' if x else 'pink_terracotta',blue,19)
        box(x+1,t-3,z,x+3,t-2,z,'red_wool')
    display('crown',0,22,13.8,0,1.2,3)
    box(-2,-1,-30,2,-1,30,'red_concrete')
    for h in [0,8]:
        for z in range(-12,13,4):
            for x in [-4,0,4]:place(x,h+7,z,lan)
        for i in [-1,1]:box(i*3,-1,-30,i*3,-1,30,gold)
    text(0,5.48,16.7,'STORYBOOK CASTLE',1.75,0,1.5)
    for j in [-1,1]:
        text(j*15,2.6,7,'二层观景廊 ↑',1.25)
        for i in range(5):display('lantern',j*5,0,19+i*6)
    for s in [-1,1]:
        for x in [-17,-10,10,17]:
            for i in range(4):
                box(x-2,0,42+i*s,x+2,0,42+i*s,'quartz_slab')
        box(27*s,0,44,27*s,5,44,quartz)
        display('crown',27*s,6.3,44,0,.54)
    # The performance basin ends before the visitor's main path.
    for x in range(-25,26,5):
        if abs(x)>6:
            box(x,-2,61,x,-1,61,lan)
            place(x,0,61,'light_blue_stained_glass')
    for j in [-1,1]:box(7*j,-1,48,7*j,-1,76,quartz)
def gardens():
    path((0,42),(0,90),6,quartz)
    disc(0,139,-1,26,quartz)
    for r,c in [(24,'polished_granite'),(20,gold),(15,teal)]:disc(0,139,-1,r,c,r-1.2)
    disc(0,139,0,9,quartz);disc(0,139,0,7,water);disc(0,139,1,3,teal)
    box(0,2,139,0,4,139,lan);place(0,5,139,water)
    for j in [-1,1]:
        for k in range(8):
            x=19+5*k
            for z in [111-2*k,170-3*k]:
                if (j==1 and z<130) or (j==-1 and z>130):flower(j*x,z,3)
        for i in range(6):
            tree(j*(78-i*2),109+11*i,i%3)
            display('bench',j*18,0,109+12*i,j*90)
        for z in [82,96,117,146,168,205,218]:display('lantern',j*10,0,z)
        for z in [80,198]:flower(j*28,z,5)
    import zodiac
    zodiac.build()
    for j in [-1,1]:
        for z in range(30,80,5):place(j*6,-1,z,lan)
    text(0,3,218,'← 明日世界     城堡 ↑     宝藏湾 →',1.9)

