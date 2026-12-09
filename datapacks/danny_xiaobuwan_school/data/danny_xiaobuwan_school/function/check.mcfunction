scoreboard players set #ok school_install 1
execute unless block 5229 68 4820 nina_mc_mod:street_crosswalk[style=4,facing=north,color=original,lit=true] unless block 5229 68 4820 nina_mc_mod:street_crosswalk[style=5,facing=north,color=original,lit=true] run scoreboard players set #ok school_install 0
function danny_xiaobuwan_school:check/0
function danny_xiaobuwan_school:check/1
function danny_xiaobuwan_school:check/2
function danny_xiaobuwan_school:check/3
function danny_xiaobuwan_school:check/4
function danny_xiaobuwan_school:check/5
function danny_xiaobuwan_school:check/6
function danny_xiaobuwan_school:check/7
function danny_xiaobuwan_school:check/8
function danny_xiaobuwan_school:check/9
function danny_xiaobuwan_school:check/10
function danny_xiaobuwan_school:check/11
function danny_xiaobuwan_school:check/12
function danny_xiaobuwan_school:check/13
function danny_xiaobuwan_school:check/14
execute if score #ok school_install matches 1 run return run function danny_xiaobuwan_school:build
tellraw @a {"text":"请先铺好湾北大道西段，或检查校园地块是否有自定义建筑。校园未覆盖现有改动。","color":"yellow"}
function danny_xiaobuwan_school:finish
