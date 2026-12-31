support=part.with_name('northern.py')
exec(compile(support.read_text(encoding="utf-8-sig"),str(support),'exec'))

bridge='Architecture/Bridges'
def finish(name,collision):
 # Abutting end faces and a common walking plane 2 m above each footing.
 verts[:]=[(max(-2,min(2,x)),y,max(0,z)) for x,y,z in verts]
 assert abs(min(p[2] for p in verts))<.001
 export_model('Bridge_'+name+'_400_01',bridge,collision,ground=False)
def deck_hulls():
 return [[0,0,1.885,4,3.126,.23]]+[[0,s*1.419,2.426,4,.312,.852] for s in (-1,1)]
def ashlar(x,y,z,w,d,h,k=None):
 stone(x,y,z,w,d,h,False,k or R.choice(['Rock','Slate','Granite','Rock','Silverstone']))
def arch(snow):
 # Radial voussoirs follow a segmental arch. A recessed spandrel sits behind the ring.
 def point(t,r,y):return (1.45*r*cos(t),y,.449+1.031*r*sin(t))
 for s in [-1,1]:
  for j in range(3):
   for m in range(5):ashlar(1.738*s,(m-2)*.61,.224*j,.579,.609,.224)
 for j in range(17):
  t0=j*pi/17;t1=(j+1)*pi/17
  def section(y):
   return [point(t0,1.032,y),point(t1,1.032,y),(min(2,1.032*1.45*cos(t1)),y,1.837),(1.032*1.45*cos(t0),y,1.837)]
  solid([section(y) for y in [-1.413,1.413]],'Slate')
  for m in range(4):
   y=-1.569+m*.784
   r=1.219+rand(-.018,.021)+(.087 if j==8 else 0)
   solid([[point(t0+.002,1,Y),point(t1-.002,1,Y),point(t1-.002,r,Y),point(t0+.002,r,Y)] for Y in [y,y+.781]],R.choice(['Granite','Rock','Silverstone','Slate']))
 for s in [-1,1]:
  for j in range(4):
   for m in range(2):ashlar(1.744*s,(m-.5)*1.417,.661+j*.287,.512,1.402,.289,'Slate')
  for side in [-1,1]:
   for j in range(4):
    w=[.24,.386,.632,1.046][j]
    ashlar(s*(2-w/2),1.416*side,.684+j*.283,w,.189,.276)
 for j in range(8):
  for m in range(6+j%2):
   w=4/(6+j%2)
   ashlar(-2+w*(m+.5),(j-3.5)*.381,1.812,w-.003,.383,.18,'Rock' if R.random()<.54 else 'Silverstone')
 for a in [-1,1]:
  y=a*1.414
  for j in range(3):
   n=7+j%2
   for m in range(n):
    w=4/n;x=-2+w*(m+.5)
    ashlar(x,y,1.976+j*.218,w,.311,.219)
  for m in range(6):
   x=(m-2.5)*.667
   ashlar(x,y,2.617,.669,.411,.167,'Slate')
   if snow:
    cap(x,y,2.761,.403,.233,rand(.095,.183))
    if m%2:icicles(x,y+a*.197,2.734,.442,4)
    cap(x,y-a*.286,1.988,.465,.213,rand(.063,.161))
   elif m%3==0:
    for q in range(8):
     lump(R.choice(['LichenGrey','Olive']),x+rand(-.278,.234),y+a*.185,2.753,rand(.046,.131),.046,.043)
  for j in [-1,1]:
   x=1.758*j
   ashlar(x,y,1.962,.481,.434,.886,'Granite')
   ashlar(x,y,2.813,.498,.516,.153,'Silverstone')
   if snow:cap(x,y,2.94,.274,.296,.169)
  # Iron tie plates and a bronze sun on the keystone
  disk('Iron',(0,y,1.642),(0,a*1.587,1.642),.129,8)
  hoop('Bronze',0,a*1.595,1.642,.094,.012,16)
  disk('Bronze',(0,y,1.642),(0,a*1.611,1.642),.048,6)
 hulls=deck_hulls()
 for s in [-1,1]:
  hulls.extend([[s*1.734,0,.891,.532,3.02,1.782],[s*1.29,0,1.478,.362,3,.585]])
 hulls.append([0,0,1.646,2.242,3,.275])
 finish('Arch'+('_Snow' if snow else ''),hulls)
