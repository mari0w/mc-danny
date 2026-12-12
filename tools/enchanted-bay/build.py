from attractions import *
from props import design
from rides import makepack
out=Path(sys.argv[1])
if out.exists():raise SystemExit('Choose a new staging folder.')
design();terrain();clockgate();shops();palace();gardens();outside();darkrides();districts()
from streets import refine
refine()
from verify import verify
verify()
save(out)
resources(out,repo/'resourcepacks/resources.zip')
makepack(out)
