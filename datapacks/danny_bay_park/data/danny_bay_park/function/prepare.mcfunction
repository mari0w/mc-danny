data modify storage danny_bay_park:install active set value 1b
scoreboard objectives add bay_park_setup dummy
scoreboard players set #timer bay_park_setup 40
execute store success storage danny_bay_park:install t0 byte 1 run forceload add 5328 4848
execute store success storage danny_bay_park:install t1 byte 1 run forceload add 5328 4864
execute store success storage danny_bay_park:install t2 byte 1 run forceload add 5328 4880
execute store success storage danny_bay_park:install t3 byte 1 run forceload add 5344 4848
execute store success storage danny_bay_park:install t4 byte 1 run forceload add 5344 4864
execute store success storage danny_bay_park:install t5 byte 1 run forceload add 5344 4880
execute store success storage danny_bay_park:install t6 byte 1 run forceload add 5360 4848
execute store success storage danny_bay_park:install t7 byte 1 run forceload add 5360 4864
execute store success storage danny_bay_park:install t8 byte 1 run forceload add 5360 4880
execute store success storage danny_bay_park:install t9 byte 1 run forceload add 5376 4848
execute store success storage danny_bay_park:install t10 byte 1 run forceload add 5376 4864
execute store success storage danny_bay_park:install t11 byte 1 run forceload add 5376 4880
schedule function danny_bay_park:await 10t replace
