support=part.with_name('northern.py')
exec(compile(support.read_text(encoding="utf-8-sig"),str(support),'exec'))
"""Post-and-beam horse stalls, fodder and split-rail boundaries."""
farm='Props/Husbandry'
barn='Architecture/Farm'
fence='Architecture/Fences'
def sheaf(x,y,z,s=1,axis=0):
 i=len(verts)
 for j in range(31):
  a=j*2.39;r=.162*sqrt((j+1)/31);X=r*cos(a);Y=r*sin(a)
  h=rand(.673,.974)
  tube(R.choice(['Straw','Reed','FlaxGold']),[(X*1.41,Y*1.41,0,.041),(X,Y,.249,.042),(.58*X,.58*Y,.47,.026),(.683*X,.683*Y,.562,.026),(X,Y,h*.91,.032),(1.19*X,1.19*Y,h,.002)],5)
 wrap(0,0,.429,.117,6)
 for j in range(13):
  a=tau*j/13
  tube('FlaxGold',[(.102*cos(a),.102*sin(a),.487,.006),(.173*cos(a),.173*sin(a),.777,.009),(.194*cos(a),.194*sin(a),.87,.001)],4)
 relocate(i,(x,y,z),rz=axis,s=s)
sheaf(0,0,0)
done('Sheaf_Rye_01',farm)
for j in range(6):sheaf(.307*cos(j*pi/3),.307*sin(j*pi/3),0,rand(.78,1.05),j)
sheaf(0,0,.001,1.27)
done('Sheaves_Harvest_01',farm,'round')
def hay(x,y,z,w,d,h,n=142):
 # Matted straw in swept layers and a ragged exposed skirt.
 solid([[(x+r*w*cos(a),y+r*d*sin(a),z+h*t+.013*cos(a*7)) for a in (i*tau/24 for i in range(24))] for t,r in [(0,.783),(.117,.961),(.384,.72),(.586,.451),(.73,.113)]],'Reed')
 for j in range(n):
  a=2.39*j
  t=rand(.16,.994);r=(1-t*t)**.54
  bend=rand(-.31,.31)
  def pos(k,u,h1,v):return (x+w*k*cos(a+u),y+d*k*sin(a+u),z+h*h1,v)
  a1=rand(.019,.046)*min(1,w/.552)
  tube(R.choice(['Straw','Reed','Straw','FlaxGold']),[pos(r*.644,0,t*.912,a1*.3),pos(r*.936,bend*.35,t,a1),pos(min(r+.167,1.034),bend,t*.623,a1*.76),pos(min(r+.223,1.144),bend*1.135,max(0,t*.622-.21),.001)],5)
hay(0,0,0,.823,.657,.484)
done('Hay_Loose_01',farm)
for snowy in [False,True]:
 for j in range(4):hay(0,0,.417*j,1.17-.15*j,.993-.123*j,.864,164)
 timber((0,0,0),(.075,.023,2.483),.059)
 if snowy:
  cap(0,0,1.936,.622,.513,.339)
  for j in [0,1,2,6,7]:
   t=tau*j/10
   cap(.64*cos(t),.559*sin(t),1.242,.326,.313,.119)
  drift(.486,-.712,.932,.541,.226)
 done('Haystack_'+('Snow' if snowy else 'Pole')+'_01',farm,[[0,0,.56,1.75,1.53,1.12],[0,0,1.586,1.1,1.002,.918]])
def trough(feed):
 for s in [-1,1]:
  box('BogOak',s*.793,0,.139,.129,.867,.278)
  beam('Elm',(s*.793,-.376,0),(s*.793,.331,.763),.099)
  beam('PineGrey',(s*.793,.376,0),(s*.793,-.331,.763),.099)
  solid([[(x,y,h) for y,h in [(-.175,.303),(.175,.303),(.37,.739),(-.37,.739)]] for x in [s*.971,s*1.026]],'BogOak')
  for j in range(3):
   i=len(verts);board(['Elm','Chestnut','PineGrey'][j],0,0,0,2.07,.162,.065)
   relocate(i,(0,s*(.207+.064*j),.371+j*.144),rx=s*1.148)
   for x in [-.932,.934]:peg(x,-.25-.067*j,.363+j*.149)
  box('Iron',0,s*.377,.751,2.11,.065,.044)
 box('Umber',0,0,.316,2.049,.437,.069)
 if feed:
  for x in [-.543,0,.54]:hay(x,0,.594,.436,.317,.399,65)
 else:
  box('Verdigris',0,0,.574,1.931,.563,.069,.021)
  for x in [-.89,.61]:cap(x,.129,.613,.163,.116,.01)
for j in [0,1]:
 trough(j)
 done('Trough_'+('Fodder' if j else 'Water')+'_01',farm,'box')
def stallpost(x,y):
 stone(x,y,0,.357,.351,.246,False)
 timber((x,y,.161),(x,y,3.012),.109,k='BogOak')
 for z in [.347,1.242,2.673]:
  box('Iron',x,y,z,.239,.237,.073)
  peg(x,y-.121,z)
 hoop('Iron',x,y-.158,1.197,.084,.013)
 disk('Bronze',(x,y-.089,1.258),(x,y-.201,1.258),.021,12)
def halfdoor():
 for j in range(9):timber((-.932+.233*j,0,0),(-.932+.233*j,0,1.291),.114)
 for z in [.214,1.084]:
  box('Umber',0,-.116,z,2.084,.099,.151)
  box('Iron',-.486,-.174,z,1.132,.033,.08)
  rivets(-.976,-.192,z,5,.218,'Bronze')
 timber((-.964,-.131,.291),(.927,-.124,.997),.066)
 box('Elm',0,0,1.321,2.116,.273,.087)
 box('Iron',.946,-.132,.88,.113,.057,.179)
 hoop('Iron',.939,-.183,.851,.077,.014)
