execute unless data storage buwanli_cinema:build {house_lighting:1b} run function buwanli_cinema:show/lighting/install
execute if block 5354 69 4878 minecraft:polished_blackstone_button[face=wall,facing=south,powered=true] unless data storage buwanli_cinema:house {button_down:1b} run function buwanli_cinema:show/pressed
execute if block 5358 74 4878 minecraft:polished_blackstone_button[face=wall,facing=north,powered=true] unless data storage buwanli_cinema:house {button_down:1b} run function buwanli_cinema:show/pressed
execute if block 5354 69 4878 minecraft:polished_blackstone_button[face=wall,facing=south,powered=false] if block 5358 74 4878 minecraft:polished_blackstone_button[face=wall,facing=north,powered=false] run data remove storage buwanli_cinema:house button_down
