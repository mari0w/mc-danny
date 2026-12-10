function danny_shop_fitout:ground_safety_apply
data modify storage danny_shop_fitout:ground_safety load_attempted set value 1b
tellraw @a[x=5257,y=66,z=4877,distance=..105] [{text:"布湾里、步行街和公园施工回执（1 代表成功）：",color:"green"},{nbt:"apply",storage:"danny_shop_fitout:ground_safety"}]
