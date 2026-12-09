execute store success score #play campus_modern run place template danny_xiaobuwan_school:basketball_ground 5258 73 4792
execute unless score #play campus_modern matches 1 run return 0
execute unless block 5261 73 4797 nina_mc_mod:xiaobuwan_basketball_wing[facing=south,style=13,color=original,lit=true] run return 0
summon nina_mc_mod:campus_basketball 5264.72 74.04 4796.45 {Item:{id:"nina_mc_mod:campus_basketball",count:1},Age:-32768s,PickupDelay:32767s}
summon nina_mc_mod:campus_basketball 5264.72 74.04 4797.55 {Item:{id:"nina_mc_mod:campus_basketball",count:1},Age:-32768s,PickupDelay:32767s}
summon nina_mc_mod:campus_basketball 5264.72 74.04 4798.65 {Item:{id:"nina_mc_mod:campus_basketball",count:1},Age:-32768s,PickupDelay:32767s}
summon nina_mc_mod:campus_football 5253.50 74.04 4800.50 {Item:{id:"nina_mc_mod:campus_football",count:1},Age:-32768s,PickupDelay:32767s}
summon nina_mc_mod:campus_football 5250.26 74.04 4802.45 {Item:{id:"nina_mc_mod:campus_football",count:1},Age:-32768s,PickupDelay:32767s}
data modify storage danny_xiaobuwan_school:modern play_done set value 1b
tellraw @a {"text":"篮球半场和球具已更新。","color":"green"}
