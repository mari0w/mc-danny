data modify storage danny_cavern_rooms:state complete set value 1b
data remove storage danny_cavern_rooms:state conflict
tellraw @a {text:"矿灯岩馆的四间地下房间已完工。",color:"gold"}
