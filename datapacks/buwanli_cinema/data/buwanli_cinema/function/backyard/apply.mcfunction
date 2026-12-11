execute if data storage buwanli_cinema:build {backyard:1b} run return 0
execute if entity @a[x=5293,y=46,z=4825,dx=85,dy=26,dz=65] run return 0
execute unless function buwanli_cinema:backyard/check run return run function buwanli_cinema:backyard/conflict
function buwanli_cinema:backyard/build
data modify storage buwanli_cinema:build backyard set value 1b
tellraw @a {text:"影院后场和学校路口已接通。",color:"gold"}
