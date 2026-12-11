execute if data storage danny_pages_tales_storefront:state {complete:1b} run return 0
execute in minecraft:overworld if loaded 5252 69 4837 run function danny_pages_tales_storefront:apply
execute unless data storage danny_pages_tales_storefront:state {complete:1b} unless data storage danny_pages_tales_storefront:state {conflict:1b} run schedule function danny_pages_tales_storefront:wait 2s replace
