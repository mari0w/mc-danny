ding='playsound minecraft:block.note_block.chime block @s ~ ~ ~ 0.7 1.2'
run=['execute as @e[type=interaction,tag=wbhit,distance=..74] at @s if data entity @s interaction run function westbay:click','execute as @e[tag=wbrest,distance=..74] at @s run function westbay:chair']
fn('chair',['tag @s remove wbused','execute on passengers on vehicle run tag @s add wbused','execute unless entity @s[tag=wbused] run kill @s'])
click=[]
for m,a,b in [('fruit','wheat','apple'),('floral','wheat_seeds','pink_tulip'),('pantry','carrot','bread')]:
 fn('deal/'+m,['execute store success score #trade wb run clear @s '+a+' 1',when('if score #trade wb matches 0','return run '+say('请带上摊前标明的物品，补给在旁边木桶里。')),'give @s '+b+' 1',ding,say('交换成功')])
 click.append(when('if entity @s[tag=wb'+m+'] on target if entity @s[gamemode=!spectator,distance=..6]',call('deal/'+m)))
for m,a in [('apple','apple'),('grape','glow_berries[custom_name={text:"紫葡萄",italic:false}]'),('berry','sweet_berries[custom_name={text:"草莓",italic:false}]')]:
 fn('pick/'+m,['execute if score @s wb matches 1.. run return run execute on target run '+say('果子还在生长，稍后再摘。'),'execute on target if entity @s[gamemode=!spectator,distance=..6] run give @s '+a+' 1','execute on target run '+ding,'scoreboard players set @s wb 300'])
 click.append(when('if entity @s[tag=wb'+m+']',call('pick/'+m)))
run+=['scoreboard players remove @e[tag=wbhit,scores={wb=1..},distance=..74] wb 1']
fn('sit',['execute if entity @e[tag=wbrest,distance=..0.7] run return 0',pig('rest','~ ~-0.23 ~'),'ride @s mount @e[tag=wbrest,sort=nearest,distance=..0.7,limit=1]',say('按潜行键起身')])
fn('click',click+['execute if entity @s[tag=wbsit] on target if entity @s[gamemode=!spectator,distance=..6] run function westbay:sit','data remove entity @s interaction'])
# Three-person pedal ferry. Score i follows a sampled smooth water route.
def routepoints():
 path=[(112.9,150.5),(116,149.7),(132.8,139.3),(139,139.75),(151,140.1),(168,140.6),(180.6,140.25),(177.5,135.2),(173.5,130),(173.5,127.8)]
 for _ in range(4):path=[path[0]]+[(x+a*(u-x),z+a*(v-z)) for (x,z),(u,v) in zip(path,path[1:]) for a in (.25,.75)]+[path[-1]]
 out=[path[0]];left=0
 for (x,z),(u,v) in zip(path,path[1:]):
  seg=hypot(u-x,v-z)
  while seg+left>=.385:
   a=(.385-left)/seg;x+=a*(u-x);z+=a*(v-z);out.append((x,z));seg-=(.385-left);left=0
  left+=seg
 out.append(path[-1])
 return out
points=routepoints();N=len(points)-1
def sc(k,v):return f'if score #{k} wb matches {v}'
def target(n):return '@e[tag=wb'+n+',distance=..100,limit=1]'
def seat(n):return target('s'+str(n))
def move(n):return 'tp '+target(n)+' '
def step(i):
 x,z=points[i];u,v=points[min(i+3,N)];a,b=points[max(0,i-3)]
 ang=atan2(u-a,v-b);y=63.12+.034*sin(i*.23)
 # Check rotated keel and player clearance against the water and structures.
 for dx in [-1.12,0,1.12]:
  for dz in [-1.95,0,1.95]:
   xx=int(x+sin(ang)*dz+cos(ang)*dx);zz=int(z+cos(ang)*dz-sin(ang)*dx)
   if at(xx,62,zz) not in ['water','seagrass','tall_seagrass'] or at(xx,63,zz)!='air':bad.add((xx,zz))
 l=[move('launch')+pos(x,y,z)+' '+num(180-degrees(ang))+' 0']
 for n,(dx,dz) in enumerate([(0,.86),(-.53,-.68),(.53,-.68)]):
  l.append(move('s'+str(n))+pos(x+sin(ang)*dz+cos(ang)*dx,y-.052,z+cos(ang)*dz-sin(ang)*dx))
 return l
