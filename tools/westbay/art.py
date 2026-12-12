"""Original cuboid models for Westbay. Distances are in game blocks."""
from math import sin, cos, atan2, pi, hypot, tan, radians, degrees
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import json, struct, zlib, random

root=Path(__file__).parent
pack=root/'Westbay-Models.zip'
palette=dict(cream='fff1cd', white='fff9ee', warm='f7ce86', sun='fffcc6', gold='edac3b',
             brass='b57131', dark='173242', teal='126068', aqua='37b8ae', marine='16768a',
             jade='239489', red='d73735', cherry='9e2334', peach='fa694d', coral='f24b38',
             wine='721f32', cocoa='622f20', leather='a44d28', toast='c97d43', brown='75482d',
             cinnamon='de9956', wood='bd7543', amber='f59627', sky='6eaaba', navy='172435',
             blue='307dae', mist='bae0dd', shadow='204555', grey='7964a5',leaf='54864e',lime='97bc52',honey='f0b451')
def paint():
 def chunk(t,d):
  return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d))
 grid=bytearray()
 colors=list(palette.values())+["ffffff"]*4
 rng=random.Random(87)
 for y in range(64):
  grid.append(0)
  for x in range(128):
   col=bytes.fromhex(colors[(y//16)*8+x//16])
   f=rng.choice([-4,-2,0,0,0,1,3])
   grid.extend([min(255,max(0,v+f)) for v in col])
 return b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',128,64,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(grid,9))+chunk(b'IEND',b'')
def triplet(v):return [round(x,5) for x in v]
class Model:
 def __init__(self,name,scale):
  self.name=name;self.scale=scale;self.parts=[]
  models[name]=self
 def box(self,x,y,z,w,h,d,c,axis='y',angle=0,tilt=0,bright=False):
  ctr=[8+16*q/self.scale for q in (x,y,z)]
  a=triplet([p-8*q/self.scale for p,q in zip(ctr,(w,h,d))])
  b=triplet([p+8*q/self.scale for p,q in zip(ctr,(w,h,d))])
  assert min(a)>=-16 and max(b)<=32,(self.name,a,b)
  i=list(palette).index(c);u=(i%8)*2;v=(i//8)*4
  face={'texture':'#coat','uv':[u+.25,v+.5,u+1.75,v+3.5]}
  part={'from':a,'to':b,'faces':{s:face for s in ('east','west','north','south','up','down')}}
  if angle or tilt:
   rot={'axis':axis,'angle':round(angle,5)} if not tilt else {'x':round(tilt,5),'y':round(angle,5),'z':0}
   part['rotation']={'origin':triplet(ctr),**rot}
  if bright or c=='sun':part['light_emission']=15;part['shade']=False
  self.parts.append(part)
 def beam(self,x,y,a,b,z,w,d,c):
  self.box((x+a)/2,(y+b)/2,z,hypot(a-x,b-y)+.012,w,d,c,'z',degrees(atan2(b-y,a-x)))
 def hoop(self,r,z,w,d,c,n=96,cx=0,cy=0):
  for j in range(n):
   a=2*pi*j/n
   self.box(cx+r*cos(a),cy+r*sin(a),z,w,(r+w/2)*2*tan(pi/n)+.003,d,c,'z',degrees(a))
 def ring(self,r,y,w,h,c,n=64,tilt=0):
  for j in range(n):
   a=2*pi*(j+.5)/n
   k=c(j) if callable(c) else c
   self.box(r*sin(a),y,r*cos(a),(r+w/2)*2*tan(pi/n)+.005,h,w,k,'y',degrees(a),tilt)
 def medal(self,x,y,z,r):
  self.box(x,y,z,1.48*r,1.48*r,.19,'teal','z',45)
  self.box(x,y,z+.01,1.87*r,1.16*r,.2,'teal')
  self.box(x,y,z+.02,1.16*r,1.87*r,.21,'teal')
  self.hoop(r,z+.12,.15*r,.24,'gold',40,x,y)
  self.hoop(.89*r,z+.17,.045*r,.19,'sun',40,x,y)
  for j in range(5):
   a=2*pi*j/5
   for k in range(15):
    d=(.22+.57*(k+.5)/15)*r
    width=(.425-.401*k/15)*r
    self.box(x+d*sin(a),y+d*cos(a),z+.24,width,.045*r,.16,'gold','z',-degrees(a))
   self.beam(x+.12*r*sin(a),y+.12*r*cos(a),x+.6*r*sin(a),y+.6*r*cos(a),z+.325,.043*r,.03,'sun')
  self.box(x,y,z+.28,.56*r,.56*r,.17,'warm','z',45)

models={}
def write():
 with ZipFile(pack,'w',ZIP_DEFLATED,compresslevel=8) as f:
  def emit(name,o):f.writestr(name,json.dumps(o,separators=(',',':'),ensure_ascii=False))
  emit('pack.mcmeta',{'pack':{'description':'小布湾 · 西湾田园水岸','min_format':[97,1],'max_format':[97,1]}})
  f.writestr('assets/westbay/textures/item/enamel.png',paint())
  for name,m in models.items():
   emit('assets/westbay/items/'+name+'.json',{'model':{'type':'minecraft:model','model':'westbay:item/'+name}})
   emit('assets/westbay/models/item/'+name+'.json',{'textures':{'coat':'westbay:item/enamel','particle':'#coat'},'elements':m.parts})
 print({name:len(m.parts) for name,m in models.items()})

from math import *
def rod(m,a,b,r,c,w=None):
 x,y,z=a;u,v,t=b
 m.box((x+u)/2,(y+v)/2,(z+t)/2,w or r,r,dist(a,b)+.012,c,'y',degrees(atan2(u-x,t-z)),-degrees(atan2(v-y,hypot(u-x,t-z))))
def roof(m,x,y,z,r,col,n=44):
 for layer,(ra,rb,dh) in enumerate([(1,.72,.32),(.72,.36,.68),(.36,.04,.78)]):
  for i in range(n):
   t=tau*i/n;d=(ra+rb)*r/2
   m.box(x+d*sin(t),y+dh/2,z+d*cos(t),2*ra*r*tan(pi/n)+.006,.105,hypot((ra-rb)*r,dh)+.05,col if (i//(n//11))%2==0 else 'cream','y',degrees(t),degrees(atan2(dh,(ra-rb)*r)))
  y+=dh
 m.ring(r,y-1.84,.1,.14,'gold',n) if x==z==0 else None
 m.box(x,y+.14,z,.2,.42,.2,'brass')
 m.box(x,y+.35,z,.31,.31,.31,'sun','y',45)

def decor():
 # counters with canvas fluting and scallops
 for k,c in [('fruit','red'),('floral','jade'),('pantry','amber')]:
  m=Model(k,4)
  for side in (-1,1):
   for j in range(13):
    x=(j-6)*.398;col=c if j%2==0 else 'cream'
    m.box(x,2.93,side*.84,.407,.095,1.86,col,'x',side*24)
    m.box(x,2.43,side*1.69,.4,.33,.108,col)
    m.box(x,2.25,side*1.69,.257,.257,.104,col,'z',45)
    m.box(x,2.59,side*1.765,.407,.051,.07,'gold')
   for sign in [-1,1]:
    m.box(side*2.1,1.4,sign*1.19,.16,2.8,.16,'wood')
    m.box(side*2.1,.27,sign*1.19,.28,.54,.26,'teal')
    m.box(side*2.1,2.52,sign*1.19,.23,.15,.23,'gold')
   m.beam(side*2.1,2.11,side*1.55,2.62,1.19,.1,.095,'toast')
  m.box(0,3.3,0,5.33,.156,.16,'brass')
  m.box(0,1.036,1,4.72,.09,1.15,'toast')
  for i in range(3):
   x=(i-1)*1.35
   m.box(x,1.19,1,1.21,.26,1,'wood')
   for j in range(2):m.box(x,1.12+.14*j,1.52,1.25,.09,.063,'toast')
   for j in range(6):
    u=x+(.33*(j%3-1));v=.81+.35*(j//3)
    if k=='floral':
     m.box(u,1.55,v,.05,.63,.05,'leaf')
     m.box(u,1.84,v,.266,.22,.22,['peach','cream','sun'][i],'y',43*j)
     m.box(u+.09,1.61,v,.18,.09,.05,'lime','z',30)
    else:
     m.box(u,1.395+.035*(j%2),v,.305,.258,.28,(['red','lime','amber'] if k=='fruit' else ['toast','white','gold'])[i],'y',43*j)
     m.box(u,1.56,v,.12,.065,.069,'leaf','z',-25)
 # fruit clumps
 for k in ['apple','grape','berry']:
  m=Model(k,1.7)
  for j in range(3):
   x=(j-1)*.35;z=.5*(j%2);y=.19*(j%2)
   c={'apple':'red','grape':'grey','berry':'cherry'}[k]
   if k=='grape':
    for i in range(3):
     for u in range(3-i):m.box(x+(u-1+i*.5)*.12,y+.33-i*.139,z,.151,.159,.163,c,'y',29*i)
   else:
    m.box(x,y+.19,z,.295,.289,.286,c,'y',32*j)
    m.box(x,y+.305,z,.24,.104,.236,c,'y',44*j)
    m.box(x+.06,y+.24,z+.15,.05,.047,.028,'warm')
   m.box(x,y+.405,z,.04,.14,.046,'wood')
   m.box(x+.082,y+.454,z,.21,.075,.119,'lime','z',25)
 # outdoor furniture
 m=Model('seat',2)
 for side in [-1,1]:
  m.beam(-.51,.03,.53,.73,side*.422,.073,.082,'wood')
  m.beam(.46,.03,-.47,.79,side*.422,.071,.082,'brass')
  m.box(.02,.692,side*.448,1.04,.083,.1,'toast')
 m.box(0,.48,0,.968,.13,.91,'teal')
 for i in range(6):
  m.box(-.435-.05*i,.597+.135*i,0,.105,.12,.92,'toast','z',18)
 m.box(-.505,1.05,0,.166,.292,.87,'cream','z',18)
 m=Model('shade',4)
 m.box(0,1.42,0,.119,2.84,.119,'wood')
 roof(m,0,2.52,0,2.26,'red')
 m=Model('string',6)
 for j in range(20):
  x=.4*j-4
  m.beam(x,.042*x*x,x+.4,.042*(x+.4)**2,0,.035,.035,'leather')
  if j%2:
   m.box(x,.042*x*x-.097,0,.077,.249,.07,'navy')
   m.box(x,.042*x*x-.28,0,.176,.204,.175,'sun','y',35)
 # Roofed canvas tents
 for k,c in [('sage','jade'),('ochre','amber')]:
  m=Model(k,4)
  for d in [-1,1]:
   m.box(d*1.28,1.67,0,4.26,.121,4.86,c,'z',-d*52)
   for z in [-2.42,2.42]:
    m.beam(0,3.4,d*2.63,.02,z,.16,.151,'cream')
    m.beam(0,3.4,d*3.06,.02,z+.34*(1 if z>0 else -1),.038,.04,'toast')
   for i in range(15):
    x=(i+.5)*.165
    m.box(d*x,(3.27-1.3*x)/2,-2.29,.17,3.27-1.3*x,.1,'cream')
    if i>7:m.box(d*x,(3.27-1.3*x)/2,2.28,.17,3.27-1.3*x,.13,'cream')
   m.box(d*1.04,1.09,2.335,.194,2.33,.17,'toast','z',d*-13)
  m.box(0,3.43,0,.125,.132,5.55,'wood');m.box(0,2.65,2.39,.26,.35,.22,'sun')
 # curved waterfront gateway
 m=Model('entry',4)
 for i in range(24):
  a=pi*i/24;b=a+pi/24
  for o,w,d,c in [(0,.4,.84,'teal'),(-.15,.09,.92,'gold')]:
   m.beam(2.78*cos(a),.94*sin(a)+o,2.78*cos(b),.94*sin(b)+o,0,w,d,c)
 for xx in (-2.47,2.47):
  m.box(xx,-.38,0,.12,.76,.12,'brass');m.box(xx,-.91,0,.38,.42,.38,'sun')
 m.medal(0,.89,.29,.65)
 # two accessible fishing rafts and the three-seat launch share detailing
 m=Model('launch',3)
 for i in range(22):
  z=(i-10.5)*.19;w=1.21-.75*(abs(z)/2.1)**4
  m.box(0,.04,z,w*2,.26,.21,'wood')
  for d in (-1,1):
   for y,c,ht in [(.12,'teal',.48),(.39,'cream',.09),(.474,'gold',.08)]:
    m.box(d*w,y,z,.128,ht,.225,c)
 for d in [-1,1]:
  m.box(0,.29,d*2.03,1.49,.4,.12,'teal')
  m.box(0,.48,d*2.03,1.58,.08,.17,'gold')
  for z in [-1.27,1.39]:
   m.box(d*.92,1.18,z,.076,2.12,.083,'brass')
   m.box(d*.92,1.989,z,.127,.135,.12,'sun')
 for j in range(11):
  u=(j-5)*.229
  m.box(u,2.37-.164*u*u,0,.242,.089,3.42,'jade' if j%2==0 else 'cream','z',-u*17)
  for d in [-1,1]:m.box(u,2.29-.164*u*u,d*1.71,.239,.155,.07,'gold')
 for x,z in [(0,-.86),(-.53,.68),(.53,.68)]:
  m.box(x,.38,z,.83,.16,.69,'toast')
  m.box(x,.64,z+.34,.83,.47,.1,'cream')
 m=Model('buoy',1)
 m.hoop(.339,0,.146,.137,'red',32)
 for i in range(4):m.box(.34*sin(pi*i/2),.34*cos(pi*i/2),0,.162,.18,.157,'white','z',90*i)
 m=Model('lanternpost',3)
 m.box(0,1.31,0,.159,2.62,.159,'wood')
 m.box(0,.36,0,.35,.72,.35,'teal')
 for j in [0,1.75]:
  m.box(0,.72+j,0,.32,.076,.32,'gold')
 m.box(0,2.866,0,.4,.755,.4,'sun')
 for d in [-1,1]:
  for v in [-1,1]:m.box(.23*d,2.87,.23*v,.056,.804,.056,'brass')
 m.box(0,3.29,0,.725,.096,.725,'teal')
 for j in range(4):m.box(0,3.38+j*.078,0,.55-.13*j,.085,.55-.13*j,'teal')
 m.box(0,3.73,0,.118,.139,.119,'gold')
decor()
if __name__=='__main__':write()
