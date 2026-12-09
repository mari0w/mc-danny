execute if data storage danny_xiaobuwan_school:modern {gate_rooms_done:1b} run return 0
execute unless loaded 5212 71 4806 run return fail
execute unless loaded 5238 69 4812 run return fail
execute unless block 5237 70 4811 minecraft:yellow_concrete unless block 5237 70 4811 minecraft:light_blue_stained_glass run return run tellraw @a {text:"校门房间点位 5237 70 4811 有调整，请核对现场。",color:"yellow"}
execute unless block 5237 71 4811 minecraft:yellow_concrete unless block 5237 71 4811 minecraft:light_blue_stained_glass run return run tellraw @a {text:"校门房间点位 5237 71 4811 有调整，请核对现场。",color:"yellow"}
execute unless block 5239 69 4811 minecraft:air unless block 5239 69 4811 nina_mc_mod:xiaobuwan_school_desk[style=1,facing=west,color=cream,lit=true] run return run tellraw @a {text:"校门房间点位 5239 69 4811 有调整，请核对现场。",color:"yellow"}
execute unless block 5240 69 4811 minecraft:air unless block 5240 69 4811 nina_mc_mod:xiaobuwan_school_chair[style=1,facing=west,color=charcoal,lit=true] run return run tellraw @a {text:"校门房间点位 5240 69 4811 有调整，请核对现场。",color:"yellow"}
execute unless block 5240 69 4810 minecraft:white_concrete unless block 5240 69 4810 minecraft:barrel[facing=south,open=false] run return run tellraw @a {text:"校门房间点位 5240 69 4810 有调整，请核对现场。",color:"yellow"}
execute unless block 5236 71 4812 minecraft:air unless block 5236 71 4812 nina_mc_mod:shop_wall_sign[style=0,facing=west,color=mist_blue,lit=true] run return run tellraw @a {text:"校门房间点位 5236 71 4812 有调整，请核对现场。",color:"yellow"}
execute unless block 5239 71 4814 minecraft:air unless block 5239 71 4814 nina_mc_mod:shop_wall_sign[style=0,facing=south,color=mist_blue,lit=true] run return run tellraw @a {text:"校门房间点位 5239 71 4814 有调整，请核对现场。",color:"yellow"}
execute unless block 5210 71 4806 nina_mc_mod:shop_checkout_counter unless block 5210 71 4806 minecraft:barrel[facing=east,open=false] run return run tellraw @a {text:"校门房间点位 5210 71 4806 有调整，请核对现场。",color:"yellow"}
execute unless block 5211 71 4806 nina_mc_mod:shop_checkout_counter unless block 5211 71 4806 minecraft:air run return run tellraw @a {text:"校门房间点位 5211 71 4806 有调整，请核对现场。",color:"yellow"}
execute unless block 5212 71 4806 nina_mc_mod:shop_checkout_counter unless block 5212 71 4806 nina_mc_mod:shop_checkout_counter[style=0,facing=east,color=cream,lit=true] run return run tellraw @a {text:"校门房间点位 5212 71 4806 有调整，请核对现场。",color:"yellow"}
execute unless block 5210 71 4807 minecraft:air unless block 5210 71 4807 nina_mc_mod:street_bakery_interior[style=2,facing=east,color=walnut,lit=true] run return run tellraw @a {text:"校门房间点位 5210 71 4807 有调整，请核对现场。",color:"yellow"}
execute unless block 5212 72 4806 minecraft:air unless block 5212 72 4806 nina_mc_mod:street_bakery_accessories[style=1,facing=east,color=original,lit=true] run return run tellraw @a {text:"校门房间点位 5212 72 4806 有调整，请核对现场。",color:"yellow"}
execute unless block 5213 71 4807 nina_mc_mod:xiaobuwan_school_desk unless block 5213 71 4807 minecraft:air run return run tellraw @a {text:"校门房间点位 5213 71 4807 有调整，请核对现场。",color:"yellow"}
execute unless block 5214 71 4807 nina_mc_mod:xiaobuwan_school_chair unless block 5214 71 4807 minecraft:air run return run tellraw @a {text:"校门房间点位 5214 71 4807 有调整，请核对现场。",color:"yellow"}
execute unless block 5217 73 4806 minecraft:air unless block 5217 73 4806 nina_mc_mod:shop_wall_sign[style=0,facing=east,color=sand,lit=true] run return run tellraw @a {text:"校门房间点位 5217 73 4806 有调整，请核对现场。",color:"yellow"}
execute unless block 5213 73 4809 minecraft:air unless block 5213 73 4809 nina_mc_mod:shop_wall_sign[style=0,facing=south,color=sand,lit=true] run return run tellraw @a {text:"校门房间点位 5213 73 4809 有调整，请核对现场。",color:"yellow"}
setblock 5237 70 4811 minecraft:light_blue_stained_glass strict
setblock 5237 71 4811 minecraft:light_blue_stained_glass strict
setblock 5239 69 4811 nina_mc_mod:xiaobuwan_school_desk[style=1,facing=west,color=cream,lit=true] strict
setblock 5240 69 4811 nina_mc_mod:xiaobuwan_school_chair[style=1,facing=west,color=charcoal,lit=true] strict
setblock 5240 69 4810 minecraft:barrel[facing=south,open=false] strict
setblock 5236 71 4812 nina_mc_mod:shop_wall_sign[style=0,facing=west,color=mist_blue,lit=true] strict
setblock 5239 71 4814 nina_mc_mod:shop_wall_sign[style=0,facing=south,color=mist_blue,lit=true] strict
setblock 5210 71 4806 minecraft:barrel[facing=east,open=false] strict
setblock 5211 71 4806 minecraft:air strict
setblock 5212 71 4806 nina_mc_mod:shop_checkout_counter[style=0,facing=east,color=cream,lit=true] strict
setblock 5210 71 4807 nina_mc_mod:street_bakery_interior[style=2,facing=east,color=walnut,lit=true] strict
setblock 5212 72 4806 nina_mc_mod:street_bakery_accessories[style=1,facing=east,color=original,lit=true] strict
setblock 5213 71 4807 minecraft:air strict
setblock 5214 71 4807 minecraft:air strict
setblock 5217 73 4806 nina_mc_mod:shop_wall_sign[style=0,facing=east,color=sand,lit=true] strict
setblock 5213 73 4809 nina_mc_mod:shop_wall_sign[style=0,facing=south,color=sand,lit=true] strict
execute unless data block 5236 71 4812 shop_sign_text run data merge block 5236 71 4812 {shop_sign_text:{"first":"门卫值班室","second":"访客登记","filtered_first":"门卫值班室","filtered_second":"访客登记",open:1b}}
execute unless data block 5239 71 4814 shop_sign_text run data merge block 5239 71 4814 {shop_sign_text:{"first":"门卫值班室","second":"入口在校内侧","filtered_first":"门卫值班室","filtered_second":"入口在校内侧",open:1b}}
execute if data block 5235 69 4814 {shop_sign_text:{first:"小布湾小学",second:"教学楼  ·  操场"}} run data merge block 5235 69 4814 {shop_sign_text:{"first":"访客登记 →","second":"请到门卫值班室","filtered_first":"访客登记 →","filtered_second":"请到门卫值班室",open:1b}}
execute unless data block 5217 73 4806 shop_sign_text run data merge block 5217 73 4806 {shop_sign_text:{"first":"食堂取餐点","second":"从这里进出","filtered_first":"食堂取餐点","filtered_second":"从这里进出",open:1b}}
execute unless data block 5213 73 4809 shop_sign_text run data merge block 5213 73 4809 {shop_sign_text:{"first":"食堂取餐点","second":"入口在东侧","filtered_first":"食堂取餐点","filtered_second":"入口在东侧",open:1b}}
execute unless data block 5240 69 4810 Items[{Slot:0b}] run item replace block 5240 69 4810 container.0 with minecraft:writable_book 1
execute unless data block 5240 69 4810 Items[{Slot:1b}] run item replace block 5240 69 4810 container.1 with minecraft:paper 12
execute unless data block 5210 71 4806 Items[{Slot:0b}] run item replace block 5210 71 4806 container.0 with minecraft:bread 8
execute unless data block 5210 71 4806 Items[{Slot:1b}] run item replace block 5210 71 4806 container.1 with minecraft:apple 8
data modify storage danny_xiaobuwan_school:modern gate_rooms_done set value 1b
tellraw @a {text:"门卫值班室和食堂取餐点已布置。",color:"green"}
