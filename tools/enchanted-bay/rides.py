"""Per-ride frames, per-player dismount handling and indoor scene transfers."""
from world import *
import shows
from scipy.interpolate import CubicSpline
rides={}; portals=[]; scenes=[]
def curve(points,count,closed=True):
    p=np.array(points,float)
    if closed:p=np.concatenate([p,p[:1]])
    t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
    if closed:cs=CubicSpline(t,p,bc_type='periodic')
    else:cs=CubicSpline(t,p)
    r=cs(np.linspace(0,t[-1],count,endpoint=not closed))
    return r.tolist()
def route(k,name,model,pad,exitp,points,sound='block.note_block.harp',spacing=1.7):
    occupants=[]
    for i,(x,y,z) in enumerate(points):
        a=points[(i+1)%len(points)]
        yaw=degrees(atan2(x-a[0],a[2]-z))
        occupants.append((x,y,z,round(yaw,2)))
    rides[k]=dict(name=name,pad=pad,out=exitp,model=model,frames=occupants,sound=sound,spacing=spacing)
    x,y,z=pad
    box(x-1,y-1,z-1,x+1,y-1,z+1,gold)
    text(x,y+2.8,z,name+'  ·  金砖上车',1.48,None,.47)
    text(x,y+2.38,z,'两人同乘  /  潜行返回',1.04,None,.32)
    box(x-1,y,z-1,x+1,y+2,z+1,air)
    u,v,w=exitp;box(u-1,v-1,w-1,u+1,v-1,w+1,teal)
    box(u-1,v,w-1,u+1,v+2,w+1,air)
def portal(p,q,yaw,name):
    x,y,z=p
    box(x-1,y-1,z-1,x+1,y-1,z+1,'emerald_block')
    box(x-1,y,z-1,x+1,y+2,z+1,air)
    text(x,y+2.16,z,name,1.45,None,.45)
    portals.append((p,q,yaw))
def region(x,y,z):return tuple(int(k)for k in world(x,y,z))
def trailing_seat(ride):
    """Keep the second car behind the first even as speed changes."""
    points = ride['frames']
    lengths = np.linalg.norm(np.diff([p[:3] for p in points + points[:1]], axis=0), axis=1)
    arc = np.r_[0, np.cumsum(lengths)]
    desired = (arc[:-1] - ride['spacing']) % arc[-1]
    coords = np.array(points + points[:1], float)
    coords[:, 3] = np.degrees(np.unwrap(np.radians(coords[:, 3])))
    return np.column_stack([np.interp(desired, arc, axis) for axis in coords.T]).tolist()


