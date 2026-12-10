execute if data storage buwanli_cinema:build {plaza:1b} run return 0
execute in minecraft:overworld if data storage buwanli_cinema:build {auditorium_v2:1b} if entity @a[x=5339,y=65,z=4884,distance=..60] if loaded 5310 64 4853 if loaded 5342 64 4887 if loaded 5312 64 4887 if loaded 5341 64 4853 run function buwanli_cinema:plaza/apply
execute unless data storage buwanli_cinema:build {plaza:1b} unless data storage buwanli_cinema:build {plaza_conflict:1b} run schedule function buwanli_cinema:plaza/await 3s replace
