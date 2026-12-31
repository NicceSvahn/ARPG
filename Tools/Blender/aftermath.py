"""Broken equipment and mortuary details. Front of a standing skull looks along -Y."""
debris='Debris/Battle'
bones='Props/Remains'
def skull(x0=0,y0=0,z=0,a=0,s=1,jaw=True):
 i=len(verts)
 # Vault, tapered face and low jaw
 solid([[(w*cos(t*tau/22),c+d*sin(t*tau/22),h) for t in range(22)] for h,w,d,c in [
 (.048,.042,.053,-.023),(.078,.061,.084,-.006),(.107,.081,.099,0),(.143,.079,.095,.006),
 (.173,.072,.089,.009),(.194,.055,.069,.013),(.205,.033,.044,.014),(.21,.009,.015,.017)]],'Bone')
 if jaw:
  arc('Bone',(0,-.015,.019),.055,.078,.013,'xy',pi,pi)
 for t in [-1,1]:
  oval('Bone',.052*t,-.067,.084,.026,.027,.02,12)
  oval('Ink',.034*t,-.088,.114,.028,.017,.024,16)
  arc('Bone',(.033*t,-.094,.113),.031,.026,.006,'xz',2.88,.085)
  stroke('Bone',[(t*.006,-.104,.129),(t*.039,-.104,.145),(t*.065,-.082,.137)],.007)
  if jaw:stroke('Bone',[(t*.057,-.014,.016),(t*.063,-.004,.063),(t*.056,-.014,.08)],.009)
 oval('Bone',0,-.082,.061,.044,.022,.021,16)
 tube('Ink',[(0,-.1,.07,.012),(0,-.103,.1,.002)],5)
 for j in range(9):
  x=(j-4)*.009;y=-.097+11*x*x
  box('Ivory',x,y,.044,.008,.01,.015,.002)
  if jaw:box('Ivory',x,y+.002,.033,.008,.009,.011,.002)
 relocate(i,(x0,y0,z),rz=a,s=s)
def femur(p,q,r=.016):
 a,c=V(p),V(q)
 v=c-a
 tube('Bone',[(*a,.021),(*(a+v*.17),r),(*(a+v*.65+V((0,0,.006))),r*.89),(*(c-v*.124),r),(*c,.024)],10)
 for j in [a,c]:
  for s in [-1,1]:
   u=j+v.normalized().cross(V((0,0,1)))*s*.012
   oval('Bone',*u,.019,.018,.021,10)
def ribs():
 for j in range(19):
  y=.025*j
  oval('Bone',0,y,.098,.021,.015,.017,10)
  line('Bone',(0,y,.094),(0,y-.012,.067),.008)
 for s in [-1,1]:
  for j in range(10):
   y=.175+j*.026;r=.136-.041*(j/10)**3-.025*cos(j*.59)
   tube('Bone',[(s*r*sin(a),y-.032*sin(a)-.013*a,.118-.083*cos(a),.008 if a<2.2 else .006) for a in [i*.18 for i in range(17-j%3)]])
 femur((-.134,.345,.115),(-.326,.244,.041),.013)
 femur((.134,.345,.115),(.356,.239,.045),.013)
 for s in [-1,1]:
  arc('Bone',(s*.066,.017,.103),.068,.068,.024,'xz',tau)
skull()
done('Skull_Human_01',bones)
skull(jaw=False)
done('Skull_Jawless_01',bones)
femur((-.213,0,0),(.214,0,0))
done('Bone_Femur_01',bones)
ribs()
done('Bones_Ribcage_01',bones)
ribs()
i=len(verts);skull();relocate(i,(0,.451,.094),rx=-1.42,ry=.46)
for s in [-1,1]:
 femur((.091*s,0,.084),(.123*s,-.424,.033))
 femur((.123*s,-.47,.033),(.212*s,-.833,.029))
 femur((.152*s,-.47,.032),(.245*s,-.829,.031),.009)
 femur((.33*s,.23,.041),(.208*s,-.018,.032),.011)
 for j in range(5):line('Bone',(.232*s,-.83,.028),(.219*s+.019*(j-2),-.964+.012*j,.021),.009)
