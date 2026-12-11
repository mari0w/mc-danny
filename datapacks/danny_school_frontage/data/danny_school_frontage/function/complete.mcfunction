data modify storage danny_school_frontage:state complete set value 1b
data remove storage danny_school_frontage:state conflict
tellraw @a {text:"校门对面的街区已完工。",color:"gold"}
