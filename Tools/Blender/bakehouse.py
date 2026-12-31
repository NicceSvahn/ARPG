support=part.with_name('northern.py')
exec(compile(support.read_text(encoding="utf-8-sig"),str(support),'exec'))

ware='Props/Baking'
food='Props/Food'
def oven(snow):
 # Open log bay below a projecting hearth, with stone cheeks and limewashed vault.
 for a in [-1,1]:
  for j in range(4):
   for m in range(3+j%2):
    d=1.838/(3+j%2)
    stone(a*.836,-.916+(m+.5)*d,j*.221,.442,d-.006,.224,False)
 for j in range(4):
  for m in range(3):
   stone((m-1)*.419,.714,j*.221,.418,.374,.221,False)
 for j in range(3):
  for m in range(5-j):
   x=(m-(4-j)/2)*.218
   z=.113+.189*j
   y=rand(-1.006,-.661)
   line(R.choice(['Bark','BogOak','Chestnut']),(x,y,z),(x,.392,z+.023),.11,10)
   disk('Break',(x,y,z),(x,y-.011,z),.096,10)
   hoop('PineGrey',x,y-.014,z,.062,.005,12)
   stroke('Bark',[(x-.051,y-.016,z+.075),(x,y-.016,z+.021),(x-.007,y-.016,z-.027)],.004)
 for j in range(4):
  stone((j-1.5)*.568,-.112,.864,.566,2.185,.184,False,'Silverstone')
 # Arch is a real aperture with a soot-darkened inner lining.
 for a in [-1,1]:
  box('Plaster',a*.766,.064,1.203,.629,1.746,.337,.044)
  box('Basalt',a*.476,.064,1.201,.066,1.739,.347)
 for j in range(27):
  def pt(t,r,y):return (cos(t)*r,y,1.364+sin(t)*r*.883)
  t0=j*pi/27;t1=(j+1)*pi/27
  for k,r,R1 in [('Limewash',.496,1.077),('Basalt',.443,.496)]:
   solid([[pt(t0,r,y),pt(t0,R1,y),pt(t1,R1,y),pt(t1,r,y)] for y in [-.817,.93]],k)
 box('Basalt',0,.823,1.377,1.12,.172,.832)
 for j in range(13):
  r=.699+rand(-.026,.018)+(.093 if j==6 else 0)
  t0=(j+.017)*pi/13;t1=(j+.983)*pi/13
  solid([[pt(t0,.439,y),pt(t0,r,y),pt(t1,r,y),pt(t1,.439,y)] for y in [-.973+rand(-.019,.021),-.802]],R.choice(['Rock','Slate','Rock','Granite']))
 for a in [-1,1]:
  for j in range(2):stone(a*.569,-.881,1.044+.157*j,.256,.218,.153,False,'Granite')
  stone(a*.574,-.906,1.314,.322,.281,.067,False,'Slate')
  for j in range(3):
   x=a*(.826+.064*j)
   tube('Rock',[(x,-.822,1.373,.014),(x+.043,-.825,1.537,.006),(x+.029,-.825,1.599,.001)],4)
 box("Ink",0,.436,2.996,.497,.516,.035)
 for j in range(18):
  x=rand(-.39,.39)
  lump(R.choice(['Basalt','Ash','Ink']),x,rand(-1.068,-.421),1.061,.059,.044,.024)
 for j in range(4):
  z=2.153+j*.213
  stone(0,.438,z,.609,.67,.209,False,'Rock' if j%2 else 'Granite')
 for a in [-1,1]:
  stone(.327*a,.438,3.006,.169,.79,.146,False,'Slate')
  stone(0,.438+a*.311,3.006,.481,.163,.146,False,'Slate')
 if snow:
  for a in [-1,1]:
   cap(.32*a,.424,3.136,.135,.416,.129)
   cap(0,.438+a*.317,3.122,.318,.138,.119)
   cap(a*.901,-1.067,1.038,.232,.186,.121)
   drift(a*.899,-.781,.488,.484,.293)
  layers=[]
  for j in range(33):
   y=-.849+1.822*j/32
   start=.442+.138*sin(y*5)+.055*cos(y*19)
   stop=2.811+.13*cos(y*7)+.031*sin(y*23)
   rim=[];base=[]
   for m in range(37):
    t=start+(stop-start)*m/36
    r=1.086+(.183+.031*cos(6*t+y*5)+.012*sin(y*16+t*9))*sin(m*pi/36)**.59*sin(j*pi/32)**.23
    rim.append(pt(t,r,y+.034*sin(7*t+2*y)))
    base.append(pt(t,1.041,y))
   layers.append(rim+base[::-1])
  solid(layers,'Snow')
  for y in [-.653,-.378,.021,.473,.741]:
   cap(-.986,y,1.766,.133,.244,.145)
  icicles(-1.041,-.701,1.744,.099,5)
 done('Oven_Vaulted'+('_Snow' if snow else '')+'_01','Architecture/Farm',[[0,0,1.141,2.136,1.823,2.282],[0,.438,2.696,.621,.665,.828]])
