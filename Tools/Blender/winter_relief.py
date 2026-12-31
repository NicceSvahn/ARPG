"""Distinctive architectural remnants of a roadside chapel. Loaded by winter.py."""
def leaf(x,y,z,length,w,tilt,k='Silverstone'):
 # Ridged carved foliage. The stem emerges from the stone before its tip curls away.
 start=len(verts)
 solid([[ (a*t*w,b1*w,h*length) for a,b1 in [(-1,0),(-.39,-.314),(0,-.62),(.38,-.306),(1,0),(0,.32)]] for h,t in [(0,.14),(.32,.44),(.68,.986),(.81,.758),(.996,.07)]],k)
 relocate(start,(x,y,z),ry=tilt)
def cinquefoil(x,y,z,r,metal=False):
 k='Bronze' if metal else 'Rock'
 disk('Basalt',(x,y+.063,z),(x,y,z),r,32)
 for j in range(5):
  t=j*tau/5
  X=x+r*.548*sin(t);Z=z+r*.548*cos(t)
  hoop(k,X,y-.013,Z,r*.337,r*.063)
  leaf(x,y-.01,z,r*.739,r*.141,t,k)
 hoop(k,x,y,z,r,r*.084,48)
 disk(k,(x,y+.01,z),(x,y-.068,z),r*.195,10)
def stonepath(fn,n,d,finish=1):
 for j in range(n):
  t0=j/n;t1=(j+1)/n
  def step(y,trim):
   return [(*fn(u,a)[:1],y,fn(u,a)[1]) for u,a in [(t0+.002+trim*.26,trim),((t0+t1)*.5,trim),(t1-.002-trim*.26,trim),(t1-.002-trim*.26,1-trim),((t0+t1)*.5,1-trim),(t0+.002+trim*.26,1-trim)]]
  solid([step(-d,.079),step(-d+.036,0),step(d-.036,0),step(d,.079)],R.choice(['Slate','Rock','Granite']))
  if finish and j>=n//2:
   x,z=fn((t0+t1)*.5,1)
   a,b1=fn(t0,1);u,v=fn(t1,1)
   i=len(verts);cap(0,0,-.013,hypot(u-a,v-b1)*.599,d*1.107,rand(.089,.159))
   relocate(i,(x,0,z),ry=-atan2(v-b1,u-a))
def lancet(s,u,t):
 a=u*.957
 return s*((2.038+.273*t)*cos(a)-1.122),2.441+(2.038+.273*t)*sin(a)
def arcade():
 for j in range(3):stone((j-1)*.892,0,j*.003,.886,.708,.473,False)
 stone(0,0,.446,2.788,.756,.19,False,'Slate')
 cap(0,0,.615,1.017,.419,.142,sharp=.491)
 for s in [-1,1]:
  for j in range(5):
   stone(1.113*s,0,.619+j*.361,.412,.592,.358,False)
  for y in [-.277,.277]:
   turned('Slate',1.004*s,y,.622,[(0,.149),(.118,.142),(.141,.109),(.184,.117),(.227,.082),(1.572,.083),(1.668,.117),(1.728,.151),(1.821,.148)],12)
   for z in [.787,2.253]:circle('Granite',1.004*s,y,z,.114,.021)
  stone(1.108*s,0,2.331,.591,.862,.144,False,'Granite')
  stonepath(lambda u,t:lancet(s,u,t),7,.321)
  for y in [-.32,.32]:
   for w,r in [(.197,.037),(.815,.026)]:
    stroke('Slate',[(lancet(s,u/30,w)[0],y,lancet(s,u/30,w)[1]) for u in range(31)],r)
  for j in range(4):
   leaf(1.073*s,-.351,2.192,.229,.045,(j-1.6)*.431)
  cap(s*1.222,.017,2.431,.247,.421,.123)
  icicles(s*1.221,-.4,2.496,.259,3)
 # The tracery sits behind the carved stone front.
 for s in [-1,1]:
  x=s*.459
  arc('Rock',(x,0,2.084),.453,.581,.071,'xz')
  arc('Silverstone',(x,-.062,2.084),.454,.579,.019,'xz')
  if s>0:
   for j in range(2):
    X=.295+j*.316
    tube('Iron',[(X,0,.697,.023),(X,0,1.27,.022),(X-.034,-.025,1.74,.021),(X-.109,-.121,2.054,.018)])
   beam('Iron',(.068,0,1.473),(.877,0,1.491),.051)
  else:
   beam('Iron',(-.81,0,.652),(-.736,.104,1.356),.042)
   tube('Iron',[(-.302,0,.671,.023),(-.336,0,1.017,.022),(-.449,-.064,1.221,.019)])
  icicles(x,0,2.657,.27,4)
 turned('Rock',0,0,.632,[(0,.142),(.173,.121),(.209,.077),(1.389,.076),(1.416,.11),(1.477,.121)],12)
 hoop('Slate',0,0,3.051,.419,.084)
 for j in range(5):
  a=tau*j/5
  hoop('Granite',.228*sin(a),-.021,3.051+.228*cos(a),.161,.031)
 for s in [-1,1]:stroke('Slate',[(0,0,3.417),(.191*s,0,3.661),(.116*s,0,4.026)],.061)
 stone(0,0,3.989,.428,.792,.406)
 cinquefoil(0,-.398,4.177,.179,True)
 shards(-1.236,-.332,17,.619)
 drift(.919,-.374,.868,.488,.317)
