support=part.with_name('northern.py')
exec(compile(support.read_text(encoding="utf-8-sig"),str(support),'exec'))

brewing='Props/Brewing'
yard='Architecture/Farm'
def hoopband(r,z,h,k):
 solid([[(q*cos(a),q*sin(a),Z) for q,Z in [(r-.017,z-h),(r+.012,z-h),(r+.012,z+h),(r-.017,z+h)]] for a in [tau*i/48 for i in range(49)]],k)
 for j in range(12):
  a=tau*j/12
  line('Bronze',((r+.005)*cos(a),(r+.005)*sin(a),z),((r+.026)*cos(a),(r+.026)*sin(a),z),.014,7)
def pipe(x,y,z):
 disk('Bronze',(x,y,z),(x,y-.241,z),.037)
 disk('Verdigris',(x,y-.066,z-.022),(x,y-.118,z-.022),.059)
 disk('Bronze',(x,y-.216,z-.102),(x,y-.216,z+.093),.039,12)
 disk('Ink',(x,y-.216,z-.104),(x,y-.216,z-.106),.029,12)
 line('BogOak',(x,y-.211,z+.071),(x,y-.211,z+.179),.021)
 line('Elm',(x-.091,y-.211,z+.175),(x+.091,y-.211,z+.175),.028,10)
def kettle():
 # Firebrick base with a vaulted firebox and wrought iron door
 for j in range(4):
  for m in range(16):
   a=tau*(m+.5*(j%2))/16
   if sin(a)<-.851 and j in [1,2]:continue
   t=tau/32-.006
   solid([[(r*cos(q),r*sin(q),z) for r,q in [(.562,a-t),(.876,a-t),(.876,a+t),(.562,a+t)]] for z in [j*.197,.193+j*.197]],R.choice(['Granite','Slate','Rock','Rock']))
 box('Basalt',0,-.669,.397,.941,.204,.419)
 box('Iron',0,-.793,.381,.713,.097,.424)
 for a in [-1,1]:
  box('Bronze',a*.331,-.847,.392,.026,.027,.384)
  box('Bronze',0,-.847,.392+a*.186,.674,.027,.031)
  peg(-.299,-.854,.392+a*.153)
 for j in range(7):box('Ink',(j-3)*.058,-.846,.396,.028,.028,.214)
 hoop('Iron',.233,-.906,.378,.063,.013)
 peg(.233,-.864,.435,.031)
 line('Iron',(0,.702,.59),(0,.712,3.239),.151,14)
 for z in [.933,1.743,2.696,3.216]:circle('Bronze',0,.712,z,.152,.018)
 vessel('Bronze',0,0,.733,.773,1.283,[(0,.69),(.18,.92),(.42,1),(.717,.989),(.817,.892),(.936,.491),(.984,.238),(1,.11)],36)
 for z,r in [(.891,.681),(1.312,.773),(1.651,.766)]:hoopband(r,z,.031,'Verdigris')
 turned('Bronze',0,0,1.977,[(0,.172),(.042,.165),(.056,.076),(.136,.076),(.157,.135),(.223,.118),(.253,.041)])
 for j in range(8):
  a=tau*j/8
  stroke('Verdigris',[(r*cos(a),r*sin(a),z) for z,r in [(1.638,.762),(1.778,.69),(1.935,.373),(1.997,.15)]],.011)
 for a in [-1,1]:
  stroke('Iron',[(a*.722,0,1.407),(a*.949,0,1.466),(a*1.02,0,1.31),(a*.926,0,1.176),(a*.724,0,1.178)],.039)
 pipe(0,-.656,1.005)
