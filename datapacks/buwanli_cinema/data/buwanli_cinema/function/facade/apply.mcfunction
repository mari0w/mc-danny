execute unless data storage buwanli_cinema:build {completed:1b,bridge_site:1b} run return 0
execute if data storage buwanli_cinema:build {facade_v3:1b} run return 0
execute if entity @a[x=5342,y=67,z=4851,dx=30,dy=14,dz=36] run return 0
execute unless block 5342 66 4884 minecraft:smooth_sandstone run return run function buwanli_cinema:facade/conflict
execute unless block 5357 76 4877 minecraft:smooth_sandstone run return run function buwanli_cinema:facade/conflict
execute unless block 5372 66 4870 minecraft:smooth_sandstone run return run function buwanli_cinema:facade/conflict
function buwanli_cinema:facade/finish
