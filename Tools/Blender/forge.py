"""Farrier, smithy and working yard."""
smith='Props/Smithing'
toolshelf='Props/Tools'
def anvil():
 # waist and flared foot
 for x in [-.129,.129]:
  box('Iron',x,0,.026,.172,.322,.052)
 solid([[(x+i*w,j*d,z) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]] for x,w,d,z in [(0,.179,.136,.045),(0,.121,.092,.098),(.008,.11,.08,.157),(.018,.178,.105,.209),(.047,.235,.114,.241),(.047,.235,.114,.32)]],'Iron')
 box('Silverstone',.041,0,.32,.509,.23,.04,.008)
 tube('Iron',[(-.139,0,.27,.078),(-.227,0,.277,.072),(-.352,0,.293,.036),(-.484,0,.312,.006)],24)
 box('Ink',.209,-.047,.339,.035,.035,.005)
 for x in [-.075,.075]:disk('Bronze',(x,-.096,.103),(x,-.099,.103),.012,8)
anvil()
done('Anvil_Iron_01',smith,'box')
def stump():
 turned('Bark',0,0,0,[(0,.338),(.067,.321),(.221,.28),(.582,.277),(.624,.296)],22)
 for j in range(25):
  a=tau*j/25
  x,y=cos(a),sin(a)
  tube(R.choice(['Bark','Umber','Chestnut']),[(.306*x,.306*y,0,.043),(.262*x,.262*y,.212,.031),(.263*x,.263*y,.421,.028),(.281*x,.281*y,.62,.027)])
 disk('Cut',(0,0,.621),(0,0,.627),.284,32)
 for z,r in [(.102,.33),(.528,.307)]:
  turned('Iron',0,0,z,[(0,r),(.063,r),(.063,r-.026),(0,r-.026)])
  for i in range(14):
   a=tau*i/14
   disk('Bronze',(r*cos(a),r*sin(a),z+.033),((r+.009)*cos(a),(r+.009)*sin(a),z+.033),.013,8)
stump();done('Stump_Banded_01',smith,'round')
stump();i=len(verts);anvil();relocate(i,(.018,0,.626))
done('Anvil_Mounted_01',smith,'round')
def hammer(k='Iron',size=.418):
 tube('Pine',[(0,0,0,.023),(0,.033,0,.027),(0,size*.69,0,.019),(0,size,0,.022)],12)
 box(k,.022,size-.048,0,.153,.089,.092,.009)
 box(k,.1,size-.048,0,.027,.093,.092,.004)
 tube(k,[(-.037,size-.048,0,.064),(-.144,size-.048,0,.019)],4)
 for j in range(8):disk('Oxblood',(0,.026+j*.018,0),(0,.042+j*.018,0),.026)
hammer();done('Hammer_Smith_01',toolshelf)
hammer('Chestnut',.349);done('Mallet_Carver_01',toolshelf)
for s in [-1,1]:
 stroke('Iron',[(s*.066,-.326,s*.008),(0,.028,s*.008),(-s*.038,.111,0),(-s*.026,.167,0)],.011)
disk('Bronze',(0,.028,-.021),(0,.028,.021),.014)
done('Tongs_Smith_01',toolshelf)
def shoe():
 arc('Iron',(0,0,0),.084,.091,.017,'xy',pi+.96,-.48)
 for s in [-1,1]:
  beam('Iron',(.075*s,-.037,0),(.059*s,-.115,0),.032,.03)
  for j in range(5):
   a=j*.324-.418
   disk('Ink',(.084*s*cos(a),.091*sin(a),.014),(.084*s*cos(a),.091*sin(a),.017),.006,9)
shoe();done('Horseshoe_01',smith)
for j in range(7):
 i=len(verts);shoe();relocate(i,(rand(-.064,.068),rand(-.061,.062),j*.024),rz=rand(-1,2))
done('Horseshoes_Heap_01',smith)
def ingot(k):
 solid([[(i*w,j*d,h) for i,j in [(-1,-1),(-1,1),(1,1),(1,-1)]] for h,w,d in [(0,.154,.064),(.007,.16,.069),(.068,.138,.047),(.071,.131,.043)]],k)
 for s in [-1,1]:beam('Iron',(s*.027,.021,.072),(0,-.021,.072),.007)
for k,n in [('Silverstone','Steel'),('Bronze','Copper'),('Gold','Gold')]:
 for j in range(3):
  for i in range(3-j):
   p=len(verts);ingot(k);relocate(p,(rand(-.019,.021),.146*(i-1+j*.5),.074*j),rz=rand(-.034,.034))
 done('Ingots_'+n+'_01',smith)
ingot('Embers');done('Billet_Heated_01',smith)
for j in range(2):
 for s in [-1,1]:
  x=.258*s
  beam('Chestnut',(x,(j-.5)*.711,0),(x,(j-.5)*.136,.838),.106)
  box('Umber',x,0,.283,.094,.681,.09)
 box('Elm',0,(j-.5)*.574,.216,.69,.096,.082)
disk('Granite',(-.131,0,.805),(.131,0,.805),.447,52)
for s in [-1,1]:
 disk('Umber',(.129*s,0,.805),(.166*s,0,.805),.114,16)
 disk('Iron',(.164*s,0,.805),(.182*s,0,.805),.073,12)
