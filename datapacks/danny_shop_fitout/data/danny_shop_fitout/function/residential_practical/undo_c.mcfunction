execute unless block 5238 69 4853 nina_mc_mod:dining_table[color=original,facing=south,style=4,length_edge=single,width_edge=single] run return fail
execute unless block 5239 69 4853 nina_mc_mod:dining_stool[color=mist_blue,facing=west,style=6] run return fail
execute unless block 5238 69 4854 nina_mc_mod:dining_stool[color=mist_blue,facing=north,style=6] run return fail
execute unless block 5239 69 4854 minecraft:air run return fail
execute unless block 5240 69 4854 minecraft:air run return fail
execute unless block 5242 70 4856 minecraft:air run return fail
execute unless block 5242 70 4857 nina_mc_mod:street_timber_window[color=original,facing=south,lit=true,style=2] run return fail
setblock 5238 69 4853 minecraft:air strict
setblock 5239 69 4853 minecraft:air strict
setblock 5238 69 4854 nina_mc_mod:dining_stool[color=mist_blue,facing=east,style=6] strict
setblock 5239 69 4854 nina_mc_mod:dining_table[color=original,facing=south,length_edge=start,style=4,width_edge=start] strict
setblock 5240 69 4854 nina_mc_mod:dining_stool[color=mist_blue,facing=west,style=6] strict
setblock 5242 70 4856 minecraft:white_stained_glass_pane[east=true,north=false,south=false,waterlogged=false,west=true] strict
setblock 5242 70 4857 nina_mc_mod:street_cottage_window[color=original,facing=south,lit=true,style=1] strict
execute unless block 5238 69 4853 minecraft:air run return fail
execute unless block 5239 69 4853 minecraft:air run return fail
execute unless block 5238 69 4854 nina_mc_mod:dining_stool[color=mist_blue,facing=east,style=6] run return fail
execute unless block 5239 69 4854 nina_mc_mod:dining_table[color=original,facing=south,length_edge=start,style=4,width_edge=start] run return fail
execute unless block 5240 69 4854 nina_mc_mod:dining_stool[color=mist_blue,facing=west,style=6] run return fail
execute unless block 5242 70 4856 minecraft:white_stained_glass_pane[east=true,north=false,south=false,waterlogged=false,west=true] run return fail
execute unless block 5242 70 4857 nina_mc_mod:street_cottage_window[color=original,facing=south,lit=true,style=1] run return fail
return 1
