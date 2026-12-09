data modify storage danny_shop_fitout:roofs installing set value 1b
scoreboard objectives add danny_shop_roof dummy
scoreboard players set #wait danny_shop_roof 40
execute store success storage danny_shop_fitout:roofs t0 byte 1 run forceload add 5264 4848
execute store success storage danny_shop_fitout:roofs t1 byte 1 run forceload add 5264 4864
execute store success storage danny_shop_fitout:roofs t2 byte 1 run forceload add 5264 4880
execute store success storage danny_shop_fitout:roofs t3 byte 1 run forceload add 5264 4896
execute store success storage danny_shop_fitout:roofs t4 byte 1 run forceload add 5264 4912
execute store success storage danny_shop_fitout:roofs t5 byte 1 run forceload add 5280 4848
execute store success storage danny_shop_fitout:roofs t6 byte 1 run forceload add 5280 4864
execute store success storage danny_shop_fitout:roofs t7 byte 1 run forceload add 5280 4880
execute store success storage danny_shop_fitout:roofs t8 byte 1 run forceload add 5280 4896
execute store success storage danny_shop_fitout:roofs t9 byte 1 run forceload add 5296 4848
execute store success storage danny_shop_fitout:roofs t10 byte 1 run forceload add 5296 4864
execute store success storage danny_shop_fitout:roofs t11 byte 1 run forceload add 5296 4880
execute store success storage danny_shop_fitout:roofs t12 byte 1 run forceload add 5296 4896
schedule function danny_shop_fitout:await_roofs 10t replace
