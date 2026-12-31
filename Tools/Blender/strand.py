support=part.with_name('northern.py')
exec(compile(support.read_text(encoding="utf-8-sig"),str(support),'exec'))

shore='Props/Fishing'
port='Architecture/Waterfront'
def oar():
 tube('PineGrey',[(-1.09,0,0,.026),(-1.064,0,0,.034),(-.83,0,0,.028),(-.793,0,0,.046),(-.435,0,0,.041),(.58,0,0,.027),(.976,0,0,.011)],10)
 for j in range(13):
  hoop('Twine',-.18+.015*j,0,0,.041,.009,12,True)
 solid([[(x,r*cos(a),h*sin(a)) for a in [tau*i/10 for i in range(10)]] for x,r,h in [(.348,.022,.021),(.45,.061,.022),(.686,.096,.021),(1.084,.111,.014),(1.1,.099,.009)]],'Elm')
 for x in [.853,.919]:box('Madder',x,0,0,.039,.194,.035,.01)
export=export_model
oar()
export('Oar_Ash_01',shore)
def skiff(snow):
 # Lap-strake hull. Station profiles converge on the stems, rising towards the gunwale.
 def pt(t,h,s,dr=0):
  return (t*(1.889+.211*h),s*((.182+.573*sin(h*1.41))*(1-abs(t)**2.23)+.019+dr),.082+.556*h**1.61+(.275+.074*h)*abs(t)**3)
 def plank(s,l,h,k):
  solid([[pt(t,l,s,-.022),pt(t,l,s,.02),pt(t,h,s,.013),pt(t,h,s,-.031)] for t in [(i-16)/16 for i in range(33)]],k)
 for s in (-1,1):
  for i,k in enumerate(['BogOak','Elm','PineGrey','Chestnut','Elm','Madder']):
   plank(s,i/6,(i+1)/6+.014,k)
  rail=[pt(i/16,1.015,s) for i in range(-16,17)]
  stroke('BogOak',rail,.043,9)
  stroke('Break',[pt(i/16,.863,s,.02) for i in range(-16,17)],.011,6)
  for j in range(-8,9):
   t=j/9
   for h in [.269,.47,.68,.938]:
    line('Iron',pt(t,h,s,.006),pt(t,h,s,.026),.012,6)
   if j%2==0:
    stroke('BogOak',[pt(t,q/8,s,-.031) for q in range(9)],.041,7)
  x,y,z=pt(-.1,1,s)
  for dx in [-.076,.076]:line('Elm',(x+dx,y,z-.084),(x+dx*1.26,y,z+.142),.029)
  for j in range(4):stroke('Twine',[(x-.111,y+.039,z+.036+j*.012),(x+.11,y+.039,z+.036+j*.012)],.008)
  tube('BogOak',[(1.783*s,0,.302,.061),(1.969*s,0,.446,.073),(2.106*s,0,.991,.074),(2.077*s,0,1.106,.054),(2.019*s,0,1.159,.022)],9)
  wrap(s*2.091,0,1.005,.074,5)
  if snow:
   for j in range(-5,6):
    x,y,z=pt(j/6,1.018,s)
    cap(x,y,z,.218,.088,.085,atan(-x*s*.35))
 solid([[(x,y,z+q) for x,y,z,q in [(*pt(t,0,1),-.061),(*pt(t,0,-1),-.061),(*pt(t,0,-1),.018),(*pt(t,0,1),.018)]] for t in [(i-16)/16 for i in range(33)]],'Umber')
 stroke('BogOak',[(1.9*t,0,.057+.28*abs(t)**3) for t in [i/16 for i in range(-16,17)]],.057)
 for j in range(-2,3):board('PineGrey',0,j*.135,.203+.007*abs(j),2.57-.29*abs(j),.13,.052)
 for x in [-1.208,.097,1.216]:
  i=len(verts);w=1.38-.326*x*x
  board('Elm',0,0,0,w,.263,.061)
  for a in [-1,1]:nail(a*(w*.5-.083),0,.031)
  if snow:cap(0,0,.026,w*.495,.137,.085)
  relocate(i,(x,0,.527+.033*abs(x)),rz=pi/2)
 if snow:
  for x in [-.64,.63]:cap(x,0,.214,.514,.492,.23)
 else:
  for s in [-1,1]:
   i=len(verts);oar();relocate(i,(.09,s*.235,.638),rz=s*.123,ry=-.035)
 done('Skiff_Clinker'+('_Snow' if snow else '')+'_01',shore,[[0,0,.33,2.25,1.398,.65]]+[[s*1.51,0,.496,.81,.706,.633] for s in [-1,1]])