arcade()
done('Window_Snow_Lancet_01','Architecture/Windows',[[0,0,.341,2.652,.718,.682],[0,0,1.546,2.419,.414,1.705],[0,0,2.908,1.917,.543,1.041]])
def rosette_pier(shattered):
 for z,w,h,k in [(0,1.237,.177,'Slate'),(.158,1.114,.204,'Granite'),(.343,.955,.139,'Basalt')]:
  stone(0,0,z,w,w,h,False,k)
 for j in range(4 if shattered else 7):
  h=.414*j+.461
  turned(R.choice(['Rock','Slate','Granite']),0,0,h,[(0,.389),(.041,.407),(.359,.409),(.409,.384)],12)
 for j in range(8):
  a=j*pi/4
  h=rand(1.241,1.97) if shattered else 2.814
  x,y=.367*sin(a),-.367*cos(a)
  turned(R.choice(['Slate','Rock']),x,y,.45,[(0,.122),(.111,.119),(.147,.083),(.297,.091),(.329,.071),(h-.148,.083),(h-.07,.109),(h,.111)],12)
  if shattered:cap(x,y,h+.401,.147,.147,.104)
  else:
   i=len(verts)
   for s in [-1,1]:
    leaf(s*.041,-.425,2.764,.473,.109,s*.529)
    arc('Granite',(s*.191,-.445,3.128),.089,.091,.029,'xz',1.661*pi)
   leaf(0,-.478,2.711,.547,.084,0)
   relocate(i,rz=a)
 if shattered:
  stone(0,0,2.069,.519,.487,.179,False)
  cap(0,0,2.158,.469,.403,.291)
  shards(.236,-.476,28,.791)
 else:
  stone(0,0,3.217,1.013,1.011,.172,False,'Slate')
  stone(0,0,3.373,1.106,1.102,.483,False,'Rock')
  stone(0,0,3.844,1.283,1.306,.167,True,'Slate')
  for j in range(4):
   i=len(verts)
   cinquefoil(0,-.559,3.631,.208)
   for s in [-1,1]:
    for k in range(2):
     leaf(.303*s,-.547,3.421,.419,.077,s*(.432 if k else -.134))
   icicles(.053,-.647,3.981,.702)
   relocate(i,rz=j*pi/2)
  cap(-.438,-.468,.446,.317,.209,.154)
 drift(-.293,-.583,.687,.356,.188)
for shattered in [False,True]:
 rosette_pier(shattered)
 done('Pillar_Snow_'+('Fractured' if shattered else 'Cinquefoil')+'_01',posts,[[0,0,.231,1.133,1.133,.462],[0,0,1.297 if shattered else 2.207,.871,.871,1.644 if shattered else 3.487]])
def wicket():
 for j in range(8):
  x=(j-3.5)*.216
  timber((x,0,.018),(x,0,2.251-.333*x*x),.107,False,False,'BogOak')
 for z in [.316,1.688]:
  box('Iron',0,-.124,z,1.72,.068,.123)
  rivets(-.737,-.159,z,9,.182,'Bronze')
  for s in [-1,1]:
   for a in [-1,1]:
    stroke('Iron',[(s*.661,-.147,z),(s*.506,-.139,z+.081*a),(s*.352,-.133,z+.217*a)],.029)
    hoop('Iron',.281*s,-.142,z+.186*a,.086,.024)
  cap(-.321,-.139,z+.067,.539,.062,.047)
 for s in [-1,1]:timber((s*.727,.136,.241),(-s*.722,.137,1.904),.064)
 cinquefoil(0,-.124,1.053,.261,True)
 hoop('Iron',0,-.203,.891,.192,.023)
 disk('Bronze',(0,-.123,1.062),(0,-.232,1.062),.043,12)
 for x in [-.691,-.349,0,.346,.689]:cap(x,0,2.228-.336*x*x,.221,.128,.097)
