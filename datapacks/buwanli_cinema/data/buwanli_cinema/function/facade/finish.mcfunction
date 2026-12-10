function buwanli_cinema:facade/skin
data remove storage buwanli_cinema:build facade_conflict
data modify storage buwanli_cinema:build facade_v3 set value 1b
function #buwanli_cinema:detail_start
tellraw @a {"text":"湾桥影院暖白、珊瑚红和湖蓝的新外墙已完工。","color":"gold"}
