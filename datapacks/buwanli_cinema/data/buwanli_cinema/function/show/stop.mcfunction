data remove storage buwanli_cinema:house playing
execute positioned 5358.0 72.5 4854.027 run kill @e[type=minecraft:item_display,tag=bay_bridge_feature_frame,distance=..2]
function buwanli_cinema:show/lighting/on
execute if block 5357 74 4876 nina_mc_mod:cinema_projector run setblock 5357 74 4876 nina_mc_mod:cinema_projector[facing=north,lit=false] strict