disk('Iron',(-.373,0,.805),(.362,0,.805),.042,12)
beam('Iron',(.362,0,.805),(.362,-.162,.691),.047)
disk('Pine',(.362,-.162,.691),(.571,-.162,.691),.032,12)
done('Grindstone_Treadle_01',smith,'box')
for z in [0,.156]:
 solid([[((.206+.066*sin(t))*cos(t),.447*sin(t),z+h) for t in (tau*j/40 for j in range(40))] for h in [0,.031]],'Elm')
 box('Pine',0,.479,z+.014,.088,.277,.034)
 for j in range(16):
  t=tau*j/16
  nail((.187+.066*sin(t))*cos(t),.405*sin(t),z+.031)
solid([[((.204+.066*sin(t))*cos(t)*r,.428*sin(t)*r,h) for t in (tau*j/40 for j in range(40))] for h,r in [(.026,.94),(.061,1.05),(.093,.94),(.129,1.05),(.159,.96)]],'Oxblood')
tube('Bronze',[(0,-.376,.093,.066),(0,-.432,.093,.075),(0,-.671,.093,.019)],12)
circle('Iron',0,.091,.19,.071,.011)
disk('Ink',(0,.091,.186),(0,.091,.189),.061)
done('Bellows_Hand_01',toolshelf)
def coals(active):
 disk('Basalt',(0,0,0),(0,0,.081),.431)
 for j in range(76):
  r=.375*sqrt(R.random());a=2.4*j
  lump('Embers' if active and j%5==1 else R.choice(['Basalt','Slate','Ink']),r*cos(a),r*sin(a),.175-r*.222,.073,.065,rand(.039,.093))
for active in [0,1]:
 coals(active)
 done('Coals_'+('Hot' if active else 'Cold')+'_01',smith)
for j in range(5):
 for s in [-1,1]:
  for n in range(3):
   i=len(verts)
   box(R.choice(['Slate','Rock','Granite']),.435*(n-1),s*.521,.09+j*.178,.429,.238,.177,.019)
   relocate(i,rz=pi/2*(j%2))
  for n in range(2):
   i=len(verts)
   box(R.choice(['Slate','Rock','Granite']),.389*(n-.5),s*.53,.09+j*.178,.383,.226,.177,.02)
   relocate(i,rz=pi/2*((j+1)%2))
box('Basalt',0,0,.858,1.31,1.31,.084)
i=len(verts);coals(True);relocate(i,(0,0,.903),s=1.19)
for s in [-1,1]:
 box('Iron',s*.586,0,.938,.093,1.31,.099)
 box('Iron',0,s*.581,.939,1.129,.097,.097)
 for y in [-.565,.565]:box('Iron',s*.565,y,1.314,.09,.09,.803)
solid([[(x*r,y*r,h) for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]] for r,h in [(.71,1.695),(.716,1.76),(.267,2.222),(.239,2.268),(.239,2.98)]],'Iron')
for z,r in [(1.722,1.45),(2.251,.576),(2.925,.582)]:box('Bronze',0,0,z,r,r,.061)
done('Forge_Canopy_01',smith,'box')
def handle(z=1.402):
 tube('Pine',[(0,0,0,.026),(0,0,.019,.032),(0,0,.102,.026),(0,0,z,.021)],12)
 disk('Iron',(0,0,z-.139),(0,0,z+.022),.032)
 for h in [z-.108,z-.012]:circle('Bronze',0,0,h,.032,.006)
handle()
for j in range(-2,3):
 x=j*.069
 tube('Iron',[(0,0,1.401,.021),(x*.95,0,1.438,.014),(x,-.025,1.494,.012),(x,-.067,1.786,.002)])
done('Fork_Hay_01',toolshelf)
handle()
solid([[(x,y,z) for x,y in [(-w,-.019),(0,.019),(w,-.019),(w,-.005),(0,.032),(-w,-.005)]] for z,w in [(1.381,.143),(1.618,.132),(1.708,.044),(1.715,.004)]],'Silverstone')
box('Iron',0,0,1.382,.322,.051,.041)
done('Spade_01',toolshelf)
handle(1.62)
box('Elm',0,0,1.619,.626,.058,.068)
for j in range(-5,6):line('Iron',(j*.056,0,1.625),(j*.056,-.125,1.661),.011)
done('Rake_Hay_01',toolshelf)
handle(1.059)
tube('Iron',[(-.372,0,.907,.003),(-.273,0,.995,.021),(-.121,0,1.054,.037),(0,0,1.065,.056),(.112,0,1.055,.035),(.351,0,.971,.008)],8)
done('Pickaxe_Miner_01',toolshelf)
handle(.941)
box('Iron',0,0,.924,.182,.087,.112)
solid([[(x,y,z) for y,z in [(-d,z1),(d,z1),(d,z2),(-d,z2)]] for x,d,z1,z2 in [(.061,.039,.873,.966),(.172,.027,.829,.978),(.241,.002,.739,1.006)]],'Silverstone')
done('Axe_Woodcutter_01',toolshelf)
handle(1.174)
beam('Elm',(0,0,.623),(.184,0,.733),.051)
solid([[(x,y,z) for y,z in [(-.011,z1),(.009,z1),(.009,z2),(-.011,z2)]] for x,z1,z2 in [(0,1.129,1.21),(.28,1.141,1.249),(.601,1.036,1.121),(.875,.783,.791)]],'Silverstone')
done('Scythe_Harvest_01',toolshelf)
