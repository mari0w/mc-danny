execute if data storage buwanli_cinema:build {facade_v3:1b} run return 0
execute in minecraft:overworld if entity @a[x=5357,y=65,z=4884,distance=..90] if loaded 5342 64 4851 if loaded 5372 64 4887 run function buwanli_cinema:facade/apply
execute unless data storage buwanli_cinema:build {facade_v3:1b} unless data storage buwanli_cinema:build {facade_conflict:1b} run schedule function buwanli_cinema:facade/await 3s replace