kettle()
done('Kettle_BrewCopper_01',brewing,[[0,0,1.014,1.613,1.623,2.028],[0,.712,2.56,.312,.312,1.363]])
def mashpaddle():
 shaft=[(-.866,.031),(-.832,.046),(-.711,.027),(.242,.032),(.3,.046)]
 tube('PineGrey',[(x,0,.036,r) for x,r in shaft],10)
 for s in [-1,1]:
  beam('Elm',(.238,0,.033),(.348,s*.108,.033),.044)
  beam('Elm',(.323,s*.103,.033),(.849,s*.103,.033),.039)
 for j in range(5):box('Elm',.355+j*.119,0,.034,.069,.201,.033)
 for j in range(8):hoop('Twine',-.654+j*.014,0,.034,.032,.009,14,True)
mashpaddle()
export_model('Paddle_Mash_01',brewing)
def vat(covered):
 for j in range(28):
  a=j*tau/28
  solid([[(r*cos(t),r*sin(t),z) for r,t in [(R1-.052,a-.111),(R1,a-.111),(R1,a+.111),(R1-.052,a+.111)]] for z,R1 in [(0,.707),(.521,.778),(1.233+rand(-.008,.01),.815)]],R.choice(['Elm','Chestnut','PineGrey','Elm']))
 for z,r in [(.097,.721),(.337,.755),(.92,.796),(1.152,.811)]:hoopband(r,z,.034,'Iron')
 pipe(0,-.744,.248)
 if covered:
  for j in range(-5,6):
   y=j*.149
   board('PineGrey',0,y,1.275,2*sqrt(.852**2-y*y),.149,.068)
  for a in [-1,1]:beam('Chestnut',(a*.375,-.665,1.336),(a*.375,.665,1.336),.071)
  disk('BogOak',(0,0,1.303),(0,0,1.451),.083,12)
  wrap(0,0,1.365,.086)
 else:
  disk('Reed',(0,0,.882),(0,0,1.009),.749,32)
  for j in range(94):
   a=j*2.39;r=.705*sqrt(j/94)
   lump(R.choice(['Straw','Tea','Reed']),r*cos(a),r*sin(a),1.008,rand(.034,.083),.039,.028)
  i=len(verts);mashpaddle();relocate(i,(.277,0,1.438),ry=1.061,rz=-.451)
 done('Vat_'+('Fermenting' if covered else 'Mash')+'_01',brewing,'round')
vat(False);vat(True)
def mill():
 for a in [-1,1]:
  for s in [-1,1]:timber((a*.434,s*.269,0),(a*.414,s*.249,1.097),.061,k='Elm')
  beam('BogOak',(a*.422,-.334,.311),(a*.422,.334,.311),.084)
  beam('Chestnut',(-.532,a*.253,.836),(.532,a*.253,.836),.116)
  box('PineGrey',a*.413,0,1.001,.089,.587,.322)
  for j in [-1,1]:peg(a*.412,-.299,.986+j*.093)
  line('Iron',(-.467,a*.11,.983),(.531,a*.11,.983),.106,16)
  for j in range(12):
   t=tau*j/12
   line('Silverstone',(-.379,a*.11+.103*sin(t),.983+.103*cos(t)),(.379,a*.11+.103*sin(t),.983+.103*cos(t)),.009,5)
 for j in range(3):
  z=1.142+j*.136
  for s in [-1,1]:
   box(R.choice(woodland),0,s*(.169+j*.089),z,.782+j*.197,.07,.17)
   box('Elm',s*(.372+j*.092),0,z,.075,.36+j*.174,.17)
 box('Reed',0,0,1.396,1.024,.561,.074)
 for j in range(74):lump('Straw',rand(-.488,.488),rand(-.253,.253),1.437,.018,.009,.011)
 beam('Iron',(.544,-.11,.983),(.544,-.289,1.291),.061)
 line('Elm',(.527,-.289,1.291),(.821,-.289,1.291),.04,10)
 board('PineGrey',0,-.118,.723,.673,.669,.053)
mill()
done('Mill_Malt_01',brewing,'box')

