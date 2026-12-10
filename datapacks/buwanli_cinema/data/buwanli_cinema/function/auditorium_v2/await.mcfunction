execute if data storage buwanli_cinema:build {auditorium_v2:1b} run return 0
execute in minecraft:overworld if entity @a[x=5357,y=66,z=4875,distance=..70] if loaded 5343 64 4853 if loaded 5371 68 4880 run function buwanli_cinema:auditorium_v2/apply
execute unless data storage buwanli_cinema:build {auditorium_v2:1b} unless data storage buwanli_cinema:build {auditorium_conflict:1b} run schedule function buwanli_cinema:auditorium_v2/await 3s replace
