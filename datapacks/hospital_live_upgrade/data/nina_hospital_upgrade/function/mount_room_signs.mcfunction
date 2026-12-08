execute in minecraft:overworld run setblock 5401 66 4878 minecraft:smooth_quartz replace
execute in minecraft:overworld run setblock 5402 66 4878 nina_mc_mod:shop_wall_sign[color=original,lit=true,facing=east,style=6] replace
execute in minecraft:overworld if block 5402 66 4878 nina_mc_mod:shop_wall_sign[color=original,lit=true,facing=east,style=6] run kill @e[type=minecraft:item,nbt={UUID:[I;1148847645,-702136309,-1565872273,1099904729]}]
execute in minecraft:overworld run setblock 5401 66 4886 minecraft:smooth_quartz replace
execute in minecraft:overworld run setblock 5402 66 4886 nina_mc_mod:shop_wall_sign[color=original,lit=true,facing=east,style=6] replace
execute in minecraft:overworld if block 5402 66 4886 nina_mc_mod:shop_wall_sign[color=original,lit=true,facing=east,style=6] run kill @e[type=minecraft:item,nbt={UUID:[I;562431877,1705986590,-1606644834,-837910260]}]
