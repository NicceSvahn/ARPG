support=part.with_name('northern.py')
exec(compile(support.read_text(encoding="utf-8-sig"),str(support),'exec'))

rock='Nature/Outcrops'
under='Nature/Understory'
grove='Nature/Deciduous'
up=V((0,0,1))
def rad(a):return V((cos(a),sin(a),0))
def slab(x,y,z,w,d,h,angle,snow=False,k=None,cover=True):
 # Each fracture has a persistent azimuth, a tilted bedding plane and uneven shoulders.
 i=len(verts)
 N=13
 def sp(t):return copysign(abs(t)**.68,t)
 phase=rand(0,6)
 path=[]
 for j in range(N):
  a=tau*(j+rand(-.24,.24))/N
  path.append((sp(cos(a))*rand(.854,1.086),sp(sin(a))*rand(.859,1.086),rand(-.048,.052)))
 dx,dy=rand(-.17,.17),rand(-.145,.145)
 def row(t,r):
  return [(w*(X*r+t*dx+.046*sin(Y*7+phase+t*4)),d*(Y*r+t*dy+.053*cos(X*4+phase+t*6)),h*(t+.115*X*r-.052*Y*r+q*r)) for X,Y,q in path]
 base=k or R.choice(['Rock','Slate','Granite','Silverstone'])
 solid([row(t,r) for t,r in [(0,.868),(.157,1),(.553,.946),(.791,.814),(.965,.665),(1,.381)]],base)
 if cover:
  mat='Snow' if snow else R.choice(['LichenGrey','Olive','Bud'])
  solid([row(t,r) for t,r in [(.841,.724),(.963,.692),(1.013,.594),(1.046,.404),(1.057,.136)]],mat)
  for j in range(10):
   a=phase+j*2.39;r=rand(.44,.638)
   X,Y=r*cos(a),r*sin(a)
   X1,Y1=w*(X+dx),d*(Y+dy)
   Z=h*(.983+.115*X-.052*Y)
   if snow:cap(X1,Y1,Z,w*.213,d*.237,h*rand(.086,.193),a)
   else:lump(R.choice(['LichenGrey','Bud','Olive']),X1,Y1,Z,w*.169,d*.185,h*.068)
 relocate(i,(x,y,z),rz=angle)
def boulders(snow):
 state=R.getstate()
 slab(0,0,0,1.112,.94,1.601,.44,snow,'Granite')
 slab(-.731,-.46,0,.681,.553,.618,-.43,snow,'Slate')
 slab(.763,-.462,.003,.434,.519,.358,.29,snow,'Silverstone',False)
 if snow:drift(.03,-.824,1.13,.56,.337)
 done('Boulder_'+('Snow' if snow else 'Moss')+'_01',rock,'round')
 R.setstate(state)
 for j,(x,y,w,d,h) in enumerate([(-1.689,.199,.852,.91,1.95),(-.651,.11,.843,.788,2.526),(.314,.21,.728,.862,2.346),(1.289,.4,.898,.813,1.758),(1.978,.156,.651,.68,1.249)]):
  a=rand(-.414,.35)
  slab(x,y,-.04,w,d,h*.694,a,snow,'Slate',False)
  slab(x+.02,y,h*.547,w*.959,d*.961,h*.234,a,snow,'Basalt',False)
  slab(x-.091,y,h*.686,w*rand(.83,1.08),d,h*rand(.264,.421),a,snow,R.choice(['Granite','Slate','Rock']))
  slab(x+.24,-.26,0,w*.477,d*.748,h*.847,a+.7,snow,'Slate',False)
  for q in range(3):
   slab(x+rand(-.591,.576),rand(-1.419,-.93),0,rand(.206,.488),rand(.14,.46),rand(.128,.427),a+q,snow,cover=q==1)
  slab(x,-.61,0,w*.821,d*.668,h*rand(.255,.472),a+.214,snow,'Granite')
  if snow:cap(x,-.98,0,w*.87,.491,.31)
 done('Ledge_'+('Snow' if snow else 'Moss')+'_01',rock,[[-1.349,.089,.924,1.784,1.682,1.848],[.092,.133,1.096,1.378,1.571,2.192],[1.615,.16,.693,1.612,1.464,1.386],[0,-.741,.33,4.2,.751,.66]])
 for j in range(15):
  a=2.39*j;r=.27*sqrt(j);W=rand(.073,.313)
  slab(1.43*r*cos(a),r*sin(a)*.729,0,W,W*rand(.509,.96),W*rand(.519,1.11),a,snow,cover=j%3!=0)
 done('Scree_'+('Snow' if snow else 'Lichen')+'_01',rock)
