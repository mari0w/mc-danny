execute if data storage danny_paper_pen_storefront:state {complete:1b} run return 0
execute in minecraft:overworld if loaded 5240 69 4837 run function danny_paper_pen_storefront:apply
execute unless data storage danny_paper_pen_storefront:state {complete:1b} unless data storage danny_paper_pen_storefront:state {conflict:1b} run schedule function danny_paper_pen_storefront:wait 2s replace
