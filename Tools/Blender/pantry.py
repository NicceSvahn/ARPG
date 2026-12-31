"""Cookhouse and provisions."""
food='Props/Food'
kitchen='Props/Cookware'
store='Props/Storage'
def loaf(x,y,z,a,s):
 i=len(verts)
 solid([[((.206*r+.004*cos(5*t))*cos(t),.094*r*sin(t),h+.003*sin(4*t)) for t in (tau*j/32 for j in range(32))] for h,r in [(0,.75),(.014,.962),(.051,1),(.083,.95),(.111,.74),(.135,.43),(.142,.138)]],'Cut')
 for n in [-1,0,1]:
  tube('Tea',[(n*.092-.027,-.058,.113-abs(n)*.014,.001),(n*.092-.013,-.024,.139-abs(n)*.016,.008),(n*.092+.009,.012,.141-abs(n)*.011,.011),(n*.092+.031,.062,.105-abs(n)*.014,.001)])
 relocate(i,(x,y,z),rz=a,s=s)
loaf(0,0,0,0,1);done('Loaf_Scored_01',food)
def basket(r,h):
 disk('Chestnut',(0,0,0),(0,0,.033),r*.784)
 for j in range(11):
  stroke('Cut' if j%3 else 'Elm',[((r*(.769+j*.022)+.009*cos(16*a+j*pi))*cos(a),(r*(.769+j*.022)+.009*cos(16*a+j*pi))*sin(a),h*(j+.65)/11) for a in (i*tau/96 for i in range(97))],h*.052,5)
 for j in range(32):
  a=j*pi/16
  line('Chestnut',(r*cos(a)*.754,r*sin(a)*.754,0),(r*cos(a),r*sin(a),h),.012)
 circle('Elm',0,0,h,r,.018)
 for s in [-1,1]:arc('Cut',(s*r*.97,0,h),.092,.074,.013,'yz')
basket(.319,.241);done('Basket_Woven_01',store)
basket(.319,.241)
oval('Tea',0,0,.087,.234,.228,.076)
for j in range(3):loaf(0,(j-1)*.172,.152,rand(-.12,.12),1.061)
for j in [-1,1]:loaf(j*.092,0,.266,1.44,.911)
done('Basket_Bread_01',food)
def cheese(x,y,z,r,h,a,cut):
 pts=[(x+r*cos(a+u),y+r*sin(a+u)) for u in (j*(tau-cut)/40 for j in range(41))]
 if cut:pts.append((x,y))
 else:pts.pop()
 solid([[(X,Y,z+v) for X,Y in pts] for v in [0,h]],'Tea')
 for j in range(40):
  p,q=pts[j],pts[(j+1)%len(pts)]
  def pos(p,t):return (x+(p[0]-x)*1.007,y+(p[1]-y)*1.007,z+t)
  face(ring([pos(p,0),pos(q,0),pos(q,h),pos(p,h)]),'Cut')
 for j in range(10):
  t=rand(a,a+tau-cut);w=rand(.18,.84)*r
  oval('Cut',x+w*cos(t),y+w*sin(t),z+h,rand(.003,.011),.006,.001,8)
cheese(0,0,0,.204,.134,-.573,1.13);done('Cheese_Cut_01',food)
cheese(0,0,0,.196,.134,0,0);cheese(.018,.012,.134,.156,.096,-.621,1.31)
done('Cheese_Wheels_01',food)
def apple(x,y,z,s=1):
 oval('Garnet',x,y,z+.044*s,.054*s,.053*s,.05*s,14)
 line('Bark',(x,y,z+.083*s),(x+.012,y,z+.116*s),.004)
 tube('Olive',[(x,y,z+.104*s,.003),(x-.024,y,z+.112*s,.01),(x-.044,y,z+.101*s,.001)])
apple(0,0,0);done('Apple_01',food)
def platter():
 turned('Elm',0,0,0,[(0,.163),(.011,.177),(.053,.229),(.064,.229),(.062,.211),(.023,.155)])
 circle('Bronze',0,0,.061,.219,.004)
platter()
for j in range(8):apple(.132*cos(tau*j/8),.132*sin(tau*j/8),.026,rand(.82,.98))
for j in range(4):apple(.068*cos(tau*j/4),.068*sin(tau*j/4),.086)
apple(0,0,.157,.92)
done('Dish_Apples_01',food)
def sausage():
 tube('Oxblood',[(.125*cos(a),.12*sin(a),0,r) for a,r in [(-.261,.008),(-.19,.025),(.09,.029),(.52,.03),(.967,.03),(pi*.5,.029),(2.14,.029),(2.623,.031),(3.069,.029),(3.331,.026),(3.401,.007)]],12)
 for s in [-1,1]:stroke('Twine',[(s*.12,-.031,0),(0,-.071,0),(-s*.12,-.031,0)],.004)
sausage();done('Sausage_Link_01',food)
board('Elm',0,0,.02,.794,.438,.046)
loaf(-.157,.054,.044,.294,.851);cheese(.169,.071,.044,.118,.098,-.435,1.2)
apple(.298,-.083,.044)
i=len(verts);sausage();relocate(i,(.058,-.126,.073),rz=pi,s=.641)
done('Board_Supper_01',food)
def fish(x,y,z,a,s):
 i=len(verts)
 solid([[(t,w*cos(u),h*sin(u)) for u in (tau*j/14 for j in range(14))] for t,w,h in [(-.212,.008,.009),(-.177,.069,.032),(-.113,.081,.047),(.031,.076,.044),(.137,.033,.024),(.164,.015,.011),(.211,.066,.007)]],'Verdigris')
 tube('Silverstone',[(-.189,.028,.004,.002),(-.124,.049,.029,.012),(.011,.048,.024,.009),(.14,.014,.009,.001)],6)
 for j in [-1,1]:
  oval('Ivory',-.161,-.026,.036*j,.012,.012,.006,10)
  oval('Ink',-.161,-.026,.041*j,.007,.007,.003,8)
 relocate(i,(x,y,z),rz=a,s=s)
