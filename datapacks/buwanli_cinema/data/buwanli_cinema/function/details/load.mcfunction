execute unless data storage buwanli_cinema:build {facade_v3:1b,bridge_site:1b} run return 0
execute if data storage buwanli_cinema:build {facade_details:1b} run return 0
execute if block 5349 68 4886 nina_mc_mod:cinema_marquee_light run return 0
data remove storage buwanli_cinema:build details_conflict
schedule function buwanli_cinema:details/await 2s replace
