data modify storage danny_xiaobuwan_school:build active set value 1b
scoreboard objectives add school_install dummy
scoreboard players set #wait school_install 50
execute store success storage danny_xiaobuwan_school:build t0 byte 1 run forceload add 5200 4784
execute store success storage danny_xiaobuwan_school:build t1 byte 1 run forceload add 5200 4800
execute store success storage danny_xiaobuwan_school:build t2 byte 1 run forceload add 5200 4816
execute store success storage danny_xiaobuwan_school:build t3 byte 1 run forceload add 5216 4784
execute store success storage danny_xiaobuwan_school:build t4 byte 1 run forceload add 5216 4800
execute store success storage danny_xiaobuwan_school:build t5 byte 1 run forceload add 5216 4816
execute store success storage danny_xiaobuwan_school:build t6 byte 1 run forceload add 5216 4832
execute store success storage danny_xiaobuwan_school:build t7 byte 1 run forceload add 5216 4848
execute store success storage danny_xiaobuwan_school:build t8 byte 1 run forceload add 5232 4784
execute store success storage danny_xiaobuwan_school:build t9 byte 1 run forceload add 5232 4800
execute store success storage danny_xiaobuwan_school:build t10 byte 1 run forceload add 5232 4816
execute store success storage danny_xiaobuwan_school:build t11 byte 1 run forceload add 5232 4832
execute store success storage danny_xiaobuwan_school:build t12 byte 1 run forceload add 5248 4784
execute store success storage danny_xiaobuwan_school:build t13 byte 1 run forceload add 5248 4800
execute store success storage danny_xiaobuwan_school:build t14 byte 1 run forceload add 5264 4784
execute store success storage danny_xiaobuwan_school:build t15 byte 1 run forceload add 5264 4800
schedule function danny_xiaobuwan_school:await 10t replace
