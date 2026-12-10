execute if data storage buwanli_cinema:build {plaza:1b} run return 0
execute if entity @a[x=5310,y=48,z=4853,dx=32,dy=28,dz=34] run return 0
execute unless function buwanli_cinema:plaza/check run return run function buwanli_cinema:plaza/conflict
function buwanli_cinema:plaza/build
data modify storage buwanli_cinema:build plaza set value 1b
tellraw @a {"text":"湾桥影院桥北公园已完工，商业街、桥头和影院已连通。","color":"gold"}
