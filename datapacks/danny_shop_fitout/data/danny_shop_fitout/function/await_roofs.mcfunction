execute in minecraft:overworld if loaded 5264 68 4848 if loaded 5264 68 4864 if loaded 5264 68 4880 if loaded 5264 68 4896 if loaded 5264 68 4912 if loaded 5280 68 4848 if loaded 5280 68 4864 if loaded 5280 68 4880 if loaded 5280 68 4896 if loaded 5296 68 4848 if loaded 5296 68 4864 if loaded 5296 68 4880 if loaded 5296 68 4896 run return run function danny_shop_fitout:install_roofs
scoreboard players remove #wait danny_shop_roof 1
execute if score #wait danny_shop_roof matches 1.. run return run schedule function danny_shop_fitout:await_roofs 10t replace
tellraw @a {"text":"商铺区块未载入，屋顶未施工。","color":"yellow"}
execute in minecraft:overworld run function danny_shop_fitout:finish_roofs
