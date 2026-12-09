function danny_bay_park:build/0
function danny_bay_park:build/1
function danny_bay_park:build/2
function danny_bay_park:build/3
function danny_bay_park:build/4
function danny_bay_park:build/5
function danny_bay_park:build/6
function danny_bay_park:build/7
function danny_bay_park:build/8
function danny_bay_park:build/9
function danny_bay_park:build/10
function danny_bay_park:build/11
execute positioned 5372.05 64 4868.4 unless entity @e[type=nina_mc_mod:garden_swing,tag=danny_bay_park,distance=..0.8] run summon nina_mc_mod:garden_swing ~ ~ ~ {style:3,swing_layout:2224,Rotation:[0f,0f],Tags:["danny_bay_park"]}
execute positioned 5375.02 64 4868.4 unless entity @e[type=nina_mc_mod:garden_swing,tag=danny_bay_park,distance=..0.8] run summon nina_mc_mod:garden_swing ~ ~ ~ {style:3,swing_layout:2224,Rotation:[0f,0f],Tags:["danny_bay_park"]}
execute positioned 5374.55 64 4873.2 unless entity @e[type=nina_mc_mod:playground_slide,tag=danny_bay_park,distance=..0.8] run summon nina_mc_mod:playground_slide ~ ~ ~ {style:2,Rotation:[90f,0f],Tags:["danny_bay_park"]}
data modify storage danny_bay_park:install applied set value 1b
tellraw @a {"text":"湾心公园已建成。","color":"green"}
function danny_bay_park:finish
