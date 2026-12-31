support=part.with_name('northern.py')
exec(compile(support.read_text(encoding="utf-8-sig"),str(support),'exec'))
pattern=part.with_name('loom.py')
exec(compile(pattern.read_text(encoding="utf-8-sig"),str(pattern),'exec'))
cloth='Decorations/Rugs'
art='Decorations/Paintings'
def woven(k,w,d):
 flat_uv[k]=(0,w,d,False)
 rows=[]
 for j in range(65):
  t=j/64-.5
  rows.append([((w-.015)*i/28+.008*sin(21*t),t*(d-.017),.014+.003*sin(13*t+i*.49)+.004*cos(i*.89)) for i in range(-14,15)])
 solid([row+[(x,y,z-.013) for x,y,z in row[::-1]] for row in rows],k)
 for s in [-1,1]:
  stroke('Hem',[(row[0 if s<0 else -1][0],row[0][1],.011) for row in rows],.009)
  for j in range(int(w*38)):
   x=(j/int(w*38)-.5)*w
   end=s*(d*.5+rand(.062,.111))
   stroke('Twine',[(x,s*(d*.5-.012),.009),(x+.011,s*d*.5,.014),(x+rand(-.026,.028),end,.008)],.006,5)
for k,n,w,d in [('LoomMadder','Hearth',2.24,3.319),('LoomIndigo','Fjord',1.852,2.658),('LoomReed','RunnerReed',1.061,4.104)]:
 woven(k,w,d);done('Rug_'+n+'_01',cloth)
flat_uv['LoomLake']=(0,2.456,2.456,False)
disk('LoomLake',(0,0,0),(0,0,.019),1.221,96)
circle('Twine',0,0,.014,1.22,.012,96)
done('Rug_Rose_01',cloth)
def panel(key,w,h,ornate):
 flat_uv[key]=(h*.5,w,h,True)
 box('Umber',0,.024,h*.5,w+.128,.063,h+.129)
 box(key,0,-.015,h*.5,w,.019,h,.002)
 for s in [-1,1]:
  for off,k,t,r in [(.032,'BogOak',.095,.079),(.081,'Chestnut',.061,.091),(-.009,'Bronze',.021,.096)]:
   box(k,0,-.039,h*.5+s*(.5*h+off),w+2*off+t,r,t,.009)
   box(k,s*(w*.5+off),-.039,h*.5,t,r,h+2*off,.008)
  if ornate:
   for j in [-1,1]:
    x=(w*.5+.054)*s;z=h*.5+j*(h*.5+.054)
    disk('Bronze',(x,-.074,z),(x,-.119,z),.063,8)
    disk('Gold',(x,-.107,z),(x,-.13,z),.024,8)
    for a in range(3):rivets(x-.104*s*(a+1),-.088,z,1,0,'Gold')
for key,n in [('PanelWatch','Watchtower'),('PanelFerry','Ferry')]:
 panel(key,1.394,.91,key=='PanelWatch')
 done('Painting_'+n+'_01',art)

home='Furniture/Cabinets'
def turnedLegs(w,d,h):
 for s in [-1,1]:
  for t in [-1,1]:
   turned('BogOak',s*(w*.5-.073),t*(d*.5-.064),0,[(0,.068),(.055,.078),(.091,.059),(h-.027,.061),(h,.083)],10)
def cupboard(w,d,h,n):
 turnedLegs(w,d,.193)
 for s in [-1,1]:
  box('Chestnut',s*(w*.5-.04),0,(h+.162)*.5,.075,d,h-.163)
  box('Elm',0,0,(.183 if s<0 else h),w+.082,d+.068,.092)
  box('BogOak',0,0,(.224 if s<0 else h-.042),w+.036,d+.024,.052)
  box('PineGrey',s*(w*.5-.064),-d*.5,h*.5+.089,.139,.106,h-.128)
 box('Umber',0,d*.5-.043,h*.5+.087,w-.071,.062,h-.163)
 gap=(h-.311)/n
 for j in range(n):
  z=.247+(j+.5)*gap
  box('Bark',0,0,z,w-.182,d-.042,gap-.01)
  box('Elm',0,-d*.5,z,w-.251,.077,gap-.016)
  box('Chestnut',0,-d*.5-.049,z,w-.337,.042,gap-.082)
  for s in [-1,1]:
   x=s*w*.228
   disk('Bronze',(x,-d*.5-.058,z+.024),(x,-d*.5-.096,z+.024),.047,10)
   hoop('Iron',x,-d*.5-.111,z-.023,.061,.009)
 for j in range(3):board(wood[j],0,(j-1)*d/3,h+.076,w+.114,d/3-.004,.059)
cupboard(1.632,.671,1.121,3)
done('Dresser_Oak_01',home,'box')
cupboard(.727,.551,.759,2)
done('Nightstand_Oak_01',home,'box')
def spiral(x,y,z,s):
 for j in [-1,1]:
  stroke('Straw',[(x+j*(.011+.0021*q)*cos(q*.218),y,z+(.011+.0021*q)*sin(q*.218)) for q in range(48)],.006)
  stroke('Straw',[(x+j*.054,y,z-.086),(x+j*.134,y,z-.05),(x+j*.211,y,z+.04),(x+j*.199,y,z+.071)],.006)
