"""One pixel per overworld block. All visitor markers are from the built world."""

import base64
from world import *
from hosts import HOSTS
from services import SITES
from attractions import indoor, stages
from rides import rides
from shows import PROGRAMS


def terrain_png():
    colors = [
        ("water", "5ba6bb"),
        ("leaves", "498661"),
        ("moss", "7b9c56"),
        ("flower", "e9949a"),
        ("grass", "a2c382"),
        ("slab", "ecdbbe"),
        ("quartz", "fff7e3"),
        ("lantern", "fdf6ac"),
        ("light_blue", "83bdd2"),
        ("blue", "445f8b"),
        ("teal", "37887e"),
        ("cyan", "54a1a9"),
        ("copper", "599c90"),
        ("prismarine", "2c6e74"),
        ("wool", "f9edcc"),
        ("brick", "b1684a"),
        ("red", "ca6653"),
        ("gold", "ffad33"),
        ("sand", "f3d49b"),
        ("dark", "4d4741"),
        ("plank", "a0764c"),
        ("log", "805d42"),
        ("wood", "966950"),
        ("terracotta", "df9987"),
        ("tuff", "7c8775"),
        ("glass", "b9d8d7"),
        ("tiles", "565164"),
        ("stone", "b5a697"),
    ]
    lut = np.array([list(bytes.fromhex(next((c for s, c in colors if s in k), "b5ad9b"))) for k in palette])
    top = 143 - (A[::-1] != ID(air)).argmax(axis=0)
    y, x = np.indices(top.shape)
    rgb = lut[A[top, y, x]]
    light = (top - np.roll(top, 1, axis=0)) * 0.09 + (top - np.roll(top, 1, axis=1)) * 0.05
    png = Image.fromarray(np.clip(rgb * np.clip(1 + light, 0.57, 1.17)[:, :, None], 0, 255).astype("uint8"))
    buf = io.BytesIO()
    png.save(buf, format="PNG")
    return base64.b64encode(buf.getvalue()).decode("ascii")


def export(path):
    points = []

    def mark(category, title, x, z, note):
        points.append([category, title, X + x, Z + z, note])

    mark("地标", "入园广场", 0, 407, "从这里向北走，穿过钟楼就是主街。")
    mark("地标", "奇幻童话城堡", 0, 0, "两侧楼梯通往上层回廊，南侧广场可以看光影秀。")
    mark("地标", "生肖花园", 51, 140, "沿着南北两面石墙，找齐十二块生肖浮雕。")
    mark("地标", "星光迷宫", 61, -25, "沿树篱寻找三颗星，再从东北角离开。")
    mark("地标", "宝藏湾登船口", 308, 45, "沿木栈道向南走到尽头，左转登船。")
    mark("地标", "探索营吊桥", 291, 264, "沿半砖坡上桥。桥面有起伏，两端都可以下桥。")
    mark("地标", "糖果店", 15, 280, "主街东侧。一层有糖果柜，外墙侧楼梯通往二层。")
    for key, r in rides.items():
        x, y, z = r["pad"]
        if y != 0:
            x, z = next((a, b - 5) for k, _, a, b, *_ in indoor if k == key)
        note = "踩绿宝石砖换场，向前走到金砖。" if y else "走到金砖上候车。"
        mark("乘坐", r["name"], x, z, note + f"乘坐约 {len(r['frames'])/10:.0f} 秒。潜行可提前下车。")
    for _, name, cn, x, z, msg in HOSTS:
        mark("集章", cn + " · " + name, x, z, msg)
    mark("演出", "花车巡游", -270, 205, "踩紫晶台开场。虚线为巡游路线。")
    for index, spot in enumerate([(0, 82, 0)] + stages):
        x, z, d = spot
        mark("演出", PROGRAMS[index][0], x, z + 1, "踩紫晶台，向北看。")
    labels = {
        "Restrooms": "洗手间",
        "Family Care": "家庭护理",
        "First Aid": "医务室",
        "Guest Services": "游客服务",
        "Garden Rest": "休息亭",
    }
    for title, x, z, _, _ in SITES:
        mark("服务", labels[title], x, z + 5, title + " · 从南侧入口进入。")
    template = (here / "guide.html").read_text()
    with path.open("x", encoding="utf-8") as f:
        f.write(
            template.replace("@@BASE@@", terrain_png())
            .replace("@@POI@@", json.dumps(points, ensure_ascii=False))
            .replace("@@PARADE@@", json.dumps(plan["parade"]["pointsXZ"]))
        )
