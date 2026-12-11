execute if data storage danny_xiaobuwan_school:build {district:1b} run return 0
execute if entity @a[x=5214,y=42,z=4833,dx=26,dy=41,dz=20] run return 0
execute if entity @a[x=5276,y=66,z=4819,dx=16,dy=7,dz=14] run return 0
execute if entity @a[x=5273,y=62,z=4785,dx=25,dy=25,dz=31] run return 0
execute unless function danny_xiaobuwan_school:district/initial run return run function danny_xiaobuwan_school:district/conflict
function danny_xiaobuwan_school:district/build
execute unless function danny_xiaobuwan_school:district/installed run return run function danny_xiaobuwan_school:district/conflict
function danny_xiaobuwan_school:district/complete
tellraw @a {text:"学校前场、林荫环路和商街过街线已开放。",color:"gold"}
