execute unless block 5243 68 4859 minecraft:moss_block run return fail
execute unless block 5245 68 4858 minecraft:grass_block run return fail
execute unless block 5245 69 4858 minecraft:air run return fail
execute unless block 5243 69 4859 nina_mc_mod:street_cottage_flowerbed[color=original,facing=south,lit=true,style=0] run return fail
execute unless block 5243 73 4858 minecraft:air run return fail
setblock 5245 69 4858 nina_mc_mod:street_cottage_flowerbed[color=original,facing=south,lit=true,style=0] strict
setblock 5243 69 4859 nina_mc_mod:street_tree_pit[color=original,facing=north,lit=true,style=0] strict
setblock 5243 73 4858 minecraft:oak_leaves[distance=7,persistent=true,waterlogged=false] strict
execute unless block 5245 69 4858 nina_mc_mod:street_cottage_flowerbed[color=original,facing=south,lit=true,style=0] run return fail
execute unless block 5243 69 4859 nina_mc_mod:street_tree_pit[color=original,facing=north,lit=true,style=0] run return fail
execute unless block 5243 73 4858 minecraft:oak_leaves[distance=7,persistent=true,waterlogged=false] run return fail
return 1
