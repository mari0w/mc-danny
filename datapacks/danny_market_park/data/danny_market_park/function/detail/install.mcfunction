scoreboard players set #built bay_detail_setup 0
scoreboard players set #skipped bay_detail_setup 0
execute unless data storage danny_market_park:details {vines:1b} run function danny_market_park:detail/vines
execute unless data storage danny_market_park:details {terraces:1b} run function danny_market_park:detail/terraces
execute unless data storage danny_market_park:details {terrace_front:1b} run function danny_market_park:detail/terrace_front
execute unless data storage danny_market_park:details {picnic:1b} run function danny_market_park:detail/picnic
execute unless data storage danny_market_park:details {companion:1b} run function danny_market_park:detail/companion
execute unless data storage danny_market_park:details {shelter:1b} run function danny_market_park:detail/shelter
execute unless data storage danny_market_park:details {services:1b} run function danny_market_park:detail/services
execute unless data storage danny_market_park:details {balance:1b} run function danny_market_park:detail/balance
execute unless data storage danny_market_park:details {winter:1b} run function danny_market_park:detail/winter
tellraw @a {"text":"公园细节施工完成。新增分区 ","extra":[{"score":{"name":"#built","objective":"bay_detail_setup"}},{"text":"，检测到现场修改而跳过 "},{"score":{"name":"#skipped","objective":"bay_detail_setup"}}]}
function danny_market_park:detail/finish
