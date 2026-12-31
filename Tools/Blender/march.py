support=part.with_name('northern.py')
exec(compile(support.read_text(encoding="utf-8-sig"),str(support),'exec'))
"""Boundaries between crofts and the old kings' road."""
walls='Architecture/Walls'
bastion='Architecture/Fortifications'
road='Architecture/Roadside'
def fieldrock(x,y,z,w,d,h):
 # Uneven dry-set courses, broad beds and clipped arrises.
 a=rand(-.071,.071)
 def sp(f):return copysign(abs(f)**.54,f)
 path=[(w*sp(cos(t))*.5,d*sp(sin(t))*.5,rand(.938,1.043)) for t in (tau*i/14 for i in range(14))]
 solid([[(x+r*k*(u*cos(a)-v*sin(a)),y+k*r*(v*cos(a)+u*sin(a)),z+h*t+rand(-.016,.016)) for u,v,k in path] for r,t in [(.721,0),(.971,.209),(1,.601),(.821,.921),(.501,1)]],R.choice(stones+['LichenGrey','Rock']))
def low(w,snow,breach=False):
 for j in range(4):
  n=round(w/.491)+j%2
  left=-w*.5
  for i in range(n):
   x=w*((i+1)/n-.5)+(rand(-.117,.117) if i+1<n else 0)
   if not (breach and abs((x+left)*.5)<.398+j*.089 and j>0):
    fieldrock((left+x)/2,rand(-.026,.027),.233*j,x-left+.031,.65-.054*j,.267)
    if snow and j==3:cap((left+x)*.5,0,.91,(x-left)*.639,.284,rand(.109,.201))
    if not snow and j==3:
     for t in range(3):lump('LichenGrey',rand(left,x),-.078,.947,.102,.116,.039)
   left=x
 for j in range(round(5*w)):
  x=rand(-w*.48,w*.48);y=R.choice([-1,1])*rand(.258,.355)
  lump(R.choice(stones),x,y,.047,.106,.093,.076)
  if j%4==0:
   for m in range(11):
    X=x+rand(-.054,.064)
    tube(R.choice(['Olive','Reed','Bud']),[(X,y,.018,.012),(X+.043,y+.023,rand(.081,.221),.006),(X+rand(.048,.107),y+.041,.239,.001)],4)
 if snow:drift(.317,-.238,w*.326,.407,.217)
for w in [2,4]:
 for snow in [0,1]:
  low(w,snow)
  done('Wall_Fieldstone_'+('Snow_' if snow else '')+str(w*100)+'_01',walls,[[0,0,.47,w,.583,.94]])
low(4,False,True)
done('Wall_Fieldstone_Breach_400_01',walls,[[1.393*s,0,.44,1.194,.593,.88] for s in [-1,1]])
i=len(verts);low(2,False);relocate(i,(0,.719,0))
i=len(verts);low(2,False);relocate(i,(-.793,-.361,0),rz=pi/2)
done('Corner_Fieldstone_01',walls,[[0,.723,.461,1.989,.561,.922],[-.784,-.531,.46,.567,1.821,.921]])
def pier(x,y,snow):
 for j in range(5):fieldrock(x,y,j*.309,.714-j*.03,.704-j*.03,.328)
 stone(x,y,1.511,.769,.759,.186,snow,'Slate')
 if not snow:
  turned('Granite',x,y,1.689,[(0,.281),(.05,.241),(.084,.184),(.144,.139)],8)
  oval('Rock',x,y,1.928,.173,.173,.179,14)
 box('Iron',x,y-.327,1.143,.211,.061,.267)
 hoop('Iron',x,y-.414,1.106,.094,.018)
 disk('Bronze',(x,y-.353,1.197),(x,y-.442,1.197),.027)
for j in range(2):
 pier(0,0,j)
 done('Pier_Fieldstone_'+('Snow' if j else 'Ball')+'_01','Architecture/Pillars','box')
for s in [-1,1]:
 pier(1.727*s,0,False)
 i=len(verts)
 for j in range(9):
  x=.122+j*.129;z=1.02+.31*(j/8)**2
  box('PineGrey',x,0,z*.5+.132,.112,.071,z)
  turned('BogOak',x,0,z+.124,[(0,.063),(.047,.063),(.164,.003)],4)
 for z in [.296,.913]:
  box('Elm',.689,.061,z,1.267,.067,.111)
  box('Iron',.995,-.046,z,.842,.033,.073)
  rivets(.619,-.068,z,4,.236,'Bronze')
 beam('BogOak',(1.289,.067,.324),(.101,.067,.872),.064)
 relocate(i,rz=0 if s==1 else pi)
