function danny_shop_fitout:residential_practical_apply
data modify storage danny_shop_fitout:residential_practical load_attempted set value 1b
tellraw @a[x=5230,y=69,z=4863,distance=..56] [{text:"布湾里住宅施工回执（1 代表已调整）：",color:"green"},{nbt:"apply",storage:"danny_shop_fitout:residential_practical"}]
