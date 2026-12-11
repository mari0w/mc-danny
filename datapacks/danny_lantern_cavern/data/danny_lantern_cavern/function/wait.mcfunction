execute if data storage danny_lantern_cavern:state {complete:1b} run return 0
execute in minecraft:overworld if loaded 5328 55 4848 if loaded 5344 55 4832 if loaded 5344 55 4848 if loaded 5360 55 4832 if loaded 5360 55 4848 if loaded 5376 55 4832 if loaded 5376 55 4848 run function danny_lantern_cavern:apply
execute unless data storage danny_lantern_cavern:state {complete:1b} unless data storage danny_lantern_cavern:state {conflict:1b} run schedule function danny_lantern_cavern:wait 2s replace