fish(0,0,0,0,1);done('Fish_River_01',food)
board('Chestnut',0,0,.03,.659,.586,.062)
for j in range(3):fish(rand(-.034,.035),(j-1)*.161,.111,rand(-.175,.113),rand(.819,1))
done('Board_Catch_01',food)
def ham():
 tube('Oxblood',[(0,0,.015,.027),(.021,0,.058,.099),(.046,0,.164,.133),(.041,0,.249,.107),(.009,0,.324,.054),(0,0,.395,.035)],18)
 line('Bone',(0,0,.379),(0,0,.459),.016)
 for s in [-1,1]:oval('Bone',s*.011,0,.465,.019,.016,.018,10)
 for j in range(4):circle('Twine',0,0,.363+.008*j,.042,.005)
 stroke('Twine',[(.036,0,.382),(.027,0,.509),(0,0,.538),(-.041,0,.507),(-.038,0,.381)],.006)
ham();done('Ham_Cured_01',food)
disk('Bark',(-.861,0,.677),(.861,0,.677),.029)
for j in range(-2,3):
 i=len(verts)
 if j%2:sausage();relocate(i,(j*.332,0,.514),rx=-pi/2)
 else:ham();relocate(i,(j*.332,0,.08),rz=rand(-.5,.5))
 hoop('Iron',j*.332,0,.633,.067,.009,side=True)
for x in [-.801,.801]:beam('Iron',(x,0,.677),(x,.213,.677),.052)
done('Rack_Smokehouse_01',food)
def pot(k):
 turned(k,0,0,0,[(0,.114),(.029,.181),(.111,.239),(.219,.251),(.296,.21),(.342,.212),(.357,.232),(.371,.228),(.373,.203),(.311,.191),(.224,.222),(.127,.218),(.049,.161)],36)
 for s in [-1,1]:
  hoop('Iron',s*.232,0,.313,.051,.011)
  disk('Bronze',(s*.223,0,.263),(s*.261,0,.263),.022)
 arc('Iron',(0,0,.338),.244,.28,.011)
pot('Iron');done('Cauldron_Iron_01',kitchen)
pot('Bronze');done('Cauldron_Copper_01',kitchen)
pot('Iron')
disk('Cut',(0,0,.245),(0,0,.303),.184,32)
for j in range(31):
 a=j*2.39;r=rand(.02,.156)
 lump(R.choice(['Olive','Oxblood','Tea']),r*cos(a),r*sin(a),.304,.017,.024,.012)
line('Elm',(.043,.085,.255),(.309,.109,.539),.014,11)
done('Cauldron_Stew_01',kitchen)
for j in range(3):
 t=j*tau/3+pi*.5
 line('Bark',(.731*cos(t),.731*sin(t),0),(-.103*cos(t),-.103*sin(t),1.546),.039,11)
for j in range(6):circle('Twine',0,0,1.321+j*.014,.082,.009)
chain((0,0,1.305),(0,0,.878),7,.042)
i=len(verts);pot('Iron');relocate(i,(0,0,.264))
done('Tripod_Cooking_01',kitchen,'round')
turned('Iron',0,0,0,[(0,.149),(.032,.174),(.072,.188),(.076,.18),(.054,.163),(.011,.146)])
beam('Iron',(.161,0,.061),(.313,0,.094),.031)
disk('Elm',(.287,0,.084),(.509,0,.125),.022,12)
hoop('Iron',.532,0,.126,.024,.005)
done('Skillet_01',kitchen)
for j in range(2):
 k=['Elm','Pot'][j]
 turned(k,0,0,0,[(0,.059),(.016,.064),(.071,.109),(.102,.121),(.111,.119),(.111,.11),(.066,.093),(.024,.051)])
 circle('Cut' if j==0 else 'Tea',0,0,.09,.116,.004)
 done('Bowl_'+k+'_01',kitchen)
turned('Granite',0,0,0,[(0,.083),(.021,.087),(.048,.075),(.102,.112),(.158,.129),(.174,.131),(.177,.11),(.087,.071),(.062,.035)])
tube('Rock',[(-.014,0,.079,.023),(.014,0,.134,.034),(.114,.064,.273,.022),(.132,.073,.291,.029)],14)
done('Mortar_Pestle_01',kitchen)
for s in [-1,1]:
 disk('Bark',(.127*s,0,0),(.268*s,0,0),.02)
disk('Cut',(-.177,0,0),(.177,0,0),.058,32)
done('Pin_Rolling_01',kitchen)
def sack(x,y,z,s):
 i=len(verts)
 solid([[((w+.012*sin(9*a+h*3))*cos(a),(.76*w+.009*sin(11*a))*sin(a),h+.009*sin(5*a)) for a in (tau*j/32 for j in range(32))] for w,h in [(.203,.01),(.261,.075),(.285,.176),(.24,.482),(.147,.596),(.061,.64),(.11,.706),(.084,.707),(.045,.65)]],'Tea')
 for j in range(4):circle('Twine',0,0,.622+.011*j,.087,.009)
 stroke('Twine',[(0,-.084,.641),(.031,-.125,.602),(.042,-.177,.532)],.007)
 relocate(i,(x,y,z),s=s,rz=rand(-.3,.3))
sack(0,0,0,1);done('Sack_Tied_01',store,'round')
for j in range(3):sack(.316*cos(tau*j/3),.316*sin(tau*j/3),0,rand(.876,1.119))
done('Sacks_Cluster_01',store,'round')
