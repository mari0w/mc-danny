from art import *
from terrain import material,ground,X,Z
import collections
rng=random.Random(528)
files={};F={};ed={};entities=[];pads={}
def num(x):return str(round(x,5))
def pos(x,y,z):return f'{num(x+X)} {num(y)} {num(z+Z)}'
def fn(n,L):
 assert n not in F,n
 F[n]=L
def at(x,y,z):return ed.get((x,y,z),material(x,y,z))
def setb(x,y,z,c):ed[x,y,z]=c
def box(x,y,z,u,v,t,c):
 for i in range(x,u+1):
  for j in range(y,v+1):
   for k in range(z,t+1):setb(i,j,k,c)
def place(m,x,y,z,tag='',yaw=0):
 sc=models[m].scale;tag=tag or 'wbprop'
 entities.append('summon item_display '+pos(x,y,z)+' {Tags:["wbsite","'+tag+'"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"westbay:'+m+'"}},item_display:"none",view_range:2.5f,teleport_duration:2,brightness:{block:11,sky:15},Rotation:['+num(yaw+180)+'f,0f],transformation:{translation:[0f,0f,0f],scale:['+','.join([str(sc)+'f']*3)+'],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]}}')
def sign(x,y,z,t,scale=.92):
 entities.append('summon text_display '+pos(x,y,z)+' {Tags:["wbsite"],billboard:"vertical",background:0,shadow:1b,alignment:"center",view_range:0.32f,text:'+json.dumps(dict(text=t,color='light_purple' if '紫' in t else 'gold',bold=True),ensure_ascii=False)+',brightness:{sky:15,block:15},transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],scale:['+','.join([str(scale)+'f']*3)+']}}')
A='air';Q='smooth_sandstone';P='spruce_planks';W='stripped_spruce_log';T='dark_prismarine';L='ochre_froglight';G='gold_block';H='oak_leaves[persistent=true,distance=1]';B='grass_block';O='oak_planks'
def plate(x,z,c=Q,y=64,space=3,deep=True):
 g=ground(x,z)
 if deep and g<y-1:box(x,max(g+1,y-13),z,x,y-2,z,'dirt' if y==64 else 'stone_bricks')
 setb(x,y-1,z,c)
 box(x,y,z,x,max(y+space-1,min(y+8,g+2)),z,A)
def lawn(x,z,u,t,c=B,y=64,h=3,deep=True):
 for i in range(x,u+1):
  for j in range(z,t+1):plate(i,j,c,y,h,deep)
def post(x,z,top=63):
 g=ground(x,z)
 while g>48 and material(x,g,z) in ('water','seagrass','tall_seagrass'):g-=1
 box(x,g+1,z,x,top,z,W)
def lamp(x,z,y=64):
 setb(x,y-1,z,L);place('lanternpost',x+.5,y,z+.5);setb(x,y,z,'barrier');setb(x,y+2,z,'light[level=14]')
def lights(x,z,y=64):
 for j in [x-4,x+4]:
  box(j,y,z,j,y+3,z,W);setb(j,y+4,z,'lantern')
 place('string',x+.5,y+2.95,z+.5)
 setb(x,y+2,z,'light[level=13]')
def stock(x,z,items,y=64):
 setb(x,y,z,'barrel[facing=up]')
 for n,item in enumerate(items.split(',')):entities.append(f'item replace block {pos(x,y,z)} container.{n} with '+item)
def hit(key,x,y,z,w=1.2,h=1.35):
 entities.append('summon interaction '+pos(x,y,z)+' {Tags:["wbsite","wbhit","wb'+key+'"],width:'+str(w)+'f,height:'+str(h)+'f,response:1b}')
def bed(x,y,z,color):
 for i,p in enumerate(['foot','head']):setb(x,y,z-i,color+'_bed[facing=north,part='+p+']')
