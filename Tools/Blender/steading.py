support=part.with_name('northern.py')
exec(compile(support.read_text(encoding="utf-8-sig"),str(support),'exec'))

yard='Architecture/Farm'
goods='Props/Husbandry'
def gable(w,d,z,snow=False):
 # Lap siding and overlapping split shakes. The bargeboards cross at the ridge.
 for side in (-1,1):
  y=side*(d-.31)
  for j in range(7):
   l=2*w*(1-(j+.48)/7)
   box(R.choice(woodland),0,y,z+w*.69*(j+.5)/7,l,.117,w*.69/7+.012)
  for a in (-1,1):
   beam('PineGrey',(0,y-.07*side,z),(a*w*.55,y-.07*side,z+w*.26),.112)
   beam('BogOak',(a*w*1.04,side*d,z-.091),(-a*.31,side*d,z+w*.69+.198),.134,.148)
   beam('Break',(a*w*1.04,side*(d+.074),z-.086),(-a*.286,side*(d+.074),z+w*.69+.2),.032)
   for t in [.1,.24,.41,.58,.75,.93]:
    peg(a*t*w,side*(d+.086),z+(1-t)*w*.69)
 for a in (-1,1):
  i=len(verts)
  length=w*1.215
  box('Umber',length/2,0,-.045,length,d*2,.104)
  n=round(length/.234)
  for row in range(n):
   m=round(d*8)+row%2
   for j in range(m):
    y=-d+2*d*(j+.5)/m
    x=(row+.64)*length/n
    box(R.choice(woodland),x+rand(-.026,.026),y,.038-.004*row,length/n*1.34,d*2/m-.002,.06,.014,rand(-.029,.029))
    if snow and (row<n-1 or j%3):
     cap(x,y,.066-.004*row,.241,d/m*1.55,rand(.079,.15))
  relocate(i,(0,0,z+w*.69),ry=atan(.69),rz=pi if a<0 else 0)
  timber((a*w,-d,z-.084),(a*w,d,z-.084),.065,k='BogOak')
  if snow:icicles(a*w,-d+.17,z-.13,.11,4)
 timber((0,-d-.13,z+w*.69+.054),(0,d+.13,z+w*.69+.054),.084,snow=snow)
def door(y,z,h):
 for j in range(7):
  box(R.choice(['Madder','Madder','Chestnut']),.145*(j-3),y,z+h*.5,.144,.078,h)
 for s in (-1,1):
  timber((s*.58,y,z),(s*.58,y,z+h+.139),.077,k='BogOak')
  for a in [.14,.27,.68,.81]:
   peg(s*.58,y-.077,z+a*h)
 for a in [.19,.82]:
  t=z+h*a
  beam('Iron',(-.613,y-.06,t),(.259,y-.06,t),.044)
  box('Bronze',.264,y-.067,t,.093,.047,.093)
  for j in range(5):peg(-.51+.16*j,y-.081,t,.012)
  for s in [-1,1]:stroke('Iron',[(.06,y-.06,t),(.12,y-.06,t+s*.072),(.197,y-.06,t+s*.064)],.016)
 t=z+h*.49
 peg(.342,y-.051,t,.045);hoop('Bronze',.342,y-.099,t-.052,.058,.012)
 box('PineGrey',0,y,z+h+.071,1.52,.194,.154)
 for j in range(9):peg((j-4)*.154,y-.1,z+h+.071)