oven(False)
oven(True)
def peel():
 tube('PineGrey',[(-1.105,0,0,.028),(-1.054,0,0,.036),(-.898,0,0,.026),(.381,0,0,.032),(.674,0,0,.018)],12)
 for m in range(8):hoop('Twine',-.859+.014*m,0,0,.032,.009,14,True)
 solid([[(x,y,h) for y,h in [(-w,-.018),(w,-.018),(w,t),(-w,t)]] for x,w,t in [(.398,.059,.031),(.553,.218,.024),(.709,.252,.017),(1.046,.243,-.004),(1.105,.177,-.011)]],'Elm')
 for x in [.514,.617]:nail(x,0,.029)
 hoop('Iron',-1.133,0,0,.046,.008)
peel();export_model('Peel_Bread_01',ware)
def handmill():
 disk('Slate',(0,0,0),(0,0,.124),.376,32)
 vessel('Silverstone',0,0,.126,.351,.157,[(0,.96),(.126,1),(.763,.962),(.976,.824),(1,.269),(.432,.211)],32)
 disk('Basalt',(0,0,.191),(0,0,.212),.072,24)
 for j in range(8):
  a=tau*j/8
  stroke('Rock',[(cos(a+t*.51)*(.098+t*.187),sin(a+t*.51)*(.098+t*.187),.281-t*.004) for t in [i/8 for i in range(9)]],.006)
 turned('Elm',.194,-.068,.274,[(0,.034),(.076,.03),(.114,.042),(.201,.046),(.226,.023)],14)
 circle('Iron',.194,-.068,.293,.038,.007)
 for j in range(23):
  a=j*2.39;r=rand(.004,.064)
  oval('Straw',cos(a)*r,sin(a)*r,.221+rand(0,.013),.014,.008,.009,7)
handmill()
done('Quern_Rotary_01',ware,'round')
def trough():
 board('PineGrey',0,0,.052,1.112,.45,.083)
 for s in [-1,1]:
  i=len(verts)
  board('Elm',0,0,0,1.414,.351,.054)
  relocate(i,(0,s*.269,.199),rx=-s*1.193)
  solid([[(x,-w,h),(x+.046,-w,h),(x+.046,w,h),(x,w,h)] for h,w,x in [(.041,.185,s*.503-.023),(.359,.322,s*.594-.023)]], 'Chestnut')
  for a in [-1,1]:peg(a*.568,s*.309,.291)
 for j in range(5):
  oval('Ivory',(j-2)*.183,.051*sin(j*2.4),.154,.121,.156,.118,16)
trough()
done('Trough_Kneading_01',ware,'box')
def sieve():
 vessel('PineGrey',0,0,0,.231,.144,[(0,.997),(.97,1),(1,.94),(.03,.94)],32)
 for z in [.023,.114]:circle('Twine',0,0,z,.229,.009)
 for j in range(-14,15):
  y=j*.015;d=sqrt(.22**2-y*y)
  line('Hem',(-d,y,.019),(d,y,.019),.0029,4)
  line('Hem',(y,-d,.016),(y,d,.016),.0029,4)
sieve()
done('Sieve_Flour_01',ware)

def hardtack(k):
 # Ring with an open centre, pin-pricked face and a scalloped baked rim.
 phase=rand(0,6.28)
 rows=[]
 for j in range(33):
  a=tau*j/32
  r=.224+.005*sin(7*a+phase)+.003*cos(a*13)
  rows.append([(w*cos(a),w*sin(a),h+.003*sin(a*4+phase)) for w,h in [(.047,-.011),(r-.012,-.013),(r,0),(r-.009,.014),(.052,.012),(.044,.004)]])
 solid(rows,k)
 for j in range(26):
  a=j*2.39;r=.112 if j%2 else .174
  disk('Reed',(r*cos(a),r*sin(a),.009),(r*cos(a),r*sin(a),.016),.007,5)
