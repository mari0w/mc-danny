"""Hand-made pieces in metres. Local forward is +Z."""
from world import *
Model=art.Model
def design():
    m=Model('clock',3)
    m.box(0,0,0,2.5,2.5,.17,'cream')
    m.hoop(1.34,0,.19,.32,'brass')
    m.hoop(1.22,.16,.06,.06,'gold')
    for i in range(12):
        a=i*pi/6;m.box(1.04*sin(a),1.04*cos(a),.21,.09,.23,.08,'dark','z',-degrees(a))
    m.beam(-.52,.47,0,0,.27,.10,.05,'dark')
    m.beam(0,0,.76,.4,.29,.09,.05,'navy');m.box(0,0,.34,.2,.2,.08,'gold','z',45)
    m=Model('lantern',3)
    for h,w,d,c in [(.18,.5,.36,'dark'),(.45,.29,.26,'teal'),(1.66,.12,2.23,'dark'),(2.8,.25,.17,'gold'),(3.46,.22,.27,'amber')]:m.box(0,h,0,w,d,w,c)
    for b in (-1,1):
        m.beam(0,2.13,b*.65,2.7,0,.095,.09,'brass')
        m.box(b*.64,3.01,0,.39,.53,.39,'sun')
        for y in [2.72,3.31]:m.box(b*.64,y,0,.53,.09,.53,'dark')
        m.box(b*.64,3.42,0,.27,.16,.27,'teal','y',45)
        for a in [-.196,.196]:m.box(b*.64+a,3.01,.19,.035,.53,.04,'brass')
    m=Model('bench',2)
    for i in range(6):m.box(0,.47,-.26+i*.106,2.15,.09,.095,'toast'if i%2 else 'wood')
    for i in range(4):m.box(0,.61+i*.124,-.32,2.15,.105,.067,'cinnamon')
    for j in [-.88,.88]:
        for k in [-.23,.23]:m.box(j,.36,k,.09,.72,.09,'dark')
        m.box(j,.77,0,.12,.09,.68,'teal')
        m.box(j,.80,-.33,.08,.65,.09,'dark')
    m=Model('pastry',2)
    m.box(0,.035,0,1.58,.069,.76,'gold')
    for i in range(-2,3):
        for j in [-.17,.17]:
            m.box(i*.299,.16,j,.23,.19,.23,'cinnamon','y',i*8)
            m.box(i*.299,.28,j,.26,.08,.26,'cream' if j<0 else 'peach')
            m.box(i*.299,.35,j,.11,.07,.1,'red','y',45)
    m=Model('crown',5)
    for j in range(7):
        a=j*pi*2/7
        m.box(0,0,0,.28,3.91,.33,'sun','z',degrees(a))
        m.box(2.61*sin(a),2.61*cos(a),0,.38,.95,.36,'gold','z',-degrees(a))
    m.hoop(2.03,0,.14,.22,'honey',84);m.hoop(2.18,0,.07,.28,'brass',84)
    m.box(0,0,.23,.88,.88,.33,'honey','z',45)
    m=Model('canopy',8)
    for j in range(12):
        r=8.7-.73*j
        m.ring(r,5+j*.292,.88,.38,lambda k:'wine'if (k//6)%2 else 'cream',96,tilt=20)
    for r,y,c in [(8.97,4.83,'brass'),(8.97,4.54,'red'),(8.99,4.33,'gold'),(8.2,4.42,'brass')]:
        m.ring(r,y,.18,.21,c,96)
    for i in range(96):
        a=i*pi/48
        m.box(9.095*sin(a),4.56,9.095*cos(a),.159,.15,.16,'sun','y',degrees(a))
        if i%8==0:
            m.box(8.15*sin(a),2.17,8.15*cos(a),.21,4.38,.21,'brass')
            m.box(8.15*sin(a),.36,8.15*cos(a),.43,.71,.43,'jade')
    m.box(0,8.79,0,.15,1.8,.15,'brass');m.box(.58,9.5,0,1.1,.57,.08,'red')
    m=Model('pony',4)
    for s in [-1,1]:
        for t in [-1,1]:
            m.box(.22*s,-.43,t*.47,.176,.78,.17,'cream','x',t*22)
            m.box(.22*s,-.81,t*.62,.18,.19,.2,'brass')
        m.box(s*.14,.95,.75,.09,.22,.11,'cream','x',12)
        m.box(s*.217,.74,.80,.04,.089,.076,'navy')
        m.box(s*.326,.08,-.13,.07,.34,.61,'red')
        m.box(s*.36,-.14,-.11,.06,.09,.39,'gold')
    m.box(0,0,0,.64,.55,1.4,'white');m.box(0,.38,.53,.4,.84,.46,'cream','x',25)
    m.box(0,.73,.81,.44,.44,.65,'white','x',12);m.box(0,.61,1.12,.39,.25,.23,'peach')
    m.box(0,.65,1,.46,.36,.064,'teal','x',16)
    for i in range(8):m.box(0,.33+i*.084,.13+i*.055,.28,.19,.26,'cinnamon'if i%2 else 'honey')
    m.box(0,-.13,-.8,.29,.84,.24,'cinnamon','x',23)
    m.box(0,.262,-.09,.72,.135,.64,'cherry')
    m.box(0,1.11,-.5,.067,5.2,.067,'brass')
    for typ,col in [('boat','wood'),('raft','amber'),('pod','teal'),('bike','navy'),('cab','blue'),('glider','peach'),('cup','cherry'),('train','leather'),('plane','sky')]:
        m=Model(typ,3);b=m.box
        b(0,-.38,0,1.32,.16,1.96,col)
        b(0,-.21,-.04,.81,.22,.88,'wine');b(0,.1,-.51,.84,.76,.16,'leather','x',-9)
        for j in [-1,1]:
            b(j*.578,-.185,0,.13,.37,1.93,col);b(j*.578,.024,0,.153,.086,1.95,'gold')
            b(j*.48,.084,.33,.07,.24,.09,'brass')
            if typ in ['cab','train','bike']:
                for k in [-.63,.63]:
                    b(.64*j,-.38,k,.16,.37,.36,'navy','x',45)
                    b(.74*j,-.38,k,.07,.21,.21,'aqua' if typ=='bike'else 'brass')
            if typ in ['plane','glider']:
                b(j*1.42,-.16,0,1.86,.1,.62,'cream','z',j*9)
                b(j*2.3,-.03,0,.16,.13,.65,'red')
            if typ=='boat':b(j*.402,-.18,1.21,.14,.4,1.08,'wood','y',-j*32)
        b(0,.22,.34,1.04,.086,.096,'gold')
        b(0,-.17,-.96,1.17,.43,.1,col)
        if typ!='boat':b(0,-.13,.93,1.18,.54,.13,col)
        if typ in ['cup','raft']:
            for j in range(4):m.ring(1.09,-.48+j*.16,.21,.18,'cream'if j==3 else col,48)
            if typ=='cup':m.hoop(.36,0,.11,.12,'cream',36,1.27,-.16)
        if typ=='bike':
            b(0,.05,.84,.73,.42,.53,'navy','x',-17)
            b(0,.26,.91,.65,.09,.38,'aqua','x',-17,bright=True)
        if typ=='train':b(0,-.06,.98,.54,.23,.05,'sun')
    m=Model('shell',6)
    for i in range(6):m.ring(4.19-i*.61,2.31+i*.31,.76,.41,lambda k:('aqua'if k%8<4 else 'blue'),64,18)
    m.ring(4.54,2.25,.09,.19,'sun',80)
    for i in range(1):m.box(0,1.12,0,.1,2.24,.1,'gold')
    m=Model('rose',3)
    for i in range(12):
        a=pi*i/6
        m.box(1.03*cos(a),1.03*sin(a),0,1.9,.11,.17,'honey','z',i*30)
        m.hoop(.38,.04,.087,.22,'gold',24,1.48*cos(a),1.48*sin(a))
    m.hoop(1.99,0,.14,.28,'gold',72)
    m.box(0,0,.06,.64,.64,.32,'sun','z',45)
    m=Model('compass',2)
    for r in [.81,1.03]:m.hoop(r,0,.06,.1,'brass',64)
    for j in range(8):m.box(0,0,.02,.09,2.22 if j%2==0 else 1.52,.08,'sun'if j%2==0 else 'gold','z',22.5*j)
    m.box(0,0,.14,.45,.45,.21,'teal','z',45)


    m=Model('ticket',2)
    for s in [-1,1]:
        m.box(.75*s,.51,0,.32,1.02,.83,'teal')
        m.box(.75*s,1.06,0,.34,.08,.87,'gold')
        m.box(.75*s,1.1,.21,.21,.04,.28,'navy')
        m.box(.75*s,1.128,.21,.09,.02,.12,'lime',bright=True)
        m.box(.75*s,.76,.43,.16,.16,.03,'cream','z',45)
    m=Model('awning',4)
    for i in range(9):
        x=(i-4)*.49
        col='wine' if i%2==0 else 'cream'
        m.box(x,2.71,0,.49,.116,2.88,col,'x',16)
        m.box(x,2.18,1.37,.49,.36,.12,col)
        m.box(x,1.997,1.37,.308,.07,.115,'brass')
    for x in [-2,2]:
        m.box(x,1.11,1.23,.094,2.22,.094,'brass')
        m.box(x,.22,1.23,.25,.44,.25,'navy')
    m=Model('cart',3)
    m.box(0,.71,0,2.49,.78,1.08,'wine')
    m.box(0,1.12,0,2.68,.11,1.23,'cream')
    for x in [-.91,.91]:
        m.hoop(.39,.53,.09,.1,'brass',42,x,.421)
        m.box(x,.43,.53,.21,.21,.14,'gold')
        for j in range(6):m.box(x,.43,.53,.04,.72,.04,'cream','z',j*30)
    for i in range(-4,5):
        m.box(.258*i,1.3,0,.18,.25,.18,'honey')
        m.box(.258*i,1.488,0,.24,.15,.24,['cherry','peach','cream'][i%3],'y',45)
    m=Model('plaque',2)
    for x in [-1.14,1.14]:
        m.box(x,.66,0,.11,1.32,.1,'brass')
        m.box(x,1.43,0,.185,.185,.185,'gold','z',45)
    m.box(0,1.12,0,2.32,.65,.12,'teal')
    for y in [.78,1.46]:m.box(0,y,0,2.39,.045,.18,'gold')
    m=Model('buoy',2)
    m.hoop(.42,0,.19,.19,'cream',48)
    for i in range(4):m.box(.412*sin(i*pi/2),.412*cos(i*pi/2),0,.25,.21,.22,'red','z',i*90)
    for j in [-1,1]:m.box(j*.48,-.53,0,.063,1.06,.06,'brass')
    m=Model('beacon',3)
    for y,r,h,c in [(.16,.4,.3,'dark'),(.45,.32,.31,'brass'),(.86,.28,.56,'sun'),(1.19,.37,.13,'brass'),(1.32,.24,.18,'teal')]:
        m.box(0,y,0,r*2,h,r*2,c,'y',45,bright=c=='sun')
    m=Model('balloons',3)
    for i in range(9):
        a=i*pi*2/9;x=.65*sin(a);z=.65*cos(a);h=2.2+(i%3)*.38
        m.beam(0,.3,x,h-.17,z,.023,.024,'cream')
        for j,r in enumerate([.32,.5,.53,.46,.28]):
            m.box(x,h+j*.16,z,r,.164,r,['red','sky','honey','jade','peach'][i%5],'y',degrees(a))
    m.box(0,.16,0,.55,.31,.56,'navy')

    m=Model('counter',3)
    m.box(0,.42,0,3.94,.84,.91,'leather')
    m.box(0,.9,0,4,.08,1.01,'cream')
    for j in range(4):
        x=-1.5+j
        m.box(x,.41,.465,.88,.61,.04,'wood')
        m.box(x,.69,.52,.22,.034,.065,'gold')
    for x in (-1.96,1.96):m.box(x,.43,0,.069,.86,.95,'brass')
    m.box(0,.12,.48,3.92,.045,.06,'brass')

