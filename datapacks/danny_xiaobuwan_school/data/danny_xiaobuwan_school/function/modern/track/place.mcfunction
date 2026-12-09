execute store success score #track campus_modern run place template danny_xiaobuwan_school:sports_ground 5245 73 4788
execute unless score #track campus_modern matches 1 run return 0
execute unless block 5246 73 4800 nina_mc_mod:xiaobuwan_track_lane[facing=south,style=10,color=original,lit=true] run return 0
execute unless block 5253 73 4800 nina_mc_mod:xiaobuwan_football_markings[facing=north,style=11,color=original,lit=true] run return 0
execute unless block 5261 73 4797 nina_mc_mod:xiaobuwan_basketball_key[facing=south,style=8,color=original,lit=true] run return 0
data modify storage danny_xiaobuwan_school:modern track_done set value 1b
tellraw @a {"text":"小布湾小学跑道和球场标线已更新。","color":"green"}
function danny_xiaobuwan_school:modern/play/check
