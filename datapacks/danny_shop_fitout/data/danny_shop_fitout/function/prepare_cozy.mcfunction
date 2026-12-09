data modify storage danny_shop_fitout:cozy installing set value 1b
scoreboard objectives add danny_cozy dummy
scoreboard players set #wait danny_cozy 40
execute store success storage danny_shop_fitout:cozy t0 byte 1 run forceload add 5264 4848
execute store success storage danny_shop_fitout:cozy t1 byte 1 run forceload add 5264 4864
execute store success storage danny_shop_fitout:cozy t2 byte 1 run forceload add 5264 4880
execute store success storage danny_shop_fitout:cozy t3 byte 1 run forceload add 5264 4896
execute store success storage danny_shop_fitout:cozy t4 byte 1 run forceload add 5264 4912
execute store success storage danny_shop_fitout:cozy t5 byte 1 run forceload add 5280 4848
execute store success storage danny_shop_fitout:cozy t6 byte 1 run forceload add 5280 4864
execute store success storage danny_shop_fitout:cozy t7 byte 1 run forceload add 5280 4880
execute store success storage danny_shop_fitout:cozy t8 byte 1 run forceload add 5280 4896
execute store success storage danny_shop_fitout:cozy t9 byte 1 run forceload add 5296 4880
execute store success storage danny_shop_fitout:cozy t10 byte 1 run forceload add 5296 4896
schedule function danny_shop_fitout:await_cozy 10t replace
