execute unless block 5207 69 4873 nina_mc_mod:dining_stool[color=sage,facing=east,style=6] run return fail
execute unless block 5208 69 4873 nina_mc_mod:dining_table[color=original,facing=north,length_edge=start,style=4,width_edge=start] run return fail
execute unless block 5207 69 4872 minecraft:air run return fail
execute unless block 5207 70 4873 minecraft:air run return fail
execute unless block 5208 70 4873 nina_mc_mod:ceiling_lamp[color=cream,facing=north,lit=true,style=0] run return fail
execute unless block 5210 72 4869 nina_mc_mod:street_cottage_window[color=original,facing=north,lit=true,style=1] run return fail
execute unless block 5210 73 4869 nina_mc_mod:street_cottage_wall run return fail
setblock 5207 69 4873 nina_mc_mod:dining_table[color=original,facing=north,style=4,length_edge=single,width_edge=single] strict
setblock 5208 69 4873 minecraft:air strict
setblock 5207 69 4872 nina_mc_mod:dining_stool[color=sage,facing=south,style=6] strict
setblock 5207 70 4873 nina_mc_mod:ceiling_lamp[color=cream,facing=north,lit=true,style=0] strict
setblock 5208 70 4873 minecraft:air strict
setblock 5210 72 4869 nina_mc_mod:street_cottage_wall[color=original,facing=north,lit=true,style=0] strict
setblock 5210 73 4869 nina_mc_mod:street_timber_window[color=original,facing=north,lit=true,style=2] strict
execute unless block 5207 69 4873 nina_mc_mod:dining_table[color=original,facing=north,style=4,length_edge=single,width_edge=single] run return fail
execute unless block 5208 69 4873 minecraft:air run return fail
execute unless block 5207 69 4872 nina_mc_mod:dining_stool[color=sage,facing=south,style=6] run return fail
execute unless block 5207 70 4873 nina_mc_mod:ceiling_lamp[color=cream,facing=north,lit=true,style=0] run return fail
execute unless block 5208 70 4873 minecraft:air run return fail
execute unless block 5210 72 4869 nina_mc_mod:street_cottage_wall[color=original,facing=north,lit=true,style=0] run return fail
execute unless block 5210 73 4869 nina_mc_mod:street_timber_window[color=original,facing=north,lit=true,style=2] run return fail
return 1
