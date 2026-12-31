"""Burial architecture. Layered courses, weathered arrises and cast ornament."""
burial='Props/Burial'
ritual='Props/Ritual'
def slab(x,y,z,w,d,h,k='Slate',erosion=.013):
 # Hand chipped profile with shallow bevels. Keep top and bed horizontal.
 a=w/2;b=d/2
 t=min(h*.21,w*.061,d*.061,.034)
 edge=[(a,b-t),(a-t,b),(-a+t,b),(-a,b-t),(-a,-b+t),(-a+t,-b),(a-t,-b),(a,-b+t)]
 pts=[]
 for i,p in enumerate(edge):
  u,v=edge[(i+1)%8]
  n=ceil(hypot(p[0]-u,p[1]-v)/.097)
  for j in range(n):
   pts.append((p[0]+(u-p[0])*j/n,p[1]+(v-p[1])*j/n,rand(0,erosion)))
 solid([[(x+i*(1-(e+f)/a),y+j*(1-(e+f)/b),z+q+(rand(-.41,.41)*t if not f else 0)) for i,j,e in pts] for f,q in [(t,0),(0,t),(0,h-t),(t,h)]],k)
def spire(x,y,z,h,r):
 turned('Slate',x,y,z,[(0,r),(.07*h,r),(.11*h,r*.72),(.26*h,r*.63),(.279*h,r),(.34*h,r),(.37*h,r*.79),(.95*h,r*.157),(h,.006)],8)
 for q in [.113,.36]:circle('Bronze',x,y,z+h*q,.8*r,.009,8)
def rune(x,y,z,r,k='Bronze'):
 hoop(k,x,y,z,r,.013)
 for i in range(4):
  a=i*pi/2
  stroke(k,[(x+r*t*cos(a+o),y,z+r*t*sin(a+o)) for t,o in [(1.26,0),(.49,.54),(.16,0),(.49,-.54),(1.26,0)]],.011)
 disk(k,(x,y+.018,z),(x,y-.025,z),r*.17,8)
def gravebase():
 for z,w,d,h,k in [(0,.948,.481,.126,'Basalt'),(.126,.84,.398,.086,'Rock'),(.212,.744,.325,.06,'Slate')]:slab(0,0,z,w,d,h,k)
def archstone(w,d,z,h):
 r=w/2
 for y,k,t in [(0,'Slate',0),(-d/2,'Rock',.047),(-d/2-.022,'Basalt',.074)]:
  q=d/2 if not t else .012
  arcpts=[(cos(a*pi/24)*(r-t),z+h+sin(a*pi/24)*(r-t)) for a in range(25)]
  solid([[(x,Y,Z) for x,Z in [(t-r,z),(r-t,z)]+arcpts] for Y in [y-q,y+q]],k)
