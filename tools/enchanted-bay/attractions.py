"""At-grade attractions, interior stages, track geometry and show cues."""
from park import *
from rides import portal,route,curve,rides
def lobby(x,z,title,w=14,d=11,h=10,c='yellow_terracotta',trim=teal,mode='food'):
    prepare(x,z,w+1,d+3,'polished_diorite')
    walls(x,z,0,w,d,h,c)
    for t in range(4):
        box(x-w-1+t,h+t,z-d-1+t,x+w+1-t,h+t,z+d+1-t,trim)
    for s in [-1,1]:
        for i in range(-w+2,w,5):
            box(x+i,1,z+d*s,x+i+2,3,z+d*s,glass)
            box(x+i,h-4,z+d*s,x+i+1,h-2,z+d*s,glass)
            box(x+i-1,0,z+s*(d+1),x+i-1,h-1,z+s*(d+1),quartz)
        for j in range(-d+2,d,5):
            box(x+w*s,1,z+j,x+w*s,4,z+j+2,glass)
            box(x+(w-1)*s,1,z+j,x+(w-1)*s,3,z+j+2,'bookshelf')
        box(x-w-1,5,z+(d+1)*s,x+w+1,5,z+(d+1)*s,quartz)
        box(x-2,0,z+(d-1)*s,x+2,3,z+(d+1)*s,air)
        for j in [-1,1]:
            box(x+j*3,0,z+(d+1)*s,x+j*3,5,z+(d+1)*s,quartz)
            place(x+j*3,3,z+(d+1)*s,lan)
        display('lantern',x+5*s,0,z+d+2)
        for j in range(-d+3,d-1,5):
            if mode=='food':table(x+s*6,z+j)
            if mode=='stage':
                box(x+4*s,0,z+j,x+(w-3)*s,0,z+j,'crimson_stairs[facing=south]')
            if mode=='queue':
                box(x+5*s,0,z+j,x+(w-3)*s,0,z+j,'tinted_glass')
    for i in range(x-w+3,x+w-2,5):
        for j in range(z-d+3,z+d-2,5):place(i,h,z+(j-z),lan)
    box(x-1,-1,z-d,x+1,-1,z+d,'red_concrete')
    if mode=='food':
        box(x-7,0,z-d+2,x-3,0,z-d+2,quartz);display('pastry',x-5,1,z-d+2)
    if mode=='stage':
        box(x-9,0,z-d+1,x+9,1,z-d+6,plank)
        box(x-8,2,z-d+1,x+8,h-1,z-d+1,'blue_concrete')
        for i in (-9,9):box(x+i-1,1,z-d+2,x+i+1,h-1,z-d+2,'red_wool')
        display('crown',x,6,z-d+2,0,1)
        text(x,8.77,z-d+1.58,'STARLIGHT',1.7,0)
    names = ['Metro Chase','Sunken Treasure','Soaring','Sky Voyage','Honey Woods','Star Patrol',
             'Heroes Hall','Moon Terrace','Starlight Hall','Digital Challenge','Toy Box','Forest Theatre',
             'Central Station','City Live','El Teatro','Lake Theatre','Lakeside Village','Lake Dining','Coffee House','Garden Tea']
    titles = [i[1] for i in indoor]+['英雄展览馆','漫月食府','星空会客厅','创界数字挑战','积木玩具屋',
             '林间剧场','动物城中央车站','新城生活秀','凡迭戈剧院','湖畔大剧院','湖畔小镇','湖畔餐厅','咖啡馆','花园茶会']
    title=dict(zip(titles,names))[title]
    text(x,5.69,z+d+1.62,title,2.18,0,1.2)
    text(x,4.39,z-d-1.64,title,1.9,180,.9)
    if mode!='stage':display('compass',x,h+1.3,z+d+1,0,1.25)
