scoreboard players set #track campus_modern 1
function danny_xiaobuwan_school:modern/track/surface_0
function danny_xiaobuwan_school:modern/track/surface_1
function danny_xiaobuwan_school:modern/track/surface_2
function danny_xiaobuwan_school:modern/track/surface_3
function danny_xiaobuwan_school:modern/track/surface_4
function danny_xiaobuwan_school:modern/track/surface_5
function danny_xiaobuwan_school:modern/track/surface_6
execute unless score #track campus_modern matches 1 run return run tellraw @a {"text":"操场有自定义方块，跑道更新已暂停。","color":"yellow"}
function danny_xiaobuwan_school:modern/track/place
execute unless data storage danny_xiaobuwan_school:modern {track_done:1b} run tellraw @a {"text":"跑道数据未能载入。请核对 Nina 版本后重试。","color":"yellow"}
