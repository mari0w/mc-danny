from pathlib import Path
from math import sin, cos, pi
import json

out = Path.cwd() / "golden_terraces"
fn = out / "data/harvest/function"
fn.mkdir(parents=True, exist_ok=True)
(out / "pack.mcmeta").write_text(
    json.dumps(
        {"pack": {"description": "金穗梯田 · 磨坊", "min_format": [121, 0], "max_format": [121, 0]}},
        ensure_ascii=False,
    )
)
tag = out / "data/minecraft/tags/function/load.json"
tag.parent.mkdir(parents=True, exist_ok=True)
tag.write_text('{"values":["harvest:load"]}\n')
n = 16
(fn / "load.mcfunction").write_text(
    "".join(f"schedule clear harvest:rotor{j}\n" for j in range(n))
    + "schedule function harvest:rotor0 1t replace\n"
)
for j in range(n):
    a = pi * (j + 0.44) / n
    (fn / f"rotor{j}.mcfunction").write_text(
        f"schedule function harvest:rotor{(j+1)%n} 20t replace\n"
        + "execute in minecraft:overworld as @e[type=minecraft:item_display,tag=golden_mill_sails,limit=1] at @s if entity @a[distance=..145] run data merge entity @s {start_interpolation:0,interpolation_duration:20,transformation:{left_rotation:[0f,0f,"
        + str(round(sin(a), 7))
        + "f,"
        + str(round(cos(a), 7))
        + "f]}}\n"
    )
