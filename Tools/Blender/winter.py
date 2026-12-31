# Seamless wind-combed snow. The normal texture uses Unreal's green channel convention.
def powder():
 size=1024
 rng=np.random.default_rng(746)
 u,v=np.mgrid[0:size,0:size].astype('f')/size
 def f(x,y,n,m):
  a=rng.uniform(-1,1,(n,m))
  p=x*n;q=y*m;i=np.floor(p).astype(int);j=np.floor(q).astype(int)
  p-=i;q-=j;p=p*p*(3-2*p);q=q*q*(3-2*q)
  return (a[i%n,j%m]*(1-p)+a[(i+1)%n,j%m]*p)*(1-q)+(a[i%n,(j+1)%m]*(1-p)+a[(i+1)%n,(j+1)%m]*p)*q
 X=u+.04*f(u,v,4,3)
 m=f(X,v,16,5)*.49+f(X,v,41,9)*.186+f(u,v,8,7)*.34
 a=f(u,v,123,136);g=f(u,v,466,431)
 h=.83*m+.038*a+.014*g
 x=(np.roll(h,1,1)-np.roll(h,-1,1))*.628
 y=(np.roll(h,-1,0)-np.roll(h,1,0))*.628
 z=1/np.sqrt(1+x*x+y*y)
 c=np.clip(.922+.067*m+.018*a+.025*g,.67,1.)
 for key,vals in [('T_Powder',(c*.965,c*.988,c)),('T_Powder_Normal',(.5+.5*x*z,.5+.5*y*z,.5+.5*z))]:
  img=b.data.images.new(key,size,size,alpha=False,float_buffer=True)
  img.colorspace_settings.name='Non-Color'
  img.pixels.foreach_set(np.dstack((*vals,np.ones_like(c))).astype('f').ravel())
  img.file_format='PNG';img.filepath_raw=str(out/(key+'.png'));img.save()
powder()
"""Snowbound hamlet. Nominal 400 cm courses. Exposed to prevailing wind along Y."""
walls='Architecture/Walls'
posts='Architecture/Pillars'
doors='Architecture/Doors'
scatter='Debris/Winter'
woodland=['BogOak','BogOak','PineGrey','Bark','Umber']
stones=['Slate','Rock','Silverstone','Granite','Slate','Basalt']
for key,ref,c in [('Snow','Ash','e1edf6'),('Ice','Silverstone','99bfce'),('BogOak','Elm','584338'),('PineGrey','Elm','796451'),('Break','Elm','b38b62')]:
 tint(key,ref,c)
# Clip buried drift skirts to the contact plane, retaining a shallow bedding layer.
export_model=done
def done(*args,**kwargs):
 global verts
 verts=[(x,y,.003*z if z<0 else z) for x,y,z in verts]
 export_model(*args,**kwargs)
def cap(x,y,z,w,d,h,angle=0,sharp=.58):
 # Drift with a compressed blue shadow under its lip and a windward bulge.
 seed=rand(0,6.28)
 N=32 if w>.52 else 20
 def step(t):return copysign(abs(t)**sharp,t)
 def ringrow(r,q):
  row=[]
  for j in range(N):
   a=tau*j/N
   k=1+.057*cos(5*a+seed)+.036*sin(9*a+seed)
   X=w*(step(cos(a))*r*k+.061*q)
   Y=d*(step(sin(a))*r*k+.169*q)
   Z=h*(q+.085*cos(3*a+seed)*r+.063*sin(a*7-seed)*r+.135*sin(a)*r)
   row.append((x+X*cos(angle)-Y*sin(angle),y+X*sin(angle)+Y*cos(angle),z+Z))
  return row
 solid([ringrow(r,q) for r,q in [(.75,-.175),(.97,.071),(1,.286),(.88,.604),(.621,.821),(.254,.978),(.069,1)]],'Snow')
def icicles(x,y,z,w,n=5):
 for j in range(n):
  X=x+w*rand(-.5,.5);Y=y+rand(-.009,.009);h=rand(.062,.291);r=rand(.012,.036)
  tube('Ice',[(X,Y,z,r),(X+.007,Y,z-h*.21,r*.693),(X+.009,Y+.003,z-h,.001)],7)
