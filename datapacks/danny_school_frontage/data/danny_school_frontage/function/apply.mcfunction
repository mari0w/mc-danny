execute if function danny_school_frontage:after run return run function danny_school_frontage:complete
execute if entity @a[x=5239,y=48,z=4834,dx=36,dy=29,dz=12] run return 0
execute unless function danny_school_frontage:before run return run function danny_school_frontage:conflict
function danny_school_frontage:build
execute unless function danny_school_frontage:after run return run function danny_school_frontage:conflict
function danny_school_frontage:complete