for snowy in [False,True]:
 for a in [-1,1]:
  for s in [-1,1]:
   x,y=a*1.24,s*.93
   stone(x,y,0,.55,.55,.25,False)
   stone(x,y,.235,.667,.681,.158,snowy)
   timber((x,y,.38),(x,y,.718),.136)
   if snowy:drift(x,y,.66,.48,.225)
  timber((a*1.24,-1.34,.677),(a*1.24,1.34,.677),.111)
 for j in range(10):
  board('BogOak',0,-1.135+.252*j,.81,3.43,.25,.109)
 for j in range(10):
  z=.969+.206*j
  for s in [-1,1]:
   timber((-1.71,s*1.131,z),(1.71,s*1.131,z),.106,k=R.choice(['Elm','Chestnut','PineGrey']))
   timber((s*1.49,-1.387,z+.08),(s*1.49,1.387,z+.08),.108)
 door(-1.286,.87,1.872)
 for s in [-1,1]:
  x=s*1.017
  box('Bark',x,-1.254,2.284,.372,.042,.493)
  for j in range(4):box('PineGrey',x,-1.287,2.1+j*.119,.33,.041,.067)
  box('BogOak',x,-1.302,2.011,.477,.224,.066)
  if snowy:cap(x,-1.37,2.039,.225,.086,.084)
 gable(1.886,1.69,2.985,snowy)
 done('Granary_Raised'+('_Snow' if snowy else '')+'_01',yard,[[0,0,1.48,3.15,2.44,2.96],[0,0,3.43,1.92,2.6,.91]])
for j in range(5):
 y=(j-2)*.297;z=.161*(j+1)
 board(R.choice(woodland),0,y,z,1.412,.301,.073)
 for s in (-1,1):
  nail(.51*s,y,z+.036)
  box('BogOak',s*.51,y,(z-.033)/2,.115,.18,z-.034)
for s in (-1,1):beam('PineGrey',(s*.61,-.69,.06),(s*.61,.722,.766),.102)
done('Steps_Granary_01',yard,[[0,(j-2)*.297,.08*(j+1),1.409,.297,.16*(j+1)] for j in range(5)])

def hive(x,y,z):
 for j in range(13):
  r=.239*sqrt(1-(j/13)**2)
  circle(R.choice(['Straw','Reed','FlaxGold']),x,y,z+.023+j*.041,r,.026,22)
 turned('Reed',x,y,z,[(0,.224),(.219,.211),(.433,.156),(.518,.085),(.548,.049)])
 oval("Straw",x,y,z+.521,.104,.104,.039)
 for j in range(8):
  a=tau*j/8
  stroke('Twine',[(x+cos(a)*(.025+.24*sqrt(1-(q/13)**2)),y+sin(a)*(.025+.24*sqrt(1-(q/13)**2)),z+.023+q*.041) for q in range(14)],.009)
 oval('Ink',x,y-.259,z+.099,.058,.019,.042)
 box('Elm',x,y-.278,z+.053,.158,.104,.021)
hive(0,0,0)
done('Beehive_Skep_01',goods,'round')
for a in [-1,1]:
 for s in [-1,1]:
  timber((a*.812,s*.321,0),(a*.812,s*.321,1.391 if s>0 else .569),.064)
 beam('PineGrey',(a*.812,-.4,.51),(a*.812,.43,.51),.111)
 beam('BogOak',(a*.812,-.408,1.143),(a*.812,.32,1.39),.104)
for j in range(5):board('Elm',0,(j-2)*.155,.604,2,.157,.056)
for j in range(12):
 beam(R.choice(woodland),(-.99+j*.18,-.54,1.157),(-.99+j*.18,.515,1.511),.178,.054)
for j in range(3):hive((j-1)*.642,-.033,.633)
done('Apiary_Sheltered_01',yard,'box')
# Octagonal pigeon tower with alternating entry holes, slate scales and a brass vane
stone(0,0,0,.648,.641,.307,False)
timber((0,0,.23),(0,0,2.127),.139)
for j in range(8):
 a=j*pi/4
 i=len(verts)
 beam('BogOak',(0,-.045,1.367),(0,-.48,2.047),.093)
 box('PineGrey',0,-.44,2.548,.367,.064,1.04)
 for q in range(2):
  z=2.24+.496*q
  oval('Ink',0,-.473,z,.085,.016,.115)
  box('Ink',0,-.48,z-.061,.167,.019,.127)
  box('Elm',0,-.507,z-.135,.309,.212,.047)
  for s in [-1,1]:box('Limewash',s*.127,-.483,z+.089,.04,.021,.371)
 for q in range(6):
  r=.723-.115*q;z=3.012+.154*q
  solid([[(-t*.41,-t,u),(t*.41,-t,u),(t*.41,-t,u+.047),(-t*.41,-t,u+.047)] for t,u in [(r,z),(r-.14,z+.185)]],R.choice(['Slate','Silverstone','Basalt']))
 relocate(i,rz=a)
