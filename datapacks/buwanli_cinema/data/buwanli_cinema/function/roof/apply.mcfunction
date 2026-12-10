execute if data storage buwanli_cinema:build {roof_bright:1b} run return 0
execute if entity @a[x=5344,y=71,z=4850,dx=26,dy=12,dz=35] run return 0
execute unless function buwanli_cinema:roof/check run return run function buwanli_cinema:roof/conflict
function buwanli_cinema:roof/finish
data modify storage buwanli_cinema:build roof_bright set value 1b
tellraw @a {"text":"湾桥影院的暖白屋顶和新正立面已完工。","color":"gold"}