def spinner(k,title,model,x,z,r,n,cycles,amp,canopy=False):
    size=int(r+5);prepare(x,z,size,size,cream)
    disc(x,z,-1,r+3,teal);disc(x,z,-1,r+2,quartz)
    disc(x,z,-1,r+.4,'chiseled_sandstone',r-.6)
    for j in range(36):
        a=j*pi/18;place(x+round((r+2)*cos(a)),-1,z+round((r+2)*sin(a)),lan)
    if canopy:
        display('canopy',x,0,z,dist=2.7)
        entities[math.floor((x+X+.5)/16),math.floor((z+Z+.5)/16)][-1]['brightness']=(10,dict(sky=(3,15),block=(3,12)))
        box(x-1,0,z-1,x+1,6,z+1,'red_terracotta')
        for h in [0,2,4]:disc(x,z,h,2,gold)
    else:
        disc(x,z,0,1.5,teal,h=5)
        for h,c in [(1,lan),(3,gold),(5,quartz)]:disc(x,z,h,2.4,c)
        if k=='jet':
            disc(x,z,0,1.03,'light_gray_concrete',h=8)
            display('orbital_hub',x,0,z,dist=2.2)
        else:
            display('shell',x,3.4,z,0,.85)
    points=[]
    for j in range(n):
        t=j/n;a=2*pi*cycles*(t-sin(2*pi*t)/(2*pi))
        x1,z1=r*sin(a),r*cos(a)
        if k=='cups' or k=='roundup':
            x1+=1.9*sin(5*a);z1+=1.9*cos(5*a)
        y=(1.14 if canopy else .66)+amp*(1-cos(4*a))*.5
        points.append((x+x1,y,z+z1))
    route(k,title,model,(x,0,z+size-1),(x+4,0,z+size-1),points,'block.note_block.flute',3.9)
    if k in ('sky','jet'):
        rides[k]['frames']=[(u,h,v,round(degrees(atan2(u-x,v-z)) * -1 - 90,3))
                            for u,h,v,_ in rides[k]['frames']]
    # Stationary display until a ride dispatches.
    count=8 if canopy else 6
    fleet=rides[k]['fleet']={}
    for b in range(1,count):
        angle=2*pi*b/count
        frames=[(x+(a-x)*cos(angle)+(c-z)*sin(angle),h,z-(a-x)*sin(angle)+(c-z)*cos(angle),yaw-degrees(angle)) for a,h,c,yaw in rides[k]['frames']]
        if b==count//2:
            rides[k]['second']=frames
            continue
        name='ebf_'+k+'_'+str(b)
        fleet[name]=frames
        a,h,c,yaw=frames[0]
        display(model,a,h,c,yaw)
        u,_,v=world(a,h,c)
        ob=entities[math.floor(u/16),math.floor(v/16)][-1]
        ob['Tags'][1][1].append(name)
        ob['teleport_duration']=(3,2)
def coaster(k,name,x,z,model,off,n,color):
    pts=curve([(x+a,b,z+c)for a,b,c in off],n)
    x0,_,z0=pts[0];x0,z0=round(x0),round(z0)
    # A ribbon deck, inset lamps and piers up to the underside of the rail.
    prev=None;last=None
    for i,(a,b,c) in enumerate(pts):
        p,q,t=round(a),math.floor(b-1.19),round(c)
        if prev:
            line(*prev,p,q,t,color)
        prev=(p,q,t)
        if last is None or hypot(last[0]-p,last[1]-t)>9:
            if q>0:box(p,0,t,p,q-1,t,'polished_blackstone_bricks'if k=='tron' else 'stripped_spruce_log')
            last=(p,t)
    for i,(a,b,c) in enumerate(pts):
        p,q,t=round(a),math.floor(b-1.19),round(c)
        box(p-1,q+1,t-1,p+1,q+3,t+1,air)
        place(p,q,t,lan if i%6==0 else color)
    route(k,name,model,(x0,0,z0+4),(x0+5,0,z0+4),pts,'block.note_block.bass',4.5)
    for i in [-1,1]:
        box(x0+8*i,0,z0-4,x0+8*i,5,z0-4,teal)
        box(x0+8*i,0,z0+2,x0+8*i,5,z0+2,teal)
        box(x0+8*i,5,z0-4,x0,5,z0+2,quartz)
        place(x0+4*i,4,z0,lan)
