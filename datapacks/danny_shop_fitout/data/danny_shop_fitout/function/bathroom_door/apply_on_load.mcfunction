function danny_shop_fitout:bathroom_door_apply
data modify storage danny_shop_fitout:bathroom_door load_attempted set value 1b
tellraw @a[x=5230,y=69,z=4863,distance=..56] [{text:"布湾里卫生间门修复回执（1 代表已补齐）：",color:"green"},{nbt:"apply",storage:"danny_shop_fitout:bathroom_door"}]