def epitaph():
 for j in range(5):
  for m in range(5-j//2):
   x=(m-(4-j//2)/2)*.076
   for d in [-.013,.014]:
    line('Silverstone',(x+d,-.147,.563-j*.046),(x+d+.01,-.147,.59-j*.046),.004)
   line('Silverstone',(x-.016,-.147,.576-j*.046),(x+.018,-.147,.576-j*.046),.005)
gravebase();archstone(.684,.22,.21,.671);rune(0,-.153,.843,.161)
epitaph()
done('Gravestone_Seal_01',burial,'box')
gravebase()
slab(0,0,.24,.247,.254,1.214,'Rock')
slab(0,0,.91,.927,.241,.205,'Granite')
hoop('Slate',0,0,1.012,.302,.061)
rune(0,-.14,1.012,.109)
for d in [-1,1]:
 slab(d*.402,0,.889,.142,.294,.249)
slab(0,0,1.398,.322,.292,.122)
done('Gravestone_Cross_01',burial,'box')
for s in [-1,1]:
 beam('Umber',(0,0,0),(.029,0,1.228),.109,.115) if s==1 else beam('Chestnut',(-.4,-.067,.729),(.412,-.067,.864),.106,.048)
for j in range(5):
 stroke('Twine',[(-.103,-.113,.85-j*.018),(.081,-.109,.84-j*.021),(.09,.064,.74+j*.022),(-.08,.067,.75+j*.019),(-.103,-.113,.85-j*.018)],.008)
for i in range(14):lump(R.choice(['Rock','Slate','Granite']),rand(-.25,.25),rand(-.137,.134),.056,.121,.092,rand(.06,.172))
done('Marker_Pauper_01',burial)
for j in range(46):
 a=j*2.39;r=.47*(1-j/49)**.63
 lump(R.choice(['Slate','Rock','Ash','Granite']),r*cos(a),r*sin(a),.089+j*.014,rand(.136,.216),rand(.12,.2),rand(.082,.137))
done('Cairn_Fieldstone_01',burial,'round')
def coffin(lid=False):
 path=[(-.236,-.994),(.236,-.994),(.407,.505),(.268,1.01),(-.268,1.01),(-.407,.505)]
 for i,(x,y) in enumerate(path):
  a,c=path[(i+1)%6]
  for j in range(4 if not lid else 1):
   box(wood[(i+j)%3],(x+a)/2,(y+c)/2,.098+j*.105 if not lid else .024,hypot(x-a,y-c),.052,.102 if not lid else .046,.009,atan2(c-y,a-x))
  nail(x,y,.465 if not lid else .052)
 solid([[(x,y,z) for x,y in path] for z in [0,.054]],'Umber')
 for j in range(14):
  y=(j-6.5)*.14;w=min(.235+.114*(y+1),.266+.275*(1-y))
  box(wood[j%4],0,y,.057,2*w,.138,.049,.008)
 if lid:
  box('Bronze',0,.239,.088,.048,1.092,.024)
  box('Bronze',0,.508,.09,.432,.054,.027)
  circle('Bronze',0,.51,.099,.149,.01)
 else:
  for t in [-.62,.42]:
   for s in [-1,1]:
    x=(.235+.114*(t+1)+.024)*s
    box('Iron',x,t,.236,.043,.081,.443,.008,-s*.105)
    hoop('Iron',x+s*.031,t,.185,.092,.012,side=True)
coffin()
done('Coffin_Open_01',burial,'box')
coffin(True)
done('Coffin_Lid_01',burial)
coffin();i=len(verts);coffin(True);relocate(i,(0,0,.463),rz=.088)
done('Coffin_Ajar_01',burial,'box')
def sarc():
 slab(0,0,0,1.269,2.547,.167,'Basalt')
 slab(0,0,.156,1.17,2.46,.132,'Rock')
 for s in [-1,1]:
  slab(s*.467,0,.279,.168,2.299,.596)
  slab(0,s*1.065,.284,.78,.17,.593)
  for j in range(5):
   y=(j-2)*.483
   turned('Granite',s*.543,y,.282,[(0,.089),(.117,.089),(.163,.053),(.47,.055),(.505,.083),(.598,.085)],8)
  for j in range(4):
   y=(j-1.5)*.483
   arc('Rock',(s*.566,y,.623),.234,.196,.042,'yz')
   box('Bronze',s*.573,y,.589,.054,.103,.103,.011)
   hoop('Iron',s*.6,y,.507,.094,.015,side=True)
  rune(0,s*1.154,.572,.183)
def lid():
 slab(0,0,0,1.251,2.457,.162,'Rock')
 slab(0,0,.156,1.137,2.326,.086,'Slate')
 slab(0,0,.232,.914,2.106,.066,'Granite')
 for s in [-1,1]:
  box('Bronze',s*.395,0,.301,.019,1.976,.021)
  box('Bronze',0,s*.982,.301,.804,.019,.021)
 circle('Bronze',0,.26,.312,.301,.014)
 for j in range(8):
  a=j*pi/4
  tube('Bronze',[(0,.26,.314,.014),(.159*cos(a),.26+.159*sin(a),.314,.042),(.35*cos(a),.26+.35*sin(a),.314,.001)],4)
 box('Bronze',0,-.18,.318,.053,1.341,.021)
sarc()
done('Sarcophagus_Empty_01',burial,'box')
lid()
done('Sarcophagus_Lid_01',burial)
sarc();i=len(verts);lid();relocate(i,(0,0,.878))
done('Sarcophagus_Sealed_01',burial,'box')
for j in range(5):
 r=.326+j*.056
 k=['Slate','Rock','Basalt'][j%3]
 turned(k,0,0,j*.073,[(0,r),(.057,r),(.07,r-.025)],12)
for i in range(8):
 t=i*pi/4
 turned('Granite',.342*cos(t),.342*sin(t),.331,[(0,.086),(.116,.083),(.16,.052),(.487,.057),(.55,.082),(.62,.085)],12)
turned('Basalt',0,0,.343,[(0,.332),(.576,.339)],16)
turned('Rock',0,0,.922,[(0,.43),(.061,.48),(.087,.456),(.151,.553),(.256,.612),(.29,.571),(.297,.516),(.209,.482),(.102,.318)],24)
circle('Bronze',0,0,1.117,.579,.019)
disk('Mistglass',(0,0,1.085),(0,0,1.096),.412,36)
done('Font_Moonwater_01',ritual,'round')
for s in [-1,1]:
 slab(.671*s,0,0,.57,.928,.122)
 slab(.671*s,0,.123,.427,.79,.641,'Basalt')
 rune(.671*s,-.402,.456,.143)
 slab(.671*s,0,.73,.583,.881,.14,'Rock')
slab(0,0,.865,2.235,1.11,.204,'Granite')
slab(0,0,1.065,2.119,1.042,.059,'Rock')
for i in range(13):box('Bronze',(i-6)*.162,-.56,.968,.044,.024,.044,.009)
done('Altar_Votive_01',ritual,'box')
for i in range(2):
 for j in range(10):
  x=rand(-.27,.28);y=rand(-.16,.19)
  lump(R.choice(['Rock','Granite','Basalt']),x,y,.041,rand(.046,.124),rand(.044,.094),rand(.031,.088))
 slab(0,0,0,.42,.464,.185,'Slate')
 slab(0,0,.182,.376,.399,.098,'Granite')
 spire(0,0,.278,1.56 if not i else .921,.207)
 for s in [-1,1]:spire(.152*s,-.161,.287,.606,.078)
 done('Finial_'+('Vault' if i else 'Steeple')+'_01','Architecture/Trim','box')
for i in range(3):
 for j in range(3):
  box(['Bronze','Iron'][j%2],0,0,.016+j*.035,.31-j*.025,.244-j*.021,.035,.01)
 if i==0:
  turned('Bronze',0,0,.091,[(0,.104),(.038,.106),(.073,.051),(.171,.119),(.247,.103),(.29,.065),(.317,.071),(.344,.03)])
  for z,r in [(.211,.092),(.34,.101),(.393,.075)]:circle('Gold',0,0,z,r,.005)
  for s in [-1,1]:hoop('Bronze',s*.119,0,.301,.046,.006)
  oval('Garnet',0,-.116,.28,.026,.014,.032)
 if i==1:
  box('Umber',0,0,.18,.27,.189,.16)
  for s in [-1,1]:box('Bronze',s*.11,0,.185,.022,.21,.188)
  box('Bronze',0,0,.278,.303,.233,.049)
  rune(0,-.103,.183,.043,'Gold')
 if i==2:
  turned('Silver',0,0,.086,[(0,.077),(.04,.087),(.084,.035),(.179,.023),(.206,.069),(.284,.096),(.31,.093),(.31,.085),(.226,.06)])
  circle('Gold',0,0,.381,.095,.006)
 done(['Urn_Funerary_01','Casket_Reliquary_01','Chalice_Sacrament_01'][i],ritual)
