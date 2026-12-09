scoreboard players set #match market_park_setup 1
execute unless block 5277 63 4888 nina_mc_mod:street_town_paving run scoreboard players set #match market_park_setup 0
execute unless block 5277 63 4904 nina_mc_mod:street_river_deck run scoreboard players set #match market_park_setup 0
function danny_market_park:check_entities
function danny_market_park:check/0
function danny_market_park:check/1
function danny_market_park:check/2
function danny_market_park:check/3
function danny_market_park:check/4
function danny_market_park:check/5
function danny_market_park:check/6
function danny_market_park:check/7
execute if score #match market_park_setup matches 1 run return run function danny_market_park:build
tellraw @a {"text":"公园地块已有其他改动，未覆盖存档。","color":"yellow"}
function danny_market_park:finish
