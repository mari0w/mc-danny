scoreboard players set #match bay_detail_setup 1
execute unless block 5257 63 4903 minecraft:dirt unless block 5257 63 4903 nina_mc_mod:bay_park_paving[style=4,facing=north,color=original,lit=true] run scoreboard players set #match bay_detail_setup 0
execute unless block 5257 64 4903 minecraft:grass_block unless block 5257 64 4903 nina_mc_mod:bay_park_companion_seat[style=0,facing=south,color=original,lit=true] run scoreboard players set #match bay_detail_setup 0
execute unless block 5258 63 4903 minecraft:dirt unless block 5258 63 4903 nina_mc_mod:bay_park_paving[style=4,facing=north,color=original,lit=true] run scoreboard players set #match bay_detail_setup 0
execute unless block 5258 64 4903 minecraft:grass_block unless block 5258 64 4903 nina_mc_mod:bay_park_companion_seat[style=0,facing=south,color=original,lit=true] run scoreboard players set #match bay_detail_setup 0
execute unless block 5259 63 4903 minecraft:dirt unless block 5259 63 4903 nina_mc_mod:bay_park_paving[style=4,facing=north,color=original,lit=true] run scoreboard players set #match bay_detail_setup 0
execute unless block 5259 64 4903 minecraft:grass_block unless block 5259 64 4903 nina_mc_mod:bay_park_picnic[style=2,facing=south,color=original,lit=true] run scoreboard players set #match bay_detail_setup 0
execute if score #match bay_detail_setup matches 1 run return run function danny_market_park:detail/place_companion
scoreboard players add #skipped bay_detail_setup 1
