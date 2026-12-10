execute unless block 5234 69 4873 nina_mc_mod:dining_table[color=original,facing=north,style=4,length_edge=single,width_edge=single] run return fail
execute unless block 5235 69 4873 nina_mc_mod:dining_stool[color=sand,facing=west,style=6] run return fail
execute unless block 5234 69 4872 nina_mc_mod:dining_stool[color=sand,facing=south,style=6] run return fail
execute unless block 5235 69 4872 minecraft:air run return fail
execute unless block 5236 69 4872 minecraft:air run return fail
execute unless block 5238 70 4870 minecraft:air run return fail
execute unless block 5238 70 4869 nina_mc_mod:street_timber_window[color=original,facing=north,lit=true,style=2] run return fail
setblock 5234 69 4873 minecraft:air strict
setblock 5235 69 4873 minecraft:air strict
setblock 5234 69 4872 nina_mc_mod:dining_stool[color=sand,facing=east,style=6] strict
setblock 5235 69 4872 nina_mc_mod:dining_table[color=original,facing=north,length_edge=start,style=4,width_edge=start] strict
setblock 5236 69 4872 nina_mc_mod:dining_stool[color=sand,facing=west,style=6] strict
setblock 5238 70 4870 minecraft:white_stained_glass_pane[east=true,north=false,south=false,waterlogged=false,west=true] strict
setblock 5238 70 4869 nina_mc_mod:street_cottage_window[color=original,facing=north,lit=true,style=1] strict
execute unless block 5234 69 4873 minecraft:air run return fail
execute unless block 5235 69 4873 minecraft:air run return fail
execute unless block 5234 69 4872 nina_mc_mod:dining_stool[color=sand,facing=east,style=6] run return fail
execute unless block 5235 69 4872 nina_mc_mod:dining_table[color=original,facing=north,length_edge=start,style=4,width_edge=start] run return fail
execute unless block 5236 69 4872 nina_mc_mod:dining_stool[color=sand,facing=west,style=6] run return fail
execute unless block 5238 70 4870 minecraft:white_stained_glass_pane[east=true,north=false,south=false,waterlogged=false,west=true] run return fail
execute unless block 5238 70 4869 nina_mc_mod:street_cottage_window[color=original,facing=north,lit=true,style=1] run return fail
return 1