halfdoor();done('Gate_Stall_210_01',fence,'box')
def stall(roof,snow=False):
 for s in [-1,1]:
  for t in [-1,1]:stallpost(1.829*s,1.794*t)
  box('Umber',s*1.825,0,2.894,.227,4,.216)
  box('Chestnut',0,s*1.797,2.889,3.973,.218,.193)
  for t in [-1,1]:
   timber((s*1.827,t*1.793,2.051),(s*1.827,t*1.049,2.863),.071)
   timber((s*1.827,t*1.79,2.118),(s*1.109,t*1.794,2.872),.079)
  for j in range(13):
   timber((s*1.818,(j-6)*.257,.064),(s*1.818,(j-6)*.257,1.441+rand(-.056,.063)),.125)
  box('PineGrey',s*1.818,0,1.478,.282,3.557,.116)
  for z in [.262,1.212]:box('Elm',s*1.681,0,z,.083,3.59,.138)
  if snow:cap(s*1.819,.04,1.52,1.725,.176,.162,pi/2,.345)
 for j in range(14):timber(((j-6.5)*.242,1.787,.053),((j-6.5)*.242,1.787,2.721),.118)
 for z in [.346,2.534]:box('Elm',0,1.628,z,3.6,.089,.147)
 timber((-1.71,1.647,.231),(1.616,1.647,2.642),.064)
 if roof:
  for s in [-1,1]:
   for y in [-1.829,0,1.829]:timber((2.088*s,y,2.892),(0,y,3.922),.104)
   for j in range(7):
    for l in range(13):
     i=len(verts)
     box(R.choice(['PineGrey','BogOak','Elm','Umber']),0,0,0,.412,.303,.054,.009)
     relocate(i,(s*(j+.49)*.314,(l-6)*.307,4.059-(j+.49)*.155+rand(-.011,.011)),ry=s*.602)
   if snow:
    for m in range(3):
     i=len(verts);cap(0,0,0,1.389,.937,.203,sharp=.288)
     relocate(i,(s*1.067,(m-1)*1.194,3.553),ry=.456*s)
    for y in [-1.26,.412]:icicles(s*2.17,y,3.021,.319,4)
  if snow:cap(0,0,4.119,2.067,.214,.094,pi/2,.281)
  box('BogOak',0,0,4.081,.162,4.069,.148)
 else:
  for s in [-1,1]:timber((1.837*s,0,2.807),(1.061*s,0,3.22),.082,True)
def bounds():
 return [[s*1.816,0,.748,.267,3.796,1.496] for s in [-1,1]]+[[0,1.789,1.432,3.364,.27,2.864]]+[[s*1.819,-1.785,2.197,.22,.21,1.377] for s in [-1,1]]+[[0,0,3.209,3.953,3.917,.787]]
for n in range(3):
 stall(n!=0,n==2)
 done('Stable_'+['Frame','Gabled','Snow'][n]+'_400_01',barn,bounds())
stallpost(0,0)
done('Post_Tether_01',barn,'box')
for s in [-1,1]:
 timber((s*1.121,0,0),(s*1.121,0,1.386),.101)
 for z in [.256,1.147]:box('Iron',s*1.121,0,z,.223,.223,.067)
 timber((s*1.107,-.299,.054),(s*1.107,0,.716),.062)
timber((-1.452,0,1.281),(1.452,0,1.281),.086)
for j in [-1,0,1]:
 hoop('Iron',j*.799,-.119,1.231,.074,.013)
 disk('Iron',(j*.799,-.052,1.281),(j*.799,-.145,1.281),.016,10)
for j in range(6):hoop('Twine',.376+.017*j,-.009,1.019,.369,.012,26,True)
done('Rail_Hitching_01',fence,'box')
for j in range(2):
 for n in range(3):
  x=1.862*(n-1)
  for s in [-1,1]:
   line('BogOak',(x,s*.11,0),(x+s*.083,s*.097,rand(1.372,1.681)),.047,9)
  for z in [.307,.744,1.189]:
   for m in range(3):arc('Reed',(x,0,z+m*.023),.11,.179,.012,'xy',tau)
 for n in range(2):
  x=-1.945+n*1.861
  for k in range(5):
   z=.092+.157*k
   y=.035 if n==1 else -.035
   timber((x,y,z),(x+2.041,y,z+.48),.063)
   if j and k==4:
    start=len(verts);cap(0,0,0,1.016,.091,.114,sharp=.341)
    relocate(start,(x+1.013,y,z+.284),ry=-.225)
 if j:
  for x in [-1.287,.769]:drift(x,0,.868,.443,.234)
 done('Fence_Wattle_'+('Snow' if j else 'Split')+'_400_01',fence,[[0,0,.607,3.961,.218,1.214]])
for s in [-1,1]:
 timber((s*.964,0,0),(s*.964,0,1.32),.072)
for j in range(7):
 x=(j-3)*.255
 tube('BogOak',[(x,0,.027,.039),(x,0,1.18,.037),(x,0,1.22,.004)])
for j in range(16):
 stroke(R.choice(['PineGrey','Reed','Elm']),[(-.971+1.942*t/56,.059*sin(t*pi/7+pi*j),.143+j*.063+.008*sin(t*.4+j)) for t in range(57)],.033,5)
done('Fence_Woven_200_01',fence,'box')
