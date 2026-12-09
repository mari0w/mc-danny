scoreboard players set #play campus_modern 1
function danny_xiaobuwan_school:modern/play/surface
execute unless score #play campus_modern matches 1 run return run tellraw @a {"text":"篮球场有自定义方块，更新已暂停。","color":"yellow"}
function danny_xiaobuwan_school:modern/play/place
execute unless data storage danny_xiaobuwan_school:modern {play_done:1b} run tellraw @a {"text":"球场玩法需要包含篮球和足球的新 Nina。","color":"yellow"}
