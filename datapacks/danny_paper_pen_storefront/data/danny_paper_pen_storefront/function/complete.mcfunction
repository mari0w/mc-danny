data modify storage danny_paper_pen_storefront:state complete set value 1b
data remove storage danny_paper_pen_storefront:state conflict
tellraw @a {text:"文具店的开放式入口和橱窗已完工。",color:"gold"}