skiff(False)
skiff(True)
def jetty(n,snow,broken):
 half=n/2
 for s in [-1,1]:
  y=s*.794
  timber((-half+.084,y,.871),(half-.084,y,.871),.099)
  for a in [-1,1]:
   x=(half-.228)*a
   h=rand(1.34,1.535)
   tube('BogOak',[(x,y,0,.123),(x,y,.427,.126),(x+.014,y,.836,.105),(x,y,h,.109)],11)
   disk('Break',(x,y,h-.003),(x,y,h+.01),.097,11)
   circle('Elm',x,y,h+.011,.063,.005)
   wrap(x,y,h-.145,.111,7)
   for j in range(3):circle('LichenGrey',x,y,.41+j*.026,.126,.018,12)
   if snow:cap(x,y,h,.136,.128,.116)
   beam('PineGrey',(x,y,.307),(x-a*.664,y,.865),.111)
  if s==1 and not broken:
   for m in range(2):
    stroke('Twine',[((half-.226)*t,y,1.285-(1-t*t)*(.156+.192*m)) for t in [j/12 for j in range(-12,13)]],.019)
 for j in range(n*5):
  x=-half+.1+j*.2
  if broken and j in [5,7]:continue
  start=len(verts)
  w=rand(2.044,2.121)
  if broken and j in [4,6,8]:
   timber((0,-.974,1.016),(0,rand(-.08,.693),1.016),.095,broken=True)
   continue
  board(R.choice(['PineGrey','BogOak','PineGrey','Elm']),0,0,1.01,w,.197,.082)
  for s in [-1,1]:
   for a in [-1,1]:nail(s*.792,a*.046,1.05)
  relocate(start,(x,0,0),rz=pi/2)
  verts[start:]=[(min(half,max(-half,X)),Y,Z) for X,Y,Z in verts[start:]]
 if snow:
  for j in range(n*3):cap(rand(-half+.443,half-.443),rand(.393,.783),1.047,.445,.305,rand(.073,.183))
  icicles(0,-1.036,.99,n*.959,n*4)
 pieces=[[0,0,.529,n,2.02,1.05]] if not broken else [[-.6,0,.529,.8,2,1.05],[.92,0,.529,.16,2,1.05]]
 done('Jetty_'+('Ruined_' if broken else 'Snow_' if snow else 'Rope_')+str(n*100)+'_01',port,pieces)
jetty(4,False,False)
jetty(4,True,False)
jetty(2,False,True)

# Open wicker eel pot, with a second inward narrowing mouth and willow hoops
def creel():
 profile=[(-.57,.196),(-.49,.242),(-.24,.275),(.284,.265),(.453,.221),(.531,.158),(.538,.125),(.386,.096),(.196,.054)]
 for j in range(32):
  a=tau*j/32
  stroke(R.choice(['Reed','PineGrey','Straw']),[(x,r*cos(a+.131*x),r*sin(a+.131*x)) for x,r in profile],.009,5)
 for x,r in profile:hoop('Twine',x,0,0,r,.014,24,True)
 for j in range(11):
  x=-.535+j*.096
  r=next(a+(b-a)*(x-u)/(v-u) for (u,a),(v,b) in zip(profile,profile[1:]) if u<=x<=v)
  hoop('Reed',x,0,0,r,.008,24,True)
 for j in range(10):
  a=tau*j/10
  line('Reed',(-.57,0,0),(-.57,.191*sin(a),.191*cos(a)),.009,6)
 stroke('Twine',[(-.52,0,.235),(-.398,0,.348),(.124,0,.36),(.44,0,.221)],.016)
