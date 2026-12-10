execute unless block 5234 71 4868 nina_mc_mod:christmas_wreath[color=original,facing=north,style=0] run return fail
execute unless block 5236 70 4868 minecraft:air run return fail
execute unless block 5234 71 4869 nina_mc_mod:street_cottage_wall run return fail
execute unless block 5236 69 4869 minecraft:spruce_door[facing=north,half=lower] run return fail
execute unless block 5236 70 4869 minecraft:spruce_door[facing=north,half=upper] run return fail
setblock 5236 70 4868 nina_mc_mod:christmas_wreath[color=original,facing=north,style=0] strict
setblock 5234 71 4868 minecraft:air strict
execute unless block 5236 70 4868 nina_mc_mod:christmas_wreath[color=original,facing=north,style=0] run return fail
execute unless block 5234 71 4868 minecraft:air run return fail
return 1
