execute if function danny_coastal_homes:after run return run function danny_coastal_homes:complete
execute if entity @a[x=5330,y=45,z=4773,dx=94,dy=33,dz=119] run return 0
execute unless function danny_coastal_homes:before run return run function danny_coastal_homes:conflict
function danny_coastal_homes:build
execute unless function danny_coastal_homes:after run return run function danny_coastal_homes:conflict
function danny_coastal_homes:complete
