execute if data storage buwanli_cinema:build {completed:1b} run return 0
execute if block 5358 68 4853 nina_mc_mod:cinema_screen_panel run return 0
execute if entity @a[x=5346,y=50,z=4851,dx=34,dy=32,dz=36] run return 0
execute unless block 5350 63 4860 minecraft:air run return run function buwanli_cinema:site_conflict
execute unless block 5355 63 4866 minecraft:air run return run function buwanli_cinema:site_conflict
execute unless block 5364 63 4872 minecraft:grass_block run return run function buwanli_cinema:site_conflict
execute unless block 5375 63 4878 minecraft:grass_block run return run function buwanli_cinema:site_conflict
execute unless block 5380 63 4884 minecraft:grass_block run return run function buwanli_cinema:site_conflict
execute unless block 5350 64 4851 minecraft:air run return run function buwanli_cinema:site_conflict
execute unless block 5346 63 4886 minecraft:air run return run function buwanli_cinema:site_conflict
execute unless block 5365 63 4888 nina_mc_mod:street_town_paving[color=original,facing=north,lit=true,style=2] run return run function buwanli_cinema:site_conflict
execute unless block 5380 63 4894 nina_mc_mod:street_town_paving run return run function buwanli_cinema:site_conflict
function buwanli_cinema:foundation
function buwanli_cinema:shell
function buwanli_cinema:auditorium
function buwanli_cinema:lobby
function buwanli_cinema:screen
data modify storage buwanli_cinema:build completed set value 1b
function buwanli_cinema:facade/apply
tellraw @a {"text":"湾桥影院已施工，64 个座席。商街过桥后，沿北侧铺装进入。","color":"gold"}
