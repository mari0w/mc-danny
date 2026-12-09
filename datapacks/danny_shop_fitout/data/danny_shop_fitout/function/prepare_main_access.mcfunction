data modify storage danny_shop_fitout:main_access installing set value 1b
scoreboard objectives add danny_main_access dummy
scoreboard players set #wait danny_main_access 40
execute store success storage danny_shop_fitout:main_access ticket_0 byte 1 run forceload add 5168 4816
execute store success storage danny_shop_fitout:main_access ticket_1 byte 1 run forceload add 5168 4832
execute store success storage danny_shop_fitout:main_access ticket_2 byte 1 run forceload add 5184 4816
execute store success storage danny_shop_fitout:main_access ticket_3 byte 1 run forceload add 5184 4832
execute store success storage danny_shop_fitout:main_access ticket_4 byte 1 run forceload add 5184 4848
execute store success storage danny_shop_fitout:main_access ticket_5 byte 1 run forceload add 5184 4864
execute store success storage danny_shop_fitout:main_access ticket_6 byte 1 run forceload add 5200 4816
execute store success storage danny_shop_fitout:main_access ticket_7 byte 1 run forceload add 5200 4832
execute store success storage danny_shop_fitout:main_access ticket_8 byte 1 run forceload add 5200 4848
execute store success storage danny_shop_fitout:main_access ticket_9 byte 1 run forceload add 5200 4864
execute store success storage danny_shop_fitout:main_access ticket_10 byte 1 run forceload add 5216 4816
execute store success storage danny_shop_fitout:main_access ticket_11 byte 1 run forceload add 5216 4832
execute store success storage danny_shop_fitout:main_access ticket_12 byte 1 run forceload add 5232 4816
execute store success storage danny_shop_fitout:main_access ticket_13 byte 1 run forceload add 5232 4832
execute store success storage danny_shop_fitout:main_access ticket_14 byte 1 run forceload add 5248 4816
execute store success storage danny_shop_fitout:main_access ticket_15 byte 1 run forceload add 5248 4832
execute store success storage danny_shop_fitout:main_access ticket_16 byte 1 run forceload add 5248 4848
execute store success storage danny_shop_fitout:main_access ticket_17 byte 1 run forceload add 5248 4864
execute store success storage danny_shop_fitout:main_access ticket_18 byte 1 run forceload add 5264 4816
execute store success storage danny_shop_fitout:main_access ticket_19 byte 1 run forceload add 5264 4832
execute store success storage danny_shop_fitout:main_access ticket_20 byte 1 run forceload add 5264 4848
execute store success storage danny_shop_fitout:main_access ticket_21 byte 1 run forceload add 5264 4864
execute store success storage danny_shop_fitout:main_access ticket_22 byte 1 run forceload add 5280 4816
execute store success storage danny_shop_fitout:main_access ticket_23 byte 1 run forceload add 5280 4832
schedule function danny_shop_fitout:await_main_access 10t replace
