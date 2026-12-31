# Furniture with turned legs, individually pegged tops and trestle joints
chairs='Furniture/Chairs';tables='Furniture/Tables';bar='Furniture/Counters'
def seat(kind):
 for s in [-1,1]:
  for t in [-1,1]:
   post(.252*s,.239*t,0,.495,.046)
  beam('Elm',(.25*s,-.239,.18),(.25*s,.239,.18),.038)
  if kind:
   post(.252*s,.239,.483,.799 if kind==2 else .626,.043,'Chestnut')
   oval('Bronze',s*.252,.239,1.3 if kind==2 else 1.114,.049,.049,.065,12)
 beam('Elm',(-.25,0,.184),(.25,0,.184),.048)
 planktop(0,0,.528,.621,.601,3)
 if kind==1:
  for z in [.792,.966]:box('Elm',0,.232,z,.492,.048,.118)
 if kind==2:
  for j in range(-3,4):line('Elm',(j*.062,.229,.51),(j*.069,.234,1.177),.021,12)
  box('Umber',0,.229,1.163,.483,.062,.121)
  arc('Bronze',(0,.193,1.13),.122,.087,.011)
  for s in [-1,1]:
   post(s*.25,-.191,.55,.238,.035)
   box('Chestnut',s*.25,0,.805,.099,.585,.051)
  box('Wine',0,0,.598,.485,.451,.081,.036)
  for i in [-1,1]:
   for j in [-1,1]:nail(.125*i,.108*j,.637)
for j,name in enumerate(['Stool_Square','Chair_Slat','Chair_Innkeeper']):
 seat(j);done(name+'_01',chairs,'box')
post(0,0,0,.766,.116)
for j in range(4):
 t=j*pi/2
 beam('Elm',(0,0,.209),(.293*cos(t),.293*sin(t),.036),.081)
circle('Bronze',0,0,.267,.235,.018)
for i in range(4):line('Bronze',(0,0,.267),(.235*cos(i*pi/2),.235*sin(i*pi/2),.267),.014)
turned('Chestnut',0,0,.755,[(0,.216),(.031,.271),(.085,.271),(.091,.236)])
turned('Oxblood',0,0,.839,[(0,.241),(.035,.253),(.063,.223)])
circle('Trim',0,0,.877,.249,.007)
done('Stool_Bar_01',chairs,'round')
def trestle(w,d,h):
 for s in [-1,1]:
  x=s*w*.382
  for t in [-1,1]:
   beam('Elm',(x,t*d*.402,.034),(x,-t*d*.334,h-.103),.127,.114)
  box('Umber',x,0,h-.108,.178,d*.914,.096)
  disk('Iron',(x-.097,0,h*.424),(x+.097,0,h*.424),.047)
 box('Chestnut',0,0,h*.33,w*.9,.098,.137)
 planktop(0,0,h-.036,w,d,max(2,round(d/.222)))
trestle(2.94,1.136,.891);done('Table_Banquet_01',tables,'box')
trestle(2.54,.414,.491);done('Bench_Trestle_01','Furniture/Benches','box')
legset(.54,.34,.736);planktop(0,0,.769,1.366,.915,4)
box('Chestnut',0,-.394,.618,.71,.071,.156);hoop('Bronze',0,-.451,.616,.052,.009)
done('Table_Drawer_01',tables,'box')
for s in [-1,1]:
 for t in [-1,1]:
  beam('Chestnut',(s*.448,t*.448,.052),(s*.074,t*.074,.281),.102)
post(0,0,.091,.712,.176,'Elm')
turned('Elm',0,0,.792,[(0,.61),(.038,.776),(.106,.776),(.121,.759)],48)
circle('Bronze',0,0,.843,.775,.014,52)
for j in range(-3,4):
 x=.19*j;v=sqrt(.752**2-x*x)
 line('Umber',(x,-v,.912),(x,v,.912),.003)
 for s in [-1,1]:nail(x,(v-.051)*s,.914)
done('Table_Round_01',tables,'round')
def counter(w):
 for j in range(12):box(wood[j%3],(j-5.5)*w/12,-.32,.56,w/12-.006,.087,1.066)
 for z in [.087,.985]:
  box('Umber',0,-.374,z,w,.094,.132);rivets(-w*.455,-.426,z,11,w*.091,'Bronze')
 for s in [-1,1]:
  box('Elm',s*(w*.5-.065),0,.543,.128,.742,1.078)
  for x in [.5,.164]:
   post(s*(w-.144)*x,-.406,0,1.08,.067)
 for z in [.131,.606]:board('Chestnut',0,.048,z,w-.193,.612,.069)
 for x in [-1,0,1]:line('Bronze',(x*w*.435,-.346,.21),(x*w*.435,-.556,.208),.024)
 line('Bronze',(-w/2,-.55,.208),(w/2,-.55,.208),.027)
 planktop(0,0,1.119,w,.989,4)
counter(3);done('Bar_Straight_300_01',bar,'box')
counter(1.5);done('Bar_End_150_01',bar,'box')
def cabinet(width,h,mid):
 for s in [-1,1]:
  box('Chestnut',s*(width/2-.055),0,h*.5,.11,.58,h)
  post(s*(width/2-.069),-.29,0,h,.067)
 for i in range(10):box(wood[i%4],(i-4.5)*width/10,.268,h/2,width/10-.004,.071,h)
 for j in range(mid+1):
  z=.115+j*(h-.219)/mid
  board('Elm',0,0,z,width+.077,.622,.079)
  if j not in (0,mid):box('Umber',0,-.293,z+.048,width,.042,.049)
 for z in [h,.099]:box('Umber',0,0,z,width+.186,.68,.122)
