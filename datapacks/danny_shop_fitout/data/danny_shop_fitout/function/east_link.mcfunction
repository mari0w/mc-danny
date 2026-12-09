
# Allow installation on the matching modern estate. Load the main-street corner first.
execute in minecraft:overworld unless block 5259 69 4864 nina_mc_mod:estate_pedestrian_gate[part=0] run return fail
execute in minecraft:overworld unless loaded 5260 69 4865 run return fail
execute in minecraft:overworld unless loaded 5276 64 4870 run return fail
execute in minecraft:overworld unless block 5277 63 4870 nina_mc_mod:street_town_paving run return fail
execute in minecraft:overworld if block 5275 63 4870 nina_mc_mod:street_town_paving[facing=east,style=4,color=original,lit=true] if block 5275 64 4869 nina_mc_mod:estate_nameplate run return fail
execute in minecraft:overworld run function danny_shop_fitout:build_east_link
