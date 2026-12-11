execute if function danny_cavern_halls:after run return run function danny_cavern_halls:complete
execute if entity @a[x=5347,y=44,z=4838,dx=32,dy=15,dz=24] run return 0
execute unless function danny_cavern_halls:before run return run function danny_cavern_halls:conflict
function danny_cavern_halls:build
execute unless function danny_cavern_halls:after run return run function danny_cavern_halls:conflict
function danny_cavern_halls:complete
