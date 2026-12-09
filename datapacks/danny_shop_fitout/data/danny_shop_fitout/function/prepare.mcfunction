# Claim only tickets this migration adds. Keep previous force-loads.
scoreboard objectives add danny_shop_fit dummy
scoreboard players set #wait danny_shop_fit 30
execute unless data storage danny_shop_fitout:migration {ticket_0:1b} store success storage danny_shop_fitout:migration ticket_0 byte 1 run forceload add 5264 4848
execute unless data storage danny_shop_fitout:migration {ticket_1:1b} store success storage danny_shop_fitout:migration ticket_1 byte 1 run forceload add 5264 4864
execute unless data storage danny_shop_fitout:migration {ticket_2:1b} store success storage danny_shop_fitout:migration ticket_2 byte 1 run forceload add 5264 4880
execute unless data storage danny_shop_fitout:migration {ticket_3:1b} store success storage danny_shop_fitout:migration ticket_3 byte 1 run forceload add 5264 4896
execute unless data storage danny_shop_fitout:migration {ticket_4:1b} store success storage danny_shop_fitout:migration ticket_4 byte 1 run forceload add 5264 4912
execute unless data storage danny_shop_fitout:migration {ticket_5:1b} store success storage danny_shop_fitout:migration ticket_5 byte 1 run forceload add 5280 4848
execute unless data storage danny_shop_fitout:migration {ticket_6:1b} store success storage danny_shop_fitout:migration ticket_6 byte 1 run forceload add 5280 4864
execute unless data storage danny_shop_fitout:migration {ticket_7:1b} store success storage danny_shop_fitout:migration ticket_7 byte 1 run forceload add 5280 4880
execute unless data storage danny_shop_fitout:migration {ticket_8:1b} store success storage danny_shop_fitout:migration ticket_8 byte 1 run forceload add 5296 4880
execute unless data storage danny_shop_fitout:migration {ticket_9:1b} store success storage danny_shop_fitout:migration ticket_9 byte 1 run forceload add 5296 4896
schedule function danny_shop_fitout:await_chunks 10t replace
