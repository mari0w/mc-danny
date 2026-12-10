execute if data storage buwanli_cinema:build {completed:1b} run return 0
execute in minecraft:overworld if entity @a[x=5360,y=65,z=4884,distance=..90] if loaded 5346 63 4851 if loaded 5380 63 4851 if loaded 5346 63 4887 if loaded 5380 63 4887 run function buwanli_cinema:apply
execute unless data storage buwanli_cinema:build {completed:1b} unless data storage buwanli_cinema:build {site_conflict:1b} run schedule function buwanli_cinema:await_site 3s replace
