# Apply this fitout only to the associated residential layout with every work chunk available.
execute in minecraft:overworld unless block 5208 75 4856 nina_mc_mod:street_cottage_ridge[style=6] run return fail
execute in minecraft:overworld unless block 5208 75 4869 nina_mc_mod:street_cottage_ridge[style=7] run return fail
execute in minecraft:overworld unless block 5255 68 4863 nina_mc_mod:street_crosswalk[style=7] run return fail
execute in minecraft:overworld if block 5202 69 4865 nina_mc_mod:estate_driveway_gate[part=0] run return run function danny_shop_fitout:east_link
execute in minecraft:overworld if loaded 5184 69 4832 if loaded 5184 69 4848 if loaded 5184 69 4864 if loaded 5200 69 4832 if loaded 5200 69 4848 if loaded 5200 69 4864 if loaded 5216 69 4832 if loaded 5216 69 4848 if loaded 5216 69 4864 if loaded 5232 69 4832 if loaded 5232 69 4848 if loaded 5232 69 4864 if loaded 5248 69 4832 if loaded 5248 69 4848 if loaded 5248 69 4864 if loaded 5264 69 4832 if loaded 5264 69 4848 if loaded 5264 69 4864 run function danny_shop_fitout:build_residential_gate
execute in minecraft:overworld run function danny_shop_fitout:east_link
