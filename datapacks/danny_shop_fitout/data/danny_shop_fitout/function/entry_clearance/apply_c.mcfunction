execute unless block 5240 70 4858 nina_mc_mod:christmas_wreath[color=original,facing=south,style=0] run return fail
execute unless block 5238 71 4858 minecraft:air run return fail
execute unless block 5238 71 4857 nina_mc_mod:street_cottage_wall run return fail
execute unless block 5240 69 4857 minecraft:spruce_door[facing=south,half=lower] run return fail
execute unless block 5240 70 4857 minecraft:spruce_door[facing=south,half=upper] run return fail
setblock 5238 71 4858 nina_mc_mod:christmas_wreath[color=original,facing=south,style=0] strict
setblock 5240 70 4858 minecraft:air strict
execute unless block 5238 71 4858 nina_mc_mod:christmas_wreath[color=original,facing=south,style=0] run return fail
execute unless block 5240 70 4858 minecraft:air run return fail
return 1