def stone(x,y,z,w,d,h,top=True,k=None):
 # Separate broken corners with continuous vertical fracture planes.
 A=w/2;B=d/2;t=min(.079,w*.141,h*.177,d*.151)
 a,c,f,g=[rand(.61,1.87)*t for _ in range(4)]
 path=[(-A,-B+a),(-A+a,-B),(.18*A,-B-.016),(A-c,-B),(A,-B+c),(A,B-f),(A-f,B),(-A+g,B),(-A,B-g)]
 def layer(v,q):
  return [(x+X*(1-q*t/A)+rand(-.012,.011),y+Y*(1-q*t/B)+rand(-.013,.014),z+v+rand(-.014,.016)) for X,Y in path]
 solid([layer(0,.71),layer(t,.047),layer(h-t,.037),layer(h,.987)],k or R.choice(stones))
 if top:
  cap(x,y,z+h-.042,w*rand(.493,.59),d*.557,rand(.103,.203),sharp=.424)
  if R.random()<.297:icicles(x,y-B,z+h+.014,w*.61,3)
 if R.random()<.49:
  X=x+rand(-.225,.206)*w
  tube('Basalt',[(X,y-B,z+h-.023,.014),(X+.04,y-B-.01,z+h*.66,.011),(X-.034,y-B-.01,z+h*.5,.006),(X-.076,y-B,z+.021,.001)],5)
def drift(x,y,L,D,h):
 cap(x,y,.002,L,D,h)
 for j in range(6):
  a=j*2.39;r=rand(.61,.871)
  cap(x+L*r*cos(a),y+D*r*sin(a),.006,L*rand(.129,.324),D*rand(.216,.414),h*rand(.25,.68))
def shards(x,y,n,r):
 for j in range(n):
  a=j*2.39;rad=r*sqrt(R.random());w=rand(.051,.192)
  X=x+rad*cos(a);Y=y+rad*.66*sin(a)
  lump(R.choice(stones),X,Y,w*.423,w,w*.712,w*.568)
  if j%3:cap(X,Y,w*.786,w*.833,w*.611,w*.372)
def pier(x,y,n,w=.66):
 stone(x,y,0,w*1.336,w*1.32,.227,False,'Basalt')
 stone(x,y,.21,w*1.172,w*1.147,.18,False,'Granite')
 for j in range(n):
  stone(x+rand(-.026,.03),y,.373+.361*j,w,w,.36,j==n-1)
  if j in [1,5]:
   for s in [-1,1]:
    box('Iron',x,y+s*w*.496,.558+j*.361,w+.04,.051,.09)
    rivets(x-w*.398,y+s*w*.53,.558+j*.361,3,w*.397,'Bronze')
 drift(x,y-w*.61,w*.7,w*.475,.216)
def timber(p,q,r,broken=False,snow=False,k=None):
 # Individual shaft fibres continue into the ragged end.
 a=V(p);v=V(q)-a;L=v.length
 rot=v.to_track_quat('Z','Y')
 k=k or R.choice(woodland)
 def world(x,y,z):return tuple(a+rot@V((x,y,z)))
 points=[]
 for j in range(24):
  t=j*tau/24
  def edge(f):return copysign(abs(f)**.32,f)*r
  points.append((edge(cos(t))+rand(-.004,.004),edge(sin(t))+rand(-.003,.003),rand(.02,.237) if broken else rand(0,.012)))
 solid([[world(X*m,Y*m,z-j*min(L*.68,loss)) for X,Y,loss in points] for m,z,j in [(.91,0,0),(1,.017,0),(.975,L*.46,0),(.963,L,1)]],k)
 if broken:
  for i in range(9):
   X=rand(-.71,.71)*r;Y=rand(-.71,.71)*r
   tube(R.choice(['Break','PineGrey',k]),[(*world(X,Y,L*.67),r*.263),(*world(X,Y,L-.057),r*.184),(*world(X*1.38,Y*1.4,L+rand(.016,min(.183,r*1.584))),.001)],4)
 if snow:
  n=max(1,int(L/.49))
  for j in range(n):
   t=(j+.5)/n
   if broken and j==n-1:continue
   X,Y,Z=a+v*t
   cap(X,Y,Z+r*.721,L/n*.629,r*1.14,rand(.066,.126),atan2(v.y,v.x),.497)
