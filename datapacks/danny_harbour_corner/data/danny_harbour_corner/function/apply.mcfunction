execute if function danny_harbour_corner:after run return run function danny_harbour_corner:complete
execute if entity @a[x=5377,y=47,z=4847,dx=35,dy=31,dz=31] run return 0
execute unless function danny_harbour_corner:before run return run function danny_harbour_corner:conflict
function danny_harbour_corner:build
execute unless function danny_harbour_corner:after run return run function danny_harbour_corner:conflict
function danny_harbour_corner:complete
