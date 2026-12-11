data modify storage danny_cavern_finish:state complete set value 1b
data remove storage danny_cavern_finish:state conflict
tellraw @a {text:"矿灯岩馆的精装改造已完工。",color:"gold"}
