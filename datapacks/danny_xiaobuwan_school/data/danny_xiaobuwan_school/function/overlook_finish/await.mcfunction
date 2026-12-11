execute if data storage danny_xiaobuwan_school:build {overlook_finish:1b} run return 0
execute in minecraft:overworld if loaded 5264 77 4784 if loaded 5280 77 4784 if function danny_xiaobuwan_school:overlook_finish/installed run return run function danny_xiaobuwan_school:overlook_finish/complete
execute in minecraft:overworld if loaded 5264 77 4784 if loaded 5280 77 4784 run function danny_xiaobuwan_school:overlook_finish/apply
execute unless data storage danny_xiaobuwan_school:build {overlook_finish:1b} unless data storage danny_xiaobuwan_school:build {overlook_conflict:1b} run schedule function danny_xiaobuwan_school:overlook_finish/await 3s replace
