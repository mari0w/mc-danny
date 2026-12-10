execute if data storage buwanli_cinema:build {completed:1b} run return 0
execute if block 5350 68 4853 nina_mc_mod:cinema_screen_panel run return 0
execute if entity @a[x=5342,y=50,z=4851,dx=30,dy=32,dz=36] run return 0
execute unless block 5342 63 4860 minecraft:air run return run function buwanli_cinema:site_conflict
execute unless block 5347 63 4866 minecraft:air run return run function buwanli_cinema:site_conflict
execute unless block 5356 63 4872 minecraft:air run return run function buwanli_cinema:site_conflict
execute unless block 5367 63 4878 minecraft:grass_block run return run function buwanli_cinema:site_conflict
execute unless block 5372 63 4884 minecraft:grass_block run return run function buwanli_cinema:site_conflict
execute unless block 5342 64 4851 minecraft:air run return run function buwanli_cinema:site_conflict
execute unless block 5344 63 4886 minecraft:grass_block run return run function buwanli_cinema:site_conflict
execute unless block 5348 64 4888 nina_mc_mod:street_river_rail[color=walnut,facing=south,lit=true,style=1] run return run function buwanli_cinema:site_conflict
execute unless block 5357 63 4888 nina_mc_mod:street_town_paving[color=original,facing=north,lit=true,style=2] run return run function buwanli_cinema:site_conflict
execute unless block 5380 63 4894 nina_mc_mod:street_town_paving run return run function buwanli_cinema:site_conflict
function buwanli_cinema:foundation
function buwanli_cinema:shell
function buwanli_cinema:auditorium
function buwanli_cinema:lobby
function buwanli_cinema:screen
data modify storage buwanli_cinema:build completed set value 1b
data modify storage buwanli_cinema:build bridge_site set value 1b
function buwanli_cinema:facade/apply
function #buwanli_cinema:auditorium_start
tellraw @a {"text":"湾桥影院主体已完成，正在装配影厅。","color":"gold"}
