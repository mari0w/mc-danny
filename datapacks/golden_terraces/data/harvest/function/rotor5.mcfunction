schedule function harvest:rotor6 20t replace
execute in minecraft:overworld as @e[type=minecraft:item_display,tag=golden_mill_sails,limit=1] at @s if entity @a[distance=..145] run data merge entity @s {start_interpolation:0,interpolation_duration:20,transformation:{left_rotation:[0f,0f,0.8763067f,0.4817537f]}}
