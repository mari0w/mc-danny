execute in minecraft:overworld if data storage danny_market_park:install {applied:1b} unless data storage danny_market_park:details {active:1b} run function danny_market_park:detail/prepare
execute in minecraft:overworld unless data storage danny_market_park:install {applied:1b} run tellraw @a {"text":"请先建好商街西侧的湾心公园。","color":"yellow"}
