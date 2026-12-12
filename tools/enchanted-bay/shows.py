"""Venue-local, finite shows. Nothing is spawned outside the loaded set."""
from world import *
# Title, lead, primary instrument, particle, melodic contour.
PROGRAMS=[
    ('城堡星河序曲', 'peacock', 'harp', 'firework', (0,2,3,4,5,4,3,2)),
    ('星港巡航', 'mechanic', 'bit','electric_spark', (0,0,3,2,5,4,6,3)),
    ('深空回声', 'heron', 'chime', 'end_rod', (2,1,4,6,2,1,5,3)),
    ('霓光节拍', 'maker', 'pling','electric_spark', (3,5,2,0,3,5,6,4)),
    ('森林来信', 'gardener', 'flute','cherry_leaves', (3,4,6,5,3,5,2,1)),
    ('城市早班车', 'postman', 'banjo','happy_villager', (4,1,3,2,5,3,1,0)),
    ('潮汐水手曲', 'sailor', 'guitar','splash', (0,2,5,4,3,2,1,2)),
    ('湖畔灯火', 'porter', 'xylophone','firework', (6,3,4,1,3,2,0,1)),
]


def performers():
    from attractions import stages
    assert len(PROGRAMS)==len(stages)+1
    for i,(x,z,d) in enumerate(stages,1):
        actor=PROGRAMS[i][1]
        display(actor,x,2,z-d+5,0,1.35,.82)
        ent=entities[(X+x)//16,(Z+z-d+5)//16][-1]
        ent['Tags'][1][1].append('ebLead'+str(i))
        ent['teleport_duration']=(3,8)


def install(emit,load,near,run):
    from attractions import stages
    load.append('scoreboard objectives add ebStars dummy')
    venues=[(0,82,0)]+stages
    for j,(x,z,d) in enumerate(venues):
        title,actor,instrument,effect,theme=PROGRAMS[j]
        pos=xyz(x,0,z+1);t='#show'+str(j)+' ebTimer'
        near.append(f'execute positioned {pos} if entity @a[distance=..1.6,gamemode=!spectator] unless score {t} matches 1.. run scoreboard players set {t} 1')
        run.append(f'execute if score {t} matches 1.. positioned {pos} run function eastbay:stage/{j}')
        show=[f'execute unless entity @a[distance=..90] run return run scoreboard players set {t} 0',
              f'execute if score {t} matches 1 run title @a[distance=..22] actionbar {{"text":"{title}","color":"gold"}}']
        for a in range(44):
            h=4*a+1
            c=effect if a%3 else 'end_rod'
            note=[.707107,.7937,.890899,1.05946,1.18921,1.41421,1.5874][theme[(a+2*(a//8))%8]]
            if j:
                lead=f'@e[type=item_display,tag=ebLead{j},limit=1,distance=..32]'
                end=a==43
                px=0 if end else 4.5*sin(a*pi/9)
                py=0 if end else .37*abs(sin(a*pi/2))
                angle=180 if end else round(180+22*cos(a*pi/4))
                show.append(f'execute if score {t} matches {h} run tp {lead} {xyz(x+px,2+py,z-d+5)} {angle} 0')
                if a%4==0 or end:
                    pose=actor if end or a%8==4 else actor+'_wave'
                    show.append(f'execute if score {t} matches {h} run data modify entity {lead} item.components."minecraft:item_model" set value "eastbay:{pose}"')
            show.append(f'execute if score {t} matches {h} run playsound minecraft:block.note_block.{"bell" if a%4==0 else instrument} player @a[distance=..36] ~ ~2 ~ 1.3 {note}')
            for s in (-1,1):
                p=xyz(x+s*(10+(a%4)*5),2+round(5*abs(sin(a/2))),61) if j==0 else xyz(x+s*(1+a%6),4+math.floor(3*abs(sin(a/2))),z-d+4)
                show.append(f'execute if score {t} matches {h} run particle minecraft:{c} {p} 0.9 1.15 0.85 0.048 27 force @a[distance=..86]')
                if not j and a%3==0:
                    q=xyz(s*(12+a%22),25+a%18,0)
                    show.append(f'execute if score {t} matches {h} run particle minecraft:firework {q} 2 2 2 0.25 90 force @a[distance=..88]')
        show.extend([f'execute if score {t} matches ..186 run scoreboard players add {t} 1',f'execute if score {t} matches 187.. unless entity @a[distance=..1.6] run scoreboard players set {t} 0'])
        emit('stage/'+str(j),show)
    emit('star',[
        'scoreboard players add @s ebStars 1',
        'title @s actionbar {"text":"收集星光  +1    ","color":"yellow","extra":[{"score":{"name":"@s","objective":"ebStars"}}]}',
        'playsound minecraft:block.note_block.bell player @s ~ ~ ~ 0.55 1.78'])
def cues(k,riders,j,n,commands):
    if k=='buzz':
        if j==0:commands.extend([f'scoreboard players set {riders} ebStars 0',f'title {riders} actionbar {{"text":"转动视角  ·  对准金色星盘收集星光","color":"aqua"}}'])
        # Cone test after aligning an eye ray with a target. Award at most one per check.
        if j%6==2:
            a,h,c,_=__import__('rides').rides[k]['frames'][j]
            u,v=min(((x,z) for x in range(-365,-294,14)for z in (57,86,115)if z!=115 or abs(x+330)>=15),key=lambda p:hypot(a-p[0],c-p[1]))
            target=xyz(u,-32,v)
            commands.append(f'particle minecraft:end_rod {target} .25 .25 .25 .01 7 force {riders}')
            commands.append(f'execute as {riders} at @s anchored eyes facing {target} anchored feet positioned ^ ^ ^1 rotated as @s positioned ^ ^ ^-1 if entity @s[distance=..0.47] run function eastbay:star')
        if j==n-2:commands.append(f'execute as {riders} run title @s actionbar {{"text":"本次收集星光  ","color":"gold","extra":[{{"score":{{"name":"@s","objective":"ebStars"}}}}]}}')
    elif j%5==0 and k in ['river','pirates','voyage','canoe']:
        commands.append(f'execute as {riders} at @s run particle minecraft:splash ~ ~.35 ~ .88 .1 .88 .08 12 normal @a[distance=..22]')
    elif j%4==0 and k in ['tron','pan','soar','hot']:
        commands.append(f'execute as {riders} at @s run particle minecraft:end_rod ~ ~.12 ~ .7 .1 .7 .02 3 normal @a[distance=..20]')

