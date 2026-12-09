scoreboard players set #match bay_detail_setup 1
execute unless block 5239 64 4896 minecraft:air unless block 5239 64 4896 nina_mc_mod:bay_park_picnic[style=0,facing=north,color=original,lit=true] run scoreboard players set #match bay_detail_setup 0
execute unless block 5239 64 4895 minecraft:air unless block 5239 64 4895 nina_mc_mod:bay_park_companion_seat[style=1,facing=south,color=original,lit=true] run scoreboard players set #match bay_detail_setup 0
execute unless block 5239 64 4897 minecraft:air unless block 5239 64 4897 nina_mc_mod:bay_park_companion_seat[style=1,facing=north,color=original,lit=true] run scoreboard players set #match bay_detail_setup 0
execute unless block 5240 64 4896 minecraft:air unless block 5240 64 4896 nina_mc_mod:bay_park_picnic[style=1,facing=north,color=original,lit=true] run scoreboard players set #match bay_detail_setup 0
execute unless block 5240 64 4895 minecraft:air unless block 5240 64 4895 nina_mc_mod:bay_park_companion_seat[style=1,facing=south,color=original,lit=true] run scoreboard players set #match bay_detail_setup 0
execute unless block 5240 64 4897 minecraft:air unless block 5240 64 4897 nina_mc_mod:bay_park_companion_seat[style=1,facing=north,color=original,lit=true] run scoreboard players set #match bay_detail_setup 0
execute if score #match bay_detail_setup matches 1 run return run function danny_market_park:detail/place_picnic
scoreboard players add #skipped bay_detail_setup 1
