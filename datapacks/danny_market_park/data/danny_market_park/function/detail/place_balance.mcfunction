execute if block 5245 63 4907 minecraft:grass_block run setblock 5245 63 4907 nina_mc_mod:bay_park_paving[style=2,facing=north,color=original,lit=true] strict
execute if block 5245 64 4907 nina_mc_mod:bay_park_flowers[style=1,facing=north,color=original,lit=true] run setblock 5245 64 4907 nina_mc_mod:park_balance_beam[style=0,facing=east,color=original,lit=true] strict
execute if block 5246 63 4907 minecraft:grass_block run setblock 5246 63 4907 nina_mc_mod:bay_park_paving[style=2,facing=north,color=original,lit=true] strict
execute if block 5246 64 4907 minecraft:air run setblock 5246 64 4907 nina_mc_mod:park_balance_beam[style=0,facing=east,color=original,lit=true] strict
data modify storage danny_market_park:details balance set value 1b
scoreboard players add #built bay_detail_setup 1
