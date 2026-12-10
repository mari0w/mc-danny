execute if data storage buwanli_cinema:build {roof_bright:1b} run return 0
execute if entity @a[x=5341,y=63,z=4850,dx=32,dy=20,dz=36] run return 0
execute unless function buwanli_cinema:roof/check run return run function buwanli_cinema:roof/conflict
function buwanli_cinema:roof/finish
data modify storage buwanli_cinema:build roof_bright set value 1b
tellraw @a {"text":"湾桥影院已换上商街同款灰泥外墙和新的单一招牌。","color":"gold"}
