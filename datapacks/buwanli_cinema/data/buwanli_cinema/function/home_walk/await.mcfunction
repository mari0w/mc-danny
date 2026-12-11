execute if data storage buwanli_cinema:build {home_walk:1b} run return 0
execute in minecraft:overworld if entity @a[x=5389,y=64,z=4944,distance=..85] if loaded 5376 64 4928 if loaded 5376 64 4944 if loaded 5392 64 4944 run function buwanli_cinema:home_walk/apply
execute unless data storage buwanli_cinema:build {home_walk:1b} unless data storage buwanli_cinema:build {home_walk_conflict:1b} run schedule function buwanli_cinema:home_walk/await 3s replace
