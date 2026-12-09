execute in minecraft:overworld unless data storage danny_shop_fitout:migration finished run function danny_shop_fitout:prepare
# Resume an explicitly started road installation if the server stopped while loading its chunks.
execute if data storage danny_shop_fitout:main_access {installing:1b} run schedule function danny_shop_fitout:await_main_access 10t replace

# Resume a sign installation started before a server restart.
execute if data storage danny_shop_fitout:identity {installing:1b} run schedule function danny_shop_fitout:await_identity 10t replace

# Resume a previously started comfort pass after a server restart.
execute if data storage danny_shop_fitout:cozy {installing:1b} run schedule function danny_shop_fitout:await_cozy 10t replace

# Resume a scheduled roof replacement after a server restart.
execute if data storage danny_shop_fitout:roofs {installing:1b} run schedule function danny_shop_fitout:await_roofs 10t replace
