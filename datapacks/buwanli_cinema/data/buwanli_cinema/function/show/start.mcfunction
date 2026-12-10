data modify storage buwanli_cinema:house playing set value 1b
execute positioned 5358.0 72.5 4854.027 run kill @e[type=minecraft:item_display,tag=bay_bridge_feature_frame,distance=..2]
summon minecraft:item_display 5358.0 72.5 4854.027 {Tags:["bay_bridge_feature_frame"],billboard:"fixed",Rotation:[0f,0f],item_display:"none",item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"nina_mc_mod:cinema_film_still"}},brightness:{block:15,sky:15},transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[15.96f,8.9775f,1f],right_rotation:[0f,0f,0f,1f]}}
execute if block 5347 66 4856 nina_mc_mod:cinema_house_sconce run setblock 5347 66 4856 nina_mc_mod:cinema_house_sconce[facing=east,lit=false] strict
execute if block 5347 66 4860 nina_mc_mod:cinema_house_sconce run setblock 5347 66 4860 nina_mc_mod:cinema_house_sconce[facing=east,lit=false] strict
execute if block 5347 67 4864 nina_mc_mod:cinema_house_sconce run setblock 5347 67 4864 nina_mc_mod:cinema_house_sconce[facing=east,lit=false] strict
execute if block 5347 68 4868 nina_mc_mod:cinema_house_sconce run setblock 5347 68 4868 nina_mc_mod:cinema_house_sconce[facing=east,lit=false] strict
execute if block 5347 69 4872 nina_mc_mod:cinema_house_sconce run setblock 5347 69 4872 nina_mc_mod:cinema_house_sconce[facing=east,lit=false] strict
execute if block 5367 66 4856 nina_mc_mod:cinema_house_sconce run setblock 5367 66 4856 nina_mc_mod:cinema_house_sconce[facing=west,lit=false] strict
execute if block 5367 66 4860 nina_mc_mod:cinema_house_sconce run setblock 5367 66 4860 nina_mc_mod:cinema_house_sconce[facing=west,lit=false] strict
execute if block 5367 67 4864 nina_mc_mod:cinema_house_sconce run setblock 5367 67 4864 nina_mc_mod:cinema_house_sconce[facing=west,lit=false] strict
execute if block 5367 68 4868 nina_mc_mod:cinema_house_sconce run setblock 5367 68 4868 nina_mc_mod:cinema_house_sconce[facing=west,lit=false] strict
execute if block 5367 69 4872 nina_mc_mod:cinema_house_sconce run setblock 5367 69 4872 nina_mc_mod:cinema_house_sconce[facing=west,lit=false] strict
execute if block 5348 66 4856 minecraft:light run setblock 5348 66 4856 minecraft:light[level=0,waterlogged=false] strict
execute if block 5348 66 4860 minecraft:light run setblock 5348 66 4860 minecraft:light[level=0,waterlogged=false] strict
execute if block 5348 67 4864 minecraft:light run setblock 5348 67 4864 minecraft:light[level=0,waterlogged=false] strict
execute if block 5348 68 4868 minecraft:light run setblock 5348 68 4868 minecraft:light[level=0,waterlogged=false] strict
execute if block 5348 69 4872 minecraft:light run setblock 5348 69 4872 minecraft:light[level=0,waterlogged=false] strict
execute if block 5366 66 4856 minecraft:light run setblock 5366 66 4856 minecraft:light[level=0,waterlogged=false] strict
execute if block 5366 66 4860 minecraft:light run setblock 5366 66 4860 minecraft:light[level=0,waterlogged=false] strict
execute if block 5366 67 4864 minecraft:light run setblock 5366 67 4864 minecraft:light[level=0,waterlogged=false] strict
execute if block 5366 68 4868 minecraft:light run setblock 5366 68 4868 minecraft:light[level=0,waterlogged=false] strict
execute if block 5366 69 4872 minecraft:light run setblock 5366 69 4872 minecraft:light[level=0,waterlogged=false] strict
execute if block 5357 74 4876 nina_mc_mod:cinema_projector run setblock 5357 74 4876 nina_mc_mod:cinema_projector[facing=north,lit=true] strict