def ashlar(counts,w=4):
 for j,n in enumerate(counts):
  end=w*(n/6)
  x=-w/2
  for i in range(n):
   u=-w/2+end*(i+1)/n+((rand(-.11,.095)+(-1)**j*.142)*w/4 if i+1<n else 0)
   top=j==len(counts)-1 or u>w*(counts[j+1]/6-.5)+.078
   stone((x+u)/2,rand(-.017,.015),j*.394,u-x-.008,rand(.569,.688),.398,top)
   x=u
  if j+1==len(counts) and n>1:cap(x-end*.55,0,.394*(j+1)-.047,end*.53,.351,.159,sharp=.439)
  if j:
   for s in [-1,1]:
    X=rand(-w/2,-w/2+end)
    cap(X,s*.283,j*.393,rand(.098,.316),.089,rand(.032,.071))
 drift(-w*.211,-.36,w*.326,.481,.242)
 shards(w*.334,-.343,18,.481)
ashlar([6,6,5,4,4,3,2,2,1])
done('Wall_Snow_Breach_400_01',walls,[[0,0,.4,4,.63,.8],[-.662,0,1.37,2.657,.601,1.136],[-1.331,0,2.51,1.33,.589,1.128]])
ashlar([6,5,4,3],2)
done('Wall_Snow_Breach_200_01',walls,[[0,0,.362,2,.61,.724],[-.477,0,1.156,1.032,.614,.802]])
ashlar([6,6])
done('Foundation_Snow_400_01',walls,[[0,0,.396,4,.629,.792]])
for j in [3,7]:
 pier(0,0,j)
 shards(.362,.19,11,.593)
 if j==7:
  stone(0,0,2.864,.788,.794,.171,False)
  stone(0,0,3.027,.958,.94,.229)
  for s in [-1,1]:
   hoop('Iron',0,s*.381,1.205,.104,.021)
   disk('Bronze',(0,s*.289,1.304),(0,s*.418,1.304),.037)
 done('Pillar_Snow_'+('Stump' if j==3 else 'Watch')+'_01',posts,[[0,0,.78 if j==3 else 1.614,.719,.723,1.56 if j==3 else 3.228]])
def arch(ruin):
 for s in [-1,1]:
  pier(s*1.391,0,5,.563)
  stone(s*1.391,0,2.164,.691,.747,.165,False)
  for j in range((3 if s>0 else 4) if ruin else (7 if s>0 else 6)):
   a=(j+.5)*pi/13
   key=j==6
   h=1.844 if key else rand(1.514,1.682)
   D=.421 if key else rand(.307,.367)
   def row(y,t):
    return [(s*r*cos(a+d),y,2.319+r*sin(a+d)) for r,d in [(1.076+t,.118-t*.55),(1.076+t,-.118+t*.55),(h-t,-.118+t*.55),(h-t,.118-t*.55)]]
   solid([row(-D,.032),row(-D+.043,0),row(D-.038,0),row(D,.03)],R.choice(stones))
   if a>.472 or (ruin and j>1):
    i=len(verts)
    cap(0,0,0,.253,.367,.181)
    relocate(i,(s*h*cos(a),0,2.319+h*sin(a)),ry=s*(pi/2-a))
   if j>2:icicles(s*1.19*cos(a),-.307,2.386+1.099*sin(a),.183,3)
  shards(1.46*s,-.458,11,.472)
 if not ruin:
  hoop('Bronze',0,-.431,3.781,.136,.021)
  for s in [-1,1]:beam('Bronze',(0,-.426,3.522),(s*.084,-.426,3.902),.037)
  icicles(0,-.384,3.457,.267)
for ruin in [False,True]:
 arch(ruin)
 hulls=[[s*1.384,0,1.161,.588,.676,2.322] for s in [-1,1]]+[[s*1.21,0,2.712,.576,.641,.771] for s in [-1,1]]
 if not ruin:hulls.append([0,0,3.642,2.071,.63,.543])
 done('Arch_Snow_'+('Broken' if ruin else 'Keystone')+'_01',doors,hulls)