hardtack('Straw')
export_model('Crispbread_Rye_01',food)
for a in [-1,1]:
 x=.946*a
 beam('BogOak',(x,.144,.012),(x,.144,.676),.084)
 beam('PineGrey',(x,.13,.522),(x,-.294,.522),.063)
 beam('Elm',(x,.119,.162),(x,-.222,.511),.051)
 for z in [.104,.584]:peg(x,.106,z)
 hoop('Iron',x,-.247,.427,.088,.014,16,True)
line('Elm',(-1.134,-.247,.384),(1.134,-.247,.384),.032,12)
for j in range(18):
 i=len(verts);hardtack(R.choice(['Straw','Reed','FlaxGold']))
 relocate(i,((j-8.5)*.084+rand(-.009,.009),-.247,.371),rx=rand(-.361,.421),ry=pi*.5+rand(-.106,.108),rz=rand(-.047,.047))
done('Rack_Crispbread_01',ware)
def pie(x,y,z,r):
 vessel('Pot',x,y,z,r,.41*r,[(0,.763),(.17,.818),(.89,1),(1,.99)],26)
 vessel('Straw',x,y,z+.38*r,r,r,[(0,.931),(.089,.917),(.203,.711),(.252,.148)],30)
 for j in range(23):
  a=j*tau/23
  lump('Reed' if j%5==1 else 'Straw',x+r*.923*cos(a),y+r*.923*sin(a),z+.473*r,r*.127,r*.104,r*.09)
 for j in range(5):
  a=j*tau/5
  tube('Chestnut',[(x+cos(a)*r*t,y+sin(a)*r*t,z+r*h,r*w) for t,h,w in [(.161,.633,.008),(.389,.616,.039),(.613,.59,.006)]],5)
pie(0,0,0,.237)
done('Pie_Hearth_01',food)
def bun(x,y,z):
 oval('Reed',x,y,z+.039,.094,.092,.044,16)
 stroke('Straw',[(x+.0021*j*cos(j*.458),y+.0021*j*sin(j*.458),z+.086-.000023*j*j) for j in range(39)],.014,6)
 for j in range(6):
  a=rand(0,tau)
  lump('Ivory',x+.047*cos(a),y+.047*sin(a),z+.089,.007,.006,.005)
board('Elm',0,0,.022,.796,.511,.043)
for x in [-.233,0,.224]:
 for y in [-.119,.114]:bun(x+rand(-.021,.021),y,.046)
done('Board_SpiralBuns_01',food)
def scoop():
 solid([[(x,.099*cos(a),-.099*sin(a)),(x,.114*cos(a),-.114*sin(a)),(.171+.061*sin(a),.114*cos(a),-.114*sin(a)),(.171+.061*sin(a),.099*cos(a),-.099*sin(a))] for x,a in [(-.113,j*pi/24) for j in range(25)]],'Elm')
 solid([[(x,.101*cos(a),-.101*sin(a)) for a in [j*pi/18 for j in range(19)]] for x in [-.122,-.096]],'Chestnut')
 line('PineGrey',(-.34,0,-.071),(-.11,0,-.062),.031)
 oval('Break',-.347,0,-.072,.043,.039,.037)
 oval('Ivory',.034,0,-.031,.137,.094,.054)
scoop()
export_model('Scoop_Flour_01',ware)
# Open grain bin
for a in [-1,1]:
 for s in [-1,1]:
  timber((.653*a,s*.376,0),(.653*a,s*.376,.983),.053)
  peg(.653*a,s*.431,.376)
 for j in range(4):
  z=.345+j*.159
  box(R.choice(woodland),0,a*.394,z,1.381,.044,.159)
  box('PineGrey',a*.653,0,z,.045,.788,.157)
 beam('Elm',(-.733,a*.398,.978),(.733,a*.398,.978),.078)
 beam('Elm',(.662*a,-.379,.984),(.662*a,.379,.984),.076)
 beam('Iron',(.412*a,-.424,.284),(.412*a,-.424,.927),.03)
