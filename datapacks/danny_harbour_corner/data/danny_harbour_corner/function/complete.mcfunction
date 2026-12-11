data modify storage danny_harbour_corner:state complete set value 1b
data remove storage danny_harbour_corner:state conflict
tellraw @a {text:"海角广场的回填、铺装和夜间照明已完工。",color:"gold"}
