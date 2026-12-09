execute in minecraft:overworld if loaded 5200 69 4784 if loaded 5200 69 4800 if loaded 5200 69 4816 if loaded 5216 69 4784 if loaded 5216 69 4800 if loaded 5216 69 4816 if loaded 5216 69 4832 if loaded 5216 69 4848 if loaded 5232 69 4784 if loaded 5232 69 4800 if loaded 5232 69 4816 if loaded 5232 69 4832 if loaded 5248 69 4784 if loaded 5248 69 4800 if loaded 5264 69 4784 if loaded 5264 69 4800 run return run function danny_xiaobuwan_school:check
scoreboard players remove #wait school_install 1
execute if score #wait school_install matches 1.. run return run schedule function danny_xiaobuwan_school:await 10t replace
execute in minecraft:overworld run function danny_xiaobuwan_school:finish
