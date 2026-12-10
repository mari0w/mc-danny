execute unless block 5250 69 4873 minecraft:air run return fail
execute unless block 5251 69 4873 minecraft:air run return fail
execute unless block 5250 69 4872 nina_mc_mod:dining_stool[color=sage,facing=east,style=6] run return fail
execute unless block 5251 69 4872 nina_mc_mod:dining_table[color=original,facing=north,length_edge=start,style=4,width_edge=start] run return fail
execute unless block 5252 69 4872 nina_mc_mod:dining_stool[color=sage,facing=west,style=6] run return fail
setblock 5250 69 4873 nina_mc_mod:dining_table[color=original,facing=north,style=4,length_edge=single,width_edge=single] strict
setblock 5251 69 4873 nina_mc_mod:dining_stool[color=sage,facing=west,style=6] strict
setblock 5250 69 4872 nina_mc_mod:dining_stool[color=sage,facing=south,style=6] strict
setblock 5251 69 4872 minecraft:air strict
setblock 5252 69 4872 minecraft:air strict
execute unless block 5250 69 4873 nina_mc_mod:dining_table[color=original,facing=north,style=4,length_edge=single,width_edge=single] run return fail
execute unless block 5251 69 4873 nina_mc_mod:dining_stool[color=sage,facing=west,style=6] run return fail
execute unless block 5250 69 4872 nina_mc_mod:dining_stool[color=sage,facing=south,style=6] run return fail
execute unless block 5251 69 4872 minecraft:air run return fail
execute unless block 5252 69 4872 minecraft:air run return fail
return 1
