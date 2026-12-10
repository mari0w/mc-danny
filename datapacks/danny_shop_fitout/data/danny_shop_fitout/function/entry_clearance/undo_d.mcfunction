execute unless block 5249 71 4857 nina_mc_mod:christmas_wreath[color=original,facing=south,style=1] run return fail
execute unless block 5251 70 4857 minecraft:air run return fail
execute unless block 5249 71 4856 nina_mc_mod:street_cottage_wall run return fail
execute unless block 5251 69 4856 minecraft:spruce_door[facing=south,half=lower] run return fail
execute unless block 5251 70 4856 minecraft:spruce_door[facing=south,half=upper] run return fail
setblock 5251 70 4857 nina_mc_mod:christmas_wreath[color=original,facing=south,style=1] strict
setblock 5249 71 4857 minecraft:air strict
execute unless block 5251 70 4857 nina_mc_mod:christmas_wreath[color=original,facing=south,style=1] run return fail
execute unless block 5249 71 4857 minecraft:air run return fail
return 1