creel()
export('Trap_Eel_Wicker_01',shore,'box')
for x in [-1.4,1.4]:
 timber((x,0,0),(x,0,2.38),.079)
 wrap(x,0,2.061,.099,9)
 for a in [-1,1]:beam('BogOak',(x,a*.569,0),(x,0,.828),.096)
def net(t,v):
 return (1.375*t+.059*v*sin(7*t),.142*v*sin(6*t)+.171*sin(pi*v)+.043*sin(14*t),2.105-.356*(1-t*t)-v*(1.362+.132*sin(7*t)))
for s in [-1,1]:
 for j in range(-19,20):
  pts=[net((j+s*q*.5)/12,q/14) for q in range(15) if abs(j+s*q*.5)<=12]
  if len(pts)>1:stroke('Reed',pts,.007,4)
for v in [0,1]:
 stroke('Twine',[net(t/24,v) for t in range(-24,25)],.016)
 for j in range(-6,7):
  p=net(j/6,v)
  if v:line('Iron',p,tuple(V(p)+V((0,0,-.076))),.024)
  else:oval('Break' if j%3 else 'Madder',*p,.071,.047,.061,10)
for t in [-1,1]:stroke('Twine',[net(t,j/14) for j in range(15)],.013)
done('Net_Mending_01',shore,[[0,0,1.07,2.915,.224,2.14]])
# Stockfish split and paired, hanging by the tail with the spine exposed
def stock(x,y,z,h):
 for a in [-1,1]:
  def row(v,w):
   return [(x+h*(w*cos(t)+.041*v*a),y+h*(a*.095*v+.038*sin(t)*w/.088),z-h*v) for t in [tau*i/8 for i in range(8)]]
  solid([row(v,w) for v,w in [(0,.011),(.097,.024),(.377,.071),(.781,.092),(1,.072)]],R.choice(['Bone','Tea','Break']))
  stroke('Reed',[(x+h*.041*v*a,y+h*(a*.095*v+a*.032),z-h*v) for v in [.152,.372,.761,.988]],.013)
  for j in range(6):
   t=.397+.086*j
   line('Ivory',(x+h*(.041*t*a-.067),y+h*(a*.095*t+a*.025),z-h*(t+.042)),(x+h*.041*t*a,y+h*(a*.095*t+a*.036),z-h*t),.006,5)
 hoop('Twine',x,y,z+.064,.083,.01,12,True)
for a in [-1,1]:
 for s in [-1,1]:
  timber((a*1.615,s*.99,0),(a*1.615,-s*.098,2.502),.059)
 timber((a*1.615,-.803,.667),(a*1.615,.803,.667),.046)
 wrap(a*1.615,0,2.182,.112,6)
for s in [-1,1]:
 for j in range(2):
  y=s*(.272+j*.421);z=1.863-j*.866
  line('BogOak',(-1.879,y,z),(1.879,y,z),.061,10)
  for m in range(10):
   if (m+3*j+s)%8:stock((m-4.5)*.303,y,z-.076,rand(.509,.758))
done('Rack_Stockfish_01',shore,'box')

# Iron grapnel with four curved flukes, eye and a bound cross-stock
tube('Iron',[(0,0,.063,.092),(0,0,.137,.077),(0,0,.828,.046),(0,0,1.003,.033)],10)
for j in range(4):
 i=len(verts)
 tube('Iron',[(0,0,.116,.067),(.149,0,.047,.048),(.272,0,.089,.047),(.343,0,.195,.037),(.349,0,.279,.018)],8)
 solid([[(x,y,z),(x+.028,y,z),(x+.028,-y,z),(x,-y,z)] for x,y,z in [(.313,.045,.174),(.333,.096,.217),(.298,.008,.394)]],'Tool')
 relocate(i,rz=j*pi/2)
line('Elm',(-.438,0,.829),(.438,0,.829),.052)
for s in [-1,1]:
 for j in range(4):hoop('Twine',s*(.358+j*.015),0,.829,.055,.009,14,True)