def route(points):
 area=set()
 for (x,z),(u,t) in zip(points,points[1:]):
  n=max(abs(u-x),abs(t-z))
  for i in range(n+1):
   a,b=round(x+(u-x)*i/n),round(z+(t-z)*i/n)
   area.update((a+j,b+k) for j in (-1,0,1) for k in (-1,0,1))
 return sorted(area)
main=route([(129,96),(87,96),(83,98),(64,98),(59,103),(52,103)])
back=route([(65,109),(66,110),(66,117),(70,119),(70,132),(75,133),(78,137),(87,137),(92,142),(98,145),(108,145),(116,143),(125,139),(131,134),(130,127),(125,122),(121,115),(121,104),(129,104)])
for x,z in main+back:
 if material(x,63,z)=='dirt_path':continue
 if 64<=x<=83 and z<102:plate(x,z,P if x%5 else O,deep=False)
 elif z>=138 or (x>122 and z>=119):
  plate(x,z,O if (x+z)%6 else P,deep=False)
  if x%3==0 and z%3==0:post(x,z)
 else:plate(x,z,Q if (x+2*z)%11 else 'sandstone')
for z in [96,100]:
 for x in range(65,83):
  plate(x,z,W,deep=False);setb(x,64,z,'spruce_fence[east=true,west=true]')
  if x in [65,69,73,77,82]:
   for j in range(97,100):setb(x,62,j,W+'[axis=z]')
   post(x,z,64);setb(x,65,z,'lantern')
 lights(73,z,65)
for z in [94,99]:
 plate(123,z,T);box(123,64,z,123,67,z,'cut_sandstone');setb(123,67,z,T)
place('entry',123.5,67.89,97,yaw=90)
sign(123.5,66.62,97,'西湾田园  ·  市集   木桥   村庄')
for x,z in [(118,98),(96,98),(61,98),(67,117),(72,131),(88,136),(94,145),(112,146),(129,138),(129,124),(119,106)]:lamp(x,z)
# Market
lawn(99,85,119,94,Q)
for n,(m,name) in enumerate([('fruit','1 小麦换 1 苹果'),('floral','1 颗种子换 1 束花'),('pantry','1 胡萝卜换 1 面包')]):
 x=102+7*n
 lawn(x-2,86,x+2,88,P)
 box(x-2,64,88,x+2,64,88,'stripped_oak_log[axis=x]')
 place(m,x+.5,64,87.5);sign(x+.5,65.77,89.45,'右键  ·  '+name,.77);hit(m,x+.5,64.05,89.36,1.62,1.52)
 for i in [-2,2]:
  setb(x+i,64,86,'barrier');setb(x+i,66,87,'light[level=14]')
  setb(x+i,63,92,T)
 for i in range(x-2,x+3):setb(i,63,91,'cut_sandstone')
for x in [103,111]:lights(x,93)
stock(117,93,'wheat 32,wheat_seeds 32,carrot 32')
# Fenced meadow, two gates
lawn(79,83,96,93)
for x in range(79,97):
 for z in range(83,94):
  if x in [79,87,96] or z in [83,93]:
   k=[]
   if z in [83,93]:k+=['east=true']*(x<96)+['west=true']*(x>79)
   if x in [79,87,96]:k+=['north=true']*(z>83)+['south=true']*(z<93)
   setb(x,64,z,'oak_fence['+','.join(k)+']')
   if x in (79,87,96) and z in (83,93):setb(x,64,z,W);setb(x,65,z,'lantern')
for x in [83,92]:
 setb(x,64,93,'oak_fence_gate[facing=south]');plate(x,94)
 for j in [-2,2]:
  box(x+j,64,84,x+j,66,84,W);box(x+j,64,86,x+j,66,86,W)
 box(x-2,67,84,x+2,67,86,'waxed_weathered_cut_copper_slab')
 setb(x,64,84,'hay_block')
 for i in [1,2,3]:setb(x-3+i*2,64,91,'short_grass')
for m,x,z in [('sheep',82,88),('cow',84,89),('chicken',91,88),('chicken',94,89),('rabbit',91,85),('rabbit',93,90)]:
 entities.append('summon '+m+' '+pos(x+.5,64,z+.5)+' {Tags:["wbsite"],PersistenceRequired:1b}')
