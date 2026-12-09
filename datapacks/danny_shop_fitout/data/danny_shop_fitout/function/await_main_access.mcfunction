execute in minecraft:overworld if data storage danny_shop_fitout:main_access {forecourt:1b} run return run function danny_shop_fitout:finish_main_access
execute in minecraft:overworld if loaded 5168 69 4816 if loaded 5168 69 4832 if loaded 5184 69 4816 if loaded 5184 69 4832 if loaded 5184 69 4848 if loaded 5184 69 4864 if loaded 5200 69 4816 if loaded 5200 69 4832 if loaded 5200 69 4848 if loaded 5200 69 4864 if loaded 5216 69 4816 if loaded 5216 69 4832 if loaded 5232 69 4816 if loaded 5232 69 4832 if loaded 5248 69 4816 if loaded 5248 69 4832 if loaded 5248 69 4848 if loaded 5248 69 4864 if loaded 5264 69 4816 if loaded 5264 69 4832 if loaded 5264 69 4848 if loaded 5264 69 4864 if loaded 5280 69 4816 if loaded 5280 69 4832 run return run function danny_shop_fitout:check_main_access
scoreboard players remove #wait danny_main_access 1
execute if score #wait danny_main_access matches 1.. run return run schedule function danny_shop_fitout:await_main_access 10t replace
tellraw @a {"text":"主路施工点未载入。布湾里施工未开始。","color":"yellow"}
execute in minecraft:overworld run function danny_shop_fitout:finish_main_access
