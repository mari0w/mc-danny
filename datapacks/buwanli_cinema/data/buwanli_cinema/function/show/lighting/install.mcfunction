execute if block 5372 67 4875 nina_mc_mod:cinema_fluted_tile run setblock 5372 67 4875 minecraft:quartz_pillar[axis=y] replace
execute if block 5342 67 4875 nina_mc_mod:cinema_fluted_tile run setblock 5342 67 4875 minecraft:quartz_pillar[axis=y] replace
execute if block 5352 77 4856 minecraft:black_wool if block 5352 76 4856 minecraft:air run setblock 5352 76 4856 nina_mc_mod:cinema_ceiling_light[facing=north,lit=false] strict
execute if block 5363 77 4856 minecraft:black_wool if block 5363 76 4856 minecraft:air run setblock 5363 76 4856 nina_mc_mod:cinema_ceiling_light[facing=north,lit=false] strict
execute if block 5359 75 4877 minecraft:ochre_froglight run setblock 5359 75 4877 nina_mc_mod:cinema_ceiling_light[facing=north,lit=false] strict
execute if block 5352 68 4857 minecraft:air run setblock 5352 68 4857 minecraft:light[level=0,waterlogged=false] strict
execute if block 5363 68 4857 minecraft:air run setblock 5363 68 4857 minecraft:light[level=0,waterlogged=false] strict
execute if block 5357 66 4858 minecraft:air run setblock 5357 66 4858 minecraft:light[level=0,waterlogged=false] strict
execute if block 5357 70 4867 minecraft:air run setblock 5357 70 4867 minecraft:light[level=0,waterlogged=false] strict
execute if block 5357 72 4873 minecraft:air run setblock 5357 72 4873 minecraft:light[level=0,waterlogged=false] strict
execute if block 5357 71 4875 minecraft:air run setblock 5357 71 4875 minecraft:light[level=0,waterlogged=false] strict
execute if block 5354 70 4878 minecraft:dark_oak_wall_sign run data merge block 5354 70 4878 {front_text:{messages:[{text:"放映开关"},{text:"全厅照明 / 银幕"},{text:""},{text:""}]}}
data modify storage buwanli_cinema:build house_lighting set value 1b
execute if data storage buwanli_cinema:house {playing:1b} run return run function buwanli_cinema:show/lighting/off
function buwanli_cinema:show/lighting/on