stock(87,94,'wheat 48,bucket 3,wheat_seeds 48,carrot 32,shears');sign(87.5,65.27,94.5,'牧场  ·  饲料与奶桶')
# Orchard
lawn(73,121,90,134)
lawn(72,127,90,129,Q);lawn(81,121,83,136,Q)
for x in [75,79]:
 for z in [123,132]:
  box(x,64,z,x,66,z,W)
  for j,r in [(66,1),(67,2),(68,1)]:
   for i in range(-r,r+1):
    for k in range(-r,r+1):
     if i*i+k*k<=r*r+1:setb(x+i,j,z+k,H)
  place('apple',x+.5,65.24,z+1.58);hit('apple',x+.5,65.05,z+1.92,1.1,.88)
for x in [85,87,89]:
 box(x,64,131,x,65,131,'spruce_fence');box(x,64,134,x,65,134,'spruce_fence')
 box(x,66,131,x,66,134,W+'[axis=z]')
 box(x,67,131,x,67,134,H)
 for z in [132,133]:
  place('grape',x+.5,65.15,z+.35);hit('grape',x+.5,65.05,z+.6,.91,.95)
for x in range(74,81,2):
 setb(x,64,126,'flowering_azalea');place('berry',x+.5,64.41,126.84);hit('berry',x+.5,64.19,127.25,1.15,.86)
for i in range(85,91):
 for z in range(121,127):
  setb(i,63,z,'farmland[moisture=7]');setb(i,64,z,['carrots','wheat','potatoes'][i%3]+'[age=7]')
setb(87,63,124,'water');setb(87,64,124,'lily_pad')
stock(84,130,'iron_hoe,wheat_seeds 32,carrot 16,potato 16');sign(81.5,65.9,128.5,'右键采果  ·  菜地请补种')
# Camp
lawn(60,133,72,143)
for x,m,col in [(63,'sage','cyan'),(69,'ochre','orange')]:
 lawn(x-2,134,x+2,138,O);place(m,x+.5,64,136.5)
 bed(x,64,136,col);setb(x,64,137,col+'_carpet');setb(x+1,64,136,'lantern')
 for i in [-2,2]:box(x+i,64,134,x+i,64,138,'barrier')
 box(x-1,64,134,x+1,65,134,'barrier')
lights(66,142)
for x in (65,67):setb(x,64,141,'campfire')
for x in (63,69):
 for i in range(2):
  for j in range(3):setb(x+i,64,140+j,('white' if (i+j)%2 else 'red')+'_carpet')
stock(66,139,'beef 12,chicken 12,potato 16,flint_and_steel')
lawn(70,139,75,140,Q);lawn(75,137,76,140,Q)
# Two hillside cabins and the orchard stairs
lawn(98,123,110,124,Q,74)
lawn(107,125,109,135,Q,74)
lawn(84,122,87,124,Q)
for x in range(88,98):
 y=64+x-88
 for z in range(122,125):plate(x,z,'spruce_stairs[facing=east]',y+1)
 for z in (121,125):
  plate(x,z,W,y+1);setb(x,y+1,z,'spruce_fence[east=true,west=true]')
  if x%4==0:setb(x,y+2,z,'lantern')
