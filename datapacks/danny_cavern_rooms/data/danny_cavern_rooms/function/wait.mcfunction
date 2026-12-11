execute if data storage danny_cavern_rooms:state {complete:1b} run return 0
execute in minecraft:overworld if loaded 5328 55 4848 if loaded 5344 55 4832 if loaded 5344 55 4848 if loaded 5360 55 4816 if loaded 5360 55 4832 if loaded 5360 55 4848 if loaded 5360 55 4864 if loaded 5376 55 4848 if loaded 5376 55 4864 run function danny_cavern_rooms:apply
execute unless data storage danny_cavern_rooms:state {complete:1b} unless data storage danny_cavern_rooms:state {conflict:1b} run schedule function danny_cavern_rooms:wait 2s replace