bad=set()
for i in range(N+1):fn('s/p'+str(i),step(i))
print('frames',N,'shoals',sorted(bad)[:24])
fn('step',['$function westbay:s/p$(i)'])
frame=['execute store result storage westbay:motion i int 1 run scoreboard players get #i wb','function westbay:step with storage westbay:motion']
place('launch',points[0][0],63.12,points[0][1],'wblaunch',-75)
init=[put(k,0) for k in 'i side wait moving cool'.split()]+[call('s/p0')]
fn('init',init)
endpoints=[(108.5,64,150.5),(173.5,64,123.5)]
out=[(104.5,64,150.5),(175.5,64,123.5)]
for j,(x,y,z) in enumerate(endpoints):
 fn('open'+str(j),[put('side',j),put('i',j*N),put('wait',50),put('moving',0),put('idle',0),call('s/p'+str(j*N))])
 fn('arrive'+str(j),[put('side',j),put('i',j*N),call('s/p'+str(j*N)),'execute as @e[tag=wbferry,distance=..100] on passengers run tp @s '+pos(*out[j])+(' 180 10' if j==0 else ' -90 10'),'kill @e[tag=wbferry,distance=..100]',put('moving',0),put('wait',0),put('cool',25),'execute positioned '+pos(*out[j])+' run playsound minecraft:block.bell.use block @a[distance=..9] ~ ~ ~ 0.65 1.4'])
def near(j):return 'positioned '+pos(*endpoints[j])+' as @a[distance=..1.6,gamemode=!spectator,tag=!wbon,tag=!wbtrip] at @s if block ~ ~-1 ~ gold_block'
for n in range(3):
 fn('mount'+str(n),[pig('s'+str(n),'~ ~ ~').replace('"wbseat"','"wbferry"'),'ride @s mount '+seat(n),'execute on vehicle on passengers run tag @s add wbtrip','execute on vehicle on passengers run tag @s add wbon',ding])
fn('join',[when('unless entity '+seat(n),'return run '+call('mount'+str(n))) for n in range(3)]+[say('本船已满，请等下一班。')])
fn('board',[when(sc('side',j)+' '+near(j),call('join')) for j in range(2)]+frame+['scoreboard players remove #wait wb 1','title @a[tag=wbon,distance=..100] actionbar {"text":"候船 5 秒  ·  同伴踩金砖加入  ·  按住前进加速","color":"gold"}',when(sc('wait',0),put('moving',1))])
fn('sail',[put('pace',1),'execute as @a[tag=wbon,distance=..100] if predicate westbay:forward run '+put('pace',2),'title @a[tag=wbon,distance=..100] actionbar {"text":"按住前进加速  ·  潜行提前返回登船点","color":"aqua"}',when(sc('side',0),'scoreboard players operation #i wb += #pace wb'),when(sc('side',1),'scoreboard players operation #i wb -= #pace wb'),when(sc('i',f'{N}..'),'return run '+call('arrive1')),when(sc('i','..0'),'return run '+call('arrive0'))]+frame)
fn('reset',['execute unless data storage westbay:site built run return 0','execute in minecraft:overworld positioned '+pos(140,64,140)+' if loaded '+pos(112,64,150)+' if loaded '+pos(173,64,128)+' run function westbay:arrive0'])
boat=['tag @a[tag=wbon,distance=..100] remove wbon','execute as @e[tag=wbferry,distance=..100] on passengers run tag @s add wbon','execute as @e[tag=wbferry,distance=..100] at @s run function westbay:chair']
for j in range(2):
 boat.append(when(sc('side',j)+' as @a[tag=wbtrip,tag=!wbon,distance=..100,gamemode=!spectator] at @s unless block ~ ~-1 ~ oak_planks unless block ~ ~-1 ~ spruce_planks','tp @s '+pos(*out[j])))
boat+=['tag @a[tag=wbtrip,tag=!wbon,distance=..100] remove wbtrip',when(sc('cool','1..'),'scoreboard players remove #cool wb 1')]
for j in range(2):
 boat.append(when(sc('cool',0)+' '+sc('wait',0)+' '+sc('moving',0)+' '+near(j),call('open'+str(j))))
boat+=[when(sc('wait','1..'),'return run '+call('board')),when(sc('moving',1),call('sail'))]
fn('boat',boat)
run+=['execute positioned '+pos(140,64,140)+' if entity @a[distance=..52] if loaded '+pos(112,64,150)+' if loaded '+pos(173,64,128)+' run function westbay:boat']
fn('run',run)
