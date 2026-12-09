execute in minecraft:overworld if loaded 5216 64 4880 if loaded 5216 64 4896 if loaded 5232 64 4880 if loaded 5232 64 4896 if loaded 5248 64 4880 if loaded 5248 64 4896 if loaded 5264 64 4880 if loaded 5264 64 4896 run return run function danny_market_park:check
scoreboard players remove #timer market_park_setup 1
execute if score #timer market_park_setup matches 1.. run return run schedule function danny_market_park:await 10t replace
tellraw @a {"text":"湾心公园区块未载入，已取消施工。","color":"yellow"}
execute in minecraft:overworld run function danny_market_park:finish
