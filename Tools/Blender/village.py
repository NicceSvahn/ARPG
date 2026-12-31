# Village fair and yard. Roof shingles overlap in courses.
yard='Architecture/Yard';market='Props/Market';transport='Props/Transport';crates='Props/Crates'
def roof(w,d,z,slope,n=5):
 for s in [-1,1]:
  beam('Umber',(0,-d/2,z),(0,d/2,z),.132)
  for y in [-d*.416,d*.416]:beam('Chestnut',(s*w/2,y,z-slope),(0,y,z),.114)
  for i in range(n):
   for j in range(7):
    x=s*(i+.58)*w/(2*n)
    v=(j-3)*d/7
    start=len(verts)
    box(wood[(j+i*3)%3],0,0,0,hypot(w/2,slope)/n+.081,d/7-.004,.048,.009)
    relocate(start,(x,v,z+.066-abs(x)*slope*2/w+rand(-.005,.005)),ry=s*(atan2(slope,w/2)+.087))
def cobbles(r,w,h,rows,n):
 for j in range(rows):
  for i in range(n):
   a=tau*(i+.5*(j%2))/n
   solid([[(q*cos(a+t),q*sin(a+t),h*j+z) for q,t in [(r-w+g,-e),(r-g,-e),(r-g,e),(r-w+g,e)]] for z,g,e in [(.002,.021,pi/n-.021),(.028,0,pi/n-.006),(h-.03,0,pi/n-.006),(h-.004,.021,pi/n-.021)]],R.choice(['Granite','Rock','Ash','Slate']))
cobbles(.968,.31,.235,4,14)
for s in [-1,1]:
 box('Elm',1.053*s,0,1.392,.18,.18,2.784)
 for z in [.217,1.097,2.168]:box('Iron',1.053*s,0,z,.208,.204,.079)
 beam('Chestnut',(1.049*s,0,2.016),(.551*s,0,2.964),.114)
line('Umber',(-1.302,0,1.773),(1.391,0,1.773),.084,14)
beam('Iron',(1.335,0,1.773),(1.335,0,2.116),.059)
line('Elm',(1.335,0,2.116),(1.688,0,2.116),.05)
for j in range(15):hoop('Twine',0,0,1.773,.102,.017,28,True);relocate(len(verts)-174,((j-7)*.033,0,0))
stroke('Twine',[(.225,-.102,1.774),(.231,-.123,.844),(.234,-.125,.03)],.017)
turned('Verdigris',0,0,.261,[(0,.756),(.024,.754)])
roof(2.943,1.967,3.349,1.004)
done('Well_Village_01',yard,'round')
wheel(0,0,.651,.58,False);done('Wheel_Wagon_01',transport)
def cart(covered):
 for s in [-1,1]:
  wheel(.938*s,0,.65,.58)
  beam('Chestnut',(.693*s,-2.61,.251),(.693*s,1.249,.916),.131)
  for y in [-1.122,1.123]:box('Umber',s*.733,y,1.212,.108,.107,1.026)
  for j in range(4):
   box(wood[j%3],.741*s,0,.983+j*.207,.063,2.31,.194)
   box(wood[j%3],0,s*1.117,.983+j*.207,1.54,.069,.194)
   for t in [-1,1]:rivets(t*.688,s*1.161,.983+j*.207,1,0)
 line('Iron',(-1.09,0,.654),(1.09,0,.654),.093)
 planktop(0,0,.841,1.533,2.31,9)
 for y in [-1.087,-.542,0,.542,1.087]:
  if covered:arc('Chestnut',(0,y,1.71),.789,.942,.043)
 if covered:
  def canvas(u,v):
   a=u*pi/2
   return (.849*sin(a),v*1.269,1.694+.991*cos(a)-.059*sin(7.31*v)**2+.013*sin(11*u+v))
  surface(canvas,44,52,'Trim')
  for s in [-1,1]:
   stroke('Wine',[canvas(j/24,s) for j in range(-24,25)],.042)
   for y in [-.869,0,.869]:line('Twine',canvas(s,y),(s*.781,y*1.269,1.186),.019)
