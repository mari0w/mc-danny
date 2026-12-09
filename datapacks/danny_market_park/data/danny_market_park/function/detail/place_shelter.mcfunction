execute if block 5236 66 4895 nina_mc_mod:bay_park_timber[style=3,facing=north,color=original,lit=true] run setblock 5236 66 4895 nina_mc_mod:bay_park_timber[style=7,facing=north,color=original,lit=true] strict
execute if block 5236 65 4895 minecraft:air run setblock 5236 65 4895 nina_mc_mod:shop_hanging_basket[style=0,facing=north,color=original,lit=true] strict
execute if block 5237 66 4899 nina_mc_mod:bay_park_timber[style=3,facing=north,color=original,lit=true] run setblock 5237 66 4899 nina_mc_mod:bay_park_timber[style=7,facing=north,color=original,lit=true] strict
execute if block 5237 65 4899 minecraft:air run setblock 5237 65 4899 nina_mc_mod:shop_hanging_basket[style=3,facing=north,color=original,lit=true] strict
data modify storage danny_market_park:details shelter set value 1b
scoreboard players add #built bay_detail_setup 1