boulders(False)
boulders(True)
def leaf(p,vec,w,k):
 side=vec.cross(up).normalized()*w
 normal=side.cross(vec).normalized()*w
 rows=[]
 for t,r in [(0,.08),(.377,1),(.685,.758),(1,.026)]:
  q=p+vec*t+normal*(.42*sin(pi*t))
  rows.append([tuple(q+side*r*a+normal*b*r) for a,b in [(-1,0),(0,.247),(1,0),(0,-.142)]])
 solid(rows,k)
def birch(H,r,L,snow=False,autumn=False):
 # Silvery lenticels wrap only a short arc of the tapered trunk.
 def center(t):return V((L*t*t+.115*sin(6*t),.088*sin(9*t),H*t))
 def width(t):return r*(1.021-.866*t+.445*exp(-t*28))
 tube('Limewash',[(*center(j/31),width(j/31)) for j in range(32)],14)
 for j in range(68):
  t=rand(.019,.903);a=rand(0,tau);l=rand(.231,1.531)
  tube(R.choice(['Bark','BogOak','PineGrey']),[(*(center(t)+width(t)*rad(a+l*q)+up*.007*sin(6*q+a)),width(t)*s) for q,s in [(0,.024),(.25,.113),(.683,.083),(1,.014)]],4)
 for j in range(8):
  e=rad(j*2.39)
  tube('Bark',[(*(e*r*3.1),.019),(*(center(.018)+e*r*1.25),r*.413),(*(center(.052)+e*r),r*.28),(*(center(rand(.074,.236))+e*r*.803),.008)],6)
 if snow:drift(0,0,r*3.55,r*2.87,r*1.391)
 for m in range(22):
  t=.235+.731*m/22;a=m*2.397
  p=center(t);e=rad(a);cross=rad(a+pi/2)
  length=H*rand(.177,.311)*(.972-.61*t)
  v=(e*(1.23-t)+up*(.141+.908*t))*length
  points=[p,p+v*.335+up*length*.102,p+v*.69+cross*.114,p+v]
  tube('BogOak' if m%4 else 'PineGrey',[(*q,r*b*(1.16-.637*t)) for q,b in zip(points,[.417,.28,.138,.025])],7)
  if snow and m%3:
   tube('Snow',[(*(q+up*r*w),b*r) for q,w,b in zip(points,[.36,.282,.137,.03],[.217,.226,.139,.014])],6)
  for j in range(5):
   q=points[1+j//2];side=(-1)**j
   tip=q+(e*.338+cross*side*rand(.191,.529)+up*rand(-.231,.271))*length
   knot=q.lerp(tip,.536)+up*.124
   tube('Bark',[(*q,r*.119),(*knot,r*.062),(*tip,.004)],5)
   for s in [-1,1]:
    end=tip+(cross*.163*s+e*.101-up*rand(.146,.368))*length
    line('Bark',knot,end,.007,4)
    tine=tip.lerp(knot,.45)+length*(cross*.32*s+e*.07+up*.061)
    tube('Bark',[(*knot,.009),(*tine,.006),(*(tine+e*.18-up*.112),.002)],4)
    if autumn:
     for u in range(4):
      d=rad(rand(0,tau))
      leaf(knot.lerp(end,.22+.226*u),d*rand(.117,.241)-up*.127,rand(.061,.119),R.choice(['Reed','Straw','FlaxGold','Olive']))
 name='Autumn' if autumn else 'Snow' if snow else 'Bare'
 done('Birch_'+name+'_01',grove,[[0,0,H*.306,2*r,2*r,H*.612]])
birch(6.89,.173,.628)
birch(7.87,.206,-.761,True)
birch(6.291,.155,.289,False,True)

def fern(x,y,scale,dead):
 for j in range(11):
  a=j*2.39
  e=rad(a);perp=rad(a+pi/2);p=V((x,y,0))
  rise=rand(.452,.974);span=rand(.317,.874)
  def spine(t):return p+scale*(up*rise*(1.6*t-.876*t*t)+span*t*t*e+perp*.066*sin(t*4))
  tube('Reed' if dead else 'Bud',[(*spine(t/12),scale*(.016-.0012*t)) for t in range(13)],5)
  for m in range(10):
   t=.21+.075*m
   k=R.choice(['Reed','PineGrey','Straw'] if dead else ['Bud','Fir','Olive'])
   for s in [-1,1]:
    l=scale*.181*(1-t*t)
    leaf(spine(t),l*(perp*s+e*.529+up*.178),l*.285,k)
  leaf(spine(.931),scale*(e*.135-up*.013),.027*scale,k)
fern(0,0,1.17,False)
done('Fern_Lady_01',under)
for j in range(3):fern(.426*cos(2.39*j),.326*sin(2.39*j),rand(.572,.84),True)
drift(0,0,.711,.466,.131)
done('Fern_Winter_01',under)
def cowberry(snow):
 for j in range(28):
  a=j*2.39;e=rad(a)
  p=e*rand(.089,.512)
  top=p+e*.169+up*rand(.239,.481)
  tube('BogOak',[(*p,.011),(*(p.lerp(top,.56)+up*.021),.008),(*top,.005)],5)
  for m in range(9):
   t=m/11+.22
   leaf(p.lerp(top,t),rad(a+2.39*m)*.107+up*.032,.051,R.choice(['Fir','Bud','Needle']))
  if j%3:
   for q in range(4):
    c=top+rad(a+q*2.39)*.033+up*.014*q
    vessel('Madder' if q%2 else 'Garnet',*(c-up*.024),.024,.048,[(0,.27),(.24,.83),(.5,1),(.812,.764),(1,.291)],7)
    line('Bark',c+up*.02,c+up*.025,.006,5)
  if snow and j%2==1:cap(*top,.118,.081,.047,a,.88)
 if snow:drift(0,0,.523,.398,.147)
 done('Lingonberry'+('_Snow' if snow else '')+'_01',under)
cowberry(False);cowberry(True)
def fungi(red):
 for j in range(7):
  a=2.39*j;x,y=.119*sqrt(j)*cos(a),.101*sqrt(j)*sin(a)
  h=rand(.109,.212)*1.27;r=h*rand(.389,.701)
  tube('Bone',[(x,y,0,h*.21),(x+.012,y,h*.372,h*.14),(x,y+.016,h,h*.102)],10)
  y+=.016
  if red:vessel('Ivory',x,y,h*.623,h*.217,.056,[(0,1),(.53,.674),(1,.39)],12)
  i=len(verts)
  vessel('Madder' if red else 'Chestnut',0,0,0,r,r,[(0,.95),(.08,1),(.43,.826),(.645,.447),(.712,.091)],18)
  disk('Tea' if red else 'Bone',(0,0,-.013),(0,0,.002),r*.931,18)
  for m in range(13):
   d=rad(m*tau/13)
   line('Hem',d*r*.17-up*.021,d*r*.899-up*.012,.004,4)
   if red:
    t=rand(.09,.791)
    p=d*t*r+up*r*(.716-.424*t*t)
    lump('Ivory',*p,.076*r,.064*r,.056*r)
  relocate(i,(x,y,h),rx=rand(-.213,.246),ry=rand(-.242,.251))
 done('Mushrooms_'+('FlyAgaric' if red else 'Bolete')+'_01',under)
fungi(False);fungi(True)
# Birch blowdown with torn bark, bracket fungi and exposed end grain
for snow in [False,True]:
 line('Limewash',(-1.631,0,.257),(1.428,0,.257),.246,16)
 for x in [-1.631,1.428]:
  s=copysign(1,x)
  disk('Break',(x,0,.257),(x+s*.008,0,.257),.225,16)
  for r in [.104,.179]:hoop('PineGrey',x+s*.01,0,.257,r,.005,16,True)
 for j in range(51):
  x=rand(-1.523,1.37);a=rand(0,pi)
  stroke(R.choice(['Bark','PineGrey']),[(x+.008*sin(t+a),.244*cos(a+t*.11),.257+.244*sin(a+t*.11)) for t in range(6)],rand(.008,.023),5)
 for j in range(7):
  x=[-1.11,-.962,-.771,-.594,.427,.668,.794][j]
  oval('Bone',x,-.232,.257+.081*sin(j*2.39),.148,.111,.032,14)
  oval('Chestnut',x,-.231,.274+.081*sin(j*2.39),.141,.106,.041,14)
 for j in range(3):
  x=[-1.26,.158,.612][j]
  tube('PineGrey',[(x,.112,.298,.078),(x+.164,.318,.476,.061),(x+.212,.42,.562,.041)],8)
 if snow:
  for j in range(7):cap(-1.334+j*.404,0,.462,.334,.199,.158)
  drift(.535,-.268,.938,.268,.126)
 done('Log_Birch'+('_Snow' if snow else '')+'_01','Nature/Deadwood',[[0,0,.251,3.027,.49,.502]])
