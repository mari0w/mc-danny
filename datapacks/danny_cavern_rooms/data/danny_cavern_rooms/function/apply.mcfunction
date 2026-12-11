execute if function danny_cavern_rooms:after run return run function danny_cavern_rooms:complete
execute if entity @a[x=5340,y=44,z=4830,dx=41,dy=17,dz=38] run return 0
execute unless function danny_cavern_rooms:before run return run function danny_cavern_rooms:conflict
function danny_cavern_rooms:build
execute unless function danny_cavern_rooms:after run return run function danny_cavern_rooms:conflict
function danny_cavern_rooms:complete
