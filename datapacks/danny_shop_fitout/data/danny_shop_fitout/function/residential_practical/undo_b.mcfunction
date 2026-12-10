execute unless block 5222 69 4852 nina_mc_mod:dining_table[color=original,facing=south,style=4,length_edge=single,width_edge=single] run return fail
execute unless block 5223 69 4852 nina_mc_mod:dining_stool[color=sage,facing=west,style=6] run return fail
execute unless block 5222 69 4853 nina_mc_mod:dining_stool[color=sage,facing=north,style=6] run return fail
execute unless block 5223 69 4853 minecraft:air run return fail
execute unless block 5224 69 4853 minecraft:air run return fail
execute unless block 5226 70 4855 minecraft:air run return fail
execute unless block 5226 70 4856 nina_mc_mod:street_timber_window[color=original,facing=south,lit=true,style=2] run return fail
setblock 5222 69 4852 minecraft:air strict
setblock 5223 69 4852 minecraft:air strict
setblock 5222 69 4853 nina_mc_mod:dining_stool[color=sage,facing=east,style=6] strict
setblock 5223 69 4853 nina_mc_mod:dining_table[color=original,facing=south,length_edge=start,style=4,width_edge=start] strict
setblock 5224 69 4853 nina_mc_mod:dining_stool[color=sage,facing=west,style=6] strict
setblock 5226 70 4855 minecraft:white_stained_glass_pane[east=true,north=false,south=false,waterlogged=false,west=true] strict
setblock 5226 70 4856 nina_mc_mod:street_cottage_window[color=original,facing=south,lit=true,style=1] strict
execute unless block 5222 69 4852 minecraft:air run return fail
execute unless block 5223 69 4852 minecraft:air run return fail
execute unless block 5222 69 4853 nina_mc_mod:dining_stool[color=sage,facing=east,style=6] run return fail
execute unless block 5223 69 4853 nina_mc_mod:dining_table[color=original,facing=south,length_edge=start,style=4,width_edge=start] run return fail
execute unless block 5224 69 4853 nina_mc_mod:dining_stool[color=sage,facing=west,style=6] run return fail
execute unless block 5226 70 4855 minecraft:white_stained_glass_pane[east=true,north=false,south=false,waterlogged=false,west=true] run return fail
execute unless block 5226 70 4856 nina_mc_mod:street_cottage_window[color=original,facing=south,lit=true,style=1] run return fail
return 1
