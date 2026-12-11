execute in minecraft:overworld if loaded 5379 62 4842 run function danny_lantern_cavern:extinguish
execute if data storage danny_lantern_cavern:state {celebrating:1b} run schedule function danny_lantern_cavern:quiet 2s replace