for x,col,roofing in [(102,'orange','brick'),(114,'cyan','dark_prismarine')]:
 lawn(x-3,126,x+3,132,O,74,8)
 lawn(x-4,133,x+4,135,P,74,4,False)
 for i in [x-4,x-2,x+2,x+4]:post(i,135,73)
 for i in range(x-4,x+5):
  setb(i,74,135,'spruce_fence[east=true,west=true]')
  if i in (x-4,x+4):setb(i,74,135,W);setb(i,75,135,'lantern')
 for i in range(x-3,x+4):
  for z in range(126,133):
   if abs(i-x)==3 or z in [126,132]:
    box(i,74,z,i,76,z,W if abs(i-x)==3 and z in [126,132] else 'white_concrete')
    if (abs(i-x)==3 and z in [128,129,130]) or (abs(i-x) in [1,2] and z in [126,132]):
     box(i,75,z,i,76,z,'glass')
   setb(i,77,z,W+'[axis=x]' if z in [126,132] else O)
 for i in range(x-4,x+5):
  y=81-abs(i-x)
  for z in range(125,134):
   if i!=x and y>78:box(i,78,z,i,y-1,z,'smooth_sandstone')
   if i==x:box(i,78,z,i,y-1,z,W+'[axis=z]')
   setb(i,y,z,roofing+('_slab' if i==x else '_stairs[facing='+('east' if i<x else 'west')+']'))
   if z in [126,132] and abs(i-x)==1:setb(i,78,z,'glass')
 for j,s in enumerate(['lower','upper']):setb(x,74+j,132,'spruce_door[facing=north,half='+s+']')
 for i in [-2,2]:setb(x+i,76,133,'lantern[hanging=true]')
 bed(x-2,74,129,col);bed(x-1,74,129,'white')
 box(x-1,74,130,x+1,74,131,col+'_carpet')
 stock(x+2,127,'bread 4,honey_bottle 2',74);setb(x+2,75,127,'lantern')
 setb(x+2,74,131,'bookshelf');setb(x+2,75,131,'potted_fern')
 setb(x+2,74,129,'spruce_stairs[facing=east]')
 setb(x+1,74,128,'crafting_table');setb(x,76,129,'lantern[hanging=true]')
 for i in [-3,3]:place('seat',x+i+.5,74,133.89,yaw=90);hit('sit',x+i+.5,74,133.89,1,.95)
 sign(x+.5,76.39,133.12,'橘灯小屋' if x==102 else '青屿小屋',.74)
setb(108,74,135,'spruce_fence[east=true,west=true]')
for x in [107,109]:setb(x,74,135,W);setb(x,75,135,'lantern')
# Marina
lawn(103,146,105,148,P,deep=False)
lawn(97,149,109,151,O,deep=False)
lawn(172,122,175,124,P,deep=False)
for x,z in [(97,149),(97,151),(101,151),(103,147),(105,147),(109,149),(109,151),(172,122),(175,124),(172,124)]:
 post(x,z,64);setb(x,65,z,'lantern')
place('shade',99.5,64,149.5);place('buoy',103.5,64.69,147.98);setb(99,64,149,'barrier')
for x in (98,100):
 place('seat',x+.5,64,151.26,yaw=90);hit('sit',x+.5,64,151.26,1,.94)
stock(101,149,'fishing_rod,fishing_rod,fishing_rod,oak_boat,spruce_boat');sign(101.5,65.2,149.5,'鱼竿  ·  右键椅子就坐',.72)
for m,x,z in [('oak',99,147),('spruce',105,153)]:entities.append(f'summon {m}_boat '+pos(x+.5,62.94,z+.5)+' {Tags:["wbsite","wbrow"],Rotation:[90f,0f]}')
for x,z,txt in [(108,150,'商业街'),(173,123,'西湾')]:
 for i in [-1,0,1]:setb(x+i,63,z,'gold_block')
 sign(x+.5,65.91,z+.5,'家庭船 → '+txt+'  ·  踩金砖上船',.84)
# Border planting, balusters and supports at the water's edge.
for x,z in [(94,145),(112,146),(129,138),(129,124)]:
 post(x,z,63)
 for u,t in back:
  if abs(u-x)+abs(t-z)<=2 and at(u,63,t)=='air':setb(u,63,t,P)
for x,z in [(110,150),(171,123)]:
 if at(x,63,z)=='air':post(x,z,63);setb(x,64,z,'spruce_slab')
for x,z in [(97,150)]:
 if (x,z)==(97,150):place('buoy',x+.18,63.67,z+.5,yaw=90)
