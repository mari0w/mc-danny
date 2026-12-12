"""Check the exact walking surface, including the old village streets."""
from build import *
import collections
scope=set(main+back)
scope.update((x,z) for x in range(48,67) for z in range(102,111))
scope.update((x,z) for x in range(131,134) for z in range(95,106))
scope.update((x,z) for x,y,z in ed if y==63)
def valid(x,z):
 return at(x,63,z).split('[')[0] in ['smooth_sandstone','sandstone','oak_planks','spruce_planks','dirt_path','nina_mc_mod:bay_park_paving','gold_block','cut_sandstone','dark_prismarine','stripped_spruce_log'] and all(at(x,y,z) in ['air','short_grass','light[level=13]','light[level=14]','fern'] for y in [64,65])
cells={p for p in scope if valid(*p)}
def link(a,b):
 stack=collections.deque([[a]]);seen={a}
 while stack:
  path=stack.popleft();x,z=path[-1]
  if (x,z)==b:return path
  for t in [(x+1,z),(x-1,z),(x,z+1),(x,z-1)]:
   if t in cells and t not in seen:seen.add(t);stack.append(path+[t])
 raise AssertionError((a,b,len(seen)))
def walk(stops):
 l=[]
 for a,b in zip(stops,stops[1:]):
  assert a in cells and b in cells,(a,b)
  l+=link(a,b)[:-1]
 return l+[stops[-1]]
stops=[(132,96),(122,96),(91,96),(71,98),(49,103),(50,109),(65,109),(66,117),(70,129),(78,137),(89,139),(104,145),(120,141),(131,133),(125,122),(121,106),(132,104),(132,96)]
loop=walk(stops)
branches=[walk([(70,128),(82,128),(82,123),(87,123)]),walk([(104,145),(104,150),(108,150)]),walk([(109,96),(109,90)]),walk([(76,137),(75,139),(72,139)])]
assert all('spruce_stairs' in at(x,x-24,123) for x in range(88,98))
assert not any(material(*p).endswith('_log') for p in ed)
assert not any(54<=x<=64 and 111<=z<=117 for x,y,z in ed)
assert not any(material(*p)=='dirt_path' and ed[p]!='dirt_path' for p in ed)
assert not any(material(*p)=='water' and ed[p]!=W for p in ed)
print('Ring length',len(loop)-1,'branch lengths',[len(p)-1 for p in branches])
exec((root/'game.py').read_text())
assert not bad
assert all(i<32 for i,c in enumerate(palette))
print('Keel samples',9*len(points),'clear. Existing logs, village path and house preserved.')
