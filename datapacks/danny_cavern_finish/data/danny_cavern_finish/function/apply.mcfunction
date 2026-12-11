execute if function danny_cavern_finish:after run return run function danny_cavern_finish:complete
execute if entity @a[x=5342,y=43,z=4834,dx=47,dy=21,dz=30] run return 0
execute unless function danny_cavern_finish:before run return run function danny_cavern_finish:conflict
function danny_cavern_finish:build
execute unless function danny_cavern_finish:after run return run function danny_cavern_finish:conflict
function danny_cavern_finish:complete
