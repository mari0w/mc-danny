data modify storage danny_market_park:install active set value 1b
scoreboard objectives add market_park_setup dummy
scoreboard players set #timer market_park_setup 40
execute store success storage danny_market_park:install t0 byte 1 run forceload add 5216 4880
execute store success storage danny_market_park:install t1 byte 1 run forceload add 5216 4896
execute store success storage danny_market_park:install t2 byte 1 run forceload add 5232 4880
execute store success storage danny_market_park:install t3 byte 1 run forceload add 5232 4896
execute store success storage danny_market_park:install t4 byte 1 run forceload add 5248 4880
execute store success storage danny_market_park:install t5 byte 1 run forceload add 5248 4896
execute store success storage danny_market_park:install t6 byte 1 run forceload add 5264 4880
execute store success storage danny_market_park:install t7 byte 1 run forceload add 5264 4896
schedule function danny_market_park:await 10t replace
