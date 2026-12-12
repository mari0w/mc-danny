"""Generate Starpark's two-tick animation frames from local boarding anchors."""
from math import atan2, cos, pi, sin


def point(x, y, z):
    return " ".join(str(round(v, 4)) for v in (x, y, z))


def orbit(wheel, origin, index, steps):
    x, y, z = origin
    result = []
    count = 12 if wheel else 6
    for k in range(count):
        angle = 2 * pi * (index / steps + k / count)
        if wheel:
            a = x + 11 * sin(angle)
            b = y + 11 - 11 * cos(angle)
            result.append(f"tp @e[tag=sbw{k},distance=..62] {point(a,b,z)}")
            if k == 0:
                for j in range(3):
                    pos = point(a + (j - 1) * .94, b - .93, z)
                    result.append(f"tp @e[tag=sbseat{j},distance=..62] {pos} 0 0")
        else:
            pos = point(x + 5*sin(angle), y + .24*(1-cos(4*angle)), z - 5 + 5*cos(angle))
            result.append(f"tp @e[tag=sbh{k},distance=..62] {pos} {round(angle*180/pi-90,2)} 0")
            result.append(f"tp @e[tag=sbh{k}pole,distance=..62] {pos}")
    return result


def playground(key, pad, t, slide):
    x, y, z = pad
    if slide:
        height = y - .37 - 3.94 * max(0, min(1, (t * 8.35 - .52) / 7.5))
        pos = point(x, height, z + t * 8.35)
        return [f"tp @e[tag={key},distance=..50] {pos} 0 0"]

    angle = sin(6*pi*t) * .75 * sin(pi*t)**.5
    height = y + 4.7 - 4.61*cos(angle)
    depth = z + 4.61*sin(angle)
    commands = [
        f"tp @e[tag={key},distance=..50] {point(x,height,depth)} 0 0",
        f"tp @e[tag={key}deck,distance=..50] {point(x,height+.34,depth)}",
    ]
    tilt = atan2(z - depth, y + 5 - (height + .34))
    for j, offset in enumerate(('-.92', '.83'), 1):
        commands.append(
            f"data merge entity @e[tag={key}line{j},distance=..50,limit=1] "
            "{start_interpolation:0,interpolation_duration:2,transformation:{translation:["
            f"{offset}f,{round(height+.34-(y+.43),4)}f,{round(depth-z-.045,4)}f],"
            f"left_rotation:[{round(sin(tilt/2),5)}f,0f,0f,{round(cos(tilt/2),5)}f],"
            "right_rotation:[0f,0f,0f,1f],scale:[.09f,4.56f,.09f]}}"
        )
    return commands


def frames(anchors):
    def xyz(name):
        return tuple(map(float, anchors[name].split()))

    for key, steps in [('w', 260), ('h', 160)]:
        origin = xyz(key + '_origin')
        for i in range(steps):
            yield f'{key}/p{i}', orbit(key == 'w', origin, i, steps)
    for j, steps in enumerate((17, 17, 90, 90)):
        key = f'sbkid{j}'
        pad = xyz(f'kid_{j}_pad')
        for i in range(1, steps + 1):
            yield f'{key}/p{i}', playground(key, pad, i / steps, j < 2)
