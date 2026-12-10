function danny_shop_fitout:entry_clearance_apply
data modify storage danny_shop_fitout:entry_clearance load_attempted set value 1b
tellraw @a[x=5230,y=69,z=4863,distance=..56] [{text:"布湾里门口花环调整回执（1 代表已移到侧墙）：",color:"green"},{nbt:"apply",storage:"danny_shop_fitout:entry_clearance"}]