box('Iron',0,-.077,.739,.399,.087,.076)
hoop('Bronze',0,-.128,.655,.074,.013)
done('Gate_Farm_Double_01','Architecture/Gates','box')
def merlon(x,z,w,snow):
 stone(x,0,z,w,.937,.368,False)
 stone(x,0,z+.356,w+.083,1.003,.149,snow,'Slate')
def rampart(snow,slit):
 for j in range(9):
  z=j*.377
  step=j in [0,1,7,8]
  D=.822+(.167 if step else 0)
  for s in [-1,1]:
   gap=.081 if slit and 3<=j<=5 else .004
   mid=rand(.811,1.227)
   if j%2:
    stone(s*(mid+gap)*.5,0,z,mid-gap,D,.374,False)
    stone(s*(1+mid*.5),0,z,1.995-mid,D,.374,False)
   else:
    for m in range(3):
     w=(1.994-gap)/3
     stone(s*(gap+(m+.5)*w),0,z,w-.003,D,.373,False)
  if not (slit and 3<=j<=5):box('Basalt',0,0,z+.188,3.951,D-.134,.392)
 if slit:
  for s in [-1,1]:
   for t in [-1,1]:box('Slate',.158*s,.417*t,1.696,.149,.143,1.178)
   for z in [1.052,2.351]:stone(0,.438*s,z-.091,.619,.208,.18,False,'Granite')
 for j in range(5):
  x=(j-2)*.8
  for s in [-1,1]:
   solid([[(x+w,y*s,z) for w,y in [(-r,.383),(r,.383),(r,d),(-r,d)]] for r,d,z in [(.104,.526,2.611),(.135,.633,2.818),(.174,.706,3.167)]],'Granite')
  stone(x,0,3.186,.791,1.433,.236,snow and j%2==1,'Slate')
 for j in range(3):merlon((j-1)*1.493,3.414,.869,snow)
 if snow:
  drift(-.486,-.481,1.221,.524,.338)
  cap(-.447,-.481,.716,1.352,.126,.091)
  icicles(-.448,-.714,3.453,.493)
for s in [0,1]:
 rampart(s,True)
 done('Rampart_'+('Snow' if s else 'ArrowSlit')+'_400_01',bastion,[[0,0,1.981,4,.919,3.962]])
for j in range(11):
 n=14
 for m in range(n):
  a=tau*(m+.5*(j%2))/n
  radius=1.309-.016*j+.179*(j in [0,1,9,10])
  solid([[(r*cos(a+t),r*sin(a+t),j*.364+z) for r,t in [(radius-.417,-h),(radius-cut,-h),(radius-cut,h),(radius-.417,h)]] for z,cut,h in [(.006,.026,pi/n-.024),(.031,0,pi/n-.004),(.332,0,pi/n-.004),(.359,.031,pi/n-.026)]],R.choice(stones))
for j in range(7):
 i=len(verts)
 merlon(0,4,.659,False)
 relocate(i,(1.004*cos(j*tau/7),1.004*sin(j*tau/7),0),rz=j*tau/7+pi*.5)
disk('Slate',(0,0,3.841),(0,0,4),1.19,28)
done('Turret_Round_01',bastion,'round')
for j in [0,1]:
 for i in range(17):
  x=(i-8)*.229
  h=rand(2.506,3.03)
  tube(R.choice(woodland),[(x,0,0,.121),(x,0,.811,.12),(x,.034,h-.288,.116),(x,.054,h-.118,.082)],9)
  tube('Break',[(x,.054,h-.126,.084),(x+.009,.064,h+.16,.002)],9)
  if j:cap(x,.063,h,.091,.092,.111)
 for z in [.531,1.998]:
  timber((-1.966,-.137,z),(1.967,-.137,z),.082,False,j)
  rivets(-1.833,-.222,z,17,.229)
 for s in [-1,1]:timber((s*1.572,.697,0),(s*1.561,.069,1.869),.088)
 done('Palisade_'+('Snow' if j else 'Oak')+'_400_01',bastion,[[0,0,1.321,3.93,.361,2.642]])
for j in range(3):
 x=(j-1)*1.457
 for s in [-1,1]:timber((x,s*.687,0),(x,-s*.589,1.288),.083)
timber((-1.727,0,.666),(1.719,0,.666),.132)
for i in range(10):
 x=(i-4.5)*.331
 tube('PineGrey',[(x,.497,.428,.059),(x,-.436,.811,.059),(x,-.993,1.066,.051)],8)
 tube('Break',[(x,-.991,1.065,.054),(x,-1.233,1.194,.001)],8)
done('Barricade_Road_01',bastion,'box')
