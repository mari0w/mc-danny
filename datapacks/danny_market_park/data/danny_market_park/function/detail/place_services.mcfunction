execute if block 5261 64 4890 minecraft:air run setblock 5261 64 4890 nina_mc_mod:street_wayfinding[style=1,facing=east,color=sage,lit=true] strict
execute if block 5260 63 4906 minecraft:dirt run setblock 5260 63 4906 nina_mc_mod:bay_park_paving[style=0,facing=north,color=original,lit=true] strict
execute if block 5260 64 4906 minecraft:grass_block run setblock 5260 64 4906 nina_mc_mod:trash_can[facing=north,style=0,color=sage] strict
data modify storage danny_market_park:details services set value 1b
scoreboard players add #built bay_detail_setup 1
