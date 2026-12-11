execute unless loaded 5152 68 4784 run return run function danny_bay_museum:waiting
execute unless loaded 5152 68 4800 run return run function danny_bay_museum:waiting
execute unless loaded 5168 68 4768 run return run function danny_bay_museum:waiting
execute unless loaded 5168 68 4784 run return run function danny_bay_museum:waiting
execute unless loaded 5168 68 4800 run return run function danny_bay_museum:waiting
execute unless loaded 5168 68 4816 run return run function danny_bay_museum:waiting
execute unless loaded 5184 68 4768 run return run function danny_bay_museum:waiting
execute unless loaded 5184 68 4784 run return run function danny_bay_museum:waiting
execute unless loaded 5184 68 4800 run return run function danny_bay_museum:waiting
execute unless loaded 5184 68 4816 run return run function danny_bay_museum:waiting
execute if entity @a[x=5158,y=60,z=4781,dx=32,dy=20,dz=35] run return run function danny_bay_museum:occupied
execute unless function danny_bay_museum:check/0 run return 0
execute unless function danny_bay_museum:check/1 run return 0
execute unless function danny_bay_museum:check/2 run return 0
execute unless function danny_bay_museum:check/3 run return 0
execute unless function danny_bay_museum:check/4 run return 0
function danny_bay_museum:foundation
function danny_bay_museum:building
function danny_bay_museum:exhibits
function danny_bay_museum:grounds
summon minecraft:text_display 5174.5 73.21 4812.02 {Tags:["bay_museum_sign"],billboard:"fixed",Rotation:[0f,0f],text:{"text":"BAY HERITAGE MUSEUM","bold":true,"color":"#F1F0EE"},background:0,alignment:"center",see_through:0b,shadow:0b,width:9f,height:1f,view_range:1.6f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2.12f,2.12f,2.12f],right_rotation:[0f,0f,0f,1f]},brightness:{block:15,sky:15}}
summon minecraft:text_display 5174.5 71.61 4803.02 {Tags:["bay_museum_sign"],billboard:"fixed",Rotation:[0f,0f],text:{"text":"BAY HISTORY","bold":true,"color":"#3D2920"},background:0,alignment:"center",see_through:0b,shadow:0b,width:9f,height:1f,view_range:1.6f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[0.68f,0.68f,0.68f],right_rotation:[0f,0f,0f,1f]},brightness:{block:15,sky:15}}
summon minecraft:text_display 5167.1 71.2 4802.02 {Tags:["bay_museum_sign"],billboard:"fixed",Rotation:[0f,0f],text:{"text":"MINERALS & FOSSILS","bold":true,"color":"#3D2920"},background:0,alignment:"center",see_through:0b,shadow:0b,width:9f,height:1f,view_range:1.6f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[0.62f,0.62f,0.62f],right_rotation:[0f,0f,0f,1f]},brightness:{block:15,sky:15}}
summon minecraft:text_display 5182.5 71.2 4802.02 {Tags:["bay_museum_sign"],billboard:"fixed",Rotation:[0f,0f],text:{"text":"TEMPORARY GALLERY","bold":true,"color":"#3D2920"},background:0,alignment:"center",see_through:0b,shadow:0b,width:9f,height:1f,view_range:1.6f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[0.61f,0.61f,0.61f],right_rotation:[0f,0f,0f,1f]},brightness:{block:15,sky:15}}
summon minecraft:text_display 5170.02 71.2 4805.8 {Tags:["bay_museum_sign"],billboard:"fixed",Rotation:[-90f,0f],text:{"text":"WORKSHOP","bold":true,"color":"#3D2920"},background:0,alignment:"center",see_through:0b,shadow:0b,width:9f,height:1f,view_range:1.6f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[0.56f,0.56f,0.56f],right_rotation:[0f,0f,0f,1f]},brightness:{block:15,sky:15}}
summon minecraft:text_display 5178.02 71.2 4805.58 {Tags:["bay_museum_sign"],billboard:"fixed",Rotation:[90f,0f],text:{"text":"RESTROOM","bold":true,"color":"#3D2920"},background:0,alignment:"center",see_through:0b,shadow:0b,width:9f,height:1f,view_range:1.6f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[0.56f,0.56f,0.56f],right_rotation:[0f,0f,0f,1f]},brightness:{block:15,sky:15}}
summon minecraft:text_display 5184.5 71.35 4810.02 {Tags:["bay_museum_sign"],billboard:"fixed",Rotation:[0f,0f],text:{"text":"SERVICE","bold":true,"color":"#3D2920"},background:0,alignment:"center",see_through:0b,shadow:0b,width:9f,height:1f,view_range:1.6f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[0.56f,0.56f,0.56f],right_rotation:[0f,0f,0f,1f]},brightness:{block:15,sky:15}}
data merge block 5172 70 4795 {Book:{id:"minecraft:written_book",count:1,components:{"minecraft:written_book_content":{title:"Bay Heritage",author:"Bay Heritage Museum",pages:[{raw:{text:"BAY HERITAGE\n\nFollow the boulevard past the school. The bay grew around its walking bridge, waterfront market and small homes.\n\nThe model across the gallery shows the bridge deck and its two stone piers."}}]}}},Page:0}
summon minecraft:text_display 5172.78 70.08 4797.44 {Tags:["bay_museum_sign"],billboard:"fixed",Rotation:[90f,0f],text:{"text":"THE FIRST CROSSING","bold":true,"color":"#3D2920"},background:0,alignment:"center",see_through:0b,shadow:0b,width:9f,height:1f,view_range:1.6f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[0.43f,0.43f,0.43f],right_rotation:[0f,0f,0f,1f]},brightness:{block:15,sky:15}}
summon minecraft:text_display 5177.02 70.1 4798.03 {Tags:["bay_museum_sign"],billboard:"fixed",Rotation:[-90f,0f],text:{"text":"BAY BRIDGE MODEL","bold":true,"color":"#3D2920"},background:0,alignment:"center",see_through:0b,shadow:0b,width:9f,height:1f,view_range:1.6f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[0.43f,0.43f,0.43f],right_rotation:[0f,0f,0f,1f]},brightness:{block:15,sky:15}}
summon minecraft:text_display 5182 69.35 4790.01 {Tags:["bay_museum_sign"],billboard:"fixed",Rotation:[0f,0f],text:{"text":"SAIL ON THE BAY","bold":true,"color":"#3D2920"},background:0,alignment:"center",see_through:0b,shadow:0b,width:9f,height:1f,view_range:1.6f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[0.42f,0.42f,0.42f],right_rotation:[0f,0f,0f,1f]},brightness:{block:15,sky:15}}
data modify storage danny_bay_museum:installation completed set value 1b
data remove storage danny_bay_museum:installation conflict
tellraw @a {"text":"BAY HERITAGE MUSEUM 已建成。入口 X5174 Y69 Z4809，位于小布湾小学西侧。","color":"gold"}