done('Skeleton_Fallen_01',bones)
for j in range(10):
 a=rand(0,tau);x=rand(-.27,.27);y=rand(-.173,.173)
 femur((x,y,.027+j*.007),(x+.34*cos(a),y+.34*sin(a),rand(.022,.069)))
skull(.148,-.197,.02,.6);skull(-.181,.175,.03,-.74,.94,False)
done('Bones_Scattered_01',bones)
for j in range(3):
 n=7-2*j
 for m in range(n):
  a=tau*m/n;r=.23-j*.094
  skull(r*sin(a),-r*cos(a),j*.154,a+rand(-.4,.4),rand(.82,.981),j!=1)
done('Skulls_Heap_01',bones)
def shield(broken=False):
 for j in range(-4,5):
  x=j*.086;d=sqrt(.396**2-x*x)
  y1=-d;y2=d
  if broken and j>0:y2=rand(-.166,.075)
  box(wood[j%4],x,(y1+y2)/2,.035,.085,y2-y1,.05,.009)
  if broken and j>0:
   for m in range(4):tube('Cut',[(x-.029+m*.019,y2,.039,.011),(x-.029+m*.019,y2+rand(.019,.12),.04,.001)],4)
 a=4.8 if broken else tau
 arc('Iron',(0,0,.042),.393,.393,.029,'xy',a,1.52,n=50)
 for i in range(17):
  t=1.52+a*i/17
  disk('Bronze',(.389*cos(t),.389*sin(t),.062),(.389*cos(t),.389*sin(t),.077),.011,9)
 turned('Silverstone',0,0,.054,[(0,.158),(.018,.158),(.02,.128),(.065,.099),(.094,.063),(.106,.011)])
 circle('Bronze',0,0,.074,.137,.007)
 for t in range(3):
  x=-.275+t*.024
  tube('Cut',[(x,-.179,.06,.001),(x+.023,-.082,.06,.006),(x+.089,.098,.06,.001)],4)
shield()
done('Shield_Round_01','Props/Armory')
shield(True)
done('Shield_Splintered_01',debris)
def arrow(x,y,z,a,b):
 i=len(verts)
 disk('Pine',(0,0,0),(0,0,.72),.006,9)
 tube('Silverstone',[(0,0,-.073,.001),(0,0,-.018,.022),(0,0,-.01,.009),(0,0,.023,.009)],4)
 for t in range(3):
  k=len(verts)
  beam('Ivory',(.007,0,.598),(.017,0,.701),.022,.003)
  relocate(k,rz=t*tau/3)
 for h in [.58,.698]:disk('GarnetCloth',(0,0,h),(0,0,h+.016),.007)
 relocate(i,(x,y,z),ry=b,rz=a)
arrow(0,0,0,0,0)
done('Arrow_Bodkin_01','Props/Armory')
shield()
for x,y,a in [(-.173,.205,.48),(-.228,.155,.69),(.181,-.044,.57)]:arrow(x,y,.059,a,.56+a*.3)
done('Shield_Pierced_01',debris)
for j in range(4):arrow(rand(-.12,.13),rand(-.14,.11),.017,rand(-.35,.35),rand(.31,.91))
done('Arrows_Impact_01',debris)
def helmet():
 turned('Silverstone',0,0,0,[(0,.147),(.023,.151),(.045,.136),(.124,.114),(.18,.072),(.209,.025),(.217,.012),(.195,.011),(.112,.101),(.009,.129)])
 circle('Bronze',0,0,.018,.149,.007)
 for t in range(4):
  a=t*pi/2
  stroke('Iron',[(r*cos(a),r*sin(a),z) for r,z in [(.151,0),(.137,.043),(.116,.123),(.074,.18),(.028,.21),(.007,.221)]],.011)
 for j in range(16):
  a=tau*j/16
  line('Bronze',(.148*cos(a),.148*sin(a),.031),(.154*cos(a),.154*sin(a),.031),.007)
 beam('Iron',(0,-.154,.039),(0,-.168,-.101),.037,.018)