board('Chestnut',0,0,.274,1.34,.791,.081)
box('Straw',0,0,.691,1.272,.748,.267)
for j in range(92):
 x=rand(-.598,.598);y=rand(-.321,.321)
 lump(R.choice(['Reed','Straw','FlaxGold']),x,y,.826,.027,.014,.013)
i=len(verts);scoop();relocate(i,(.184,-.094,.927),rz=.461)
done('Bin_Grain_01',ware,'box')
for j in range(4):box('Woad',0,0,.186*j+.129,1.144,.091,.181,.019)
for s in [-1,1]:
 box('Elm',s*.561,0,.403,.063,.133,.804)
 box('Elm',0,0,.402+s*.374,1.182,.13,.054)
 for z in [.076,.749]:peg(.562*s,-.073,z)
 hoop('Iron',s*.419,0,.863,.076,.014)
 for j in range(4):hoop('Iron',s*.419,0,.964+j*.071,.049,.011,14,j%2==1)
line('Iron',(-.711,0,1.212),(.891,0,1.212),.029)
box('Iron',.846,0,1.199,.068,.168,.409)
beam('Iron',(.849,0,1.013),(.497,0,1.211),.039)
for s in [-1,1]:
 oval('Straw',0,s*.051,.403,.32,.053,.172)
 for j in range(3):
  x=(j-1)*.142
  stroke('Reed',[(x-.058,s*.091,.501),(x,s*.107,.419),(x+.043,s*.099,.364)],.017)
 for a in [-1,1]:
  stroke('FlaxGold',[(a*.267,s*.063,.142),(a*.402,s*.063,.311),(a*.463,s*.063,.619)],.01)
  for m in range(5):
   x=a*(.41+.012*m);z=.337+.053*m
   for q in [-1,1]:tube('Straw',[(x,.067*s,z,.01),(x+.039*q,.067*s,z+.051,.023),(x+.047*q,.067*s,z+.096,.002)],6)
done('Sign_Baker_01','Decorations/Signs')

# Kneading table with a raised back and a flour-dusted marble inset
legset(.926,.414,.872)
planktop(0,0,.901,2.217,1.116,6)
for s in [-1,1]:
 beam('Elm',(-.924,s*.412,.234),(.927,s*.412,.234),.083)
 beam('BogOak',(s*.921,-.408,.24),(s*.921,.416,.24),.076)
for j in range(4):board('Elm',0,(j-1.5)*.177,.301,1.773,.172,.051)
box('PineGrey',0,.511,1.044,2.192,.081,.224)
box('Silverstone',-.287,-.061,.958,1.323,.829,.049)
for j in range(24):
 a=j*2.39;r=rand(.101,.333)
 oval('Ivory',-.283+cos(a)*r*1.467,-.083+sin(a)*r,.984,rand(.014,.079),rand(.014,.047),.003,9)
for a in [-1,1]:oval('Bone',-.281+a*.224,-.054,1.079,.176,.163,.114,18)
i=len(verts);sieve();relocate(i,(.763,.137,.942))
i=len(verts);scoop();relocate(i,(.593,-.233,1.047),rz=-.324)
done('Bench_Kneading_01','Furniture/Workbenches',[[0,0,.47,2.195,1.111,.94]])
# Wooden proving bowl with a folded linen cloth over one side
vessel('Chestnut',0,0,0,.284,.215,[(0,.516),(.163,.671),(.638,.936),(.91,1),(1,.963),(.961,.899),(.43,.736),(.113,.533)])
circle('Reed',0,0,.176,.281,.011)
oval('Ivory',0,0,.173,.253,.251,.116)
rows=[]
for j in range(24):
 v=j/23
 row=[]
 for m in range(29):
  u=(m-14)/14
  x=u*.185
  y=.062-.369*sin(v*1.73)+.048*u*u
  z=.31-.109*v*v-.039*u*u-.146*max(0,(v-.739)/.261)+.013*sin(11*u+v)
  row.append((x,y,z))
 rows.append(row+[(x,y,z-.009) for x,y,z in row[::-1]])
solid(rows,'Hem')
for a in [2,4,24,26]:stroke('Madder',[row[a] for row in rows],.004)
done('Bowl_Proofing_01',ware)