for h in [1.961,2.491,3.012]:disk('BogOak',(0,0,h),(0,0,h+.075),.591,8)
line('Iron',(0,0,3.78),(0,0,4.413),.024)
oval('Bronze',0,0,3.991,.088,.088,.139)
beam('Bronze',(-.303,0,4.222),(.324,0,4.222),.034)
for s in [-1,1]:beam('Bronze',(.216,0,4.222+s*.089),(.342,0,4.222),.035)
box('Madder',-.239,0,4.222,.143,.032,.17)
done('Dovecote_Octagonal_01',yard,[[0,0,1.023,.515,.515,2.046],[0,0,2.564,1.02,1.02,1.141]])

# Milk churn, small cheese press, waxed wheels and a slatted drying stand
def churn(x,y,z):
 for j in range(16):
  i=len(verts)
  beam(R.choice(['Pine','Elm','Break']),(0,-.183,0),(0,-.131,.644),.063,.043)
  relocate(i,(x,y,z),rz=tau*j/16)
 turned('Umber',x,y,z,[(0,.176),(.64,.121)])
 for t in [.044,.125,.51,.61]:circle('Iron',x,y,z+t,.205-t*.081,.014)
 disk('Elm',(x,y,z+.64),(x,y,z+.674),.161)
 line('PineGrey',(x,y,z+.67),(x,y,z+1.092),.024)
 line('Elm',(x-.111,y,z+1.076),(x+.111,y,z+1.076),.026)
churn(0,0,0)
done('Churn_Butter_01',goods,'round')
def cheese(x,y,z,r):
 vessel('Straw',x,y,z,r,r*.599,[(0,.91),(.089,.986),(.52,1.01),(.914,.985),(1,.912)])
 circle('Reed',x,y,z+.322*r,r,.004)
 circle('Reed',x,y,z+.599*r,r*.491,.004)
 for j in [-1,1]:
  beam('Reed',(x-.024,y,z+.601*r),(x+.024,y+j*.029,z+.601*r),.006)
cheese(0,0,0,.194)
done('Cheese_Rind_01','Props/Food')
for s in [-1,1]:
 timber((.397*s,0,0),(.397*s,0,1.34),.066)
 beam('BogOak',(.397*s,-.411,.078),(.397*s,.411,.078),.141)
 for a in [-1,1]:beam('Chestnut',(.397*s,.322*a,.121),(.397*s,0,.454),.071)
 peg(.397*s,-.068,1.198)
board('Elm',0,0,.307,1.02,.58,.087)
box('BogOak',0,0,1.195,1.14,.185,.142)
turned('Pine',0,0,.352,[(0,.221),(.233,.22),(.26,.205)])
for j in range(4):circle('Umber',0,0,.366+j*.073,.22,.014)
disk('Elm',(0,0,.601),(0,0,.651),.207)
line('BogOak',(0,0,.65),(0,0,1.48),.061)
stroke('Chestnut',[(.065*cos(i*.54),.065*sin(i*.54),.694+i*.0037) for i in range(202)],.01)
line('Elm',(-.34,-.16,1.429),(.34,.16,1.429),.025)
done('Press_Cheese_01',goods,'box')
for s in [-1,1]:
 for a in [-1,1]:post(.793*a,s*.289,0,1.717,.042)
 if s==1:beam('Elm',(-.79,s*.29,.071),(.79,s*.29,1.533),.057)
for j in range(5):
 z=.147+j*.355
 for m in range(4):board('PineGrey',0,(m-1.5)*.177,z,1.788,.174,.046)
 for m in range(4):
  if j==4 and m>1 or j==2 and m==0:continue
  cheese((m-1.5)*.371,rand(-.109,.101),z+.025,rand(.155,.182))
done('Rack_Cheese_01',goods,'box')