helmet()
post(0,0,-.331,.49,.052)
turned('Chestnut',0,0,-.34,[(0,.138),(.023,.136),(.04,.107),(.054,.066)])
done('Helmet_Stand_01','Props/Armory')
helmet();relocate(0,rx=2.06,ry=.38)
done('Helmet_Discarded_01',debris)
def blade(l,broken=False):
 solid([[(0,y,.009),(-w,y,0),(0,y,-.009),(w,y,0)] for y,w in [(.012,.036),(l*.72,.029),(l*.98,.022 if broken else .005),(l,.019 if broken else .001)]],'Silver')
 line('Oxblood',(0,-.025,0),(0,-.238,0),.021,12)
 for j in range(12):disk('Bark',(0,-.031-.017*j,0),(0,-.037-.017*j,0),.022)
 stroke('Silverstone',[(-.177,.043,0),(-.11,0,0),(0,-.008,0),(.11,0,0),(.177,.043,0)],.022)
 for x in [-.171,.171]:oval('Bronze',x,.04,0,.024,.024,.025)
 oval('Bronze',0,-.245,0,.042,.041,.039)
 box('Bronze',0,0,0,.09,.04,.045)
blade(.953)
done('Sword_Guard_01','Props/Armory')
blade(.284,True)
i=len(verts)
solid([[(0,y,.009),(-w,y,0),(0,y,-.009),(w,y,0)] for y,w in [(0,.019),(.348,.018),(.647,.001)]],'Silver')
relocate(i,(.082,.301,-.029),rz=-.87)
done('Sword_Fractured_01',debris)
for j in [-1,1]:
 i=len(verts)
 disk('Pine',(0,0,0),(0,.726,0),.022,11)
 for k in range(5):
  x=.014*cos(tau*k/5);z=.014*sin(tau*k/5)
  tube('Cut',[(x,0,z,.009),(x,-rand(.019,.079),z,.0005)],4)
 if j>0:
  tube('Silverstone',[(0,.618,0,.025),(0,.72,0,.028),(0,.81,0,.057),(0,1.073,0,.001)],4)
 else:disk('Iron',(0,.646,0),(0,.743,0),.024)
 relocate(i,(j*.091,0,0),rz=j*1.14)
done('Spear_Snapped_01',debris)
for n in range(14):
 i=len(verts)
 q=rand(.16,.76)
 box(wood[n%4],0,0,0,q,rand(.049,.127),.024,.005)
 for j in range(4):tube('Cut',[(q*.5,j*.013-.023,0,.008),(q*.5+rand(.014,.093),j*.013-.023,0,.001)],4)
 relocate(i,(rand(-.4,.4),rand(-.3,.3),.015+.004*n),ry=rand(-.063,.063),rz=rand(-.9,.9))
done('Timber_Splinters_01','Debris/Wood')
# Bound burial shroud
sections=[(-1,.03,.032),(-.934,.128,.116),(-.81,.131,.111),(-.695,.102,.087),(-.602,.201,.117),(-.491,.234,.135),(-.29,.214,.15),(-.135,.19,.132),(0,.177,.142),(.155,.178,.12),(.276,.153,.102),(.48,.131,.091),(.625,.124,.084),(.731,.098,.074),(.86,.114,.113),(.937,.031,.023)]
solid([[((w+.007*cos(11*a+y))*sin(a),y,h+(h+.006*cos(7*a))*cos(a)) for a in (i*tau/36 for i in range(36))] for y,w,h in sections],'Tea')
for j in [3,7,10,13]:
 y,w,h=sections[j]
 for d in [-.01,0,.01]:
  stroke('Twine',[((w+.008)*sin(a),y+d+.007*cos(a*3),(h+.007)*(1+cos(a))) for a in (i*tau/30 for i in range(31))],.006)
 oval('Twine',0,y,2*h+.01,.041,.023,.021)
done('Shroud_Bound_01',bones)