wicket()
relocate(0,(-.091,-1.082,.182),rx=-1.455,rz=-.149)
drift(.519,-.189,.671,1.137,.203)
shards(-.593,.712,19,.551)
done('Door_Snow_Fallen_01',scatter)
def shrine():
 for i in range(3):
  stone(0,0,i*.179,1.157-i*.129,.913-i*.117,.182,i==2)
 for j in range(4):stone(0,0,.531+j*.386,.721,.548,.392,False,'Slate')
 for s in [-1,1]:
  timber((.267*s,-.319,.561),(.267*s,-.323,2.011),.062)
  timber((s*.603,-.067,1.941),(0,-.067,2.613),.091,False,False)
  beam('BogOak',(.302*s,-.278,1.576),(.487*s,-.267,1.976),.084)
  for j in range(4):
   i=len(verts);box(R.choice(woodland),0,0,0,.244,.954,.061)
   relocate(i,(s*(j+.5)*.152,0,2.657-(j+.5)*.166),ry=.838*s)
  i=len(verts);cap(0,0,0,.526,.521,.183,sharp=.369)
  relocate(i,(.314*s,0,2.344),ry=.819*s)
  icicles(.561*s,-.407,2.116,.162)
 timber((-.594,-.293,2.009),(.597,-.293,2.009),.086)
 timber((0,-.55,2.68),(0,.55,2.68),.054)
 cinquefoil(0,-.312,1.532,.184,True)
 timber((-.518,-.416,.951),(.521,-.416,.951),.081)
 cap(.331,-.446,1.014,.204,.108,.089)
 for j in range(4):
  x=j*.116-.192
  h=[.119,.201,.154,.087][j]
  z=1.029
  solid([[(x+r*cos(a),-.418+r*sin(a),z+q+.006*cos(4*a+j)+.003*sin(9*a)) for a in (i*tau/24 for i in range(24))] for r,q in [(.047,0),(.042,.021),(.039,h-.016),(.042,h),(.034,h+.003),(.019,h-.019),(.007,h-.021)]],'Ivory')
  tube('Ink',[(x,-.418,z+h-.02,.004),(x+.003,-.418,z+h+.004,.004),(x-.004,-.417,z+h+.014,.002)])
  for t in range(5):
   a=-pi+rand(.112,3.012)
   X=x+.039*cos(a);Y=-.418+.039*sin(a)
   H=rand(.032,h*.92)
   tube('Ivory',[(X,Y,z+h-.008,.01),(X,Y,z+h-H*.566,.004),(X,Y,z+h-H,.008),(X,Y,z+h-H-.006,.003)])
  oval('Ivory',x,-.429,1.028,.067,.068,.011,14)
  if j==1:
   for m in range(3):
    X=x-.024+m*.025
    tube('Ivory',[(X,-.459,1.026,.018),(X,-.496,1.02,.013),(X,-.5,.994,.009),(X,-.502,.951+.023*m,.006),(X,-.502,.943+.023*m,.009)])
 drift(.109,-.473,.677,.391,.283)
shrine()
done('Shrine_Snow_Wayside_01','Props/Ritual',[[0,0,1.131,.916,.781,2.262]])
# Half-collapsed bell yoke, split along the right cheek.
for s in [-1,1]:
 upright(s*.786,0,2.452 if s<0 else 1.923,.142)
 timber((s*.788,-.796,.067),(s*.781,.791,.067),.096,False,True)
 for v in [-1,1]:timber((s*.782,v*.697,.117),(s*.786,0,1.238),.079)
timber((-1.119,0,2.427),(1.143,0,1.91),.144,True,True)
i=len(verts)
turned('Verdigris',0,0,0,[(0,.474),(.033,.472),(.067,.414),(.181,.363),(.451,.277),(.577,.274),(.651,.201),(.692,.13),(.701,.068),(.619,.072),(.58,.184),(.469,.216),(.154,.307),(.026,.395)],36)
for h,r in [(.041,.457),(.159,.376),(.467,.28),(.517,.28)]:circle('Bronze',0,0,h,r,.013)
hoop('Iron',0,0,.781,.118,.032)
disk('Iron',(0,0,.643),(0,0,-.051),.031)
oval('Bronze',0,0,-.047,.082,.084,.093)
cap(.094,0,.608,.239,.226,.103)
relocate(i,(-.302,0,1.127),ry=.158)
chain((-.164,0,1.99),(-.164,0,2.238),3,.064)
icicles(.288,-.132,2.177,.336)
drift(-.491,-.314,.774,.614,.249)
done('Bell_Snow_Yoke_01','Architecture/Yard',[[0,0,1.12,1.806,.412,2.24]])