for j in [0,1]:
 cart(j);done(['Cart_Farm_01','Wagon_Covered_01'][j],transport,'box')
wheel(0,-.669,.396,.331)
line('Iron',(-.309,-.669,.396),(.309,-.669,.396),.063)
for s in [-1,1]:
 beam('Elm',(s*.152,-.903,.342),(s*.405,1.291,.985),.089)
 beam('Umber',(s*.276,.349,.616),(s*.276,.48,.032),.081)
 for j in range(3):
  box(wood[j],s*(.372+j*.044),0,.682+.148*j,.061,1.18,.144)
  box(wood[j],0,s*.543,.681+.148*j,.784+j*.088,.057,.142)
planktop(0,0,.602,.74,1.112,6)
done('Wheelbarrow_01',transport,'box')
def stall(color):
 for s in [-1,1]:
  for t in [-1,1]:
   box('Chestnut',s*1.366,t*.558,1.31+t*.094,.118,.121,2.62+t*.188)
   for i in range(4):circle('Twine',s*1.366,t*.558,.96+i*.031,.083,.018)
  for j in range(4):box('Elm',s*1.34,0,.136+j*.227,.101,1.12,.213)
  beam('Umber',(s*1.365,-.929,2.306),(s*1.365,.926,2.909),.087)
  beam('Chestnut',(s*1.361,-.55,1.871),(s*.881,-.55,2.386),.08)
 for i in range(12):
  box(wood[i%3],(i-5.5)*.212,-.537,.486,.208,.089,.912)
 for z in [.127,.818]:
  box('Umber',0,-.604,z,2.83,.078,.099);rivets(-1.16,-.647,z,9,.29)
 planktop(0,0,1.003,2.923,1.426,6)
 for i in range(9):
  x=(i-4)*.359;k=[color,'Trim'][i%2]
  def cloth(u,v):return (x+.18*u,v*1.051,2.676+v*.335-.105*(1-v*v)+.031*u*u+.014*sin(u*6+v))
  surface(cloth,10,19,k)
  def fringe(u,v):
   a,y,z=cloth(u,-1)
   return a,y-.038*(v+1),z-(.107+.059*sqrt(max(0,1-u*u)))*(v+1)
  surface(fringe,12,4,k)
  stroke('Trim',[fringe(j/10,1) for j in range(-10,11)],.014)
for col,n in [('Wine','Wine'),('Sage','Sage')]:
 stall(col);done('Stall_Striped_'+n+'_01',market,'box')
def crate(w,d,h,lid,diagonal):
 for s in [-1,1]:
  for t in [-1,1]:box('Umber',s*(w/2-.055),t*(d/2-.055),h/2,.081,.081,h)
  for j in range(4):
   z=(j+.5)*h/4
   box(wood[j%3],0,s*d/2,z,w,.049,h/4-.014,.009)
   box(wood[(j+1)%3],s*w/2,0,z,.047,d,h/4-.014,.009)
  for z in [.043,h-.043]:
   box('Chestnut',0,s*(d/2+.033),z,w+.079,.048,.083)
   rivets(-w*.421,s*(d/2+.062),z,4,w*.281)
  if diagonal:beam('Elm',(-w*.427,s*(d/2+.042),.073),(w*.427,s*(d/2+.042),h-.072),.079,.054)
 planktop(0,0,.034,w-.04,d-.04,4)
 if lid:planktop(0,0,h+.029,w+.074,d+.065,5)
for w,d,h,closed,diag,n in [(1,.81,.91,1,1,'Freight'),(.916,.71,.331,0,0,'Market'),(.56,.53,.487,1,0,'Small'),(.9,.779,.963,0,1,'Open')]:
 crate(w,d,h,closed,diag);done('Crate_'+n+'_01',crates,'box')
for i,(x,y,z,s) in enumerate([(-.544,0,0,1),(.504,0,0,.922),(-.088,.018,.939,.786)]):
 j=len(verts);crate(1,.773,.918,True,True);relocate(j,(x,y,z),rz=.071*i,s=s)
