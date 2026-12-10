execute unless data storage buwanli_cinema:build {bridge_site:1b,completed:1b} run return 0
execute if data storage buwanli_cinema:build {auditorium_v2:1b} run return 0
execute if entity @a[x=5343,y=64,z=4853,dx=28,dy=13,dz=24] run return 0
execute unless block 5350 68 4853 nina_mc_mod:cinema_screen_panel run return run function buwanli_cinema:auditorium_v2/conflict
execute unless block 5357 63 4859 minecraft:deepslate_tiles run return run function buwanli_cinema:auditorium_v2/conflict
function buwanli_cinema:auditorium_v2/finish
data modify storage buwanli_cinema:build auditorium_v2 set value 1b
function buwanli_cinema:show/stop
schedule function buwanli_cinema:show/poll 2t replace
tellraw @a {"text":"湾桥影院影厅已换装，观众从后排进出，入口旁可开关放映。","color":"gold"}
