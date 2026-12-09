scoreboard players set #match bay_detail_setup 1
execute unless block 5245 63 4907 minecraft:grass_block unless block 5245 63 4907 nina_mc_mod:bay_park_paving[style=2,facing=north,color=original,lit=true] run scoreboard players set #match bay_detail_setup 0
execute unless block 5245 64 4907 nina_mc_mod:bay_park_flowers[style=1,facing=north,color=original,lit=true] unless block 5245 64 4907 nina_mc_mod:park_balance_beam[style=0,facing=east,color=original,lit=true] run scoreboard players set #match bay_detail_setup 0
execute unless block 5246 63 4907 minecraft:grass_block unless block 5246 63 4907 nina_mc_mod:bay_park_paving[style=2,facing=north,color=original,lit=true] run scoreboard players set #match bay_detail_setup 0
execute unless block 5246 64 4907 minecraft:air unless block 5246 64 4907 nina_mc_mod:park_balance_beam[style=0,facing=east,color=original,lit=true] run scoreboard players set #match bay_detail_setup 0
execute if score #match bay_detail_setup matches 1 run return run function danny_market_park:detail/place_balance
scoreboard players add #skipped bay_detail_setup 1
