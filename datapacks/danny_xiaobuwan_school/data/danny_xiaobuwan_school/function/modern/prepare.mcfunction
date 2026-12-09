data modify storage danny_xiaobuwan_school:modern active set value 1b
scoreboard objectives add campus_modern dummy
scoreboard players set #wait campus_modern 40
execute store success storage danny_xiaobuwan_school:modern t0 byte 1 run forceload add 5200 4784
execute store success storage danny_xiaobuwan_school:modern t1 byte 1 run forceload add 5200 4800
execute store success storage danny_xiaobuwan_school:modern t2 byte 1 run forceload add 5216 4784
execute store success storage danny_xiaobuwan_school:modern t3 byte 1 run forceload add 5216 4800
execute store success storage danny_xiaobuwan_school:modern t4 byte 1 run forceload add 5232 4784
execute store success storage danny_xiaobuwan_school:modern t5 byte 1 run forceload add 5232 4800
execute store success storage danny_xiaobuwan_school:modern t6 byte 1 run forceload add 5248 4784
execute store success storage danny_xiaobuwan_school:modern t7 byte 1 run forceload add 5248 4800
execute store success storage danny_xiaobuwan_school:modern t8 byte 1 run forceload add 5264 4784
execute store success storage danny_xiaobuwan_school:modern t9 byte 1 run forceload add 5264 4800
schedule function danny_xiaobuwan_school:modern/await 10t replace