def upright(x,y,h,w=.144):
 stone(x,y,0,w*3.1,w*3,.311,False)
 timber((x,y,.183),(x,y,h),w,True)
 for z in [.376,h*.61]:
  box('Iron',x,y,z,w*2.141,w*2.171,.093,.01)
  rivets(x-w*.68,y-w*1.094,z,2,w*1.36,'Bronze')
  cap(x,y-w,z+.044,w*.91,.051,.056)
 drift(x,y-.207,.467,.334,.214)
upright(0,0,2.617)
timber((0,0,1.39),(-.67,0,2.163),.092)
timber((-.805,0,2.189),(.721,0,2.189),.129,True,True)
icicles(-.39,-.119,2.287,.48)
done('Post_Snow_Gallows_01',posts,[[0,0,1.3,.32,.32,2.6]])
upright(0,0,1.083)
done('Post_Snow_Split_01',posts,[[0,0,.55,.323,.32,1.1]])
def plankwall(tall):
 for j in range(6):stone((j-2.5)*.665,0,0,.661,.445,.378,False)
 for x,h in [(-1.831,2.919),(0,2.538 if tall else 1.52),(1.831,1.738 if tall else .697)]:upright(x,0,h)
 for j in range(9 if tall else 6):
  end=min(1.927,2.774-j*.427) if tall else 1.92-.612*j
  z=.478+.222*j
  timber((-1.969,.044,z),(end,.044,z+rand(-.041,.042)),.113,True)
  if end<1.891:cap(end-.359,0,z+.076,rand(.174,.285),.153,rand(.062,.113))
  if j>=2:rivets(-1.839,-.144,z,1,1)
  if j==(8 if tall else 5):cap((end-2)/2,.063,z+.089,(end+2)/2,.176,.159)
 timber((-1.811,-.144,.45),(-.013,-.162,2.206 if tall else 1.481),.087,not tall)
 shards(1.409,-.371,14,.651)
 drift(-.659,-.271,.979,.468,.321)
for v in [True,False]:
 plankwall(v)
 done('Wall_Snow_Logs_400_0'+('1' if v else '2'),walls,[[0,0,.577,4,.401,1.154],[-1,0,1.693,2,.388,1.071]] if v else [[0,0,.374,4,.404,.748],[-1.04,0,1.2,1.89,.368,.9]])
def frame():
 for s in [-1,1]:
  upright(s*.931,0,2.837,.137)
  timber((s*.923,0,1.824),(s*.511,0,2.403),.071)
 timber((-1.329,0,2.511),(1.48,0,2.511),.147,True,True)
 icicles(.133,-.142,2.679,.69)
 timber((-.719,0,.068),(.719,0,.068),.062)
frame()
done('Doorframe_Snow_160_01',doors,[[s*.934,0,1.229,.297,.328,2.458] for s in [-1,1]]+[[0,0,2.522,1.563,.292,.317]])
for j in range(9):
 x=(j-4)*.166
 timber((x,0,.046),(x,0,2.228 if j<6 else 2.084-(j-6)*.461),.082,j>=6)
cap(-.246,0,2.209,.512,.113,.087)
for z in [.354,1.599]:
 timber((-.761,-.073,z),(.737 if z<1 else .432,-.073,z),.069,z>1,True)
 box('Iron',-.352,-.148,z,.836,.047,.081)
 rivets(-.699,-.175,z,5,.171,'Bronze')
timber((-.644,-.11,.418),(.292,-.111,1.553),.061)
box('Iron',.487,-.097,.997,.172,.051,.23)
hoop('Iron',.494,-.172,.958,.095,.019)
disk('Bronze',(.491,-.093,1.047),(.491,-.181,1.047),.03)
drift(.141,-.112,.626,.219,.157)
done('Door_Snow_Splintered_150_01',doors,[[0,0,1.094,1.497,.226,2.188]])

def brokenwheel(r,broken):
 for j in range(10):
  a=tau*j/10
  if broken and j in [1,2,3]:
   timber((0,0,r),(r*.54*cos(a),0,r+.54*r*sin(a)),.026,True)
   continue
  timber((0,0,r),(r*cos(a),0,r+r*sin(a)),.032,k='PineGrey')
  for k,rad,th in [('BogOak',r,.061),('Iron',r+.057,.014)]:
   arc(k,(0,0,r),rad,rad,th,'xz',.628,a-.314,n=7)
  if sin(a)>.14:
   i=len(verts)
   cap(0,0,0,.218,.088,.089)
   relocate(i,(r*cos(a),0,r+r*sin(a)+.045),ry=pi*.5-a)
  for s in [-1,1]:
   line('Iron',(r*cos(a),0,r+r*sin(a)),(r*cos(a),s*.072,r+r*sin(a)),.014)
 for k,w,d in [('Umber',.129,.119),('Iron',.11,.152),('Cut',.071,.177)]:
  disk(k,(0,-d,r),(0,d,r),w,14)
 cap(0,-.021,r+.086,.139,.154,.094)
