data modify storage danny_lantern_cavern:state complete set value 1b
data remove storage danny_lantern_cavern:state conflict
tellraw @a {text:"矿灯岩馆与四条地下游线已完工。",color:"gold"}