done('Crates_Stacked_01',crates,'box')
# Market produce trays
for n,k in [('Apples','Oxblood'),('Pears','Olive'),('Turnips','Ivory'),('Plums','Wine')]:
 crate(.831,.571,.249,False,False)
 for j in range(3):
  for u in range(5-j):
   for v in range(3-j):
    x=.143*(u-(4-j)/2)+rand(-.016,.016);y=.142*(v-(2-j)/2)+rand(-.019,.019);z=.145+.109*j
    r=rand(.062,.081)
    oval(k,x,y,z,r,r,r,10)
    if n=='Pears':oval(k,x+.006,y,z+.055,r*.68,r*.66,r*.77,9)
    line('Bark',(x,y,z+.041),(x+.018,y+.004,z+.106),.006)
    if rand(0,1)<.47:oval('Sage',x+.019,y+.018,z+.088,.031,.014,.006,8)
 done('Crate_'+n+'_01','Props/Food','box')
def fence(gate):
 for x in [-1,1]:
  box('Umber',x,0,.726,.151,.153,1.448)
  turned('Chestnut',x,0,1.427,[(0,.1),(.06,.099),(.191,.006)],8)
  for z in [.497,1.16]:box('Iron',x,0,z,.163,.183,.071)
 for z in [.373,1.021]:box('Chestnut',0,0,z,2.068,.084,.144)
 if gate:
  for i in range(10):
   x=(i-4.5)*.178
   box(wood[i%3],x,-.072,.684,.163,.052,1.111+rand(-.06,.07))
  beam('Umber',(-.806,-.127,.29),(.808,-.127,1.11),.102)
  for z in [.361,1.039]:
   box('Iron',-.732,-.173,z,.65,.049,.081)
   rivets(-.946,-.202,z,4,.154,'Bronze')
  hoop('Iron',.79,-.193,.86,.079,.014)
 else:
  for x in [-1,1]:beam('Elm',(.949*x,-.084,.384),(-x*.944,-.084,1.025),.067)
for j in [0,1]:
 fence(j);done(['Fence_Rail_200_01','Gate_Paddock_200_01'][j],yard,'box')
box('Chestnut',0,0,1.14,.186,.195,2.29)
for j,s in enumerate([-1,1,1]):
 z=1.981-.379*j
 i=len(verts);box('Elm',.399*s,-.133,z,1.168,.069,.293)
 solid([[(x,y,h) for x,h in [(.936*s,z+.138),(1.241*s,z),(.936*s,z-.138)]] for y in [-.172,-.096]],'Elm')
 rivets(-.043,-.178,z,2,.089)
 for a in range(2):stroke('Trim',[(s*(.682+a*.103),-.176,z-.092),(s*(.79+a*.103),-.176,z),(s*(.682+a*.103),-.176,z+.092)],.016)
 relocate(i,rz=[-.176,.226,-.093][j])
done('Signpost_Crossroads_01',yard,'box')
# The smith, the inn and the apothecary
for n in ['Inn','Smith','Healer']:
 signboard(1.196,.849,.472)
 for s in [-1,1]:chain((s*.479,0,.891),(s*.479,0,1.258),5)
 line('Iron',(-.756,0,1.257),(.756,0,1.257),.042)
 if n=='Inn':
  box('Bronze',-.069,-.079,.434,.412,.068,.445)
  for i in range(3):box('Trim',-.198+i*.126,-.122,.432,.034,.023,.383)
  arc('Gold',(.119,-.087,.461),.181,.153,.031,off=-pi/2)
  for i in range(4):oval('Ivory',-.239+i*.11,-.109,.671,.093,.052,rand(.061,.108),12)
 elif n=='Smith':
  for s in [-1,1]:
   start=len(verts);box('Trim',0,-.095,.416,.053,.041,.506);box('Silver',0,-.094,.69,.309,.051,.157)
   relocate(start,(s*.237,0,.055),ry=-s*.51)
 else:
  hoop('Bronze',0,-.093,.486,.316,.025)
  for s in [-1,1]:
   beam('Sage',(0,-.123,.212),(s*.189,-.123,.591),.034)
   for j in range(3):oval('Olive',s*(.061+j*.048),-.126,.368+j*.089,.096,.029,.045,10)
 done('Sign_'+n+'_01','Decorations/Signs')