for broken in [False,True]:
 brokenwheel(.476,broken)
 relocate(0,(0,0,.071),rx=-.162 if not broken else -.338,ry=.117 if broken else 0)
 drift(.039,.071,.633,.308,.181)
 shards(.35,-.091,9,.334)
 done('Wheel_Snow_'+('Broken' if broken else 'Cart')+'_01',scatter)
def chimney():
 # A black firebox, split mantel and a narrow, wind-eaten stack.
 for j in range(5):
  stone(0,.348,.316*j,1.772,.336,.312,False,'Basalt')
  for s in [-1,1]:stone(s*.688,-.146,.312*j,.429,.727,.316,False)
 stone(0,-.131,1.534,1.982,.959,.24,False,'Basalt')
 timber((-1.089,-.622,1.641),(1.142,-.622,1.641),.108,False,True,'BogOak')
 for j in range(7):
  w=max(.846,1.713-j*.344)
  for s in [-1,1]:
   if s>0 and j==6:continue
   stone(w*.25*s,.045,1.762+j*.303,w/2-.012,max(.716,1.041-j*.16),.299,j==6 or (j==5 and s>0))
   if j<3:cap(s*w*.437,.083,2.025+j*.303,.207,.433,.11)
   if j==6:cap(-.156,.027,3.874,.27,.374,.125)
 for s in [-1,1]:timber((s*.361,-.544,.047),(-s*.314,-.283,.092),.051,True,k='Basalt')
 icicles(-.286,-.71,1.803,.535)
 shards(.78,-.611,17,.592)
 drift(-.726,-.607,.567,.414,.249)
 cap(0,-.54,.014,.489,.244,.065)
chimney()
done('Chimney_Snow_Hearth_01',walls,[[0,0,.88,1.794,1.068,1.762],[0,0,2.589,.941,.783,1.657]])
def casement():
 for x,h in [(-1.846,2.873),(-.713,2.841),(.712,2.636),(1.843,1.35)]:upright(x,0,h,.113)
 for j in range(6):stone((j-2.5)*.665,0,0,.649,.448,.383,False)
 for j in range(3):timber((-1.958,0,.477+j*.205),(1.957,0,.477+j*.205),.104,False,j==2)
 for j in range(7):
  z=1.111+j*.209
  timber((-1.934,0,z),(-.694,0,z),.106)
  if j<5:timber((.678,0,z),(1.918-j*.193,0,z),.106,True)
 timber((-1.957,0,2.539),(1.293,0,2.539),.129,True,True)
 timber((-.866,-.131,1.049),(.897,-.131,1.049),.091,False,True)
 for j in range(4):
  x=-.553+j*.158
  timber((x,-.062,2.411),(x,-.062,rand(1.122,1.761)),.079,j>0)
 for z in [1.874,2.242]:box('Iron',-.366,-.139,z,.82,.057,.044);rivets(-.682,-.174,z,4,.171,'Bronze')
 icicles(.321,-.122,2.586,.361,6)
 icicles(.294,-.223,1.154,.328,4)
 timber((-1.765,-.129,1.12),(-.749,-.129,2.311),.077)
 drift(.734,-.312,1.097,.414,.318)
casement()
done('Wall_Snow_Shutter_400_01',walls,[[0,0,.548,4,.41,1.094],[-1.341,0,1.917,1.322,.349,1.635],[1.241,0,1.519,1.216,.347,.843]])
def gable():
 for s in [-1,1]:
  upright(1.839*s,0,2.294 if s<0 else 1.931)
  timber((1.837*s,0,.319),(1.928*s,0,2.051),.13)
  timber((2*s,0,2.123),(.062 if s<0 else 1.147,0,3.588 if s<0 else 2.657),.119,True,True)
  timber((s*1.791,0,1.244),(s*.988,0,2.094),.084)
 timber((-1.986,0,2.109),(1.973,0,2.109),.134,False,True)
 for j in range(7):
  x=-1.719+j*.221
  timber((x,0,2.163),(x,0,2.34+.151*j),.106)
 icicles(-1.145,-.169,2.248,.321)
 icicles(.514,-.146,2.228,.456)
