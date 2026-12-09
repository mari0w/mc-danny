execute if data storage danny_xiaobuwan_school:modern {classroom_boards_done:1b} run return 0
execute unless loaded 5218 71 4795 run return fail
execute unless loaded 5237 80 4794 run return fail
execute unless block 5220 72 4790 nina_mc_mod:xiaobuwan_school_chalkboard[facing=south,style=0] run return run tellraw @a {text:"教室黑板 5220 72 4790 与布局不符，已保留现场。",color:"yellow"}
execute unless block 5221 72 4790 nina_mc_mod:xiaobuwan_school_chalkboard[facing=south,style=1] run return run tellraw @a {text:"教室黑板 5221 72 4790 与布局不符，已保留现场。",color:"yellow"}
execute unless block 5222 72 4790 nina_mc_mod:xiaobuwan_school_chalkboard[facing=south,style=0] run return run tellraw @a {text:"教室黑板 5222 72 4790 与布局不符，已保留现场。",color:"yellow"}
execute unless block 5227 72 4790 nina_mc_mod:xiaobuwan_school_chalkboard[facing=south,style=0] run return run tellraw @a {text:"教室黑板 5227 72 4790 与布局不符，已保留现场。",color:"yellow"}
execute unless block 5228 72 4790 nina_mc_mod:xiaobuwan_school_chalkboard[facing=south,style=1] run return run tellraw @a {text:"教室黑板 5228 72 4790 与布局不符，已保留现场。",color:"yellow"}
execute unless block 5229 72 4790 nina_mc_mod:xiaobuwan_school_chalkboard[facing=south,style=0] run return run tellraw @a {text:"教室黑板 5229 72 4790 与布局不符，已保留现场。",color:"yellow"}
execute unless block 5234 72 4790 nina_mc_mod:xiaobuwan_school_chalkboard[facing=south,style=0] run return run tellraw @a {text:"教室黑板 5234 72 4790 与布局不符，已保留现场。",color:"yellow"}
execute unless block 5235 72 4790 nina_mc_mod:xiaobuwan_school_chalkboard[facing=south,style=1] run return run tellraw @a {text:"教室黑板 5235 72 4790 与布局不符，已保留现场。",color:"yellow"}
execute unless block 5236 72 4790 nina_mc_mod:xiaobuwan_school_chalkboard[facing=south,style=0] run return run tellraw @a {text:"教室黑板 5236 72 4790 与布局不符，已保留现场。",color:"yellow"}
execute unless block 5220 76 4790 nina_mc_mod:xiaobuwan_school_chalkboard[facing=south,style=0] run return run tellraw @a {text:"教室黑板 5220 76 4790 与布局不符，已保留现场。",color:"yellow"}
execute unless block 5221 76 4790 nina_mc_mod:xiaobuwan_school_chalkboard[facing=south,style=1] run return run tellraw @a {text:"教室黑板 5221 76 4790 与布局不符，已保留现场。",color:"yellow"}
execute unless block 5222 76 4790 nina_mc_mod:xiaobuwan_school_chalkboard[facing=south,style=0] run return run tellraw @a {text:"教室黑板 5222 76 4790 与布局不符，已保留现场。",color:"yellow"}
execute unless block 5227 76 4790 nina_mc_mod:xiaobuwan_school_chalkboard[facing=south,style=0] run return run tellraw @a {text:"教室黑板 5227 76 4790 与布局不符，已保留现场。",color:"yellow"}
execute unless block 5228 76 4790 nina_mc_mod:xiaobuwan_school_chalkboard[facing=south,style=1] run return run tellraw @a {text:"教室黑板 5228 76 4790 与布局不符，已保留现场。",color:"yellow"}
execute unless block 5229 76 4790 nina_mc_mod:xiaobuwan_school_chalkboard[facing=south,style=0] run return run tellraw @a {text:"教室黑板 5229 76 4790 与布局不符，已保留现场。",color:"yellow"}
execute unless block 5234 76 4790 nina_mc_mod:xiaobuwan_school_chalkboard[facing=south,style=0] run return run tellraw @a {text:"教室黑板 5234 76 4790 与布局不符，已保留现场。",color:"yellow"}
execute unless block 5235 76 4790 nina_mc_mod:xiaobuwan_school_chalkboard[facing=south,style=1] run return run tellraw @a {text:"教室黑板 5235 76 4790 与布局不符，已保留现场。",color:"yellow"}
execute unless block 5236 76 4790 nina_mc_mod:xiaobuwan_school_chalkboard[facing=south,style=0] run return run tellraw @a {text:"教室黑板 5236 76 4790 与布局不符，已保留现场。",color:"yellow"}
execute unless data block 5221 72 4790 shop_sign_text run data merge block 5221 72 4790 {shop_sign_text:{"first":"语文课","second":"朗读课文，找出关键词","filtered_first":"语文课","filtered_second":"朗读课文，找出关键词",open:1b}}
execute unless data block 5228 72 4790 shop_sign_text run data merge block 5228 72 4790 {shop_sign_text:{"first":"数学课","second":"认识分数，练习简单加法","filtered_first":"数学课","filtered_second":"认识分数，练习简单加法",open:1b}}
execute unless data block 5235 72 4790 shop_sign_text run data merge block 5235 72 4790 {shop_sign_text:{"first":"科学课","second":"观察叶片，记录颜色和形状","filtered_first":"科学课","filtered_second":"观察叶片，记录颜色和形状",open:1b}}
execute unless data block 5221 76 4790 shop_sign_text run data merge block 5221 76 4790 {shop_sign_text:{"first":"阅读课","second":"用一句话概括这一段","filtered_first":"阅读课","filtered_second":"用一句话概括这一段",open:1b}}
execute unless data block 5228 76 4790 shop_sign_text run data merge block 5228 76 4790 {shop_sign_text:{"first":"英语课","second":"Today: weather and seasons","filtered_first":"英语课","filtered_second":"Today: weather and seasons",open:1b}}
execute unless data block 5235 76 4790 shop_sign_text run data merge block 5235 76 4790 {shop_sign_text:{"first":"美术课","second":"用冷暖色画一张风景","filtered_first":"美术课","filtered_second":"用冷暖色画一张风景",open:1b}}
execute if data block 5221 72 4790 shop_sign_text if data block 5228 72 4790 shop_sign_text if data block 5235 72 4790 shop_sign_text if data block 5221 76 4790 shop_sign_text if data block 5228 76 4790 shop_sign_text if data block 5235 76 4790 shop_sign_text run data modify storage danny_xiaobuwan_school:modern classroom_boards_done set value 1b
execute unless data storage danny_xiaobuwan_school:modern {classroom_boards_done:1b} run return run tellraw @a {text:"请更新到包含可编辑校园黑板的 Nina，再执行教室更新。",color:"yellow"}
tellraw @a {text:"六间普通教室的板书已就绪。",color:"green"}
