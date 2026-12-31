support=part.with_name('northern.py')
exec(compile(support.read_text(encoding="utf-8-sig"),str(support),'exec'))

bath='Props/Bathing'
seats='Furniture/Benches'
# Split staves around an elliptical coopered tub. The ends rise into two carrying ears.
def tub(w,d,h,n,full):
 def xy(a,t,r=0):
  return ((w*(.844+.156*t)+r)*cos(a),(d*(.844+.156*t)+r)*sin(a),h*t)
 def boundary(a,b,t,inset):
  return [xy(u,t,r) for u,r in [(a,-.041+inset),(a,-inset),(b,-inset),(b,-.041+inset)]]
 for j in range(n):
  a=tau*j/n
  top=rand(.986,1.017)+(.226 if j in [0,n//2] else 0)
  l=a-pi/n+.001;r=a+pi/n-.001
  solid([boundary(l,r,t,b) for t,b in [(0,.006),(.016,0),(top-.015,0),(top,.008)]],R.choice(['Elm','Chestnut','PineGrey','Elm']))
  if j in [0,n//2]:
   x,y,z=xy(a,1.106)
   s=copysign(1,x)
   disk('Iron',(x-s*.046,y,z),(x+s*.021,y,z),.027,10)
   hoop('Iron',x+s*.027,0,z-.074,.079,.011,18,True)
 for t in [.14,.319,.839]:
  solid([[(X,Y,Z+q) for r,q in [(-.013,-.024),(.009,-.024),(.009,.024),(-.013,.024)] for X,Y,Z in [xy(tau*j/n,t,r)]] for j in range(n+1)],'Iron')
  for j in range(0,n,3):
   a=tau*j/n
   line('Bronze',xy(a,t,.001),xy(a,t,.021),.013,7)
 def fill(t,k):
  solid([[xy(tau*j/n,q,-.02) for j in range(n)] for q in [t-.041,t]],k)
 fill(.134,'BogOak')
 if full:
  fill(.72,'Verdigris')
  for j in range(3):
   stroke('FrostFir',[(.21*w+cos(a*.092)*w*(.101+j*.052),.22*d+sin(a*.092)*d*(.101+j*.052),.72*h) for a in range(4*j,52-7*j)],.003)
 else:
  for j in range(-3,4):
   y=d*j*.181
   box('PineGrey',0,y,h*.137,w*1.63*sqrt(1-(j*.208)**2),d*.176,.029,.009)
def towel(w,l,k):
 # Woven strip folds over a horizontal support at local Z=0.
 rows=[]
 for j in range(49):
  t=j/24-1
  a=pi*.5+min(pi*.5,max(-pi*.5,t*10))
  row=[]
  for m in range(37):
   u=m/18-1
   x=u*w*.496+.009*sin(3*t)
   y=.065*cos(a)+(.009+.016*abs(t))*sin(u*9+t*2)+.013*sin(4*u-.74)
   z=.064*sin(a)-max(0,abs(t)-.157)*l*(1 if t>0 else .569)+.008*sin(13*u+2*t)
   row.append((x,y,z))
  rows.append(row+[(x,y+.006*cos(a),z+.006*sin(a)) for x,y,z in row[::-1]])
 solid(rows,k)
 for j in [1,3,44,46]:stroke('Madder',[(x,y+(.008 if j<5 else -.008),z) for x,y,z in rows[j][:37]],.006,6)
 for x,y,z in rows[-1][:37:2]:
  line('Twine',(x,y,z),(x+.003,y+.006,z-rand(.019,.044)),.004,4)
for full in [False,True]:
 tub(1.007,.583,.754,36,full)
 if full:
  i=len(verts);towel(.419,.486,'Hem');relocate(i,(-.277,-.536,.758),rz=-.148)
 hulls=[[0,0,.068,1.699,.958,.136]]
 for j in range(12):
  a=tau*j/12
  hulls.append([.899*cos(a),.521*sin(a),.369,.102+.486*abs(sin(a)),.084+.294*abs(cos(a)),.738])
 done('Tub_Oak_'+('Filled' if full else 'Empty')+'_01',bath,'box' if full else hulls)
def dipper():
 vessel('Elm',0,0,0,.117,.127,[(0,.47),(.21,.811),(.686,1),(.98,.971),(1,.872),(.466,.747),(.191,.298)],20)
 tube('PineGrey',[(.064,0,.074,.022),(.143,0,.116,.026),(.494,0,.202,.019),(.571,0,.223,.029)],9)
 for j in range(5):hoop('Twine',.456+j*.011,0,.194+.0026*j,.022,.006,12,True)
dipper()
done('Dipper_Birch_01',bath)
def whisk():
 for j in range(13):
  a=j*2.39
  x,y=.124*cos(a),.077*sin(a)
  h=rand(.392,.647)
  tube('PineGrey',[(.117*x,.117*y,0,.008),(.189*x,.164*y,.157,.007),(x,y,h,.004)],5)
  for m in range(5):
   t=.484+m*.107
   p=V((x*t,y*t,h*t))
   b=m*2.39+a
   e=V((.098*cos(b),.098*sin(b),.066));r=V((-.048*sin(b),.048*cos(b),0))
   solid([[tuple(p+e*u+r*i*width+V((0,0,.014*sin(u*pi)+q*width))) for i,q in [(-1,0),(0,.009),(1,0),(0,-.004)]] for u,width in [(0,.043),(.39,1),(.711,.782),(1,.017)]],R.choice(['Olive','Bud','Fir']))
 wrap(0,0,.044,.025,7)
 hoop('Twine',0,0,-.039,.061,.009,14)
whisk()
export_model('Whisk_Birch_01',bath)
def platform(w,d,h,n):
 for s in [-1,1]:
  for a in [-1,1]:
   timber((s*(w*.5-.132),a*(d*.5-.086),0),(s*(w*.5-.132),a*(d*.5-.086),h-.058),.054,k='BogOak')
  beam('Elm',(s*(w*.5-.131),-.5*d,h-.101),(s*(w*.5-.131),.5*d,h-.101),.079)
  box('PineGrey',0,s*(d/2-.078),h-.172,w-.136,.089,.129,.014)
 for j in range(n):
  y=(j-(n-1)/2)*d/n
  board(R.choice(['Elm','PineGrey','PineGrey']),0,y,h-.031,w,d/n-.017,.062)
  for a in [-1,1]:nail(a*(w*.5-.131),y,h)
platform(2.396,.739,.459,5)
done('Bench_Slatted_01',seats,'box')
for j in range(2):
 i=len(verts);platform(2.396,.704,.42*(j+1),5);relocate(i,(0,(j-.5)*.705,0))
for s in [-1,1]:
 timber((s*1.072,.666,.251),(s*1.072,.666,1.556),.055,k='BogOak')
for j in range(3):box('Elm',0,.592,1.047+.187*j,2.38,.054,.152)
i=len(verts);towel(.492,.572,'Bone');relocate(i,(.377,.59,1.493))
done('Bench_Sauna_Tiered_01',seats,[[0,-.352,.21,2.396,.704,.42],[0,.352,.42,2.396,.704,.84],[0,.631,1.183,2.351,.121,.686]])
def stove():
 for s in [-1,1]:
  for a in [-1,1]:stone(s*.316,a*.351,0,.294,.312,.192,False,'Slate')
 box('Iron',0,0,.531,.901,.929,.774,.071)
 for z in [.198,.792,.911]:box('Basalt',0,0,z,.977,1.002,.066)
 for m in range(2):
  z=.321+.264*m
  box('Bronze',0,-.482,z,.578,.058,.168+.114*m)
  box('Iron',0,-.517,z,.522,.04,.126+.114*m)
  for a in [-1,1]:peg(-.218,-.536,z+a*.048)
  hoop('Iron',.166,-.571,z-.024,.036,.01,14)
  peg(.166,-.537,z+.009)
  for j in range(-2,3):box('Ink',j*.047-.037,-.538,z,.024,.016,.083+.024*m)
 for j in range(4):
  z=.947+.097*j
  for s in [-1,1]:
   box('Iron',s*.442,0,z,.03,.948,.029)
   box('Iron',0,s*.457,z,.922,.031,.029)
 for s in [-1,1]:
  box('Iron',s*.441,0,1.061,.036,.038,.434)
  for a in [-1,1]:box('Iron',a*.441,s*.451,1.059,.037,.036,.412)
 for j in range(3):
  for m in range(4):
   for t in range(4):
    x,y=(m-1.5)*.199,(t-1.5)*.204
    if y>.17 and abs(x)<.14:continue
    lump(R.choice(['Rock','Granite','Slate','Basalt']),x+rand(-.018,.018),y,1.004+.125*j+rand(-.029,.026),.144,.137,rand(.089,.146))
 vessel('Iron',0,.274,1.09,.126,1.771,[(0,1),(.171,1),(.23,.832),(.989,.832),(1,.883)],18)
 for z in [1.507,2.196,2.859]:circle('Bronze',0,.274,z,.109,.016,18)
stove()
done('Stove_Sauna_01','Furniture/Hearths',[[0,0,.67,.961,.985,1.34],[0,.274,2.048,.241,.241,1.637]])

def washboard():
 for s in [-1,1]:
  box('Elm',s*.205,0,.418,.054,.061,.834,.009)
  box('Elm',0,0,.493+s*.299,.366,.059,.069)
 for m in range(16):
  z=.244+m*.028
  beam('Silverstone',(-.181,0,z),(.181,0,z),.023)
  line('Silver',(-.18,-.011,z),(.18,-.011,z),.009,6)
 box('PineGrey',0,0,.713,.364,.038,.097)
 for x in [-.203,.203]:
  for z in [.196,.771]:peg(x,-.031,z,.012)
washboard()
done('Washboard_Ribbed_01',bath)
tub(.453,.397,.416,22,True)
i=len(verts);washboard();relocate(i,(.018,-.179,.093),rx=-.767,rz=.079)
done('Tub_Washday_01',bath,'round')
def soap():
 box('Bone',0,0,.042,.174,.102,.074,.026)
 circle('Tea',0,0,.079,.031,.003,16)
 for i in range(5):
  a=tau*i/5
  line('Tea',(0,0,.079),(.019*cos(a),.019*sin(a),.079),.003,6)
def brush():
 board('PineGrey',0,0,.081,.271,.118,.043)
 for j in range(9):
  for m in range(4):
   x=(j-4)*.027;y=(m-1.5)*.026
   tube(R.choice(['Reed','FlaxGold','Straw']),[(x*1.092,y*1.162,.004,.014),(x,y,.062,.009)],6)
 arc('Spine',(0,0,.093),.083,.062,.014)
brush()
done('Brush_Scrub_01',bath)
board('Elm',0,0,.027,.342,.226,.041)
for s in [-1,1]:
 box('Elm',s*.164,0,.057,.024,.214,.06)
 box('Chestnut',0,s*.101,.057,.324,.024,.057)
i=len(verts);soap();relocate(i,(.036,0,.046),rz=.21)
done('Dish_Soap_01',bath)
def ewer():
 vessel('Bone',0,0,0,.139,.378,[(0,.618),(.089,.638),(.195,.924),(.411,1),(.591,.729),(.703,.485),(.924,.489),(1,.667),(.998,.529),(.837,.38)])
 for z,r in [(.031,.091),(.181,.133),(.199,.123),(.356,.079)]:circle('Woad',0,0,z,r,.007)
 stroke('Bone',[(.062,0,.308),(.125,0,.327),(.184,0,.306),(.209,0,.251),(.191,0,.195),(.124,0,.156)],.019)
 solid([[(-.069,-.041,.318),(-.084,-.041,.37),(-.084,.041,.37),(-.069,.041,.318)],[(-.143,-.019,.389),(-.143,-.021,.404),(-.143,.021,.404),(-.143,.019,.389)]],'Bone')
def basin():
 vessel('Bone',0,0,0,.301,.175,[(0,.511),(.163,.528),(.561,.87),(.917,1),(1,.987),(.974,.918),(.687,.842),(.237,.53),(.153,.363)])
 circle('Woad',0,0,.166,.298,.009)
 circle('Woad',0,0,.121,.277,.006)
ewer();done('Ewer_BlueRim_01',bath)
basin();done('Basin_BlueRim_01',bath)
legset(.643,.261,.829)
planktop(0,0,.859,1.512,.73,4)
for j in range(3):board('Elm',0,(j-1)*.178,.224,1.35,.174,.041)
for a in [-1,1]:
 beam('PineGrey',(a*.638,-.269,.182),(a*.638,.269,.182),.077)
 beam('Elm',(a*.64,.308,.88),(a*.64,.308,1.216),.061)
box('BogOak',0,.318,1.047,1.24,.052,.273)
for fn,p,t in [(ewer,(.484,.025,.896),-.316),(basin,(-.119,-.011,.896),0),(soap,(-.573,-.044,.896),.26),(brush,(-.408,-.096,.244),.184)]:
 i=len(verts);fn();relocate(i,p,rz=t)
for x in [-.685,-.413]:line('Bronze',(x,-.244,.805),(x,-.371,.805),.014)
line('Bronze',(-.685,-.371,.805),(-.413,-.371,.805),.016)
i=len(verts);towel(.203,.397,'Hem');relocate(i,(-.545,-.384,.818))
done('Washstand_Ewer_01','Furniture/Tables','box')
# Hinged linen screen. Each rail meets the next at its hinge pivot.
for j in range(3):
 i=len(verts)
 for s in [-1,1]:
  post(s*.383,0,0,1.993,.041,k='BogOak')
  oval('Bronze',s*.383,0,2.034,.046,.046,.061,12)
  box('Elm',0,0,1.088+s*.849,.741,.064,.109)
  for m in [-1,1]:peg(s*.38,-.039,1.088+m*.849,.013)
 def screenpoint(u,v):return (u*.357,.018*sin(17*u+v)+.007*cos(23*u-v),1.088+v*.814-.021*(1-u*u))
 rows=[]
 for q in range(21):
  row=[screenpoint(m/16-1,q/10-1) for m in range(33)]
  rows.append(row+[(x,y+.009,z) for x,y,z in row[::-1]])
 solid(rows,'Hem')
 for s in [-1,1]:
  for v in [.754,.817]:
   stroke('Woad',[(x,y-.004,z) for x,y,z in [screenpoint(m/16-1,v*s) for m in range(33)]],.009,5)
 for s in [-1,1]:
  for q in range(8):
   z=.369+q*.196
   line('Twine',(.341*s,-.011,z),(.397*s,-.049,z+.044),.006)
   line('Twine',(.341*s,-.011,z),(.397*s,-.049,z-.044),.006)
 ang=.451*(1 if j%2 else -1)
 relocate(i,((j-1)*.772,0,0),rz=ang)
for s in [-1,1]:
 for z in [.419,1.631]:
  disk('Bronze',(s*.386,s*.179,z),(s*.386,s*.179,z+.121),.029,12)
done('Screen_Linen_01','Furniture/Partitions','box')
for a in [-1,1]:
 x=1.909*a
 timber((x,0,0),(x,0,2.349),.071)
 wrap(x,0,2.037,.101,8)
 beam('Elm',(x,-.538,0),(x,0,.594),.085)
 beam('Elm',(x,.538,0),(x,0,.594),.085)
stroke('Twine',[(t*1.914,0,1.834+.272*t*t) for t in [m/18 for m in range(-18,19)]],.016)
for x,w,l,k in [(-1.398,.648,1.266,'Bone'),(-.592,.814,1.57,'Hem'),(.064,.322,.764,'Woad'),(.587,.521,1.184,'Madder'),(1.362,.748,1.715,'Ivory')]:
 i=len(verts)
 towel(w,l,k)
 for a in [-1,1]:box('Break',a*w*.379,0,.05,.033,.074,.146,.008)
 relocate(i,(x,0,1.831+.272*(x/1.914)**2),ry=-atan(.148*x))
done('Line_Laundry_01','Architecture/Yard',[[x,0,1.16,.155,.16,2.32] for x in [-1.908,1.908]])
