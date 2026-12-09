execute unless dimension minecraft:overworld run return fail
function danny_shop_fitout:residential_interiors/a
execute unless data storage danny_shop_fitout:residential_interiors {a:1b} run tellraw @a {text:"布湾里 A 栋的原布局有变动或区块尚未载入，已跳过该栋。",color:"yellow"}
function danny_shop_fitout:residential_interiors/b
execute unless data storage danny_shop_fitout:residential_interiors {wide_b:1b} run tellraw @a {text:"布湾里 B 栋的原布局有变动或区块尚未载入，已跳过该栋。",color:"yellow"}
function danny_shop_fitout:residential_interiors/c
execute unless data storage danny_shop_fitout:residential_interiors {wide_c:1b} run tellraw @a {text:"布湾里 C 栋的原布局有变动或区块尚未载入，已跳过该栋。",color:"yellow"}
function danny_shop_fitout:residential_interiors/d
execute unless data storage danny_shop_fitout:residential_interiors {wide_d:1b} run tellraw @a {text:"布湾里 D 栋的原布局有变动或区块尚未载入，已跳过该栋。",color:"yellow"}
function danny_shop_fitout:residential_interiors/e
execute unless data storage danny_shop_fitout:residential_interiors {e:1b} run tellraw @a {text:"布湾里 E 栋的原布局有变动或区块尚未载入，已跳过该栋。",color:"yellow"}
function danny_shop_fitout:residential_interiors/f
execute unless data storage danny_shop_fitout:residential_interiors {wide_f:1b} run tellraw @a {text:"布湾里 F 栋的原布局有变动或区块尚未载入，已跳过该栋。",color:"yellow"}
function danny_shop_fitout:residential_interiors/g
execute unless data storage danny_shop_fitout:residential_interiors {wide_g:1b} run tellraw @a {text:"布湾里 G 栋的原布局有变动或区块尚未载入，已跳过该栋。",color:"yellow"}
function danny_shop_fitout:residential_interiors/h
execute unless data storage danny_shop_fitout:residential_interiors {wide_h:1b} run tellraw @a {text:"布湾里 H 栋的原布局有变动或区块尚未载入，已跳过该栋。",color:"yellow"}
tellraw @a {text:"布湾里住宅内装施工检查完成。",color:"green"}