gable()
done('Gable_Snow_Rafters_400_01',walls,[[1.83*s,0,1.052,.311,.346,2.099] for s in [-1,1]]+[[0,0,2.142,3.342,.282,.289]])
def tail():
 for j in range(6):
  z=.124+.213*j
  timber((0,0,z),(2.81-.367*j,0,z),.109,True)
  cap(2.49-.367*j,0,z+.089,.224,.139,.082)
 upright(.213,0,1.519)
 upright(1.599,0,.797)
 drift(.877,-.179,1.094,.396,.247)
def corner():
 i=len(verts);casement();relocate(i,(0,1.778,0))
 i=len(verts);tail();relocate(i,(-1.817,1.596,0),rz=-pi*.5)
 timber((-1.834,1.755,2.731),(-1.511,-1.419,.061),.106,True,True)
 shards(-1.158,.652,23,.714)
corner()
done('Corner_Snow_Cabin_01','Architecture/Ruins',[[0,1.773,.739,4,.487,1.476],[-1.73,.266,.491,.631,2.477,.982]])
def cottage():
 i=len(verts);corner();relocate(i,(0,.316,0))
 i=len(verts);chimney();relocate(i,(1.937,.56,0),rz=-pi/2)
 i=len(verts);frame();relocate(i,(-.518,-1.963,0))
 i=len(verts);tail();relocate(i,(1.867,-1.947,0),rz=pi*.5)
 for j in range(4):stone(.692+j*.341,-1.932,0,.336,.408,.473)
 for j in range(5):
  timber((-.899+j*.361,.284,.119),(-1.114+j*.334,-1.013,.061),.068,True,j%2==1)
 drift(.458,1.349,.579,.829,.237)
 shards(.833,-1.164,16,.516)
cottage()
done('House_Snow_Hearth_01','Architecture/Ruins',[[0,2.09,1.054,4,.48,2.108],[-1.733,.568,.5,.61,2.48,1],[1.91,.56,1.515,1.074,1.749,3.03],[1.839,-1.097,.528,.471,1.623,1.055],[1.073,-1.949,.25,1.324,.434,.5],[-1.457,-1.969,1.345,.318,.347,2.69],[.414,-1.968,1.345,.317,.347,2.69],[-.512,-1.97,2.514,1.519,.326,.319]])
for j in range(3):
 drift(0,0,[.684,1.362,2.051][j],[.516,.871,.744][j],[.184,.489,.631][j])
 if j==2:shards(-1.562,-.286,11,.607)
 done('Drift_Snow_0'+str(j+1),scatter)
for j in range(3):
 timber((-1.293,j*.292,.114),(.993-j*.364,j*.301,.133),.118,True,True)
timber((.77,-.327,.124),(-.743,.966,.388),.094,True,True)
drift(.258,.144,.86,.625,.245)
shards(.79,-.289,19,.436)
done('Rafters_Snow_Fallen_01',scatter)
for j in range(3):
 upright((j-1)*1.562,0,rand(.686,1.617),.091)
for j in range(2):
 timber((-1.548,0,.493+j*.443),(.032,0,.387+j*.433),.079,False,True)
timber((.04,0,.82),(1.342,0,.089),.078,True,True)
drift(1.344,0,.647,.396,.209)
done('Fence_Snow_Broken_01','Architecture/Yard',[[0,0,.46,3.245,.194,.92]])
for j in range(2):
 i=len(verts);ashlar([6,5,4,3-j,2-j],2);relocate(i,(0,.977,0) if not j else (-.94,-.079,0),rz=-pi/2 if j else 0)
shards(.224,.286,22,.716)
done('Corner_Snow_Stone_01','Architecture/Ruins',[[0,.975,.613,2,.623,1.226],[-.943,-.076,.646,.607,2,1.292]])

