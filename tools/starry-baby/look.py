"""Load only the original region from Git. Share the terrain reader with Golden Terraces."""

from pathlib import Path
import sys
import subprocess

repo = Path(__file__).resolve().parents[2]
sys.path.insert(1, str(repo / "tools" / "golden-terraces"))
import st

region = "dimensions/minecraft/overworld/region/r.10.9.mca"
before = "b23afe6858276b174607daf531e1e2a935f3ff81"


def load(data):
    st.region = data
    st.chunk.cache_clear()
    st.section.cache_clear()


load(subprocess.check_output(["git", "-C", str(repo), "show", before + ":" + region]))


def top(x, z):
    for y in range(130, 44, -1):
        a = st.block(x, y, z)
        if a not in [
            "air",
            "tall_grass",
            "short_grass",
            "light",
            "bush",
            "barrier",
            "dandelion",
            "poppy",
            "cornflower",
            "oxeye_daisy",
        ]:
            return y, a
