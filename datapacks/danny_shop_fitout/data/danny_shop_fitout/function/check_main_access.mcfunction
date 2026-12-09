execute if block 5202 69 4865 nina_mc_mod:estate_driveway_gate[part=0] if block 5259 69 4864 nina_mc_mod:estate_pedestrian_gate[part=0] if block 5277 66 4845 minecraft:smooth_sandstone if block 5277 63 4852 nina_mc_mod:street_town_paving run return run function danny_shop_fitout:install_main_access
tellraw @a {"text":"请先在 Danny 存档里安装现代围合和东侧门。","color":"yellow"}
function danny_shop_fitout:finish_main_access