for x in range(96,117):
 for z in range(136,144):
  y=ground(x,z)
  if y<=63 or ground(x,z+1)>=y or at(x,y,z)!=B or at(x,y+1,z) not in (A,'short_grass','fern'):continue
  v=(3*x+z)%8
  if v in [0,1,2,4]:
   setb(x,y+1,z,'flowering_azalea' if v in (2,4) else 'azalea')
  elif v in [3,5]:
   setb(x,y+1,z,'azure_bluet' if v==3 else 'oxeye_daisy')
  else:
   for j in range(min(4,y-ground(x,z+1))):
    if at(x,y-j,z+1)==A:setb(x,y-j,z+1,'azalea_leaves[persistent=true,distance=1]' if j else 'flowering_azalea_leaves[persistent=true,distance=1]')
for x in [98,106,110,118]:
 setb(x,74,134,'potted_azalea_bush' if x in [98,110] else 'potted_flowering_azalea_bush')
for z in (133,134):
 for x in [98,118]:
  setb(x,74,z,'spruce_fence[north=true,south=true]')
for x in [98,106,110,118]:
 setb(x,74,134,'potted_flowering_azalea_bush' if x in (106,110) else 'spruce_fence[north=true,south=true]')
for x in [98,106,110,118]:post(x,134,72)
for x in [98,120]:
 for z in [86,87,88,89,90,91,92,93]:
  plate(x,z,B)
  setb(x,64,z,H if z%3 else 'flowering_azalea')
for x in range(99,120):
 plate(x,84,B)
 setb(x,64,84,'flowering_azalea' if x%3==0 else H)
for x in (106,113):
 for z in [86,87,88]:
  setb(x,64,z,'spruce_trapdoor[half=top]')
  setb(x,65,z,'potted_'+(['cornflower','white_tulip','orange_tulip'][z%3]))
 for z in [85,89]:setb(x,64,z,W);setb(x,65,z,'lantern')
for x,z in [(121,99),(123,100),(121,93),(125,94),(100,98),(101,98),(102,98),(103,98),(104,98),(105,98),(106,98),(107,98),(108,98),(109,98),(110,98),(111,98),(112,98),(113,98),(114,98),(115,98),(116,98)]:
 if at(x,64,z) in [A,'short_grass','fern','bush'] and at(x,63,z)==B:
  setb(x,64,z,'flowering_azalea' if x%4==0 else 'azalea' if x%3 else 'oxeye_daisy')
for x,z in [(76,139),(77,139),(73,143),(72,143),(71,143),(84,135),(86,135),(89,135),(90,135)]:
 if at(x,64,z) in [A,'short_grass','fern','bush'] and at(x,63,z)==B:setb(x,64,z,'oxeye_daisy' if x%2 else 'red_tulip')
for x,z in [(65,140),(67,140),(65,142),(67,142)]:
 setb(x,64,z,'smooth_stone_slab')
for x,z in [(63,144),(69,144)]:
 if material(x,64,z) in (A,'short_grass','fern'):
  place('seat',x+.5,64,z+.5,yaw=-90);hit('sit',x+.5,64,z+.5,1,.94)
for x in (105,111):
 for z in (142,143):
  if at(x,63,z)==A and at(x,62,z)=='water':post(x,z);setb(x,64,z,'lantern')
for i in range(102,109):setb(i,64,151,'spruce_fence[east=true,west=true]')
for i in (173,174):setb(i,64,124,'spruce_fence[east=true,west=true]')
for i in (102,108):setb(i,64,151,W);setb(i,65,151,'lantern')
for i in [103,105]:setb(i,64,149,'spruce_fence[north=true]')
def emit(n,o):files[n]=json.dumps(o,ensure_ascii=False).encode()
def guard(c,s):return 'execute '+c+' run return run tellraw @s {"text":"'+s+'","color":"yellow"}'
def call(n):return 'function westbay:'+n
def put(k,v):return f'scoreboard players set #{k} wb {v}'
def when(c,s):return 'execute '+c+' run '+s
def say(s):return 'title @s actionbar {"text":"'+s+'","color":"gold"}'
def pig(t,loc):
 return 'summon pig '+loc+' {Tags:["wbsite","wbseat","wb'+t+'"],NoAI:1b,NoGravity:1b,Invulnerable:1b,Silent:1b,PersistenceRequired:1b,DeathLootTable:"minecraft:empty",active_effects:[{id:"minecraft:invisibility",duration:-1,amplifier:0,show_particles:0b}]}'