for s in [-1,1]:
 box('Elm',.741*s,0,1.1,.084,.701,1.929)
 box('BogOak',0,0,(.17 if s<0 else 2.081),1.661,.806,.133)
 box('PineGrey',0,0,(.25 if s<0 else 2.181),1.63,.756,.071)
 box('Umber',.366*s,-.351,1.149,.721,.089,1.783)
 for j in range(4):box('Elm',.366*s+(j-1.5)*.136,-.396,1.147,.134,.036,1.638)
 for t in [-1,1]:
  box('Chestnut',.365*s+t*.316,-.426,1.149,.092,.064,1.786)
  box('Chestnut',.365*s,-.426,1.15+.836*t,.706,.064,.113)
  box('Iron',.573*s,-.461,1.149+.622*t,.369,.039,.065)
  rivets(.573*s-.132,-.484,1.149+.622*t,3,.132,'Bronze')
 box('BogOak',.366*s,-.433,1.154,.591,.049,.289)
 spiral(.373*s,-.464,1.144,s)
 hoop('Bronze',s*.076,-.484,1.148,.051,.011)
 disk('Bronze',(s*.076,-.445,1.194),(s*.076,-.499,1.194),.021,12)
box('Umber',0,.306,1.141,1.477,.051,1.832)
turnedLegs(1.546,.664,.191)
done('Wardrobe_Vine_01',home,'box')
def settle(w):
 for s in [-1,1]:
  for y in [-.298,.287]:post(s*(w/2-.078),y,0,.761 if y<0 else 1.221,.067,'BogOak')
  box('Elm',s*(w/2-.078),0,.688,.102,.794,.082)
  box('Umber',0,s*.276,.364,w-.128,.08,.19)
 for j in range(4):board(wood[j],0,(j-1.5)*.151,.478,w-.114,.149,.061)
 for z in [.722,.885,1.054]:board('Chestnut',0,.312,z,w-.149,.126,.159)
 box('BogOak',0,.316,1.164,w+.04,.139,.106)
 for s in [-1,1]:spiral(w*.212*s,.245,.903,1)
settle(2.121)
done('Bench_Settle_01','Furniture/Benches','box')
def cushion(x,y,z,w,d,h,k):
 def sp(a):return copysign(abs(a)**.448,a)
 solid([[(x+r*w*sp(cos(t)),y+r*d*sp(sin(t)),z+h*(q+.079*r*sin(t*5))) for t in (tau*j/40 for j in range(40))] for r,q in [(.144,.01),(.818,.073),(1,.431),(.944,.591),(.724,.81),(.451,.947),(.114,.913)]],k)
 stroke('Straw',[(x+w*sp(cos(t)),y+d*sp(sin(t)),z+h*(.433+.077*sin(t*5))) for t in (tau*j/40 for j in range(41))],.006)
 disk('Bronze',(x,y,z+.846*h),(x,y,z+.933*h),.021,12)
for k in ['Madder','Woad']:
 cushion(0,0,0,.311,.236,.127,k)
 done('Cushion_'+k+'_01','Decorations/Textiles')
settle(1.717)
for s in [-1,1]:cushion(s*.341,-.019,.507,.334,.244,.117,'Woad')
done('Bench_Cushioned_01','Furniture/Benches','box')
for j in range(4):box('PineGrey',(j-1.5)*.216,0,1.058,.214,.07,2.067)
for s in [-1,1]:
 box('BogOak',s*.486,0,1.064,.106,.114,2.128)
 box('BogOak',0,0,1.052+.99*s,1.049,.132,.137)
 for j in range(6):
  z=.294+.292*j
  line('Elm',(s*.363,0,z),(s*.354,-.177,z+.054),.02,12)
  oval('Elm',s*.354,-.176,z+.054,.029,.03,.031,10)
  if (j+s)%3==0:
   i=len(verts)
   turned('Ivory' if j%2 else 'Pot',0,0,0,[(0,.089),(.022,.103),(.077,.127),(.083,.121),(.028,.086)],22)
   circle('Woad',0,0,.072,.118,.007)
   relocate(i,(s*.311,-.091,z+.115),rx=pi/2)
box('Iron',0,-.061,1.062,.044,.06,2.014)
done('Rack_Crockery_01','Furniture/Shelves','box')
# Small spinning wheel on splayed legs, drive band, spindle and paired uprights
for x,y in [(-.385,-.107),(.412,-.095),(.021,.138)]:beam('BogOak',(1.21*x,1.5*y,0),(x,y,.491),.079)
board('Chestnut',0,0,.484,1.213,.377,.094)
for y in [-.161,.161]:post(-.194,y,.499,.601,.047)
for y in [-.031,.031]:hoop('PineGrey',-.194,y,1.041,.437,.026,48)
for j in range(12):
 a=tau*j/12
 line('Elm',(-.194,0,1.041),(-.194+.432*cos(a),0,1.041+.432*sin(a)),.016,10)
disk('Elm',(-.194,-.213,1.041),(-.194,.216,1.041),.068)
for y in [-.081,.081]:post(.461,y,.495,.421,.043)
disk('Twine',(.461,-.067,.87),(.461,.067,.87),.077)
for y,z in [(-.011,1.354),(.018,.61)]:line('Reed',(.461,0,.87),(.097,y,z),.009)
board('Elm',.017,-.186,.071,.357,.199,.039)
line('Iron',(-.194,-.211,1.04),(.003,-.186,.092),.012)
done('Wheel_Spinning_01','Props/Tools','box')
