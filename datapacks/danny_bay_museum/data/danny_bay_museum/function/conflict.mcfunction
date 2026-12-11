$data modify storage danny_bay_museum:installation conflict set value [$(x),$(y),$(z)]
$tellraw @a {"text":"博物馆施工暂停：现场方块已变化（$(x) $(y) $(z)）。","color":"yellow"}
return 0