# Halted mill wheel and a split bearing. The channel is open below the axle.
def millwheel():
 r=1.216
 for j in range(16):
  t=j*tau/16
  if j in [1,2]:continue
  for s in [-1,1]:
   for k,radius,g in [('BogOak',r,.084),('Iron',r+.074,.013)]:
    arc(k,(0,s*.412,0),radius,radius,g,'xz',.397,t-.198,8)
   line('Bronze',(r*cos(t),s*.47,r*sin(t)),(r*cos(t),s*.51,r*sin(t)),.026,9)
   if j%2==0:timber((0,s*.41,0),(r*cos(t),s*.41,r*sin(t)),.061,k='PineGrey')
  i=len(verts)
  box(R.choice(woodland),1.249,0,0,.331,.784,.074,.011)
  relocate(i,ry=-t)
  if sin(t)>.28:
   cap(1.307*cos(t),0,1.307*sin(t),.218,.453,.143)
   if j%2:icicles(1.269*cos(t),-.436,1.304*sin(t),.181,4)
 for s in [-1,1]:
  disk('BogOak',(0,0,0),(0,s*.626,0),.267,16)
  disk('Iron',(0,s*.54,0),(0,s*.651,0),.212,16)
  disk('Break',(0,s*.641,0),(0,s*.669,0),.153,14)
  cap(0,s*.513,.223,.232,.17,.126)
 timber((0,-.327,0),(.617,-.4,.613),.059,True)
millwheel()
relocate(0,(0,0,1.415),rx=.103,ry=.087)
drift(.013,-.269,1.288,.702,.378)
shards(.861,-.361,12,.442)
done('Wheel_Snow_Mill_01','Architecture/Yard',[[0,0,1.197,2.284,1.03,2.394]])
def wreck():
 for s in [-1,1]:
  i=len(verts);brokenwheel(.521,s<0);relocate(i,(s*.832,.018,.045),rz=-pi*.5)
  timber((s*.621,.776,.471),(s*.621,-2.14,.073),.074,True,True)
  for y in [-.628,.668]:timber((s*.62,y,.423),(s*.631,y,1.319),.061,True)
  for j in range(3):
   timber((s*.638,.737,.682+j*.173),(s*.621,-.706+.23*j,.692+j*.174),.088,j>0,j==2)
 timber((-1,0,.519),(1,0,.519),.079)
 for j in range(9):box(R.choice(woodland),.141*(j-4),0,.578,.139,1.559,.111)
 for j in range(3):timber((-.619,.689,.69+j*.171),(.62,.689,.69+j*.171),.087,False,j==2)
 cap(0,.028,.589,.651,.781,.319)
 cap(.168,.378,.736,.447,.444,.368)
 drift(-.667,-.713,.438,.998,.238)
wreck()
done('Cart_Snow_Wreck_01','Props/Transport',[[0,0,.52,1.846,1.43,1.04]])
# Hinge strap and split pickets of a collapsed wicket
for s in [-1,1]:upright(s*.916,0,1.607,.121)
i=len(verts)
for j in range(8):
 x=j*.191
 H=rand(1.28,1.536) if j not in [3,4] else rand(.67,.781)
 timber((x,0,.019),(x,0,H),.098,True)
 if j in [0,1,6]:cap(x,0,H-.091,.121,.092,.084)
for z in [.244,.548]:
 timber((-.074,-.134,z),(1.392,-.134,z),.065,False,True)
 box('Iron',.219,-.199,z,.72,.034,.064)
 rivets(-.104,-.219,z,5,.149,'Bronze')
relocate(i,(-.683,0,.324),rx=.201,ry=.194,rz=-.309)
drift(.446,-.321,.687,.412,.267)
done('Gate_Snow_Hinged_01',doors,[[0,-.212,.693,1.992,.74,1.386]])
for j in range(7):
 X=rand(-.391,.412);Y=rand(-.335,.33)
 stone(X,Y,0,rand(.262,.491),rand(.217,.444),rand(.259,.471),j>2)
stone(.02,.037,.396,.689,.481,.434,True)
shards(.019,.037,28,.791)
done('Rubble_Snow_Masonry_01',scatter)
relief=part.with_name('winter_relief.py')
exec(compile(relief.read_text(encoding='utf-8-sig'),str(relief),'exec'))
