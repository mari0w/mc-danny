execute unless data storage buwanli_cinema:build {auditorium_v2:1b} run return 0
execute in minecraft:overworld if entity @a[x=5357,y=66,z=4875,distance=..70] if loaded 5354 69 4878 run function buwanli_cinema:show/check
schedule function buwanli_cinema:show/poll 2t replace
