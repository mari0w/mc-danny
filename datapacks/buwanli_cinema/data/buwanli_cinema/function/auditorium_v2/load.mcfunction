execute if block 5350 68 4853 nina_mc_mod:cinema_matte_screen if data storage buwanli_cinema:build {auditorium_v2:1b} run return run schedule function buwanli_cinema:show/poll 2t replace
execute if data storage buwanli_cinema:build {bridge_site:1b,completed:1b} unless data storage buwanli_cinema:build {auditorium_v2:1b} run schedule function buwanli_cinema:auditorium_v2/await 2s replace