arch(False)
arch(True)
def timber_span(snow,covered):
 for j in range(20):
  i=len(verts)
  board(R.choice(['PineGrey','PineGrey','Elm','BogOak']),0,0,1.952,rand(3.008,3.125),.198,.091)
  for y in [-1.378,-.456,.456,1.378]:
   nail(y,rand(-.053,.053),1.997)
  relocate(i,((j-9.5)*.2,0,0),rz=pi/2)
 for y in [-1.357,-.456,.456,1.357]:
  timber((-2,y,1.786),(2,y,1.786),.127,k='BogOak')
 hulls=deck_hulls()
 for a in [-1,1]:
  x=a*1.703
  timber((x,-1.629,1.527),(x,1.629,1.527),.127,k='PineGrey')
  for s in [-1,1]:
   y=s*1.39
   timber((x,y,-.021),(x,y,4.562 if covered else 3.018),.098,k='BogOak')
   hulls.append([x,y,.9,.217,.217,1.8])
   for t in [.275,1.302,2.788]:wrap(x,y,t,.139,6)
   beam('Elm',(x,y,.332),(a*.288,y,1.688),.172)
   beam('PineGrey',(x,y,.616),(x,s*.495,1.527),.124)
   for h in [.446,1.53,2.246,2.895]:
    disk('Iron',(x,y,h),(x,1.519*s,h),.037,8)
   if snow and not covered:cap(x,y,3.008,.154,.156,.141)
  if covered:
   beam('Elm',(x,-1.611,4.374),(x,1.611,4.374),.153)
   for s in [-1,1]:
    beam('PineGrey',(x,s*1.382,3.657),(x,s*.638,4.392),.131)
    beam('BogOak',(x,s*1.818,4.306),(x,0,5.219),.142)
 for s in [-1,1]:
  y=s*1.389
  for z in [2.192,2.907]:
   timber((-2,y,z),(2,y,z),.081,k='Elm')
  for j in [-1,1]:
   beam('PineGrey',(j*1.685,y,2.203),(0,y,2.879),.114)
   beam('BogOak',(j*1.685,y+s*.067,2.878),(0,y+s*.067,2.184),.105)
   disk('Bronze',(.837*j,y,2.538),(.837*j,y+s*.149,2.538),.043,9)
  if snow:
   for j in range(7):
    x=(j-3)*.569
    cap(x,y-.111*s,1.994,.394,.211,.119)
    if not covered:cap(x,y,2.963,.361,.129,.124)
  if covered:
   timber((-2,y,4.399),(2,y,4.399),.114)
   for j in range(9):
    i=len(verts)
    d=.223*j
    box('BogOak',0,0,0,4,.269,.069)
    for m in range(14):
     x=(m-6.5)*.286
     box(R.choice(woodland),x,rand(-.029,.026),.053,.284,.319,.054,.009)
    if snow:
     for m in range(6):cap((m-2.5)*.667,0,.071,.456,.218,.14)
    relocate(i,(0,s*(.092+d),5.273-.503*d),rx=-s*.466)
   if snow:icicles(0,s*1.986,4.396,3.881,21)
   hulls.append([0,y,3.613,4,.211,1.526])
 if covered:
  timber((-2,0,5.446),(2,0,5.446),.099)
  hulls.append([0,0,4.459,4,3.263,.283])
 finish(('Covered' if covered else 'Trestle')+('_Snow' if snow else ''),hulls)
for c in [False,True]:
 for sn in [False,True]:timber_span(sn,c)

# Land end with flared wing walls. Local +X meets the span.
for snow in [False,True]:
 box('Slate',0,0,.949,4,2.964,1.891)
 for j in range(8):
  for m in range(6+j%2):
   w=4/(6+j%2)
   ashlar(-2+w*(m+.5),(j-3.5)*.381,1.809,w,.381,.182)
 hulls=[[0,0,1,4,3.126,2]]
 for s in [-1,1]:
  for j in range(6):
   x=1.666-j*.667
   y=s*(1.412+max(0,j-1)*.177)
   width=abs(y)-1.122
   for q in range(6):
    ashlar(x,s*(1.187+width*.5),q*.332,.674,width+.294,.334)
   top=2.61-j*.084
   ashlar(x,y,1.987,.664,.391,top-1.987,'Rock')
   ashlar(x,y,top,.673,.471,.131,'Silverstone')
   if snow:cap(x,y,top+.121,.397,.247,.131)
   hulls.append([x,y,(top+2.123)/2,.667,.423,top-1.877])
  ashlar(1.71,s*1.418,2.715,.486,.481,.368,'Slate')
  ashlar(1.71,s*1.418,3.063,.577,.583,.119)
  if snow:cap(1.71,s*1.418,3.156,.309,.313,.163)
 finish('Landing'+('_Snow' if snow else ''),hulls)
