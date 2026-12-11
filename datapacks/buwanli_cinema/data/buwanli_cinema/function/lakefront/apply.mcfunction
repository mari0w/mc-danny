execute if data storage buwanli_cinema:build {lakefront:1b} run return 0
execute if entity @a[x=5347,y=58,z=4893,dx=46,dy=16,dz=49] run return 0
execute unless function buwanli_cinema:lakefront/check run return run function buwanli_cinema:lakefront/conflict
function buwanli_cinema:lakefront/build
data modify storage buwanli_cinema:build lakefront set value 1b
tellraw @a {text:"湾桥湖畔公园已开放。影院口和医院口均可进入。",color:"gold"}
