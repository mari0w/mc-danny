kill @e[tag=nina_coast_hospital_20261208,type=minecraft:text_display,x=5410.5,y=67,z=4899.5,distance=..0.5]
kill @e[tag=nina_coast_hospital_20261208,type=minecraft:text_display,x=5396.5,y=71,z=4899.5,distance=..0.2]
kill @e[tag=nina_coast_hospital_20261208,type=minecraft:text_display,x=5396.5,y=70,z=4899.5,distance=..0.2]
summon minecraft:text_display 5396 71 4899 {Tags:["nina_coast_hospital_20261208"],billboard:"fixed",Rotation:[90.0f,0f],text:{text:"小布湾医院",color:"white",bold:1b},alignment:"center",background:-15252162,see_through:0b,shadow:1b,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[3.05f,3.05f,3.05f],right_rotation:[0f,0f,0f,1f]},brightness:{block:15,sky:15}}
summon minecraft:text_display 5396 70 4899 {Tags:["nina_coast_hospital_20261208"],billboard:"fixed",Rotation:[90.0f,0f],text:{text:"XIAOBU BAY MEDICAL CENTER",color:"aqua",bold:1b},alignment:"center",background:-15252162,see_through:0b,shadow:1b,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[0.9f,0.9f,0.9f],right_rotation:[0f,0f,0f,1f]},brightness:{block:15,sky:15}}
summon minecraft:text_display 5409 67 4899 {Tags:["nina_coast_hospital_20261208"],billboard:"fixed",Rotation:[90.0f,0f],text:{text:"挂号 · 导诊",color:"white",bold:1b},alignment:"center",background:0,see_through:0b,shadow:1b,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[1.05f,1.05f,1.05f],right_rotation:[0f,0f,0f,1f]},brightness:{block:15,sky:15}}
summon minecraft:text_display 5409 66.63 4899 {Tags:["nina_coast_hospital_20261208"],billboard:"fixed",Rotation:[90.0f,0f],text:{text:"1F  急诊 · 影像 · 药房",color:"aqua",bold:1b},alignment:"center",background:0,see_through:0b,shadow:1b,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[0.58f,0.58f,0.58f],right_rotation:[0f,0f,0f,1f]},brightness:{block:15,sky:15}}
setblock 5407 66 4895 minecraft:air replace
setblock 5407 66 4903 minecraft:air replace
fill 5409 65 4894 5409 66 4894 minecraft:polished_diorite replace
setblock 5408 66 4894 nina_mc_mod:shop_wall_sign[facing=west,style=2,lit=true] replace
fill 5409 65 4904 5409 66 4904 minecraft:polished_diorite replace
setblock 5408 66 4904 nina_mc_mod:shop_wall_sign[facing=west,style=3,lit=true] replace
fill 5399 73 4897 5399 79 4901 minecraft:white_concrete replace
fill 5398 74 4899 5398 78 4899 minecraft:red_concrete replace
fill 5398 76 4897 5398 76 4901 minecraft:red_concrete replace
setblock 5399 73 4897 minecraft:sea_lantern replace
setblock 5399 79 4897 minecraft:sea_lantern replace
setblock 5399 73 4901 minecraft:sea_lantern replace
setblock 5399 79 4901 minecraft:sea_lantern replace
fill 5400 64 4878 5400 64 4879 minecraft:quartz_bricks replace
fill 5400 64 4889 5400 64 4890 minecraft:quartz_bricks replace
fill 5400 64 4910 5400 64 4911 minecraft:quartz_bricks replace
fill 5400 64 4921 5400 64 4922 minecraft:quartz_bricks replace
setblock 5423 65 4909 nina_mc_mod:shop_wall_finish[facing=west,style=3,lit=false] replace
setblock 5423 65 4910 nina_mc_mod:shop_wall_finish[facing=west,style=3,lit=false] replace
setblock 5423 65 4917 nina_mc_mod:shop_wall_finish[facing=west,style=3,lit=false] replace
setblock 5423 65 4919 nina_mc_mod:shop_wall_finish[facing=west,style=3,lit=false] replace
place template nina_hospital:placed_furniture 5400 63 4876
tellraw @s {text:"十字门徽、院内导诊和母婴室家具已就位",color:"aqua"}
