execute unless block 5209 72 4850 nina_mc_mod:dining_stool[color=sand,facing=east,style=4] run return fail
execute unless block 5210 72 4851 minecraft:air run return fail
execute unless block 5210 72 4850 nina_mc_mod:study_desk[color=original,facing=west,lit=false,style=0,wing=false] run return fail
execute if data block 5210 72 4850 Items[0] run return fail
setblock 5209 72 4850 minecraft:air strict
setblock 5210 72 4851 nina_mc_mod:dining_stool[color=sand,facing=north,style=4] strict
setblock 5210 72 4850 nina_mc_mod:study_desk[color=original,facing=south,lit=false,style=0,wing=false] strict
execute unless block 5209 72 4850 minecraft:air run return fail
execute unless block 5210 72 4851 nina_mc_mod:dining_stool[color=sand,facing=north,style=4] run return fail
execute unless block 5210 72 4850 nina_mc_mod:study_desk[color=original,facing=south,lit=false,style=0,wing=false] run return fail
return 1
