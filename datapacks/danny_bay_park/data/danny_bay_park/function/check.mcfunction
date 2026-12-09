scoreboard players set #match bay_park_setup 1
execute unless block 5357 63 4888 nina_mc_mod:street_town_paving run scoreboard players set #match bay_park_setup 0
execute unless block 5375 63 4888 nina_mc_mod:street_town_paving run scoreboard players set #match bay_park_setup 0
function danny_bay_park:check_entities
function danny_bay_park:check/0
function danny_bay_park:check/1
function danny_bay_park:check/2
function danny_bay_park:check/3
function danny_bay_park:check/4
function danny_bay_park:check/5
function danny_bay_park:check/6
function danny_bay_park:check/7
function danny_bay_park:check/8
function danny_bay_park:check/9
function danny_bay_park:check/10
function danny_bay_park:check/11
execute if score #match bay_park_setup matches 1 run return run function danny_bay_park:build
tellraw @a {"text":"公园地块已有其他改动，未覆盖存档。","color":"yellow"}
function danny_bay_park:finish
