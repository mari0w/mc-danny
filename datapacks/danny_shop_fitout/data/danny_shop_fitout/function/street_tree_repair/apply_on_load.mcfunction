function danny_shop_fitout:street_tree_repair_apply
data modify storage danny_shop_fitout:street_tree_repair load_attempted set value 1b
tellraw @a[x=5230,y=69,z=4863,distance=..56] [{text:"布湾里树木修复回执（1 代表成功）：",color:"green"},{nbt:"apply",storage:"danny_shop_fitout:street_tree_repair"}]
