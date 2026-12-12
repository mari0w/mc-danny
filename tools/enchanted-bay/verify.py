from attractions import *
from rides import portals, trailing_seat
from services import SITES
from hosts import HOSTS
from festival import STARS
from scipy.ndimage import label

def verify():
    free={air,'azure_bluet','poppy','cornflower','allium','short_grass','red_carpet'}
    def components(y):
        f=np.array([s in free for s in palette])
        floor=np.array([s not in free and s!=water for s in palette])
        return label(f[A[64+y]] & f[A[65+y]] & floor[A[63+y]])[0]
    g=components(0);b=components(-38)
    main=g[north+407,west]
    problems=[]
    assert main
    def check(k,p,expect=main):
        x,y,z=p
        grid=g if y==0 else b
        v=grid[z+north,x+west]
        if not v or v!=expect:problems.append((k,p,[get(x,h,z)for h in range(y-1,y+2)]))
    for k,r in rides.items():
        x,y,z=r['pad']
        v=main if y==0 else b[z+north,x+west]
        for p in [r['pad'],r['out'],(x,y,z+3)]:check(k,p,v)
        if get(x,y-1,z)!=gold:problems.append((k,'pad covered',get(x,y-1,z)))
        seen=[]
        if 'second' not in r:r['second']=trailing_seat(r)
        assert min(math.dist(p[:3],q[:3]) for p,q in zip(r['frames'],r['second'])) > 1.55,k
        for a,h,c,yaw in list(r['frames'])+list(r['second']):
            for u in {math.floor(a+.2),math.floor(a+.8)}:
                for t in {math.floor(c+.2),math.floor(c+.8)}:
                    for i in range(math.floor(h+.08),math.floor(h+1.43)+1):
                        material=get(u,i,t)
                        if material not in free:seen.append((u,i,t,material))
        if seen:problems.append((k,len(seen),seen[:3]))
    for n,x,z,_,_ in SITES:
        check(n,(x,0,z+5))
        if n!='Restrooms':check(n,(x,0,z+1))
        else:assert 'door' in get(x,0,z+4)
    for k,_,_,x,z,_ in HOSTS:check(k,(x,0,z+1))
    for x,z in STARS:check('maze',(x,0,z))
    check('parade',(-270,0,205))
    for p,q,_ in portals:
        assert get(p[0],p[1]-1,p[2])=='emerald_block',p
        for x,y,z in (p,q):
            if y==0:check('portal',(x,y,z))
            else:
                k=min((key for key,r in rides.items() if r['pad'][1]==y),key=lambda k:math.dist((x,y,z),rides[k]['pad']))
                i,_,j=rides[k]['pad'];check(k,(x,y,z),b[north+j,west+i])
    for x,z,d in stages:check('stage',(x,0,z+1))
    for s in [-1,1]:
        for i in range(6):
            for x in [16,19,26]:check('shop',(s*x,0,244+18*i))
        for x in range(17,20):
            for t in range(16):
                assert all(get(s*x,t//2+h,6-t)==air for h in range(1,4))
    for p in [(0,0,0),(0,0,83),(0,0,-20),(61,0,-27),(90,0,-56),(308,0,54),(-80,0,472)]:check('walk',p)
    print('Checked',len(rides),'rides with',sum(len(r['frames'])for r in rides.values()),'samples;',len(portals),'doors')
    if problems:raise ValueError(problems)

