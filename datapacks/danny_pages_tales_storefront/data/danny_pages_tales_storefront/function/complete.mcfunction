data modify storage danny_pages_tales_storefront:state complete set value 1b
data remove storage danny_pages_tales_storefront:state conflict
tellraw @a {text:"书店的开放式入口和橱窗已完工。",color:"gold"}
