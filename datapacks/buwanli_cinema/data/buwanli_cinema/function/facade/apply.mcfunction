execute unless data storage buwanli_cinema:build {completed:1b} run return 0
execute if data storage buwanli_cinema:build {facade_v2:1b} run return 0
execute if entity @a[x=5350,y=67,z=4851,dx=30,dy=14,dz=36] run return 0
execute unless block 5350 66 4884 minecraft:smooth_sandstone run return run function buwanli_cinema:facade/conflict
execute unless block 5365 76 4877 minecraft:smooth_sandstone run return run function buwanli_cinema:facade/conflict
execute unless block 5380 66 4870 minecraft:smooth_sandstone run return run function buwanli_cinema:facade/conflict
function buwanli_cinema:facade/skin
data modify storage buwanli_cinema:build facade_v2 set value 1b
tellraw @a {"text":"湾桥影院新外立面已完工，正门和医院步行线可照常通行。","color":"gold"}