def cone(x,y,z,r):
 vessel('Olive',x,y,z,r,2.38*r,[(0,.15),(.313,.816),(.651,1),(.89,.711),(1,.361)],7)
 for j in range(9):
  a=j*2.39
  c=V((x,y,z+r*(.587+j*.169)))
  e=V((cos(a),sin(a),0));w=V((-sin(a),cos(a),0))
  solid([[tuple(c+r*(e*(d+v)+w*u*b+V((0,0,t)))) for u,v in [(-1,0),(0,.177),(1,0),(0,-.117)]] for t,d,b in [(-.576,1.051,.023),(-.193,.944,.55),(.381,.437,.193)]],R.choice(['Sage','Straw','Bud']))
def vine(x,y,h):
 def pt(t):
  a=t*24+x*3
  return V((x+.094*cos(a),y+.094*sin(a),h*t))
 stroke('Fir',[pt(j/72) for j in range(73)],.013,5)
 for j in range(34):
  t=.127+j*.025
  p=pt(t);a=t*24+3*x
  e=V((cos(a),sin(a),rand(-.391,.223)));w=V((-sin(a),cos(a),0))
  q=p+e*rand(.153,.254)
  line('Sage',p,q,.008,4)
  for m in [-1,0,1]:
   d=(e+w*m*.819+V((0,0,-.592)))*rand(.109,.201)
   solid([[tuple(q+d*t+w*u*f+V((0,0,v*f))) for u,v in [(-1,0),(0,.31),(1,0),(0,-.142)]] for t,f in [(0,.011),(.319,.088),(.66,.062),(1,.003)]],R.choice(['Fir','Bud','Olive']))
  if j%4==0:cone(q.x,q.y,q.z-.12,.057)
for snow in [False,True]:
 for a in [-1,1]:
  timber((a*1.713,0,0),(a*1.713,0,3.717),.084,k='BogOak')
  beam('Elm',(a*1.139,0,0),(a*1.713,0,1.063),.096)
  wrap(a*1.713,0,3.276,.116,9)
  if snow:drift(a*1.641,0,.433,.34,.206)
 timber((-1.993,0,3.482),(1.993,0,3.482),.07,snow=snow,k='PineGrey')
 for j in range(4):
  x=(j-1.5)*.696
  line('Twine',(x,0,.081),(x,0,3.502),.014)
  line('Elm',(x,0,0),(x,0,.445),.037)
  if not snow:vine(x,0,rand(2.917,3.447))
  else:
   stroke('Reed',[(x+.044*sin(t*.441),.044*cos(t*.441),t*.042) for t in range(36+j*7)],.009,5)
   drift(x,0,.359,.268,.127)
 done('Trellis_Hops'+('_Snow' if snow else '')+'_01',yard,[[0,0,1.756,3.542,.329,3.512]])
def tray():
 for j in range(14):line('Twine',(-.539,(j-6.5)*.046,.043),(.539,(j-6.5)*.046,.043),.006,5)
 for m in range(24):line('Twine',((m-11.5)*.044,-.311,.038),((m-11.5)*.044,.311,.038),.006,5)
 for a in [-1,1]:
  box('PineGrey',0,a*.313,.062,1.145,.052,.122)
  box('Elm',a*.543,0,.062,.059,.586,.122)
  for s in [-1,1]:nail(a*.533,s*.308,.123)
 for j in range(31):
  i=len(verts);cone(0,0,0,rand(.037,.056))
  relocate(i,(rand(-.419,.406),rand(-.173,.176),.104),rx=1.453,rz=rand(0,tau))
tray()
done('Tray_DryingHops_01',brewing)
# Glazed stoneware with waxed corks. Band colours distinguish the batches.
def flask(x,y,z,k,a):
 vessel(k,x,y,z,.092,.408,[(0,.839),(.057,1),(.412,.99),(.569,.941),(.693,.49),(.719,.356),(.918,.33),(.921,.462),(.972,.463),(1,.366)],14)
 circle('Tea',x,y,z+.168,.09,.007,14)
 circle('Tea',x,y,z+.182,.09,.005,14)
 disk('Break',(x,y,z+.391),(x,y,z+.439),.03,9)
 wrap(x,y,z+.347,.033,2)
 disk('Madder',(x,y,z+.433),(x,y,z+.448),.034,9)
 disk('Bone',(x,y-.088,z+.214),(x,y-.099,z+.214),.027,6)
 disk(a,(x,y-.099,z+.214),(x,y-.102,z+.214),.013,5)
