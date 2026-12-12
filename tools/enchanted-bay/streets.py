"""Approach paths, planting, entrances and the view from the queue."""
from attractions import *
from scipy.ndimage import distance_transform_edt

def refine():
    # Link the public side of each attraction to the nearest promenade.
    route_map=Image.new('1',(W,D));draw=ImageDraw.Draw(route_map)
    for row in plan['roads']:
        if row['kind'] not in ('future','rail'):
            draw.line([(x-X+west,z-Z+north)for x,z in row['pointsXZ']],fill=1,width=2)
    _,nearest=distance_transform_edt(~np.asarray(route_map),return_indices=True)
    approach=[(x,z+15)for k,name,x,z,*rest in indoor]
    approach+=[(x,z+d+3)for x,z,d in stages]
    approach+=[(x,z+5)for r in rides.values()for x,y,z in [r['pad']]if y==0]
    approach+=[(61,-24),(108,-24),(138,136),(-191,-216),(189,-240),(308,35),(-152,395)]
    for x,z in approach:
        i,j=nearest[:,z+north,x+west]
        i=int(i)-north;j=int(j)-west
        n=max(abs(j-x),abs(i-z),1)
        for t in range(n+1):
            u,v=round(x+(j-x)*t/n),round(z+(i-z)*t/n)
            for dx in range(-3,4):
                for dz in range(-3,4):
                    a,b=u+dx,v+dz
                    if get(a,-1,b) not in (grass,'polished_diorite'):continue
                    if get(a,0,b) not in [air,'allium','azure_bluet','poppy','short_grass','cornflower']:continue
                    place(a,0,b,air)
                    place(a,-1,b,cream if dx*dx+dz*dz>7 else tile)
    # Thematic entrance silhouettes.
    for k,name,x,z,model,wall,front,sound,n in indoor:
        for s in [-1,1]:
            a=x+s*14
            if k=='pirates':
                turret(a,z+11,4,14,20,'sandstone','red_terracotta')
                display('buoy',a,2.5,z+15.2)
                box(a,20,z+11,a,22,z+11,wood)
                box(a+1,21,z+11,a+3,22,z+11,'red_wool')
                box(x-8,6,z+14,x+8,6,z+15,wood)
                for h in (1,8,15):place(a,h,z+15,lan)
            if k in ('soar','pooh'):
                for h in range(5):
                    disc(a,z+11,h*3,5-h*.63,'mossy_stone_bricks' if k=='soar' else 'oak_log',h=3)
                if k=='pooh':
                    for h in range(-4,5):disc(a,z+11,16+h,7-abs(h),leaves)
                else:
                    box(a,14,z+11,a,18,z+11,'chiseled_stone_bricks')
                    display('compass',a,16,z+12.5,0,1.55)
            if k=='pan':
                turret(a,z+10,4,16,28,'white_terracotta',blue)
                display('clock',a,10,z+14.3,0,1.4)
            if k=='hot':
                box(a-2,0,z+12,a+2,17,z+14,'gray_concrete')
                for j in range(3):
                    box(a-1,4+j*4,z+14,a+1,6+j*4,z+14,glass)
                    box(a-1,5+j*4,z+13,a+1,5+j*4,z+13,lan)
                box(x-10,9,z+13,x+10,9,z+15,teal)
                for j in (-8,-4,4,8):place(x+j,9,z+15,lan)
            if k=='buzz':
                box(a-1,0,z+13,a+1,16,z+15,'blue_concrete')
                box(a,0,z+15,a,15,z+15,lan)
                display('rose',a,13,z+15.8,0,1.1)
            display('lantern',x+6*s,0,z+17)
            for j in [4,8]:
                place(x+6*s,-1,z+j,lan)
            for t in [2,7,-3]:
                display('plaque',x+7*s,0,z+t)
                text(x+7*s,1,z+t+.135,'候乘通道',1.12,0,.36)
            # Lit flanking piers and a short dark passage conceal the scene change.
            box(x+3*s,0,z-9,x+3*s,4,z-1,teal)
            box(x+3*s,2,z-2,x+3*s,3,z-2,lan)
            box(x-3,4,z-8,x+3,4,z-1,dark)
            box(x-2,0,z-9,x+2,3,z-9,wall)
            display('beacon',x+s*2,0,z-1)
        for a in [-9,-5,5,9]:
            place(x+a,4,z+14,lan)
            box(x+a,5,z+13,x+a,5,z+14,quartz)
    # Crown the rose castle approaches with formal gardens and a lit balustrade.
    for s in [-1,1]:
        for j in range(5):
            a=s*(28+j*12)
            for z in [58,70]:
                flower(a,z,4)
                if j%2==0:display('lantern',a,1,z,90)
        for j in range(8):
            x,z=s*(43+6*j),41+int(4*sin(j/3))
            if get(x,-1,z)==grass:tree(x,z,j%3)
        for z in range(18,76):
            if z in range(32,49) or get(s*6,-1,z)==air:continue
            place(s*6,0,z,'smooth_quartz_slab')
            if z%6==0:
                place(s*6,0,z,quartz)
                display('beacon',s*6,1,z)
        for z in range(24,74,10):
            place(s*4,-1,z,lan)
    # Floating lanterns and mineral veins in the cave, pendant lamps in the lobbies.
    for k,title,x,z,model,wall,front,sound,n in indoor:
        for a,b in [(-9,7),(9,7),(-9,-5),(9,-5)]:
            box(x+a,8,z+b,x+a,11,z+b,iron)
            box(x+a,7,z+b,x+a,7,z+b,lan)
            display('crown',x+a,7,z+b+.65,0,.38)
        if k=='pirates':
            for s in [-1,1]:
                for a in range(-31,32,6):
                    b=z+29*s
                    if s==1 and abs(a)<14:continue
                    h=5+(a+31)%9
                    box(x+a,-38,b,x+a,-38+h,b,'prismarine_bricks')
                    for j in range(h):
                        if j%3==1:place(x+a,-38+j,b-s,lan)
                    display('rose',x+a,-38+h,b-1.8*s,0,1)
                for a in range(-12,13,4):
                    display('beacon',x+a,-36,z+3*s)
                    place(x+a,-37,z+3*s,lan)
                for a in (9,14,19):
                    for b in range(3):
                        box(x+s*a+b,-38,z-27,x+s*a+b,-34+b,z-27,'amethyst_block')
                        place(x+s*a+b,-33+b,z-27,lan)
    # Low front edge for the pastry counters. Top surface at 0.94 m.
    for s in [-1,1]:
        for j in range(6):
            z=244+j*18
            for t in (-1,1):
                place(26*s,3,z+5*t,lan)
                box(25*s,0,z+7*t,27*s,2,z+7*t,'bookshelf')
                for h in [5,6]:
                    place(25*s,h,z+7*t,'bookshelf')
                if j%2==0:
                    box(29*s,0,z+3*t,29*s,0,z+6*t,air)
                    display('counter',29*s,0,z+4.5*t,90*s)
                else:display('balloons',31*s,0,z+t,0,.72)
            display('plaque',14*s,0,z+2,90*s)
            text(13.88*s,1,z+2,'入口',1.16,90*s,.32)

