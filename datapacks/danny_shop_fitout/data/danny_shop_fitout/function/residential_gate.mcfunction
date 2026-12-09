# Run only alongside the planned, built-out residential street.
execute in minecraft:overworld unless block 5208 75 4856 nina_mc_mod:street_cottage_ridge[style=6] run return fail
execute in minecraft:overworld unless block 5208 75 4869 nina_mc_mod:street_cottage_ridge[style=7] run return fail
execute in minecraft:overworld unless block 5255 68 4863 nina_mc_mod:street_crosswalk[style=7] run return fail
execute in minecraft:overworld unless loaded 5202 69 4847 run return fail
execute in minecraft:overworld unless loaded 5259 69 4878 run return fail
execute in minecraft:overworld run function danny_shop_fitout:build_residential_gate
