"""Venue-local, finite shows. Nothing is spawned outside the loaded set."""
from world import *
def install(emit,load,near,run):
    from attractions import stages
    load.append('scoreboard objectives add ebStars dummy')
    venues=[(0,82,0)]+stages
    for j,(x,z,d) in enumerate(venues):
        pos=xyz(x,0,z+1);t='#show'+str(j)+' ebTimer'
        near.append(f'execute positioned {pos} if entity @a[distance=..1.6,gamemode=!spectator] unless score {t} matches 1.. run scoreboard players set {t} 1')
        run.append(f'execute if score {t} matches 1.. positioned {pos} run function eastbay:stage/{j}')
        show=[f'execute unless entity @a[distance=..90] run return run scoreboard players set {t} 0',
              f'execute if score {t} matches 1 run title @a[distance=..22] actionbar {{"text":"星河序曲","color":"gold"}}']
        for a in range(44):
            h=4*a+1
            c='firework' if a%4==0 else 'end_rod' if a%3 else 'cherry_leaves'
            note=[.707107,.890899,1.05946,1.18921,1.41421,1.18921,1.05946,.890899][(a+2*(a//8))%8]
            show.append(f'execute if score {t} matches {h} run playsound minecraft:block.note_block.{"bell" if a%4==0 else "harp"} player @a[distance=..36] ~ ~2 ~ 1.3 {note}')
            for s in (-1,1):
                p=xyz(x+s*(10+(a%4)*5),2+round(5*abs(sin(a/2))),61) if j==0 else xyz(x+s*(1+a%6),4+math.floor(3*abs(sin(a/2))),z-d+4)
                show.append(f'execute if score {t} matches {h} run particle minecraft:{c} {p} 0.9 1.15 0.85 0.048 27 force @a[distance=..86]')
                if not j and a%3==0:
                    q=xyz(s*(12+a%22),25+a%18,0)
                    show.append(f'execute if score {t} matches {h} run particle minecraft:firework {q} 2 2 2 0.25 90 force @a[distance=..88]')
        show.extend([f'scoreboard players add {t} 1',f'execute if score {t} matches 187.. unless entity @a[distance=..1.6] run scoreboard players set {t} 0'])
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

