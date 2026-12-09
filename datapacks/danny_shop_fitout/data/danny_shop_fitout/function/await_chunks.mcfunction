execute in minecraft:overworld if loaded 5264 64 4848 if loaded 5264 64 4864 if loaded 5264 64 4880 if loaded 5264 64 4896 if loaded 5264 64 4912 if loaded 5280 64 4848 if loaded 5280 64 4864 if loaded 5280 64 4880 if loaded 5296 64 4880 if loaded 5296 64 4896 run return run function danny_shop_fitout:check_original
scoreboard players remove #wait danny_shop_fit 1
execute if score #wait danny_shop_fit matches 1.. run return run schedule function danny_shop_fitout:await_chunks 10t replace
tellraw @a {"text":"小布湾内装未应用，商街区块未能载入。","color":"yellow"}
execute in minecraft:overworld run function danny_shop_fitout:cleanup
