execute if data storage buwanli_cinema:build {roof_bright:1b} run return 0
execute if entity @a[x=5341,y=63,z=4850,dx=34,dy=20,dz=37] run return 0
execute unless function buwanli_cinema:roof/check run return run function buwanli_cinema:roof/conflict
function buwanli_cinema:roof/finish
data modify storage buwanli_cinema:build roof_bright set value 1b
tellraw @a {"text":"BAY BRIDGE CINEMA 暖砖三拱立面已完工。","color":"gold"}
