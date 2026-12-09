function danny_market_park:build/0
function danny_market_park:build/1
function danny_market_park:build/2
function danny_market_park:build/3
function danny_market_park:build/4
function danny_market_park:build/5
function danny_market_park:build/6
function danny_market_park:build/7
execute unless entity @e[type=nina_mc_mod:garden_swing,tag=danny_market_park_0,x=5250.2,y=64,z=4908.4,distance=..0.85] run place template danny_market_park:equipment_0 5250 64 4908
execute unless entity @e[type=nina_mc_mod:garden_swing,tag=danny_market_park_1,x=5253.0,y=64,z=4908.4,distance=..0.85] run place template danny_market_park:equipment_1 5253 64 4908
execute unless entity @e[type=nina_mc_mod:playground_slide,tag=danny_market_park_2,x=5255.45,y=64,z=4908.0,distance=..0.85] run place template danny_market_park:equipment_2 5255 64 4908
execute if entity @e[type=nina_mc_mod:garden_swing,tag=danny_market_park_0,x=5250.2,y=64,z=4908.4,distance=..0.85] if entity @e[type=nina_mc_mod:garden_swing,tag=danny_market_park_1,x=5253.0,y=64,z=4908.4,distance=..0.85] if entity @e[type=nina_mc_mod:playground_slide,tag=danny_market_park_2,x=5255.45,y=64,z=4908.0,distance=..0.85] run return run function danny_market_park:complete
tellraw @a {"text":"公园已铺设，游乐设施载入未完成。重新执行来补齐。","color":"yellow"}
function danny_market_park:finish
