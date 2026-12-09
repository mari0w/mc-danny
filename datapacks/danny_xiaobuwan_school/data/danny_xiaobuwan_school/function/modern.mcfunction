execute unless data storage danny_xiaobuwan_school:build {done:1b} run return run tellraw @a {"text":"请先建成学校。","color":"yellow"}
execute in minecraft:overworld unless data storage danny_xiaobuwan_school:modern {active:1b} unless data storage danny_xiaobuwan_school:modern {track_done:1b} run function danny_xiaobuwan_school:modern/prepare
