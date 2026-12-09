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
execute unless entity @e[type=nina_mc_mod:garden_swing,tag=danny_bay_park_0,x=5372.05,y=64,z=4868.4,distance=..0.85] run place template danny_bay_park:equipment_0 5372 64 4868
execute unless entity @e[type=nina_mc_mod:garden_swing,tag=danny_bay_park_1,x=5375.02,y=64,z=4868.4,distance=..0.85] run place template danny_bay_park:equipment_1 5375 64 4868
execute unless entity @e[type=nina_mc_mod:playground_slide,tag=danny_bay_park_2,x=5374.55,y=64,z=4873.2,distance=..0.85] run place template danny_bay_park:equipment_2 5374 64 4873
execute if entity @e[type=nina_mc_mod:garden_swing,tag=danny_bay_park_0,x=5372.05,y=64,z=4868.4,distance=..0.85] if entity @e[type=nina_mc_mod:garden_swing,tag=danny_bay_park_1,x=5375.02,y=64,z=4868.4,distance=..0.85] if entity @e[type=nina_mc_mod:playground_slide,tag=danny_bay_park_2,x=5374.55,y=64,z=4873.2,distance=..0.85] run return run function danny_bay_park:complete
tellraw @a {"text":"公园已铺设，游乐设施载入未完成。重新执行来补齐。","color":"yellow"}
function danny_bay_park:finish