wrap(0,0,.696,.056,6)
hoop('Iron',0,0,1.081,.101,.021)
done('Anchor_Grapnel_01',shore,'round')
def floatline():
 for j in range(9):
  t=j*.069
  stroke('Twine',[((.397-.022*j)*cos(a),(.3-.016*j)*sin(a),.024+j*.019+.009*sin(3*a+t)) for a in [tau*q/30+t for q in range(31)]],.018)
 for x,y,z in [(-.236,-.197,.146),(.109,-.241,.132),(.332,-.113,.123)]:
  turned('Break',x,y,z-.098,[(0,.044),(.044,.075),(.144,.075),(.192,.039)],12)
  for q in [0,.022]:circle('Madder',x,y,z+q,.074,.013)
  circle('Twine',x,y,z-.062,.072,.013)
floatline()
export('Line_CorkFloats_01',shore)
# Mooring timber with a chafed rope, worn cap and iron cross bolt
timber((0,0,0),(0,0,.956),.148,k='BogOak')
line('Iron',(-.344,0,.734),(.344,0,.734),.044)
for s in [-1,1]:disk('Iron',(s*.318,0,.734),(s*.356,0,.734),.063)
for j in range(5):circle('Twine',0,0,.468+j*.041,.204,.023)
stroke('Twine',[(.204,0,.51),(.193,-.22,.375),(.107,-.254,.083),(-.117,-.301,.029),(-.411,-.167,.028),(-.487,.017,.031)],.022)
box('Iron',0,0,.879,.316,.316,.065)
peg(0,-.153,.879)
done('Bollard_Tarred_01',port,[[0,0,.482,.343,.343,.964]])
# Shore winch, separate from the jetty to allow corner placement.
for s in [-1,1]:
 x=.548*s
 timber((x,-.55,.062),(x,.55,.062),.068)
 timber((x,0,.111),(x,0,1.101),.087,k='PineGrey')
 peg(x,-.084,.927)
 for a in (-1,1):beam('Elm',(x,a*.491,.12),(x,0,.564),.095)
 beam('BogOak',(-.614,s*.322,.166),(.614,s*.322,.166),.104)
line('BogOak',(-.726,0,.79),(.735,0,.79),.106,14)
for s in [-1,1]:
 disk('Elm',(s*.368,0,.79),(s*.436,0,.79),.287,16)
 hoop('Iron',s*.412,0,.79,.281,.021,24,True)
 for j in range(8):
  a=tau*j/8
  line('Iron',(s*.43,.21*cos(a),.79+.21*sin(a)),(s*.45,.21*cos(a),.79+.21*sin(a)),.016)
for q in range(3):
 stroke('Twine',[(-.344+.68*i/354,(.129+q*.044)*cos(i*.31),.79+(.129+q*.044)*sin(i*.31)) for i in range(355)],.021,5)
beam('Iron',(.702,0,.79),(.702,-.292,1.1),.064)
line('Elm',(.694,-.292,1.1),(1.004,-.292,1.1),.042)
stroke('Twine',[(.341,.209,.791),(.324,.177,.557),(.137,-.074,.136),(.041,-.507,.039),(-.073,-.879,.021)],.022)
done('Winch_Slipway_01',port,[[0,0,.571,1.429,.693,1.142]])
# Reed beds for transitions at the water's edge
for snow in [False,True]:
 for j in range(9):
  x=rand(-.747,.747);y=rand(-.349,.349);h=rand(.77,1.661)
  for i in range(13):
   a=tau*i/13;dx=cos(a)*rand(.163,.443);dy=sin(a)*rand(.18,.364)
   H=rand(.43,.88)*h
   tube(R.choice(['Reed','Sage','Straw','LichenGrey']),[(x+dx*.2,y+dy*.2,0,.024),(x+dx*.339,y+dy*.339,H*.541,.021),(x+dx*.67,y+dy*.67,H*.913,.016),(x+dx,y+dy,H,.001)],4)
  line('Reed',(x,y,0),(x+.137,y,h),.012)
  tube('Chestnut',[(x+.113,y,h-.211,.022),(x+.12,y,h-.19,.037),(x+.137,y,h,.032),(x+.138,y,h+.011,.017)])
  if snow:
   cap(x,y,.029,.317,.235,.176)
   cap(x+.138,y,h,.053,.044,.045)
 done('Reeds_Bulrush'+('_Snow' if snow else '')+'_01','Nature/Wetlands')
