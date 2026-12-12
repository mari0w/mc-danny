from attractions import *
from props import design
from rides import makepack

out = Path(sys.argv[1])
if out.exists():
    raise SystemExit("Choose a new staging folder.")
import hosts, ornaments, district_detail, festival, workshop

design()
hosts.design()
ornaments.design()
festival.design()
workshop.design()
terrain()
clockgate()
shops()
palace()
gardens()
outside()
darkrides()
districts()
from streets import refine

refine()
district_detail.finish()
festival.layout()
import scenery

scenery.install()
import landscape

landscape.finish()
from verify import verify

verify()
save(out)
resources(out, repo / "resourcepacks/resources.zip")
makepack(out)
if len(sys.argv) == 3:
    import guide

    guide.export(Path(sys.argv[2]))
