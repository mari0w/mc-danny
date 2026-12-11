execute if data storage buwanli_cinema:build {home_walk:1b} run return 0
execute unless data storage buwanli_cinema:build {lakefront:1b} run return 0
execute if entity @a[x=5378,y=62,z=4937,dx=21,dy=8,dz=13] run return 0
execute unless function buwanli_cinema:home_walk/check run return run function buwanli_cinema:home_walk/conflict
function buwanli_cinema:home_walk/build
data modify storage buwanli_cinema:build home_walk set value 1b
tellraw @a {text:"湖畔公园到老家的木板步道已开放。",color:"gold"}