# Bent ash runners with iron shoes and rope lashings
def sleigh():
 for s in (-1,1):
  x=.469*s
  path=[(.97,.156),(.842,.084),(.712,.063),(-.807,.063),(-1.078,.103),(-1.274,.215),(-1.369,.379),(-1.356,.485),(-1.288,.53),(-1.231,.517)]
  for k,r,w in [('Iron',-.053,.013),('Elm',0,.055)]:
   solid([[(x+dx,y,z+r+dz) for dx,dz in [(-.048,-w),(.048,-w),(.048,w),(-.048,w)]] for y,z in path],k)
  for y in [-.726,0,.726]:
   beam('Chestnut',(x,y,.096),(x*.893,y,.403),.095)
   wrap(x*.945,y,.197,.073,4)
  beam('BogOak',(x,-.896,.358),(x,.906,.358),.095)
  for y in [-.791,.791]:
   beam('Elm',(x,y,.412),(x*1.202,y,.824),.071)
   wrap(x*1.16,y,.713,.049,4)
  beam('PineGrey',(x*1.17,-.978,.741),(x*1.17,.944,.741),.061)
  hoop('Iron',x,-1.314,.46,.094,.013,side=True)
 for j in range(9):board(R.choice(woodland),0,(j-4)*.194,.432,1.1,.19,.063)
 line('Elm',(-.53,-1.291,.461),(.53,-1.291,.461),.044)
 stroke('Twine',[(-.419,-1.291,.461),(0,-1.664,.074),(.419,-1.291,.461)],.018)
sleigh()
done('Sled_Runner_01',goods,'box')
sleigh()
for j in range(3):
 for q in range(4-j):
  x=(q-(3-j)/2)*.234;z=.586+j*.207
  line(R.choice(['Bark','BogOak','PineGrey']),(x,-.984,z),(x,rand(.87,1.124),z),.116,12)
  line('Break',(x,-.988,z),(x,-.995,z),.101,12)
  hoop('Chestnut',x,-.998,z,.058,.004)
  if j==2:cap(x,0,z+.079,.157,.842,.127)
for s in [-1,1]:
 stroke('Twine',[(x,s*.64,z) for x,z in [(-.52,.371),(-.447,.751),(-.175,1.134),(.172,1.134),(.442,.761),(.52,.371)]],.023)
done('Sled_Timber_01',goods,'box')
for x in [-.744,-.372,0,.372,.744]:
 beam('PineGrey',(x,-.674,.194),(x,.674,.194),.109)
 for j in range(5):
  y=(j-2)*.256
  tube('Iron',[(x,y,.255,.033),(x,y,.079,.026),(x,y+.032,0,.006)],5)
for y in [-.393,.393]:
 beam('Elm',(-.844,y,.286),(.844,y,.286),.11)
 for s in [-1,1]:wrap(s*.744,y,.306,.077,3)
for s in [-1,1]:beam('BogOak',(s*.745,-.549,.186),(0,-1.16,.19),.084)
hoop('Iron',0,-1.186,.191,.103)
done('Harrow_Spike_01',goods,'box')
# Sheaves are draped over each side of the rack, with ragged straw tips.
for s in [-1,1]:
 timber((s*1.652,0,0),(s*1.652,0,2.139),.077)
 for a in [-1,1]:beam('BogOak',(s*1.652,a*.66,0),(s*1.652,0,.953),.092)
for j in range(3):
 z=.674+j*.552
 line('Elm',(-1.831,0,z),(1.83,0,z),.057)
 for s in [-1,1]:wrap(1.65*s,0,z-.045,.107,8)
 for m in range(9):
  if j==2 and m<3 or j==1 and m==0:continue
  x=(m-4)*.319
  for s in [-1,1]:
   for i in range(12):
    a=x+rand(-.155,.155)
    y=s*rand(.144,.292)
    tube(R.choice(['Reed','Straw','FlaxGold']),[(a,0,z+.067,.052),(a+.01,y*.669,z+.034,.055),(a,y,z-.219,.041),(a+rand(-.062,.062),y*1.12,z-rand(.419,.651),.004)],5)
done('Rack_Hay_01',yard,[[0,0,1.02,3.454,.434,2.04]])
