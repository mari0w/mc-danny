execute unless data storage danny_shop_fitout:main_access {finished:1b} run function danny_shop_fitout:build_main_roads
execute unless data storage danny_shop_fitout:main_access {finished:1b} run function danny_shop_fitout:build_north_promenade
function danny_shop_fitout:build_north_forecourt
data modify storage danny_shop_fitout:main_access finished set value 1b
data modify storage danny_shop_fitout:main_access forecourt set value 1b
tellraw @a {"text":"湾北大道、西门车行路和商业街主步道已接通。","color":"green"}
function danny_shop_fitout:finish_main_access