def runtime():
 emit('pack.mcmeta',{'pack':{'description':'小布湾 · 西湾田园水岸','min_format':[121,0],'max_format':[121,0]}})
 emit('data/minecraft/tags/function/load.json',dict(values=['westbay:load']))
 emit('data/westbay/predicate/forward.json',{'type':'minecraft:entity_properties','entity':'this','predicate':{'minecraft:type_specific/player':{'input':{'forward':True}}}})
 check=[guard('unless dimension minecraft:overworld','请到主世界。'),guard('if data storage westbay:site built','西湾已建成，无需重复安装。'),guard(f'if entity @a[gamemode=!spectator,x={X+50},y=48,z={Z+82},dx=81,dy=37,dz=70]','请先离开施工区，到湾心公园内等候。'),guard(f'if entity @a[gamemode=!spectator,x={X+171},y=58,z={Z+121},dx=5,dy=12,dz=5]','请先离开商业街码头。')]
 for i,j in sorted({((x+X)//16,(z+Z)//16) for x,y,z in ed}):
  check.append(guard(f'unless loaded {i*16} 68 {j*16}','请在公园西侧等区块加载。建议模拟距离至少 8。'))
 for x,z,c in [(131,96,'bay_park_paving'),(131,104,'bay_park_paving'),(176,123,'street_river_deck')]:
  check.append(guard('unless block '+pos(x,63,z)+' nina_mc_mod:'+c,'未找到原路或商业街码头，请核对存档。'))
 patch=[]
 for p,c in sorted(ed.items(),key=lambda q:q[0][1]):
  old=material(*p);k=pos(*p)
  assert old in 'bush fern jungle_leaves vine oak_leaves seagrass water air tall_grass grass_block short_grass dirt nina_mc_mod:bay_park_flowers'.split(),(p,old)
  cond='unless block '+k+' '+old
  if old in ('dirt','grass_block'):cond+=' unless block '+k+' '+('dirt' if old=='grass_block' else 'grass_block')
  if old in ('vine','short_grass','tall_grass','jungle_leaves','oak_leaves','fern','bush'):cond+=' unless block '+k+' air'
  if old=='air':cond+=' unless block '+k+' vine'
  check.append(guard(cond,'未施工，请核对 '+k+' 附近的地形。'))
  if old!=c:patch.append('setblock '+k+' '+c+' strict')
 fn('apply',check+['data modify storage westbay:site ready set value 1b',call('build')])
 fn('build',['execute unless data storage westbay:site ready run return 0','data remove storage westbay:site ready','execute if data storage westbay:site built run return 0']+patch+entities+['scoreboard objectives add wb dummy','data modify storage westbay:site built set value 1b',call('init'),call('load'),'tellraw @s {"text":"西湾建成。沿西门到村庄，从果园回湖边。","color":"gold"}'])
 fn('load',['execute if data storage westbay:site built run schedule function westbay:tick 2t replace'])
 fn('tick',['schedule function westbay:tick 2t replace','execute in minecraft:overworld positioned '+pos(117,65,125)+' if entity @a[distance=..102] run function westbay:run'])
 print(len(check),len(patch),len(entities))
 for k,v in F.items():files[f'data/westbay/function/{k}.mcfunction']=('\n'.join(v)+'\n').encode()
 with ZipFile(root/'Westbay-Data.zip','w',ZIP_DEFLATED,compresslevel=8) as f:
  for k,v in files.items():f.writestr(k,v)
if __name__=='__main__':
 write()
 exec((root/'game.py').read_text())
 runtime()
