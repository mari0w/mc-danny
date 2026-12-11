execute if data storage danny_cavern_halls:state {complete:1b} run return 0
execute in minecraft:overworld if loaded 5344 55 4832 if loaded 5344 55 4848 if loaded 5360 55 4832 if loaded 5360 55 4848 if loaded 5376 55 4848 run function danny_cavern_halls:apply
execute unless data storage danny_cavern_halls:state {complete:1b} unless data storage danny_cavern_halls:state {conflict:1b} run schedule function danny_cavern_halls:wait 2s replace
