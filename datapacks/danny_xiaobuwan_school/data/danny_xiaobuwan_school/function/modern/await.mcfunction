execute in minecraft:overworld if loaded 5200 74 4784 if loaded 5200 74 4800 if loaded 5216 74 4784 if loaded 5216 74 4800 if loaded 5232 74 4784 if loaded 5232 74 4800 if loaded 5248 74 4784 if loaded 5248 74 4800 if loaded 5264 74 4784 if loaded 5264 74 4800 run return run function danny_xiaobuwan_school:modern/check
scoreboard players remove #wait campus_modern 1
execute if score #wait campus_modern matches 1.. run return run schedule function danny_xiaobuwan_school:modern/await 10t replace
tellraw @a {"text":"校园改造未开始。施工区块未载入。","color":"yellow"}
execute in minecraft:overworld run function danny_xiaobuwan_school:modern/finish
