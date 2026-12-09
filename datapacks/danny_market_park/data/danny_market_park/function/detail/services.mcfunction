scoreboard players set #match bay_detail_setup 1
execute unless block 5261 64 4890 minecraft:air unless block 5261 64 4890 nina_mc_mod:street_wayfinding[style=1,facing=east,color=sage,lit=true] run scoreboard players set #match bay_detail_setup 0
execute unless block 5260 63 4906 minecraft:dirt unless block 5260 63 4906 nina_mc_mod:bay_park_paving[style=0,facing=north,color=original,lit=true] run scoreboard players set #match bay_detail_setup 0
execute unless block 5260 64 4906 minecraft:grass_block unless block 5260 64 4906 nina_mc_mod:trash_can[facing=north,style=0,color=sage] run scoreboard players set #match bay_detail_setup 0
execute if score #match bay_detail_setup matches 1 run return run function danny_market_park:detail/place_services
scoreboard players add #skipped bay_detail_setup 1
