data modify storage danny_shop_fitout:identity installing set value 1b
scoreboard objectives add danny_identity dummy
scoreboard players set #wait danny_identity 40
execute store success storage danny_shop_fitout:identity t0 byte 1 run forceload add 5264 4848
execute store success storage danny_shop_fitout:identity t1 byte 1 run forceload add 5264 4864
execute store success storage danny_shop_fitout:identity t2 byte 1 run forceload add 5264 4880
execute store success storage danny_shop_fitout:identity t3 byte 1 run forceload add 5264 4896
execute store success storage danny_shop_fitout:identity t4 byte 1 run forceload add 5264 4912
execute store success storage danny_shop_fitout:identity t5 byte 1 run forceload add 5280 4848
execute store success storage danny_shop_fitout:identity t6 byte 1 run forceload add 5280 4864
execute store success storage danny_shop_fitout:identity t7 byte 1 run forceload add 5280 4880
execute store success storage danny_shop_fitout:identity t8 byte 1 run forceload add 5296 4880
schedule function danny_shop_fitout:await_identity 10t replace
