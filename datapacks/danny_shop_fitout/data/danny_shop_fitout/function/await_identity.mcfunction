execute in minecraft:overworld if loaded 5264 64 4848 if loaded 5264 64 4864 if loaded 5264 64 4880 if loaded 5264 64 4896 if loaded 5264 64 4912 if loaded 5280 64 4848 if loaded 5280 64 4864 if loaded 5280 64 4880 if loaded 5296 64 4880 run return run function danny_shop_fitout:install_identity
scoreboard players remove #wait danny_identity 1
execute if score #wait danny_identity matches 1.. run return run schedule function danny_shop_fitout:await_identity 10t replace
execute in minecraft:overworld run function danny_shop_fitout:finish_identity