flask(0,0,0,'Verdigris','Woad')
done('Flask_SealedAle_01',brewing)
def case():
 board('PineGrey',0,0,.033,.852,.557,.061)
 for a in [-1,1]:
  for j in range(2):
   box('Elm',0,a*.254,.122+j*.134,.847,.039,.113)
   box('PineGrey',a*.396,0,.122+j*.134,.046,.483,.113)
  for s in [-1,1]:box('BogOak',s*.392,a*.223,.219,.054,.064,.369)
  box('Elm',a*.18,0,.181,.022,.469,.246)
 box('Elm',0,0,.182,.763,.019,.24)
 for j in range(4):
  for m in [-1,1]:flask((j-1.5)*.189,m*.117,.062,'Verdigris' if j%2 else 'Pot','Woad')
case()
done('Case_SealedAle_01',brewing,'box')
for s in [-1,1]:
 for t in [-1,1]:timber((s*.766,t*.229,0),(s*.766,t*.229,1.952),.041,k='BogOak')
 beam('Elm',(s*.758,-.244,.257),(s*.758,.244,1.811),.076)
beam('PineGrey',(-.761,.261,.183),(.761,.261,1.871),.064)
for j in range(4):
 z=.123+j*.498
 board('Elm',0,0,z,1.617,.529,.047)
 line('Bronze',(-.762,-.244,z+.147),(.762,-.244,z+.147),.013)
 for m in range(6):
  if (j*7+m)%9 in (0,2):continue
  flask((m-2.5)*.218,rand(-.09,.072),z+.023,['Pot','Woad','Verdigris','Chestnut'][j],'Woad' if m%3 else 'Madder')
done('Rack_SealedAle_01','Furniture/Shelves','box')
def horn():
 profile=[(-.236,.012,.007),(-.182,.044,.024),(-.073,.049,.048),(.057,.086,.068),(.131,.147,.079),(.183,.216,.087),(.214,.302,.093),(.221,.354,.095)]
 tube('Bone',[(x,0,z,r) for x,z,r in profile],16)
 for j in [2,4,6]:
  x,z0,r0=profile[j]
  p=V((x,0,z0));v=V((profile[j+1][0]-profile[j-1][0],0,profile[j+1][1]-profile[j-1][1])).normalized()
  disk('Bronze',p-.017*v,p+.017*v,r0+.006,18)
 disk('Bronze',(.218,0,.338),(.221,0,.369),.103,22)
 disk('Umber',(.221,0,.369),(.221,0,.371),.087,22)
board('BogOak',0,0,.029,.533,.21,.054)
for x,z in [(-.107,.11),(.116,.191)]:
 for a in [-1,1]:beam('Bronze',(x,0,.036),(x,a*.079,z+.033),.021)
i=len(verts);horn();relocate(i,(0,0,.079))
done('Horn_AleStand_01','Props/Tableware')

# Horizontal cellaring tuns in a pegged oak cradle
def tun(x,y,z,tapped):
 i=len(verts)
 for j in range(20):
  a=tau*j/20
  solid([[(r*cos(q),r*sin(q),h) for r,q in [(rad-.031,a-.155),(rad,a-.155),(rad,a+.155),(rad-.031,a+.155)]] for h,rad in [(-.502,.348),(-.249,.397),(0,.412),(.249,.397),(.502,.348)]],R.choice(['Elm','Chestnut','PineGrey','BogOak']))
 for a in [-1,1]:
  disk('Elm',(0,0,a*.446),(0,0,a*.478),.327,22)
  for t in range(-2,3):
   v=t*.129
   w=sqrt(.32**2-v*v)
   line('BogOak',(v,-w,a*.478),(v,w,a*.478),.004,4)
  hoopband(.36,a*.46,.029,'Iron')
  hoopband(.403,a*.185,.027,'Iron')
 relocate(i,(x,y,z),rx=pi/2)
 if tapped:pipe(x,y-.438,z-.199)
 else:disk('BogOak',(x,y-.478,z),(x,y-.51,z),.059,12)
 for m in range(2):
  t=.57+m*.249
  stroke('Tea',[(x+.124*cos(a),y-.485,z+.124*sin(a)+.082) for a in [t+j*.214 for j in range(29)]],.006)
