data modify storage buwanli_cinema:house button_down set value 1b
execute if data storage buwanli_cinema:house {playing:1b} run return run function buwanli_cinema:show/stop
function buwanli_cinema:show/start
