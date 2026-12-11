execute if data storage danny_harbour_corner:state {complete:1b} run return 0
execute in minecraft:overworld if loaded 5376 64 4832 if loaded 5376 64 4848 if loaded 5376 64 4864 if loaded 5392 64 4832 if loaded 5392 64 4848 if loaded 5392 64 4864 if loaded 5408 64 4848 if loaded 5408 64 4864 run function danny_harbour_corner:apply
execute unless data storage danny_harbour_corner:state {complete:1b} unless data storage danny_harbour_corner:state {conflict:1b} run schedule function danny_harbour_corner:wait 2s replace