cabinet(1.73,2.32,4);done('Shelf_Hutch_01','Furniture/Shelves','box')
cabinet(1.53,1.14,1)
for s in [-1,1]:
 x=s*.357
 for j in range(5):box(wood[j%2],x+(j-2)*.139,-.308,.569,.137,.064,.827)
 for z in [.29,.865]:
  box('Iron',x+s*.149,-.361,z,.385,.039,.079)
  rivets(x+s*.149-.138,-.389,z,3,.138,'Bronze')
 hoop('Bronze',s*.12,-.391,.616,.059,.011)
done('Cabinet_Low_01','Furniture/Cabinets','box')
# Oak keg with staves on a low cradle, tap and bung
for t in [-1,1]:
 box('Elm',0,.335*t,.079,.99,.14,.151)
 for s in [-1,1]:beam('Chestnut',(s*.392,.335*t,.11),(s*.463,.335*t,.46),.123)
for j in range(18):
 a=tau*j/18

 solid([[(q*cos(a+u),y,.576+q*sin(a+u)) for q,u in [(r-.054,-.171),(r,-.171),(r,.171),(r-.054,.171)]] for y,r in [(-.54,.376),(-.28,.431),(0,.448),(.28,.431),(.54,.376)]],wood[j%3])
for y,r in [(-.473,.396),(-.218,.444),(.218,.444),(.473,.396)]:hoop('Iron',0,y,.576,r,.026,40)
disk('Elm',(0,-.507,.576),(0,.507,.576),.352)
for j in range(-2,3):
 a=j*.119;v=sqrt(.34**2-a*a)
 line('Umber',(a,-.508,.576-v),(a,-.508,.576+v),.004)
disk('Bronze',(0,-.502,.442),(0,-.699,.442),.044)
disk('Bronze',(0,-.665,.36),(0,-.665,.573),.025)
line('Umber',(-.082,-.665,.568),(.082,-.665,.568),.028)
done('Keg_Tapped_01','Props/Barrels','box')
def bottle(k,r,h,stop=True):
 vessel(k,0,0,0,r,h,[(0,.85),(.044,1),(.573,1),(.643,.87),(.725,.38),(.898,.335),(.906,.448),(.966,.452),(.98,.33),(.976,.24),(.89,.251)])
 if stop:
  turned('Cut',0,0,h*.943,[(0,r*.251),(.043,r*.281)])
  circle('Oxblood',0,0,h*.916,r*.421,.009)
for k,n,r,h in [('Olive','Wine',.079,.404),('Pot','Bitters',.073,.272),('Verdigris','Spirits',.098,.361)]:
 bottle(k,r,h);done('Bottle_'+n+'_01','Props/Pottery')
for i in range(5):
 q=len(verts);bottle(['Pot','Verdigris','Olive'][i%3],.066,rand(.26,.41),i%2)
 relocate(q,((i-2)*.151,rand(-.039,.044),0))
done('Bottles_Assorted_01','Props/Pottery')
wares='Props/Tableware'
def mug(k,band):
 vessel(k,0,0,0,.103,.224,[(0,.79),(.067,.979),(.838,.916),(.982,.9),(1,.832),(.97,.766),(.112,.803)])
 for z in [.034,.176]:circle(band,0,0,z,.099,.008)
 arc(band,(.084,0,.119),.077,.071,.014,off=-pi/2)
for k,bnd,n in [('Elm','Iron','Wood'),('Iron','Bronze','Pewter'),('Pot','Ivory','Clay')]:
 mug(k,bnd);done('Tankard_'+n+'_01',wares)
for k in ['Silver','Bronze']:
 turned(k,0,0,0,[(0,.078),(.02,.08),(.043,.027),(.137,.016),(.16,.049),(.176,.064),(.288,.092),(.299,.085),(.291,.079),(.197,.047)])
 circle('Gold',0,0,.27,.088,.004)
 done('Goblet_'+k+'_01',wares)
for k in ['Ivory','Elm']:
 turned(k,0,0,0,[(0,.114),(.009,.129),(.042,.194),(.055,.185),(.026,.135)])
 circle('Olive' if k=='Ivory' else 'Umber',0,0,.045,.171,.004)
 done('Plate_'+k+'_01',wares)
for j in range(5):
 turned('Ivory',rand(-.01,.01),rand(-.01,.01),j*.027,[(0,.122),(.056,.196),(.064,.184),(.03,.134)])
 circle('Bronze',0,0,j*.027+.048,.188,.004)
done('Plates_Stack_01',wares)
box('Silver',.057,0,.011,.217,.048,.009,.005);box('Umber',-.109,0,.014,.134,.043,.027)
for x in [-.143,-.081]:nail(x,0,.028)
done('Knife_Table_01',wares)
line('Silver',(-.132,0,.017),(.067,0,.017),.011)
oval('Silver',.09,0,.019,.046,.032,.011)
done('Spoon_01',wares)
board('Elm',0,0,.036,.753,.415,.066);box('Elm',.417,0,.036,.242,.116,.061)
circle('Iron',.523,0,.067,.034,.007)
for j in range(14):
 x=rand(-.25,.25);y=rand(-.16,.061)
 line('Cut',(x,y,.069),(x+.035,y+.102,.069),.002)
done('Board_Cutting_01',wares)
