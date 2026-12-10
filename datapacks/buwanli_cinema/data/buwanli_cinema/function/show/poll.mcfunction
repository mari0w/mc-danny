execute unless data storage buwanli_cinema:build {auditorium_v2:1b} run return 0
execute in minecraft:overworld if entity @a[x=5357,y=66,z=4875,distance=..70] if loaded 5352 76 4856 if loaded 5363 76 4856 if loaded 5342 68 4875 if loaded 5343 71 4854 if loaded 5354 69 4878 if loaded 5366 69 4872 run function buwanli_cinema:show/check
schedule function buwanli_cinema:show/poll 2t replace
