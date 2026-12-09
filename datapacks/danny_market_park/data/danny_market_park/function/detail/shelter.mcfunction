scoreboard players set #match bay_detail_setup 1
execute unless block 5236 66 4895 nina_mc_mod:bay_park_timber[style=3,facing=north,color=original,lit=true] unless block 5236 66 4895 nina_mc_mod:bay_park_timber[style=7,facing=north,color=original,lit=true] run scoreboard players set #match bay_detail_setup 0
execute unless block 5236 65 4895 minecraft:air unless block 5236 65 4895 nina_mc_mod:shop_hanging_basket[style=0,facing=north,color=original,lit=true] run scoreboard players set #match bay_detail_setup 0
execute unless block 5237 66 4899 nina_mc_mod:bay_park_timber[style=3,facing=north,color=original,lit=true] unless block 5237 66 4899 nina_mc_mod:bay_park_timber[style=7,facing=north,color=original,lit=true] run scoreboard players set #match bay_detail_setup 0
execute unless block 5237 65 4899 minecraft:air unless block 5237 65 4899 nina_mc_mod:shop_hanging_basket[style=3,facing=north,color=original,lit=true] run scoreboard players set #match bay_detail_setup 0
execute if score #match bay_detail_setup matches 1 run return run function danny_market_park:detail/place_shelter
scoreboard players add #skipped bay_detail_setup 1
