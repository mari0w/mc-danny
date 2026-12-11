execute if function danny_lantern_cavern:after run return run function danny_lantern_cavern:complete
execute if entity @a[x=5342,y=43,z=4834,dx=49,dy=22,dz=30] run return 0
execute unless function danny_lantern_cavern:before run return run function danny_lantern_cavern:conflict
function danny_lantern_cavern:build
execute unless function danny_lantern_cavern:after run return run function danny_lantern_cavern:conflict
function danny_lantern_cavern:complete
