execute if data storage buwanli_cinema:build {facade_details:1b} run return 0
execute in minecraft:overworld if entity @a[x=5357,y=65,z=4884,distance=..80] if loaded 5342 64 4851 if loaded 5372 64 4887 run function buwanli_cinema:details/apply
execute unless data storage buwanli_cinema:build {facade_details:1b} unless data storage buwanli_cinema:build {details_conflict:1b} run schedule function buwanli_cinema:details/await 3s replace
