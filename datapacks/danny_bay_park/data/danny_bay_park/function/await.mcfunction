execute in minecraft:overworld if loaded 5328 64 4848 if loaded 5328 64 4864 if loaded 5328 64 4880 if loaded 5344 64 4848 if loaded 5344 64 4864 if loaded 5344 64 4880 if loaded 5360 64 4848 if loaded 5360 64 4864 if loaded 5360 64 4880 if loaded 5376 64 4848 if loaded 5376 64 4864 if loaded 5376 64 4880 run return run function danny_bay_park:check
scoreboard players remove #timer bay_park_setup 1
execute if score #timer bay_park_setup matches 1.. run return run schedule function danny_bay_park:await 10t replace
tellraw @a {"text":"湾心公园区块未载入，已取消施工。","color":"yellow"}
execute in minecraft:overworld run function danny_bay_park:finish
