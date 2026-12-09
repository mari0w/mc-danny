execute in minecraft:overworld if loaded 5232 64 4880 if loaded 5232 64 4896 if loaded 5248 64 4880 if loaded 5248 64 4896 run return run function danny_market_park:detail/install
scoreboard players remove #wait bay_detail_setup 1
execute if score #wait bay_detail_setup matches 1.. run return run schedule function danny_market_park:detail/await 10t replace
tellraw @a {"text":"公园细节未施工，区块未载入。","color":"yellow"}
execute in minecraft:overworld run function danny_market_park:detail/finish