def outside():
    spinner('carousel','幻想曲旋转木马','pony',41,184,5.8,246,2,.29,True)
    spinner('sky','云朵飞行','jade_airship',-60,96,9,230,2,3.6)
    spinner('jet','喷气背包飞行器','jetpack',-216,97,12,270,3,6)
    spinner('roundup','牛仔嘉年华','cab',-149,-191,7,210,2,.22)
    spinner('spring','弹簧环车','spring_car',-178,-170,7,198,3,.82)
    spinner('cups','旋转蜜罐','cup',71,-200,9,218,2,.16)
    prepare(-208,-199,16,14,cream)
    shuttle=[]
    for j in range(236):
        f=j/236;s=sin(8*pi*f)*sin(pi*f)**.5
        shuttle.append((-208+14*s,1.31+13*(s**2),-199))
    for x in range(-14,15):
        h=round(13*(x/14)**2)
        box(-208+x,-1,-200,-208+x,h-1,-198,'yellow_concrete')
        place(-208+x,h-1,-199,'red_concrete')
    route('rex','冲天赛车','cab',(-208,0,-194),(-203,0,-194),shuttle,'block.note_block.bell',4.4)
    # Parallel lanes keep the two cars apart at reversals.
    first=rides['rex']['frames']
    rides['rex']['second']=[(a,h,c+.92,d) for a,h,c,d in first]
    rides['rex']['frames']=[(a,h,c-.92,d) for a,h,c,d in first]
    prepare(-359,-113,67,48,'light_gray_concrete')
    coaster('tron','创极速光轮',-359,-113,'bike',[(0,1.42,28),(32,1.52,25),(55,6,14),(54,15,-12),(27,18,-27),(-3,9,-19),(-24,4,-29),(-55,5,-17),(-54,12,4),(-31,6,19),(-17,1.65,24)],248,'cyan_concrete')
    # Sweeping canopy ribs over the launch curve.
    for j in range(25):
        a=pi*(j/24)
        u=round(-359+52*cos(a));v=round(-114-25*sin(a));h=24+round(6*sin(a*2))
        for i in range(-15,16):
            z=v+i;y=h-round(5*(i/15)**2)
            if j>0:line(old[i][0],old[i][1],old[i][2],u,y,z,quartz if i%5==0 else 'light_blue_stained_glass')
        old={i:(u,h-round(5*(i/15)**2),v+i)for i in range(-15,16)}
        if j%3==0:
            box(u,0,v-15,u,h-5,v-15,quartz)
            box(u,h-6,v-14,u,h-6,v+14,lan)
    prepare(157,-142,51,39,'moss_block')
    for a,b,r,h in [(-16,-5,14,16),(17,-4,18,13),(-1,7,12,22),(32,14,10,10)]:
        for i in range(h):disc(157+a,-142+b,i,r*(1-i/h)**.65,rng.choice(['tuff','brown_terracotta','granite','andesite']))
    coaster('mine','七峰矿车',157,-142,'train',[(0,1.54,28),(27,2,27),(44,11,18),(40,17,-11),(16,10,-23),(1,7,-10),(-25,3,-21),(-43,10,-13),(-38,12,8),(-21,5,23),(-12,1.76,27)],257,'dark_oak_planks')
    for i in [-1,1]:
        box(157+i*4,4,-152,157+i*4,11,-152,wood)
    # Canyon river under a shared mountain skyline.
    prepare(325,292,46,31,'moss_block')
    for x,z,r,h in [(339,296,27,39),(306,288,22,24),(356,282,16,27)]:
        for i in range(h):
            disc(x+round(3*sin(i/7)),z,i,max(1,r*(1-i/h)**.68),rng.choice(['gray_terracotta','stone','andesite','tuff','dripstone_block']))
    for i in range(7):box(336+i,1,313,336+i,21-int(abs(i-3)*2),315,'light_blue_stained_glass')
    for key,name,model,control,n in [
        ('river','雷鸣山漂流','raft',[(210,323),(228,306),(272,312),(313,327),(357,329),(363,347),(313,362),(245,354),(210,337)],309),
        ('canoe','探险家独木舟','boat',[(196,114),(222,92),(252,97),(299,118),(341,128),(307,145),(248,140),(202,131)],358),
        ('voyage','晶彩奇航','boat',[(-63,-85),(-91,-76),(-99,-57),(-75,-48),(-43,-53),(-20,-65),(-31,-84)],278)]:
        pts=curve([(a,.18,b)for a,b in control],n)
        for x,y,z in pts:
            a,b=round(x),round(z)
            disc(a,b,-4,4,'sand',h=3);disc(a,b,-2,4,water);disc(a,b,-1,4,air,h=8)
        x,z=control[0]
        pad=(x-6,0,z) if key!='voyage' else (x,0,z-6)
        out=(pad[0]-4,0,pad[2])
        box(pad[0]-6,-2,pad[2]-2,pad[0]+2,-1,pad[2]+2,plank)
        route(key,name,model,pad,out,pts,'ambient.underwater.enter',4.1)
    for x,z in [(-86,-65),(-56,-70),(-115,-69)]:
        disc(x,z,-3,5,teal,h=4);display('rose',x,3,z,0,1.28);box(x,0,z,x,2,z,quartz)
    for i in range(18):
        x=293+i;z=264
        h=min(8,i//2)
        box(x,0,z-1,x,h,z+1,'spruce_planks')
        for j in [-2,2]:place(x,h+1,z+j,'spruce_fence')
    for i in range(30):
        h=8-round(2*sin(pi*i/29));x=311+i
        box(x,h,263,x,h,265,'spruce_slab[type=top]')
        for z in [262,266]:place(x,h+1,z,'spruce_fence')
    for i in range(18):
        h=8-i//2
        box(341+i,0,263,341+i,h,265,plank)
    text(292,2.4,264,'CAMP BRIDGE',1.55)


# Underground soundstages. Each doorway has its own two-way transfer.
indoor=[
 ('hot','热力追踪',225,-222,'patrol','cyan_terracotta','red_terracotta','block.note_block.bit',318),
 ('pirates','沉落宝藏之战',387,-12,'galleon','dark_prismarine','sandstone','ambient.underwater.enter',440),
 ('soar','翱翔·飞越地平线',391,398,'glider','light_blue_concrete','cut_sandstone','block.note_block.chime',393),
 ('pan','天空奇航',-63,-228,'boat','blue_concrete','white_terracotta','block.note_block.harp',348),
 ('pooh','百亩林历险',125,-258,'honey_pot','lime_terracotta','yellow_terracotta','block.note_block.flute',360),
 ('buzz','星际光能挑战',-330,86,'pod','black_concrete','light_gray_concrete','block.note_block.pling',310)]
def citytower(x,y,z,w,h,c):
    box(x-w,y,z-w,x+w,y+h-1,z+w,c)
    box(x-w-1,y+h,z-w-1,x+w+1,y+h,z+w+1,quartz)
    box(x-w+1,y+h+1,z-w+1,x+w-1,y+h+2,z+w-1,teal)
    for j in range(2,h-1,4):
        for i in range(-w+1,w,2):
            for s in [-1,1]:
                col=lan if (i+j+x)%5==0 else 'light_blue_stained_glass'
                box(x+i,y+j,z+s*w,x+i,y+j+1,z+s*w,col)
                box(x+w*s,y+j,z+i,x+w*s,y+j+1,z+i,col)
def ship(x,y,z,r=1):
    for t in range(6):
        disc(x,z,y+t,13+t,wood if t in (1,4) else plank,h=1,ratio=.32)
    for a in range(-16,17,2):
        for s in [-1,1]:
            b=round(5.55*sqrt(1-(a/18)**2))*s
            place(x+a,y+6,z+b,'spruce_fence')
    for i,h in [(-10,14),(0,20),(10,16)]:
        box(x+i,y+6,z,x+i,y+6+h,z,wood)
        box(x+i,y+h+4,z-6,x+i,y+h+4,z+6,wood)
        for j in range(9):
            w=5-j//6;u=x+i+round(sin(j*pi/8)*2)
            box(u,y+h+3-j,z-w,u,y+h+3-j,z+w,'white_wool' if j!=5 else 'red_wool')
        box(x+i+1,y+h+5,z,x+i+3,y+h+6,z,'red_wool')
    for i in [-14,14]:
        for t in [-2,2]:place(x+i,y+6,z+t,lan)
def darkrides():
    for k,title,x,z,model,wall,front,sound,n in indoor:
        lobby(x,z,title,16,12,12,front,teal if k not in ('pan','pooh')else blue,'queue')
        for s in [-1,1]:
            for dx in [5,10]:
                display('lantern',x+s*dx,0,z+4)
            text(x+s*4,1.1,z+3,'候乘厅  ↑',.94,None,.3)
        y=-38
        box(x-41,y-1,z-32,x+41,y+29,z+32,wall)
        box(x-40,y,z-31,x+40,y+28,z+31,air)
        floor={'pirates':water,'hot':'gray_concrete','pan':'black_concrete','soar':'light_blue_concrete','pooh':'moss_block','buzz':'blue_concrete'}[k]
        box(x-40,y-1,z-31,x+40,y-1,z+31,floor)
        for j in range(180):
            v=rng.randint(-39,39);u=rng.randint(-30,30)
            place(x+v,y+29,z+u,lan)
            if j%2:place(x+v,y+rng.randint(8,26),z-32,lan)
        for v in range(-36,37,8):
            for u in range(-28,29,8):place(x+v,y-1,z+u,lan)
        # The scene starts on the far side of a threshold. All distances are in blocks.
        if k in ['hot','pan']:
            for a in range(-34,35,9):
                for b in (-26,26,0):
                    if b==26 and abs(a)<14:continue
                    citytower(x+a,y,z+b,3,rng.randrange(7,21 if k=='hot' else 12),rng.choice(['brown_terracotta','orange_terracotta','light_gray_concrete',brick]))
            for a in range(-30,32,5):
                for b in (-16,13):box(x+a,y-1,z+b,x+a+2,y-1,z+b,quartz)
            if k=='hot':
                for a in (-17,17):
                    box(x+a,y+7,z-21,x+a,y+7,z-6,quartz)
                    box(x+a,y+7,z+6,x+a,y+7,z+21,quartz)
                    for b in (-15,14):
                        for h in range(3):place(x+a,y+4+h,z+b,['lime_concrete','yellow_concrete','red_concrete'][h])
                for j in range(6):
                    text(x-21+j*8,y+5,z-22,['STATION','NEON PLAZA','RAINFOREST RD','MAIN ST','ICE TOWN','EXIT'][j],1.3)
            else:
                display('clock',x,y+9,z+4,0,1.1)
                disc(x+16,z-8,y+19,3.5,lan,h=3)
        if k=='pirates':
            ship(x,y-4,z)
            for a in [-36,-19,-9,8,20,36]:
                for b in [-26,26]:
                    if b==26 and abs(a)<15:continue
                    for j in range(19):
                        disc(x+a,z+b,y+j,5-j/5,'tuff')
                        if j<7:disc(x+a,z+b,y+j,3-j/3,'amethyst_block')
                    place(x+a,y+18,z+b,lan)
            for a in range(-10,11,3):
                box(x+a,y+1,z-8,x+a+1,y+2,z-7,gold)
                place(x+a,y+3,z-8,lan)
            for j in (-1,1):
                for i in range(9):
                    box(x+36*j,y,z+i-4,x+36*j,y+17-(i-4)**2,z+i-4,'light_blue_stained_glass')
                box(x+37*j,y+5,z-4,x+37*j,y+5,z+4,lan)
        if k=='soar':
            for i in range(65):
                a=rng.randint(-37,37);b=rng.randint(-29,28)
                if b>9 and abs(a)<16:continue
                h=max(1,round((12-abs(b)/3)*(1-abs(a)/44)))+rng.randint(0,3)
                for j in range(h):disc(x+a,z+b,y+j,min(4,.8+(h-j)*.47),'snow_block' if j>h-3 else 'stone')
            for i in range(23):
                a=rng.randint(-34,34);b=rng.randint(-28,28)
                disc(x+a,z+b,y+rng.randint(20,25),6,'white_wool',h=2,ratio=.66)
            for a in range(-38,39,5):box(x+a,y+12,z-32,x+a+2,y+18,z-32,lan)
        if k=='pooh':
            for a in [-36,-22,-10,0,10,22,36]:
                for b in [-26,0,26]:
                    if b==26 and abs(a)<20:continue
                    h=rng.randrange(8,17)
                    disc(x+a,z+b,y,1.68,'oak_log',h=h)
                    for i in range(-4,5):disc(x+a,z+b,y+h+i,6-abs(i)*.65,leaves)
                    for s in [-1,1]:place(x+a+s,y+3,z+b+2,lan)
            for a in [-17,1,17]:
                for j in range(6):disc(x+a,z+5,y+j,[2,3,3,3,2,3][j],'yellow_terracotta'if j!=4 else gold)
                display('pastry',x+a,y+6,z+5,0,1.7)
        if k=='buzz':
            for a in range(-35,36,14):
                for b in (-29,0,29):
                    if b==29 and abs(a)<15:continue
                    display('rose',x+a,y+6,z+b,0,1.78)
                    box(x+a-1,y,z+b-1,x+a+1,y+12,z+b-1,'purple_concrete')
                    box(x+a,y+3,z+b,x+a,y+10,z+b,lan)
            for j in range(6):
                disc(x,z,y+17+j,9-j,'purple_stained_glass',ri=7-j)
        box(x-11,y-1,z+17,x+12,y-1,z+30,plank)
        for a in (-10,-4,4,11):
            box(x+a,y,z+27,x+a,y+5,z+27,wood)
            box(x+a,y+4,z+26,x+a,y+4,z+26,lan)
            for b in (18,24):place(x+a,y-1,z+b,lan)
        box(x-10,y+6,z+17,x+11,y+6,z+28,front)
        for a in (-7,0,7):
            for b in (19,24):place(x+a,y+6,z+b,lan)
        portal((x,0,z-5),(x,y,z+24),180,'进入  ·  '+title)
        portal((x+8,y,z+24),(x+1,0,z+6),0,'返回地面')
        heights={'pan':[6,12,17,13,10,6],'soar':[9,16,18,11,14,10],'pirates':[.45,.45,.45,.45,.45,.45],'hot':[1,1,1,1,1,1],'buzz':[2,6,4,7,3,4],'pooh':[1,1,1,1,1,1]}[k]
        controls=[(0,1 if k!='pirates'else .45,14),(11,2 if k in ('pan','soar')else heights[0],14)]
        controls+=list(zip([25,30,21,-12,-29,-25],heights,[10,-5,-16,-16,-7,10]))
        controls+=[(-11,2 if k in ('pan','soar')else heights[5],14)]
        pts=curve([(x+a,y+h,z+b)for a,h,b in controls],n)
        pts=[(a,max(h,y+.39),b) for a,h,b in pts]
        for a,h,b in pts:
            u,v=round(a),round(b)
            box(u-2,max(y,math.floor(h-.51)),v-2,u+2,math.floor(h+3.3),v+2,air)
            if k=='hot':place(u,y-1,v,'polished_blackstone')
        route(k,title,model,(x,y,z+19),(x+5,y,z+19),pts,sound,4)


stages=[]
def districts():
    for x,z,name,w,d,col,mode in [
        (-150,21,'英雄展览馆',19,14,'gray_concrete','stage'),
        (138,122,'漫月食府',14,12,'red_terracotta','food'),
        (-267,100,'星空会客厅',14,11,'blue_concrete','stage'),
        (-375,-36,'创界数字挑战',21,15,'cyan_terracotta','stage'),
        (-191,-229,'积木玩具屋',12,10,'red_concrete','food'),
        (-107,-276,'林间剧场',21,15,'green_terracotta','stage'),
        (189,-255,'动物城中央车站',15,11,'orange_terracotta','food'),
        (190,-202,'新城生活秀',14,10,'orange_terracotta','stage'),
        (438,118,'凡迭戈剧院',21,14,'red_terracotta','stage'),
        (-97,294,'湖畔大剧院',22,17,'red_terracotta','stage'),
        (-152,380,'湖畔小镇',15,10,'yellow_terracotta','food'),
        (-118,381,'湖畔餐厅',14,10,'orange_terracotta','food'),
        (-187,380,'咖啡馆',13,10,'white_terracotta','food'),
        (108,-39,'花园茶会',13,11,'white_terracotta','food')]:
        lobby(x,z,name,w,d,12 if mode=='stage' else 10,col,blue if x<0 else teal,mode)
        if mode=='stage':
            stages.append((x,z,d))
            disc(x,z+1,-1,1.5,'amethyst_block')
            text(x,1.28,z+1,'紫晶台  ·  开场',1.1)
            for u in [-7,7]:display('lantern',x+u,2,z-d+4)
        else:
            for s in [-1,1]:
                display('awning',x+9*s,0,z+d+1)
                display('cart',x+9*s,0,z+d+2)
                for f in [-4,4]:display('pastry',x+s*6,1.08,z-d+3+5*((d-3+f)//5))
        if x==138:
            for t in range(8):box(x-8+t,14+t,z-7+t,x+8-t,14+t,z+7-t,teal)
            for u in [-12,12]:turret(x+u,z+8,2,13,20,'red_terracotta',teal,10)
    for i in range(9):
        for j in [0,1]:
            x,z=162+i*14,-282+j*26
            if j and x<210:continue
            prepare(x,z,6,6,'stone_bricks')
            citytower(x,0,z,5,rng.randrange(13,33),['yellow_terracotta',brick,'green_terracotta','orange_terracotta','blue_terracotta'][i%5])
            box(x-4,0,z-4,x+4,5,z+4,air)
            box(x-1,0,z+5,x+1,3,z+5,air)
            for a in [-3,3]:
                place(x+a,6,z,lan);display('bench',x+a,0,z,90)
    display('clock',189,9,-242,0,1.7)
    text(225,8,-208,'POLICE',2.25,0)
    for s in [-1,1]:
        for u in (0,1,2,3):
            display('ticket',s*(1.5+2.7*u if u<2 else (14 if u==2 else 32)),0,374)
        display('balloons',s*9,0,353);display('balloons',s*8,0,230)
        for j in range(4):
            x=s*(8 if j%2 else 10);z=261+24*j
            display('cart',x,0,z,90*s)
        for j in range(7):
            x=s*6;z=240+j*17
            box(x-1,-1,z-2,x+1,-1,z+2,'polished_andesite')
            box(x,0,z-1,x,0,z+1,leaves)
            for t in (-1,1):place(x,1,z+t,'flowering_azalea')
            place(x,1,z,lan)
        for i in range(9):
            x=s*(31+i*7)
            tree(x,78-abs(i-3)*4,i%3)
            tree(x,166-abs(i-3)*5,1)
        for z in [193,90,60,43,22]:
            for i in [11,15,19]:
                if z!=43 and get(i*s,-1,z) in (grass,cream,'moss_block'):flower(i*s,z,2)
    for x,z in [(14,148),(24,212),(-19,162),(-14,195),(-30,130),(13,114),(-14,76),(14,76),(-152,399)]:
        display('balloons',x-2,0,z)
        display('cart',x,0,z)
        display('awning',x,0,z)
    for x,z,t in [(0,349,'城堡 ↑'),(4,220,'旋转木马 ↗'),(-11,120,'明日世界 ←'),(-82,-160,'玩具区 ←'),(129,-188,'动物城 ↗'),(168,149,'宝藏湾 →'),(187,273,'探险岛 →'),(224,-194,'热力追踪 ↑')]:
        if not x:x=-5
        display('plaque',x,0,z)
        text(x,1,z+.13,t,1.06,0,.36)
    # Boardwalk and a ship accessible from shore.
    ship(332,-4,95)
    box(306,-2,34,310,-1,93,plank)
    box(307,-2,92,318,-1,98,plank)
    box(314,0,93,317,4,97,air)
    for j in range(4):
        box(314+j,j//2,93,314+j,j//2,97,'spruce_slab'if j%2==0 else plank)
    box(318,2,93,321,2,97,air)
    for i in (307,309):
        for j in range(54,92,6):
            place(i,-1,j,lan)
            display('beacon',i+(-1 if i==307 else 1),0,j)
    text(308,2,53,'SHIP ACCESS',1.8)
    for a,b in [(321,94),(344,97),(316,96)]:display('buoy',a,3.1,b)
    prepare(273,65,13,10,'sand')
    for x in (266,273,280):
        disc(x,65,0,3.5,'sandstone');disc(x,65,0,2.5,water)
        place(x,1,65,lan);display('buoy',x,2.4,65)
    text(273,2,74,'SPLASH COVE',1.8)
    # Connected hedge maze. DFS generates passages two blocks wide.
    x,z=60,-57
    prepare(x+15,z+15,16,16,cream)
    box(x,0,z,x+30,1,z+30,leaves)
    cells=set()
    def walk(i,j):
        cells.add((i,j))
        a,b=x+1+i*3,z+1+j*3
        box(a,0,b,a+1,1,b+1,air)
        if (i+j)%4==0:place(a,-1,b,lan)
        ns=[(-1,0),(1,0),(0,-1),(0,1)];rng.shuffle(ns)
        for u,v in ns:
            if 0<=i+u<10 and 0<=j+v<10 and (i+u,j+v)not in cells:
                box(a+u,0,b+v,a+1+u,1,b+1+v,air)
                walk(i+u,j+v)
    walk(0,9)
    box(x+1,0,z+30,x+2,1,z+30,air);box(x+30,0,z+1,x+30,1,z+2,air)
    text(x+2,2.6,z+31,'GARDEN MAZE',1.7)
    display('rose',x+31,3,z+1,90)
    for a,b in [(41,184),(-60,96),(-216,97),(-149,-191),(-178,-170),(71,-200)]:
        # Recessed lights are visible from a low camera as well.
        for j in [-1,1]:
            place(a+3*j,-1,b,lan)
            place(a,-1,b+3*j,lan)
    for k,r in rides.items():
        a,h,b=r['pad']
        if h!=0:continue
        for j in [-1,1]:
            display('beacon',a+2*j,h,b+1)
            place(a+2*j,-1,b+1,lan)
        if k in ('voyage','canoe','river'):
            box(a-2,-1,b+2,a+2,-1,b+5,plank)
            display('buoy',a-2,1.1,b+4)
        else:
            for j in [-1,1]:display('lantern',a+4*j,h,b+4)
    box(-1,-1,82,1,-1,84,'amethyst_block')
    text(-3,1.5,83,'紫晶台  ·  城堡光影秀',1.45)

    path((181,323),(198,323),2,plank)
    path((-63,-95),(-63,-115),2,plank)
    path((308,35),(308,15),3,plank)
    # Cut the full swept envelope through roof ribs and any adjacent support.
    for k in ['mine','tron']:
        for a,h,c,_ in rides[k]['frames']:
            u,v=round(a),round(c)
            box(u-1,math.floor(h-.15),v-1,u+1,math.floor(h+2.7),v+1,air)

