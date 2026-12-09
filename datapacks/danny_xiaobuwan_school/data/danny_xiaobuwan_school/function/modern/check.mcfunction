execute if data storage danny_xiaobuwan_school:modern {done:1b} run return run function danny_xiaobuwan_school:modern/track/refresh
scoreboard players set #result campus_modern 1
scoreboard players set #teaching campus_modern 1
function danny_xiaobuwan_school:modern/teaching/check_0
function danny_xiaobuwan_school:modern/teaching/check_1
function danny_xiaobuwan_school:modern/teaching/check_2
function danny_xiaobuwan_school:modern/teaching/check_3
function danny_xiaobuwan_school:modern/teaching/check_4
function danny_xiaobuwan_school:modern/teaching/check_5
function danny_xiaobuwan_school:modern/teaching/check_6
function danny_xiaobuwan_school:modern/teaching/check_7
execute if score #teaching campus_modern matches 0 run tellraw @a {"text":"现场与底图不同：teaching。校园改造已暂停。","color":"yellow"}
execute if score #teaching campus_modern matches 0 run scoreboard players set #result campus_modern 0
scoreboard players set #library campus_modern 1
function danny_xiaobuwan_school:modern/library/check_0
execute if score #library campus_modern matches 0 run tellraw @a {"text":"现场与底图不同：library。校园改造已暂停。","color":"yellow"}
execute if score #library campus_modern matches 0 run scoreboard players set #result campus_modern 0
scoreboard players set #canteen campus_modern 1
function danny_xiaobuwan_school:modern/canteen/check_0
execute if score #canteen campus_modern matches 0 run tellraw @a {"text":"现场与底图不同：canteen。校园改造已暂停。","color":"yellow"}
execute if score #canteen campus_modern matches 0 run scoreboard players set #result campus_modern 0
scoreboard players set #guard campus_modern 1
function danny_xiaobuwan_school:modern/guard/check_0
execute if score #guard campus_modern matches 0 run tellraw @a {"text":"现场与底图不同：guard。校园改造已暂停。","color":"yellow"}
execute if score #guard campus_modern matches 0 run scoreboard players set #result campus_modern 0
scoreboard players set #gate campus_modern 1
function danny_xiaobuwan_school:modern/gate/check_0
execute if score #gate campus_modern matches 0 run tellraw @a {"text":"现场与底图不同：gate。校园改造已暂停。","color":"yellow"}
execute if score #gate campus_modern matches 0 run scoreboard players set #result campus_modern 0
scoreboard players set #washrooms campus_modern 1
function danny_xiaobuwan_school:modern/washrooms/check_0
function danny_xiaobuwan_school:modern/washrooms/check_1
execute if score #washrooms campus_modern matches 0 run tellraw @a {"text":"现场与底图不同：washrooms。校园改造已暂停。","color":"yellow"}
execute if score #washrooms campus_modern matches 0 run scoreboard players set #result campus_modern 0
scoreboard players set #table_tennis campus_modern 1
function danny_xiaobuwan_school:modern/table_tennis/check_0
execute if score #table_tennis campus_modern matches 0 run tellraw @a {"text":"现场与底图不同：table_tennis。校园改造已暂停。","color":"yellow"}
execute if score #table_tennis campus_modern matches 0 run scoreboard players set #result campus_modern 0
scoreboard players set #sports campus_modern 1
function danny_xiaobuwan_school:modern/sports/check_0
execute if score #sports campus_modern matches 0 run tellraw @a {"text":"现场与底图不同：sports。校园改造已暂停。","color":"yellow"}
execute if score #sports campus_modern matches 0 run scoreboard players set #result campus_modern 0
execute if score #result campus_modern matches 1 run function danny_xiaobuwan_school:modern/place
function danny_xiaobuwan_school:modern/finish