def makepack(out):
    files={}
    def emit(k,lines):
        files[k]='\n'.join(lines)+'\n'
    load=['scoreboard objectives add ebTimer dummy','scoreboard objectives add ebRide dummy','scoreboard objectives add ebPass dummy','schedule function eastbay:tick 2t replace']
    tick=['schedule function eastbay:tick 2t replace','execute in minecraft:overworld run function eastbay:world']
    run=['scoreboard players remove @a[scores={ebPass=1..}] ebPass 1',
         'execute as @a[scores={ebRide=1..}] at @s run function eastbay:check',
         'execute if entity @a[x=6256,y=0,z=3824,dx=1310,dy=260,dz=1184,gamemode=!spectator] run function eastbay:near']
    check=['tag @s remove ebseated','execute on vehicle if entity @s[tag=eb_vehicle] on passengers run tag @s add ebseated','execute unless entity @s[tag=ebseated] run function eastbay:return','tag @s remove ebseated']
    ret=['ride @s dismount']
    near=[];idle=[]
    shows.install(emit,load,near,run)
    import hosts
    hosts.install(emit,load,near,run)
    import festival
    festival.install(emit,load,near,run)
    load.append('scoreboard objectives add ebPark trigger')
    run.extend([
        'execute as @a[scores={ebPark=1..}] at @s if dimension minecraft:overworld unless score @s ebRide matches 1.. run function eastbay:bus',
        'scoreboard players reset @a[scores={ebPark=1..}] ebPark',
        'scoreboard players reset @a[scores={ebPark=..-1}] ebPark',
        'scoreboard players enable @a ebPark'])
    emit('bus',[
        'execute if score @s ebPark matches 3 run tag @s add ebFree',
        'execute if score @s ebPark matches 4 run tag @s remove ebFree',
        'execute if entity @s[x=6272,y=0,z=3840,dx=1279,dy=259,dz=1151] if score @s ebPark matches 2 run return run function eastbay:home',
        'execute if score @s ebPark matches 1 run function eastbay:enter'])
    emit('board',[
        'tellraw @s {"text":"输入 /trigger ebGuide 查看集章进度、向导位置和演出地点","color":"aqua"}',
        'title @s actionbar {"text":"金砖乘坐 · 绿砖换场 · 紫晶开场 · 潜行下车","color":"yellow"}',
        'playsound minecraft:block.note_block.chime player @s ~ ~ ~ 0.45 1.25'])
    for i,(p,q,yaw) in enumerate(portals):
        near+=['execute positioned '+xyz(*p)+' as @a[distance=..1.52,gamemode=!spectator] unless score @s ebPass matches 1.. unless score @s ebRide matches 1.. if block ~ ~-1 ~ emerald_block run function eastbay:door/'+str(i)]
        emit('door/'+str(i),['scoreboard players set @s ebPass 20','playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.7 1','tp @s '+xyz(*q)+' '+str(yaw)+' 0'])
    for i,(k,r) in enumerate(rides.items(),1):
        n=len(r['frames']);pad=xyz(*r['pad']);name=r['name'];idx='#'+k+' ebTimer'
        veh=f'ebv_{k}';sel=f'@e[type=item_display,tag={veh}]'
        riders=f'@a[scores={{ebRide={i}}}]'
        model=r['model'];sc=art.models[model].scale
        # A separate seat carries each player.
        ret.append(f'execute if score @s ebRide matches {i} in minecraft:overworld run tp @s {xyz(*r["out"])} 0 0')
        load.append(f'execute unless score {idx} matches -1.. run scoreboard players set {idx} -1')
        run.append(f'execute if score {idx} matches 0.. positioned {pad} run function eastbay:{k}/step')
        near.append(f'execute if score {idx} matches -1 positioned {pad} if entity @a[distance=..1.52,gamemode=!spectator] if block ~ ~-1 ~ gold_block run function eastbay:{k}/ready')
        emit(k+'/ready',[f'scoreboard players set {idx} 0',f'title @a[distance=..6] actionbar {{"text":"{name}   ·   1.5 秒后出发","color":"yellow"}}',f'playsound minecraft:block.note_block.chime player @a[distance=..6] ~ ~ ~ 0.55 1.1'])
        # One selector per seat. A multi-target execute resolves every branch
        # before the first summon, so it cannot reserve a seat atomically.
        start=[f'kill {sel}', 'tag @a[distance=..1.54] remove ebDispatch',
               'execute as @a[distance=..1.54,gamemode=!spectator] unless score @s ebRide matches 1.. unless data entity @s RootVehicle run tag @s add ebDispatch']
        if 'second' not in r:
            r['second']=trailing_seat(r)
        for j in range(2):
            start.append(f'execute as @a[distance=..1.54,tag=ebDispatch,sort=nearest,limit=1] run function eastbay:{k}/ride{j}')
            obj='{Tags:["eb_vehicle","'+veh+'","'+veh+'_'+str(j)+'"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"eastbay:'+model+'"}},Invulnerable:1b,item_display:"none",teleport_duration:2,transformation:{scale:['+','.join([str(sc)+'f']*3)+'],translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]}}'
            a=(r.get('second',r['frames']) if j else r['frames'])[0]
            tag=f'@e[type=item_display,tag={veh}_{j},limit=1,sort=nearest,distance=..180]'
            emit(k+f'/ride{j}',['tag @s remove ebDispatch',f'summon item_display {xyz(*a[:3])} '+obj,f'execute store success score @s ebPass run ride @s mount {tag}',f'execute if score @s ebPass matches 1 run scoreboard players set @s ebRide {i}',f'execute unless score @s ebPass matches 1 run kill {tag}'])
        start.append('tag @a[distance=..1.54,tag=ebDispatch] remove ebDispatch')
        emit(k+'/start',start)
        end=[f'execute as {riders} at @s run function eastbay:return',f'kill {sel}',f'scoreboard players set {idx} -1']
        for tag,ff in r.get('fleet',{}).items():
            a,h,c,d=ff[0]
            end.append(f'tp @e[tag={tag},type=item_display,limit=1,distance=..40] {xyz(a,h,c)} {round(d+180,2)} 0')
        emit(k+'/end',end)
        steps=[f'scoreboard players add {idx} 1',f'execute if score {idx} matches 15 run function eastbay:{k}/start',
           f'execute if score {idx} matches 15.. unless entity {riders} run return run function eastbay:{k}/end',
           f'execute if score {idx} matches {n+15}.. run return run function eastbay:{k}/end',
           f'execute if score {idx} matches 15.. store result storage eastbay:motion t int 1 run scoreboard players get {idx}',
           f'execute if score {idx} matches 15.. run function eastbay:{k}/to with storage eastbay:motion']
        emit(k+'/step',steps)
        emit(k+'/to',[f'$function eastbay:{k}/f$(t)'])
        for j,(x,y,z,yaw) in enumerate(r['frames']):
            commands=[]
            for b in range(2):
                x1,y1,z1,yaw1=r['second' if b else 'frames'][j]
                commands.append(f'tp @e[tag={veh}_{b},type=item_display,limit=1] {xyz(x1,y1,z1)} {round(yaw1+180,2)} 0')
            for tag,ff in r.get('fleet',{}).items():
                a,h,c,d=ff[j]
                commands.append(f'tp @e[tag={tag},type=item_display,limit=1,distance=..40] {xyz(a,h,c)} {round(d+180,2)} 0')
            shows.cues(k,riders,j,n,commands)
            if k not in ('rex','buzz') and 'fleet' not in r:
                # Follow the direction change, preserve the rider's own look offsets.
                for b in range(2):
                    a0=r['second' if b else 'frames'][j]
                    a1=r['second' if b else 'frames'][j-1]
                    turn=round((a0[3]-a1[3]+180)%360-180,2)
                    if abs(turn)<.1 and j:continue
                    angle=str(a0[3])+' 6' if not j else '~'+str(turn)+' ~'
                    commands.append(f'execute as @e[tag={veh}_{b},type=item_display,limit=1] on passengers at @s unless entity @s[tag=ebFree] run rotate @s {angle}')
            if j%28==0:commands.append(f'execute as {riders} at @s run playsound minecraft:{r["sound"]} player @s ~ ~ ~ 0.42 '+str([.89,1.12,1.34,1.19][(j//28)%4]))
            emit(k+f'/f{j+15}',commands)
    ret+=['scoreboard players set @s ebRide 0','scoreboard players set @s ebPass 18','playsound minecraft:block.note_block.bell player @s ~ ~ ~ 0.4 1.42']
    emit('return',ret)
    emit('check',check)
    emit('world',run);emit('near',near)
    emit('load',load);emit('tick',tick)
    emit('enter',['execute in minecraft:overworld run tp @s '+xyz(0,0,407)+' 180 -7','execute at @s run function eastbay:board'])
    emit('home',['execute in minecraft:overworld run tp @s 5281.5 69 4824.5 90 0'])
    emit('exit',['execute if score @s ebRide matches 1.. run function eastbay:return','function eastbay:enter'])
    for k,r in rides.items():
        x,y,z=r['pad']
        emit('visit/'+k,['execute in minecraft:overworld run tp @s '+xyz(x,y,z+3)+' 180 10'])
    file=out/'datapacks/EastBay.zip';file.parent.mkdir(parents=True,exist_ok=True)
    with ZipFile(file,'x')as arc:
        zipped(arc,'pack.mcmeta',dict(pack=dict(description='小布湾 · 东部乐园',min_format=[121,0],max_format=[121,0])))
        zipped(arc,'data/minecraft/tags/function/load.json',dict(values=['eastbay:load']))
        for k,v in sorted(files.items()):zipped(arc,'data/eastbay/function/'+k+'.mcfunction',v)
    print(len(files),'functions')