yard='Architecture/Yard'
def toll(snow):
 for s in [-1,1]:
  x=s*.86
  for a in [-1,1]:
   y=.719*a
   ashlar(x,y,0,.331,.337,.216)
   timber((x,y,.139),(x,y,2.584),.094,k='BogOak')
   wrap(x,y,2.262,.134,6)
  for j in range(8):
   box(R.choice(woodland),x,(j-3.5)*.179,.665,.088,.177,1.217,.011)
  for h in [.161,1.236,2.455]:beam('Chestnut',(x,-.822,h),(x,.819,h),.128)
  beam('Elm',(x,-.69,.184),(x,.69,1.197),.11)
  beam('PineGrey',(x,-.614,1.991),(x,-.161,2.471),.093)
  for a in [-1,1]:
   beam('PineGrey',(x,a*.719,2.434),(0,a*.719,3.147),.129)
   beam('Elm',(x,a*.719,1.945),(x*.486,a*.719,2.444),.117)
  for j in range(7):
   i=len(verts)
   box('BogOak',0,0,0,2.213,.249,.067)
   for q in range(9):box(R.choice(woodland),(q-4)*.246,rand(-.026,.018),.047,.243,.272,.058)
   if snow:
    for m in range(4):cap((m-1.5)*.552,0,.043,.369,.221,.144)
   relocate(i,(s*(.064+j*.175),0,3.188-j*.143),rx=-.686,rz=-s*pi*.5)
  if snow:drift(x,-.711,.451,.49,.221)
 for a in [-1,1]:
  beam('Elm',(-1.041,a*.719,2.476),(1.041,a*.719,2.476),.13)
  for j in range(4):box('PineGrey',0,a*.719,2.59+j*.139,1.493-j*.321,.065,.139)
 timber((0,-1.19,3.305),(0,1.19,3.305),.071,snow=snow)
 for j in range(9):box(R.choice(['Madder','Chestnut','BogOak']),(j-4)*.178,-.731,.566,.175,.094,1.069)
 board('Elm',0,-.743,1.137,2.058,.42,.094)
 for s in [-1,1]:
  beam('Iron',(.611*s,-.791,.737),(.611*s,-.919,1.101),.048)
  for z in [.26,.969]:peg(.611*s,-.784,z)
 box('Woad',0,-.809,2.574,.622,.058,.263)
 for m in range(3):disk('Bronze',((m-1)*.158,-.84,2.575),((m-1)*.158,-.863,2.575),.056,8)
 if snow:icicles(0,-1.109,2.894,.717,6)
 done('Booth_Toll'+('_Snow' if snow else '')+'_01',yard,[[s*.852,0,1.236,.195,1.651,2.472] for s in [-1,1]]+[[0,-.713,.561,1.711,.276,1.122],[0,0,2.699,1.884,1.681,.617]])
toll(False);toll(True)
for raised in [False,True]:
 for a in [-1,1]:
  x=a*1.606
  ashlar(x,0,0,.474,.49,.299)
  for s in [-1,1]:
   timber((x,.128*s,.153),(x,.128*s,1.474 if a==-1 else 1.26),.072,k='BogOak')
  box('Iron',x,0,.984,.16,.413,.073)
  wrap(x,0,.409,.184,4)
 disk('Iron',(-1.606,-.29,1.183),(-1.606,.302,1.183),.049,12)
 i=len(verts)
 timber((-.79,0,0),(3.424,0,0),.067,k='PineGrey')
 for j in range(8):box('Madder',.213+j*.407,0,0,.194,.145,.143,.012)
 box('Iron',-.534,0,0,.426,.239,.343)
 for x in [-.673,-.394]:peg(x,-.119,0,.036)
 relocate(i,(-1.606,0,1.183),ry=-1.426 if raised else 0)
 hulls=[[s*1.606,0,.698,.288,.434,1.396] for s in [-1,1]]
 if not raised:hulls.append([0,0,1.15,3.224,.146,.168])
 else:hulls.append([-1.354,0,2.883,.564,.153,3.417])
 done('Barrier_Toll_'+('Raised' if raised else 'Lowered')+'_01',yard,hulls)
for snow in [False,True]:
 ashlar(0,0,0,.641,.691,.245)
 timber((0,0,.184),(0,0,2.892),.117,k='PineGrey')
 timber((-.994,0,2.549),(.232,0,2.549),.086,k='BogOak',snow=snow)
 beam('Elm',(0,0,1.979),(-.451,0,2.532),.109)
 for z in [.376,1.981,2.695]:wrap(0,0,z,.16,5)
 hoop('Iron',-.731,0,2.436,.115,.021)
 vessel('Bronze',-.731,0,1.824,.304,.535,[(0,1),(.086,1),(.17,.871),(.399,.676),(.899,.589),(.986,.322),(1,.126)],24)
 for z,r in [(1.878,.296),(2.253,.184)]:circle('Gold',-.731,0,z,r,.014)
 oval('Iron',-.731,0,1.782,.078,.078,.105,12)
 stroke('Twine',[(-.731,0,1.724),(-.769,-.073,1.371),(-.81,-.107,.983)],.017)
 hoop('Twine',-.81,-.107,.911,.086,.016,16)
 if snow:
  cap(0,0,2.891,.173,.172,.177)
  drift(0,0,.54,.426,.346)
 done('Bell_Crossing'+('_Snow' if snow else '')+'_01',yard,[[0,0,1.431,.336,.332,2.862]])
