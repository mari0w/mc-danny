execute if data storage danny_xiaobuwan_school:build {leisure:1b} run return 0
execute if entity @a[x=5293,y=48,z=4768,dx=42,dy=42,dz=44] run return 0
execute if entity @a[x=5311,y=48,z=4812,dx=6,dy=27,dz=19] run return 0
execute unless function danny_xiaobuwan_school:leisure/initial run return run function danny_xiaobuwan_school:leisure/conflict
function danny_xiaobuwan_school:leisure/build
execute unless function danny_xiaobuwan_school:leisure/installed run return run function danny_xiaobuwan_school:leisure/conflict
function danny_xiaobuwan_school:leisure/complete
tellraw @a {text:"学校外侧游乐园和樱花野餐区已开放。",color:"gold"}
