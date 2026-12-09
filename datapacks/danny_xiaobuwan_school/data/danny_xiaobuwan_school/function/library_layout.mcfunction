execute unless dimension minecraft:overworld run return fail
execute if data storage danny_xiaobuwan_school:modern {library_done:1b} run return 0
execute unless loaded 5210 71 4800 run return fail
execute unless loaded 5217 73 4800 run return fail
execute unless block 5216 71 4800 minecraft:oxidized_copper_door[facing=east,half=lower] run return fail
execute unless block 5216 73 4800 minecraft:lime_concrete run return fail
execute unless block 5214 73 4802 minecraft:white_concrete run return fail
execute unless block 5210 71 4800 nina_mc_mod:street_layered_shelf[facing=south] run return fail
execute unless block 5211 71 4800 nina_mc_mod:street_layered_shelf[facing=south] run return fail
execute unless block 5212 71 4800 nina_mc_mod:street_layered_shelf[style=0,facing=south,color=original,lit=true] run return fail
execute if data block 5212 71 4800 Items[0] run return fail
execute unless block 5213 71 4800 nina_mc_mod:xiaobuwan_school_desk[style=0,facing=east,color=original,lit=true] run return fail
execute unless block 5214 71 4800 nina_mc_mod:xiaobuwan_school_chair[style=1,facing=west,color=original,lit=true] run return fail
execute unless block 5214 71 4799 minecraft:white_concrete run return fail
execute unless block 5217 73 4800 minecraft:air run return fail
execute unless block 5214 73 4803 minecraft:air run return fail
setblock 5212 71 4800 nina_mc_mod:xiaobuwan_school_chair[style=1,facing=east,color=sage,lit=true] strict
setblock 5213 71 4800 nina_mc_mod:xiaobuwan_school_desk[style=1,facing=east,color=cream,lit=true] strict
setblock 5214 71 4800 minecraft:air strict
setblock 5214 71 4799 minecraft:barrel[facing=south] strict
item replace block 5214 71 4799 container.0 with minecraft:writable_book 1
item replace block 5214 71 4799 container.1 with minecraft:paper 8
execute unless data block 5210 71 4800 Items[0] run data merge block 5210 71 4800 {Items:[{Slot:6b,id:"minecraft:written_book",count:1,components:{"minecraft:written_book_content":{title:{raw:"小布湾借阅指南"},author:"小布湾小学",pages:[{raw:"小布湾图书借阅室\n\n选好书后，到桌前登记书名。还书时请先登记，再把书放回空格。"}]}}},{Slot:7b,id:"minecraft:book",count:1},{Slot:8b,id:"minecraft:book",count:1}],Price6:"借阅指南",Price7:"校园阅读",Price8:"校园阅读"}
execute unless data block 5211 71 4800 Items[0] run data merge block 5211 71 4800 {Items:[{Slot:6b,id:"minecraft:written_book",count:1,components:{"minecraft:written_book_content":{title:{raw:"湾边自然笔记"},author:"小布湾小学",pages:[{raw:"湾边自然笔记\n\n沿着湾边走，同一棵树在晴天和雨后的样子有什么不同？画下叶子的形状，并记下观察日期。"}]}}},{Slot:7b,id:"minecraft:book",count:1}],Price6:"自然笔记",Price7:"自然阅读"}
setblock 5217 73 4800 nina_mc_mod:shop_wall_sign[style=0,facing=east,color=sage,lit=true] strict
data merge block 5217 73 4800 {shop_sign_text:{first:"图书借阅室",second:"借书 · 还书",filtered_first:"图书借阅室",filtered_second:"借书 · 还书",open:1b}}
setblock 5214 73 4803 nina_mc_mod:shop_wall_sign[style=0,facing=south,color=sage,lit=true] strict
data merge block 5214 73 4803 {shop_sign_text:{first:"图书借阅室 →",second:"入口在东侧",filtered_first:"图书借阅室 →",filtered_second:"入口在东侧",open:1b}}
data modify storage danny_xiaobuwan_school:modern library_done set value 1b
tellraw @a {text:"一楼图书借阅室已布置。",color:"green"}
