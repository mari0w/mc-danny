execute if data storage danny_xiaobuwan_school:build {overlook_finish:1b} run return 0
execute if entity @a[x=5277,y=78,z=4786,dx=17,dy=2,dz=3] run return 0
execute if entity @a[x=5277,y=81,z=4783,dx=17,dy=6,dz=8] run return 0
execute if entity @a[x=5284,y=77,z=4794,dx=5,dy=0,dz=0] run return 0
execute unless function danny_xiaobuwan_school:overlook_finish/initial run return run function danny_xiaobuwan_school:overlook_finish/conflict
function danny_xiaobuwan_school:overlook_finish/build
execute unless function danny_xiaobuwan_school:overlook_finish/installed run return run function danny_xiaobuwan_school:overlook_finish/conflict
function danny_xiaobuwan_school:overlook_finish/complete
tellraw @a {text:"学校上层樱花观景台精修完成。",color:"gold"}
