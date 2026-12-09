scoreboard players set #match danny_shop_fit 1
execute unless block 5268 64 4872 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5268 64 4899 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5268 64 4900 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5269 64 4855 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5269 64 4857 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5269 64 4865 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5269 64 4880 nina_mc_mod:street_pets_interior[color=walnut,lit=true,facing=south,style=3] run scoreboard players set #match danny_shop_fit 0
execute unless block 5269 64 4883 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5269 64 4892 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5269 64 4894 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5269 64 4900 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5269 64 4901 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5269 64 4902 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5269 64 4915 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5269 64 4916 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5269 65 4857 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5269 65 4900 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5270 64 4857 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5270 64 4867 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5270 64 4875 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5270 64 4880 nina_mc_mod:street_pets_interior[color=walnut,lit=true,facing=south,style=2] run scoreboard players set #match danny_shop_fit 0
execute unless block 5270 64 4885 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5270 64 4894 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5270 64 4902 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5270 64 4907 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5270 64 4915 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5270 64 4918 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5270 65 4875 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5270 65 4902 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5270 65 4907 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5271 64 4857 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5271 64 4866 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5271 64 4867 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5271 64 4875 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5271 64 4885 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5271 64 4894 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5271 64 4910 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5271 65 4867 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5271 65 4885 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5271 65 4894 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5272 64 4891 nina_mc_mod:street_bakery_interior[color=walnut,lit=true,facing=south,style=0] run scoreboard players set #match danny_shop_fit 0
execute unless block 5272 64 4907 nina_mc_mod:street_dessert_interior[color=cream,lit=true,facing=south,style=0] run scoreboard players set #match danny_shop_fit 0
execute unless block 5272 64 4915 nina_mc_mod:street_tea_interior[color=cream,lit=true,facing=south,style=0] run scoreboard players set #match danny_shop_fit 0
execute unless block 5272 65 4910 nina_mc_mod:street_dessert_accessories[color=original,lit=true,facing=east,style=1] run scoreboard players set #match danny_shop_fit 0
execute unless block 5272 65 4915 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5273 64 4854 nina_mc_mod:street_showcase[color=walnut,lit=true,facing=east,style=0] run scoreboard players set #match danny_shop_fit 0
data modify storage danny_shop_fitout:migration before set value [{Slot:0b,id:"minecraft:book",count:1},{Slot:1b,id:"minecraft:paper",count:1},{Slot:2b,id:"minecraft:writable_book",count:1}]
execute store success score #different danny_shop_fit run data modify storage danny_shop_fitout:migration before set from block 5273 64 4854 Items
execute if score #different danny_shop_fit matches 1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4854 Price0 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4854 Price1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4854 Price2 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4854 Price3 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4854 Price4 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4854 Price5 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4854 Price6 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4854 Price7 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4854 Price8 run scoreboard players set #match danny_shop_fit 0
execute unless block 5273 64 4857 nina_mc_mod:street_layered_shelf[color=walnut,lit=true,facing=east,style=1] run scoreboard players set #match danny_shop_fit 0
data modify storage danny_shop_fitout:migration before set value [{Slot:0b,id:"minecraft:paper",count:1},{Slot:1b,id:"minecraft:writable_book",count:1},{Slot:2b,id:"minecraft:book",count:1}]
execute store success score #different danny_shop_fit run data modify storage danny_shop_fitout:migration before set from block 5273 64 4857 Items
execute if score #different danny_shop_fit matches 1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4857 Price0 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4857 Price1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4857 Price2 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4857 Price3 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4857 Price4 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4857 Price5 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4857 Price6 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4857 Price7 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4857 Price8 run scoreboard players set #match danny_shop_fit 0
execute unless block 5273 64 4862 nina_mc_mod:street_showcase[color=cream,lit=true,facing=east,style=0] run scoreboard players set #match danny_shop_fit 0
data modify storage danny_shop_fitout:migration before set value [{Slot:0b,id:"minecraft:snowball",count:1},{Slot:1b,id:"minecraft:clock",count:1},{Slot:2b,id:"minecraft:amethyst_shard",count:1}]
execute store success score #different danny_shop_fit run data modify storage danny_shop_fitout:migration before set from block 5273 64 4862 Items
execute if score #different danny_shop_fit matches 1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4862 Price0 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4862 Price1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4862 Price2 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4862 Price3 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4862 Price4 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4862 Price5 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4862 Price6 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4862 Price7 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4862 Price8 run scoreboard players set #match danny_shop_fit 0
execute unless block 5273 64 4867 nina_mc_mod:street_layered_shelf[color=cream,lit=true,facing=east,style=0] run scoreboard players set #match danny_shop_fit 0
data modify storage danny_shop_fitout:migration before set value [{Slot:0b,id:"minecraft:clock",count:1},{Slot:1b,id:"minecraft:amethyst_shard",count:1},{Slot:2b,id:"minecraft:snowball",count:1}]
execute store success score #different danny_shop_fit run data modify storage danny_shop_fitout:migration before set from block 5273 64 4867 Items
execute if score #different danny_shop_fit matches 1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4867 Price0 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4867 Price1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4867 Price2 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4867 Price3 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4867 Price4 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4867 Price5 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4867 Price6 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4867 Price7 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4867 Price8 run scoreboard players set #match danny_shop_fit 0
execute unless block 5273 64 4872 nina_mc_mod:street_showcase[color=charcoal,lit=true,facing=east,style=0] run scoreboard players set #match danny_shop_fit 0
data modify storage danny_shop_fitout:migration before set value [{Slot:0b,id:"minecraft:leather_boots",count:1},{Slot:1b,id:"minecraft:leather_helmet",count:1},{Slot:2b,id:"minecraft:white_wool",count:1}]
execute store success score #different danny_shop_fit run data modify storage danny_shop_fitout:migration before set from block 5273 64 4872 Items
execute if score #different danny_shop_fit matches 1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4872 Price0 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4872 Price1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4872 Price2 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4872 Price3 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4872 Price4 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4872 Price5 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4872 Price6 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4872 Price7 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4872 Price8 run scoreboard players set #match danny_shop_fit 0
execute unless block 5273 64 4875 nina_mc_mod:street_layered_shelf[color=charcoal,lit=true,facing=east,style=0] run scoreboard players set #match danny_shop_fit 0
data modify storage danny_shop_fitout:migration before set value [{Slot:0b,id:"minecraft:leather_helmet",count:1},{Slot:1b,id:"minecraft:white_wool",count:1},{Slot:2b,id:"minecraft:leather_boots",count:1}]
execute store success score #different danny_shop_fit run data modify storage danny_shop_fitout:migration before set from block 5273 64 4875 Items
execute if score #different danny_shop_fit matches 1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4875 Price0 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4875 Price1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4875 Price2 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4875 Price3 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4875 Price4 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4875 Price5 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4875 Price6 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4875 Price7 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4875 Price8 run scoreboard players set #match danny_shop_fit 0
execute unless block 5273 64 4880 nina_mc_mod:street_showcase[color=walnut,lit=true,facing=east,style=0] run scoreboard players set #match danny_shop_fit 0
data modify storage danny_shop_fitout:migration before set value [{Slot:0b,id:"minecraft:lead",count:1},{Slot:1b,id:"minecraft:bone",count:1},{Slot:2b,id:"minecraft:rabbit_hide",count:1}]
execute store success score #different danny_shop_fit run data modify storage danny_shop_fitout:migration before set from block 5273 64 4880 Items
execute if score #different danny_shop_fit matches 1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4880 Price0 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4880 Price1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4880 Price2 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4880 Price3 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4880 Price4 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4880 Price5 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4880 Price6 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4880 Price7 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4880 Price8 run scoreboard players set #match danny_shop_fit 0
execute unless block 5273 64 4885 nina_mc_mod:street_layered_shelf[color=walnut,lit=true,facing=east,style=1] run scoreboard players set #match danny_shop_fit 0
data modify storage danny_shop_fitout:migration before set value [{Slot:0b,id:"minecraft:bone",count:1},{Slot:1b,id:"minecraft:rabbit_hide",count:1},{Slot:2b,id:"minecraft:lead",count:1}]
execute store success score #different danny_shop_fit run data modify storage danny_shop_fitout:migration before set from block 5273 64 4885 Items
execute if score #different danny_shop_fit matches 1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4885 Price0 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4885 Price1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4885 Price2 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4885 Price3 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4885 Price4 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4885 Price5 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4885 Price6 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4885 Price7 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4885 Price8 run scoreboard players set #match danny_shop_fit 0
execute unless block 5273 64 4891 nina_mc_mod:street_showcase[color=walnut,lit=true,facing=east,style=0] run scoreboard players set #match danny_shop_fit 0
data modify storage danny_shop_fitout:migration before set value [{Slot:0b,id:"minecraft:bread",count:1},{Slot:1b,id:"minecraft:cookie",count:1},{Slot:2b,id:"minecraft:pumpkin_pie",count:1}]
execute store success score #different danny_shop_fit run data modify storage danny_shop_fitout:migration before set from block 5273 64 4891 Items
execute if score #different danny_shop_fit matches 1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4891 Price0 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4891 Price1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4891 Price2 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4891 Price3 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4891 Price4 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4891 Price5 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4891 Price6 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4891 Price7 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4891 Price8 run scoreboard players set #match danny_shop_fit 0
execute unless block 5273 64 4894 nina_mc_mod:street_layered_shelf[color=walnut,lit=true,facing=east,style=0] run scoreboard players set #match danny_shop_fit 0
data modify storage danny_shop_fitout:migration before set value [{Slot:0b,id:"minecraft:cookie",count:1},{Slot:1b,id:"minecraft:pumpkin_pie",count:1},{Slot:2b,id:"minecraft:bread",count:1}]
execute store success score #different danny_shop_fit run data modify storage danny_shop_fitout:migration before set from block 5273 64 4894 Items
execute if score #different danny_shop_fit matches 1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4894 Price0 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4894 Price1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4894 Price2 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4894 Price3 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4894 Price4 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4894 Price5 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4894 Price6 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4894 Price7 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4894 Price8 run scoreboard players set #match danny_shop_fit 0
execute unless block 5273 64 4899 nina_mc_mod:street_showcase[color=walnut,lit=true,facing=east,style=0] run scoreboard players set #match danny_shop_fit 0
data modify storage danny_shop_fitout:migration before set value [{Slot:0b,id:"minecraft:cookie",count:1},{Slot:1b,id:"minecraft:cocoa_beans",count:1},{Slot:2b,id:"minecraft:glass_bottle",count:1}]
execute store success score #different danny_shop_fit run data modify storage danny_shop_fitout:migration before set from block 5273 64 4899 Items
execute if score #different danny_shop_fit matches 1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4899 Price0 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4899 Price1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4899 Price2 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4899 Price3 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4899 Price4 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4899 Price5 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4899 Price6 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4899 Price7 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4899 Price8 run scoreboard players set #match danny_shop_fit 0
execute unless block 5273 64 4902 nina_mc_mod:street_layered_shelf[color=walnut,lit=true,facing=east,style=0] run scoreboard players set #match danny_shop_fit 0
data modify storage danny_shop_fitout:migration before set value [{Slot:0b,id:"minecraft:cocoa_beans",count:1},{Slot:1b,id:"minecraft:glass_bottle",count:1},{Slot:2b,id:"minecraft:cookie",count:1}]
execute store success score #different danny_shop_fit run data modify storage danny_shop_fitout:migration before set from block 5273 64 4902 Items
execute if score #different danny_shop_fit matches 1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4902 Price0 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4902 Price1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4902 Price2 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4902 Price3 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4902 Price4 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4902 Price5 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4902 Price6 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4902 Price7 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4902 Price8 run scoreboard players set #match danny_shop_fit 0
execute unless block 5273 64 4907 nina_mc_mod:street_showcase[color=cream,lit=true,facing=east,style=0] run scoreboard players set #match danny_shop_fit 0
data modify storage danny_shop_fitout:migration before set value [{Slot:0b,id:"minecraft:cake",count:1},{Slot:1b,id:"minecraft:cookie",count:1},{Slot:2b,id:"minecraft:sweet_berries",count:1}]
execute store success score #different danny_shop_fit run data modify storage danny_shop_fitout:migration before set from block 5273 64 4907 Items
execute if score #different danny_shop_fit matches 1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4907 Price0 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4907 Price1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4907 Price2 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4907 Price3 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4907 Price4 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4907 Price5 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4907 Price6 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4907 Price7 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4907 Price8 run scoreboard players set #match danny_shop_fit 0
execute unless block 5273 64 4910 nina_mc_mod:street_layered_shelf[color=cream,lit=true,facing=east,style=1] run scoreboard players set #match danny_shop_fit 0
data modify storage danny_shop_fitout:migration before set value [{Slot:0b,id:"minecraft:cookie",count:1},{Slot:1b,id:"minecraft:sweet_berries",count:1},{Slot:2b,id:"minecraft:cake",count:1}]
execute store success score #different danny_shop_fit run data modify storage danny_shop_fitout:migration before set from block 5273 64 4910 Items
execute if score #different danny_shop_fit matches 1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4910 Price0 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4910 Price1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4910 Price2 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4910 Price3 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4910 Price4 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4910 Price5 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4910 Price6 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4910 Price7 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4910 Price8 run scoreboard players set #match danny_shop_fit 0
execute unless block 5273 64 4915 nina_mc_mod:street_showcase[color=cream,lit=true,facing=east,style=0] run scoreboard players set #match danny_shop_fit 0
data modify storage danny_shop_fitout:migration before set value [{Slot:0b,id:"minecraft:honey_bottle",count:1},{Slot:1b,id:"minecraft:sugar",count:1},{Slot:2b,id:"minecraft:glass_bottle",count:1}]
execute store success score #different danny_shop_fit run data modify storage danny_shop_fitout:migration before set from block 5273 64 4915 Items
execute if score #different danny_shop_fit matches 1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4915 Price0 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4915 Price1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4915 Price2 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4915 Price3 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4915 Price4 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4915 Price5 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4915 Price6 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4915 Price7 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4915 Price8 run scoreboard players set #match danny_shop_fit 0
execute unless block 5273 64 4918 nina_mc_mod:street_layered_shelf[color=cream,lit=true,facing=east,style=0] run scoreboard players set #match danny_shop_fit 0
data modify storage danny_shop_fitout:migration before set value [{Slot:0b,id:"minecraft:sugar",count:1},{Slot:1b,id:"minecraft:glass_bottle",count:1},{Slot:2b,id:"minecraft:honey_bottle",count:1}]
execute store success score #different danny_shop_fit run data modify storage danny_shop_fitout:migration before set from block 5273 64 4918 Items
execute if score #different danny_shop_fit matches 1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4918 Price0 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4918 Price1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4918 Price2 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4918 Price3 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4918 Price4 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4918 Price5 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4918 Price6 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4918 Price7 run scoreboard players set #match danny_shop_fit 0
execute if data block 5273 64 4918 Price8 run scoreboard players set #match danny_shop_fit 0
execute unless block 5290 64 4854 nina_mc_mod:street_showcase[color=cream,lit=true,facing=west,style=0] run scoreboard players set #match danny_shop_fit 0
data modify storage danny_shop_fitout:migration before set value [{Slot:0b,id:"minecraft:shears",count:1},{Slot:1b,id:"minecraft:glass_bottle",count:1},{Slot:2b,id:"minecraft:white_wool",count:1}]
execute store success score #different danny_shop_fit run data modify storage danny_shop_fitout:migration before set from block 5290 64 4854 Items
execute if score #different danny_shop_fit matches 1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4854 Price0 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4854 Price1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4854 Price2 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4854 Price3 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4854 Price4 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4854 Price5 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4854 Price6 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4854 Price7 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4854 Price8 run scoreboard players set #match danny_shop_fit 0
execute unless block 5290 64 4857 nina_mc_mod:street_layered_shelf[color=cream,lit=true,facing=west,style=0] run scoreboard players set #match danny_shop_fit 0
data modify storage danny_shop_fitout:migration before set value [{Slot:0b,id:"minecraft:glass_bottle",count:1},{Slot:1b,id:"minecraft:white_wool",count:1},{Slot:2b,id:"minecraft:shears",count:1}]
execute store success score #different danny_shop_fit run data modify storage danny_shop_fitout:migration before set from block 5290 64 4857 Items
execute if score #different danny_shop_fit matches 1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4857 Price0 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4857 Price1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4857 Price2 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4857 Price3 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4857 Price4 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4857 Price5 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4857 Price6 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4857 Price7 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4857 Price8 run scoreboard players set #match danny_shop_fit 0
execute unless block 5290 64 4862 nina_mc_mod:street_showcase[color=charcoal,lit=true,facing=west,style=0] run scoreboard players set #match danny_shop_fit 0
data modify storage danny_shop_fitout:migration before set value [{Slot:0b,id:"minecraft:cookie",count:1},{Slot:1b,id:"minecraft:apple",count:1},{Slot:2b,id:"minecraft:glass_bottle",count:1}]
execute store success score #different danny_shop_fit run data modify storage danny_shop_fitout:migration before set from block 5290 64 4862 Items
execute if score #different danny_shop_fit matches 1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4862 Price0 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4862 Price1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4862 Price2 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4862 Price3 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4862 Price4 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4862 Price5 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4862 Price6 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4862 Price7 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4862 Price8 run scoreboard players set #match danny_shop_fit 0
execute unless block 5290 64 4865 nina_mc_mod:street_layered_shelf[color=charcoal,lit=true,facing=west,style=0] run scoreboard players set #match danny_shop_fit 0
data modify storage danny_shop_fitout:migration before set value [{Slot:0b,id:"minecraft:apple",count:1},{Slot:1b,id:"minecraft:glass_bottle",count:1},{Slot:2b,id:"minecraft:cookie",count:1}]
execute store success score #different danny_shop_fit run data modify storage danny_shop_fitout:migration before set from block 5290 64 4865 Items
execute if score #different danny_shop_fit matches 1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4865 Price0 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4865 Price1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4865 Price2 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4865 Price3 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4865 Price4 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4865 Price5 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4865 Price6 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4865 Price7 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4865 Price8 run scoreboard players set #match danny_shop_fit 0
execute unless block 5290 64 4870 nina_mc_mod:street_showcase[color=cream,lit=true,facing=west,style=0] run scoreboard players set #match danny_shop_fit 0
data modify storage danny_shop_fitout:migration before set value [{Slot:0b,id:"minecraft:glass_bottle",count:1},{Slot:1b,id:"minecraft:honey_bottle",count:1},{Slot:2b,id:"minecraft:paper",count:1}]
execute store success score #different danny_shop_fit run data modify storage danny_shop_fitout:migration before set from block 5290 64 4870 Items
execute if score #different danny_shop_fit matches 1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4870 Price0 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4870 Price1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4870 Price2 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4870 Price3 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4870 Price4 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4870 Price5 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4870 Price6 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4870 Price7 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4870 Price8 run scoreboard players set #match danny_shop_fit 0
execute unless block 5290 64 4873 nina_mc_mod:street_layered_shelf[color=cream,lit=true,facing=west,style=1] run scoreboard players set #match danny_shop_fit 0
data modify storage danny_shop_fitout:migration before set value [{Slot:0b,id:"minecraft:honey_bottle",count:1},{Slot:1b,id:"minecraft:paper",count:1},{Slot:2b,id:"minecraft:glass_bottle",count:1}]
execute store success score #different danny_shop_fit run data modify storage danny_shop_fitout:migration before set from block 5290 64 4873 Items
execute if score #different danny_shop_fit matches 1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4873 Price0 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4873 Price1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4873 Price2 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4873 Price3 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4873 Price4 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4873 Price5 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4873 Price6 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4873 Price7 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4873 Price8 run scoreboard players set #match danny_shop_fit 0
execute unless block 5290 64 4879 nina_mc_mod:street_showcase[color=walnut,lit=true,facing=west,style=0] run scoreboard players set #match danny_shop_fit 0
data modify storage danny_shop_fitout:migration before set value [{Slot:0b,id:"minecraft:pink_tulip",count:1},{Slot:1b,id:"minecraft:lily_of_the_valley",count:1},{Slot:2b,id:"minecraft:cornflower",count:1}]
execute store success score #different danny_shop_fit run data modify storage danny_shop_fitout:migration before set from block 5290 64 4879 Items
execute if score #different danny_shop_fit matches 1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4879 Price0 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4879 Price1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4879 Price2 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4879 Price3 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4879 Price4 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4879 Price5 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4879 Price6 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4879 Price7 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4879 Price8 run scoreboard players set #match danny_shop_fit 0
execute unless block 5290 64 4882 nina_mc_mod:street_layered_shelf[color=walnut,lit=true,facing=west,style=0] run scoreboard players set #match danny_shop_fit 0
data modify storage danny_shop_fitout:migration before set value [{Slot:0b,id:"minecraft:lily_of_the_valley",count:1},{Slot:1b,id:"minecraft:cornflower",count:1},{Slot:2b,id:"minecraft:pink_tulip",count:1}]
execute store success score #different danny_shop_fit run data modify storage danny_shop_fitout:migration before set from block 5290 64 4882 Items
execute if score #different danny_shop_fit matches 1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4882 Price0 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4882 Price1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4882 Price2 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4882 Price3 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4882 Price4 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4882 Price5 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4882 Price6 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4882 Price7 run scoreboard players set #match danny_shop_fit 0
execute if data block 5290 64 4882 Price8 run scoreboard players set #match danny_shop_fit 0
execute unless block 5292 64 4855 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5292 64 4857 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5292 64 4865 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5292 64 4873 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5292 64 4882 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5292 65 4857 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5292 65 4865 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5292 65 4873 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5292 65 4882 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5293 64 4865 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5293 64 4873 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5293 64 4882 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5294 64 4854 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5294 64 4857 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5294 64 4865 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5294 64 4870 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5297 64 4896 nina_mc_mod:street_showcase[color=walnut,lit=true,facing=north,style=0] run scoreboard players set #match danny_shop_fit 0
data modify storage danny_shop_fitout:migration before set value [{Slot:0b,id:"minecraft:apple",count:1},{Slot:1b,id:"minecraft:carrot",count:1},{Slot:2b,id:"minecraft:melon_slice",count:1}]
execute store success score #different danny_shop_fit run data modify storage danny_shop_fitout:migration before set from block 5297 64 4896 Items
execute if score #different danny_shop_fit matches 1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5297 64 4896 Price0 run scoreboard players set #match danny_shop_fit 0
execute if data block 5297 64 4896 Price1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5297 64 4896 Price2 run scoreboard players set #match danny_shop_fit 0
execute if data block 5297 64 4896 Price3 run scoreboard players set #match danny_shop_fit 0
execute if data block 5297 64 4896 Price4 run scoreboard players set #match danny_shop_fit 0
execute if data block 5297 64 4896 Price5 run scoreboard players set #match danny_shop_fit 0
execute if data block 5297 64 4896 Price6 run scoreboard players set #match danny_shop_fit 0
execute if data block 5297 64 4896 Price7 run scoreboard players set #match danny_shop_fit 0
execute if data block 5297 64 4896 Price8 run scoreboard players set #match danny_shop_fit 0
execute unless block 5297 64 4900 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5300 64 4899 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5302 64 4896 nina_mc_mod:street_layered_shelf[color=walnut,lit=true,facing=north,style=1] run scoreboard players set #match danny_shop_fit 0
data modify storage danny_shop_fitout:migration before set value [{Slot:0b,id:"minecraft:carrot",count:1},{Slot:1b,id:"minecraft:melon_slice",count:1},{Slot:2b,id:"minecraft:apple",count:1}]
execute store success score #different danny_shop_fit run data modify storage danny_shop_fitout:migration before set from block 5302 64 4896 Items
execute if score #different danny_shop_fit matches 1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5302 64 4896 Price0 run scoreboard players set #match danny_shop_fit 0
execute if data block 5302 64 4896 Price1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5302 64 4896 Price2 run scoreboard players set #match danny_shop_fit 0
execute if data block 5302 64 4896 Price3 run scoreboard players set #match danny_shop_fit 0
execute if data block 5302 64 4896 Price4 run scoreboard players set #match danny_shop_fit 0
execute if data block 5302 64 4896 Price5 run scoreboard players set #match danny_shop_fit 0
execute if data block 5302 64 4896 Price6 run scoreboard players set #match danny_shop_fit 0
execute if data block 5302 64 4896 Price7 run scoreboard players set #match danny_shop_fit 0
execute if data block 5302 64 4896 Price8 run scoreboard players set #match danny_shop_fit 0
execute unless block 5302 64 4898 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5302 64 4899 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5302 64 4900 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5302 65 4898 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5302 65 4899 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5304 64 4884 nina_mc_mod:street_showcase[color=charcoal,lit=true,facing=south,style=0] run scoreboard players set #match danny_shop_fit 0
data modify storage danny_shop_fitout:migration before set value [{Slot:0b,id:"minecraft:bread",count:1},{Slot:1b,id:"minecraft:brown_mushroom",count:1},{Slot:2b,id:"minecraft:red_mushroom",count:1}]
execute store success score #different danny_shop_fit run data modify storage danny_shop_fitout:migration before set from block 5304 64 4884 Items
execute if score #different danny_shop_fit matches 1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5304 64 4884 Price0 run scoreboard players set #match danny_shop_fit 0
execute if data block 5304 64 4884 Price1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5304 64 4884 Price2 run scoreboard players set #match danny_shop_fit 0
execute if data block 5304 64 4884 Price3 run scoreboard players set #match danny_shop_fit 0
execute if data block 5304 64 4884 Price4 run scoreboard players set #match danny_shop_fit 0
execute if data block 5304 64 4884 Price5 run scoreboard players set #match danny_shop_fit 0
execute if data block 5304 64 4884 Price6 run scoreboard players set #match danny_shop_fit 0
execute if data block 5304 64 4884 Price7 run scoreboard players set #match danny_shop_fit 0
execute if data block 5304 64 4884 Price8 run scoreboard players set #match danny_shop_fit 0
execute unless block 5304 66 4883 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5305 64 4881 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5305 64 4882 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5306 64 4882 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5306 65 4882 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5309 64 4881 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5309 64 4882 minecraft:air run scoreboard players set #match danny_shop_fit 0
execute unless block 5309 64 4884 nina_mc_mod:street_layered_shelf[color=charcoal,lit=true,facing=south,style=0] run scoreboard players set #match danny_shop_fit 0
data modify storage danny_shop_fitout:migration before set value [{Slot:0b,id:"minecraft:brown_mushroom",count:1},{Slot:1b,id:"minecraft:red_mushroom",count:1},{Slot:2b,id:"minecraft:bread",count:1}]
execute store success score #different danny_shop_fit run data modify storage danny_shop_fitout:migration before set from block 5309 64 4884 Items
execute if score #different danny_shop_fit matches 1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5309 64 4884 Price0 run scoreboard players set #match danny_shop_fit 0
execute if data block 5309 64 4884 Price1 run scoreboard players set #match danny_shop_fit 0
execute if data block 5309 64 4884 Price2 run scoreboard players set #match danny_shop_fit 0
execute if data block 5309 64 4884 Price3 run scoreboard players set #match danny_shop_fit 0
execute if data block 5309 64 4884 Price4 run scoreboard players set #match danny_shop_fit 0
execute if data block 5309 64 4884 Price5 run scoreboard players set #match danny_shop_fit 0
execute if data block 5309 64 4884 Price6 run scoreboard players set #match danny_shop_fit 0
execute if data block 5309 64 4884 Price7 run scoreboard players set #match danny_shop_fit 0
execute if data block 5309 64 4884 Price8 run scoreboard players set #match danny_shop_fit 0
data remove storage danny_shop_fitout:migration before
execute if score #match danny_shop_fit matches 1 run return run function danny_shop_fitout:install
data modify storage danny_shop_fitout:migration finished set value "conflict"
tellraw @a {"text":"小布湾商街已另行装修，自动内装已跳过。","color":"yellow"}
function danny_shop_fitout:cleanup
