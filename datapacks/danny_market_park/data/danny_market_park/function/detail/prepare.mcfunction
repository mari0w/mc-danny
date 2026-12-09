data modify storage danny_market_park:details active set value 1b
scoreboard objectives add bay_detail_setup dummy
scoreboard players set #wait bay_detail_setup 40
execute store success storage danny_market_park:details t0 byte 1 run forceload add 5232 4880
execute store success storage danny_market_park:details t1 byte 1 run forceload add 5232 4896
execute store success storage danny_market_park:details t2 byte 1 run forceload add 5248 4880
execute store success storage danny_market_park:details t3 byte 1 run forceload add 5248 4896
schedule function danny_market_park:detail/await 10t replace
