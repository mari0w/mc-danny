execute if data storage buwanli_cinema:build {plaza:1b} run return 0
execute if entity @a[x=5329,y=53,z=4872,dx=13,dy=20,dz=15] run return 0
execute unless function buwanli_cinema:plaza/check run return run function buwanli_cinema:plaza/conflict
function buwanli_cinema:plaza/build
data modify storage buwanli_cinema:build plaza set value 1b
tellraw @a {"text":"湾桥影院等候广场已完工，从桥东端沿步道进入。","color":"gold"}