for upper in [False,True]:
 for j in range(2 if upper else 1):
  z=.22+j*.941
  for s in [-1,1]:
   beam('BogOak',(-1.123,.351*s,z),(1.123,.351*s,z),.147)
   for a in [-1,1]:
    x=a*.478
    for m in [-1,1]:box('Elm',x+.253*m,.351*s,z+.132,.139,.142,.197)
   tun(.478*s,0,z+.459,j==0)
 for s in [-1,1]:
  for a in [-1,1]:
   timber((s*.986,a*.355,0),(s*.986,a*.355,1.976 if upper else 1.03),.078,k='PineGrey')
   peg(s*.986,a*.429,.213)
  beam('Elm',(s*.986,-.499,.082),(s*.986,.499,.082),.107)
  if upper:
   beam('BogOak',(s*.986,-.344,.51),(s*.986,.344,1.661),.083)
   peg(s*.986,-.432,1.169)
 done('Rack_Tuns_'+('Cellar' if upper else 'Serving')+'_01',brewing,'box')
board('Chestnut',0,0,.038,.897,.243,.059)
for j in range(4):
 x=(j-1.5)*.216
 circle('Bronze',x,0,.069,.083,.005,20)
 vessel('Tea',x,0,.073,.073,.134,[(0,.699),(.149,.732),(.86,1),(.98,.991),(1,.837),(.249,.653)],16)
 disk(['Straw','Reed','Chestnut','Umber'][j],(x,0,.172),(x,0,.194),.062,16)
 for m in range(8):
  a=rand(0,tau)
  lump('Bone',x+.047*cos(a),.047*sin(a),.195,.012,.008,.006)
done('Board_AleFlight_01','Props/Tableware')
# Double-faced sign. Raised tankard, foam, copper hoops and barley ears.
for j in range(5):
 z=.198*j+.136
 box('Woad',0,0,z,.697+.242*sin(pi*j/4),.09,.202,.019)
for s in [-1,1]:
 y=s*.063
 for a in [-1,1]:
  box('Bronze',0,y,.532+.397*a,.688,.022,.038)
  stroke('Bronze',[(a*x,y,z) for x,z in [(.33,.135),(.444,.4),(.443,.626),(.331,.93)]],.019)
  stroke('Straw',[(a*.207,y,.239),(a*.315,y,.494),(a*.31,y,.752)],.012)
  for m in range(4):
   for t in [-1,1]:
    tube('FlaxGold',[(a*.311,y,.48+m*.063,.007),(.311*a+t*.031,y,.505+m*.063,.022),(.311*a+t*.046,y,.559+m*.063,.002)],5)
 hoop('Bronze',.144,y,.499,.11,.029,16)
 box('Straw',-.043,s*.097,.513,.297,.087,.417)
 for z in [.352,.636]:box('Bronze',-.043,s*.151,z,.329,.038,.039)
 for m in range(5):oval('Bone',-.168+m*.065,s*.132,.728+rand(-.023,.022),.059,.054,.052,10)
 for j in range(5):hoop('Iron',.233*s,0,.989+j*.078,.054,.012,16,j%2==1)
line('Iron',(-.597,0,1.341),(.796,0,1.341),.033)
box('BogOak',.754,0,1.223,.096,.212,.617)
beam('Iron',(.708,0,.997),(.39,0,1.343),.043)
done('Sign_Brewer_01','Decorations/Signs')
