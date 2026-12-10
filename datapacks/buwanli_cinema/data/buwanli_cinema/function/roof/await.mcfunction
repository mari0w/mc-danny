execute if data storage buwanli_cinema:build {roof_bright:1b} run return 0
execute in minecraft:overworld if data storage buwanli_cinema:build {facade_details:1b,auditorium_v2:1b} if entity @a[x=5357,y=68,z=4871,distance=..75] if loaded 5342 79 4851 if loaded 5372 79 4851 if loaded 5342 72 4887 if loaded 5372 72 4887 run function buwanli_cinema:roof/apply
execute unless data storage buwanli_cinema:build {roof_bright:1b} unless data storage buwanli_cinema:build {roof_conflict:1b} run schedule function buwanli_cinema:roof/await 3s replace
