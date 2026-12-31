support=part.with_name('northern.py')
exec(compile(support.read_text(encoding="utf-8-sig"),str(support),'exec'))

walls='Architecture/Logwork'
def logrun(x1,x2,z,i,r=.135):
 k=R.choice(['Elm','PineGrey','BogOak','PineGrey','Chestnut'])
 n=12
 phase=rand(0,6)
 def ringrow(x,f):
  return [(x,(r*f+.003*sin(j*7+phase))*cos(j*tau/n+phase),z+(r*f+.004*sin(j*3+phase))*sin(j*tau/n+phase)) for j in range(n)]
 solid([ringrow(x1,.91),ringrow(x1+.031,1),ringrow((x1+x2)/2,.987),ringrow(x2-.023,.998),ringrow(x2,.928)],k)
 # Hewn checks, pegs and exposed heartwood
 for x,s in [(x1,-1),(x2,1)]:
  disk('Break',(x,0,z),(x+.006*s,0,z),r*.817,12)
  hoop('BogOak',x+.008*s,0,z,r*.558,.005,14,True)
  t=rand(0,tau)
  line('Bark',(x+.009*s,.015*cos(t),z+.015*sin(t)),(x+.009*s,.116*cos(t),z+.116*sin(t)),.006,5)
 if i%2==0:
  x=rand(x1+.19,x2-.19)
  tube('Bark',[(x-.134,-.126,z,.002),(x,-.133,z+.006,.009),(x+.155,-.131,z-.011,.001)],5)
def footing(a,b):
 n=round((b-a)/.568)
 w=(b-a)/n
 for j in range(n):stone(a+(j+.5)*w,0,-.013,w,.356,.263,False)
def opening(snow,kind):
 door=kind=='Entry';window=kind=='Window'
 left=.918 if door else .763
 if door:
  for s in [-1,1]:footing(*sorted([s*left,2*s]))
 else:footing(-2,2)
 for j in range(12):
  z=.354+j*.229
  if (door and j<10) or (window and 4<=j<9):
   logrun(-2,-left,z,j)
   logrun(left,2,z,j)
  else:logrun(-2,2,z,j)
 for s in [-1,1]:
  # Tie the exposed butt joints where bays meet.
  x=s*1.903
  for q in [1,5,10]:
   box('BogOak',x,-.128,.354+q*.229,.117,.038,.291)
   peg(x,-.155,.354+q*.229)
 if kind!='Blind':
  base=0 if door else 1.139;h=2.477 if door else 2.317
  for s in [-1,1]:
   x=(left-.021)*s
   timber((x,0,base),(x,0,h+.1),.101,k='BogOak')
   box('PineGrey',x,-.134,(h+base)/2,.162,.083,h-base)
   for t in [.082,.147,.891,.947]:peg(x,-.181,base+t*(h-base),.015)
   if door:
    for m in range(3):
     z=.604+m*.531
     stroke('Break',[(x,-.184,z-.162),(x+.055,-.184,z),(x,-.184,z+.162),(x-.055,-.184,z),(x,-.184,z-.162)],.009,5)
    beam('Chestnut',(s*.818,-.041,2.073),(s*.514,-.041,2.413),.099)
  box('BogOak',0,0,h,left*2+.518,.39,.189)
  box('Elm',0,-.197,h+.067,2*left+.711,.261,.079)
  for s in [-1,1]:peg(s*left,-.206,h)
  if snow:
   cap(0,-.198,h+.086,left+.32,.172,.12)
   icicles(0,-.306,h+.071,2*left,6)
  if window:
   box('PineGrey',0,-.084,1.128,1.989,.496,.118)
   for m in range(-2,3):box('Elm',m*.231,0,1.732,.041,.086,1.124)
   for z in [1.451,1.75,2.038]:box('Elm',0,0,z,1.482,.071,.036)
   for s in [-1,1]:
    x=s*1.26
    for m in range(4):box('Madder',x+(m-1.5)*.177,-.191,1.689,.173,.068,1.068)
    for z in [1.325,2.049]:
     box('Iron',x-s*.077,-.244,z,.741,.029,.059)
     for a in range(3):peg(x+(a-1)*.243,-.256,z,.012)
    beam('BogOak',(x-.307*s,-.253,1.36),(x+.307*s,-.253,2.029),.053)
    if snow:cap(x,-.173,2.217,.381,.088,.081)
   if snow:cap(0,-.224,1.172,.941,.153,.144)
 if snow:
  for s in [-1,1]:drift(s*1.517,-.178,.424,.289,.227)
 verts[:]=[(max(-2,min(2,x)),y,max(0,min(z,3))) for x,y,z in verts]
 hulls=[[s*1.4,0,1.5,1.2,.338,3] for s in [-1,1]]+[[0,0,2.681,1.601,.37,.638]] if door else 'box'
 done('LogBay_'+kind+('_Snow' if snow else '')+'_400_01',walls,hulls)
for sn in [False,True]:
 for k in ['Blind','Window','Entry']:opening(sn,k)
# Independent crossed log ends at a right-angle intersection
for sn in [False,True]:
 stone(0,0,-.012,.43,.423,.244,False)
 for j in range(12):
  i=len(verts)
  logrun(-.364,.177,.354+j*.229,j)
  if j%2:relocate(i,rz=pi/2)
  if sn and j%2:cap(0,-.272,.458+j*.229,.135,.119,.078)
 done('LogJoint_Cross'+('_Snow' if sn else '')+'_01',walls,'box')
for snow in [False,True]:
 solid([[(-2,y,0),(2,y,0),(0,y,1.396)] for y in [-.058,.058]],'BogOak')
 for j in range(6):
  w=1.846-j*.309
  logrun(-w,w,.108+.214*j,j,.127)
 for s in [-1,1]:
  beam('BogOak',(1.982*s,-.184,.011),(0,-.184,1.366),.154)
  beam('Break',(1.982*s,-.266,.011),(0,-.266,1.366),.031)
  beam('Chestnut',(1.18*s,-.144,.021),(0,-.144,.736),.102)
  for m in range(7):
   x=(.104+m*.293)*s;peg(x,-.278,1.358-.684*abs(x))
  if snow:
   for q in range(4):cap(s*(.19+q*.261),-.224,.124,.197,.119,.071)
   cap(0,-.244,.921,.191,.081,.072)
 box('BogOak',0,-.149,.677,.127,.146,1.357)
 disk('Bronze',(0,-.188,.706),(0,-.261,.706),.273,12)
 disk('Verdigris',(0,-.252,.706),(0,-.276,.706),.238,12)
 for m in range(8):
  a=m*tau/8
  tube('Bronze',[(0,-.282,.706,.021),(.121*cos(a),-.282,.706+.121*sin(a),.039),(.209*cos(a),-.282,.706+.209*sin(a),.009)],5)
 # Keep the gable pivot at the wall top. Trim overhanging fascia at the eaves.
 verts[:]=[(x,y,max(0,z)) for x,y,z in verts]
 done('LogGable_Sun'+('_Snow' if snow else '')+'_400_01',walls)

# Eaves sit 50 cm below the upper wall course. Turf is a continuous growing layer.
for snow in [False,True]:
 for a in [-1,1]:
  def slope(u,v,depth):
   return (a*u,v,1.869-u*.68+depth)
  for j in range(12):
   u=.102+.201*j
   solid([[slope(U,v,z) for U,z in [(u-.1,-.101),(u+.1,-.101),(u+.1,0),(u-.1,0)]] for v in [-2,2]],R.choice(woodland))
  for j in range(6):
   y=(j-2.5)*.711
   beam('BogOak',slope(0,y,-.149),slope(2.396,y,-.156),.14)
  timber((a*2.383,-2,.265),(a*2.383,2,.265),.115,k='PineGrey')
  box("BogOak",a*2.347,0,.088,.129,4,.176,.015)
  for t in range(8):
   y=(t-3.5)*.5
   beam('Elm',(a*2.271,y,.137),(a*2.518,y,.521),.082)
  for k,o,h in [('Bark',-.008,.151),('LichenGrey',.117,.107)]+([('Snow',.191,.206)] if snow else []):
   rows=[]
   for j in range(35):
    v=j/34*4-2
    def surf(u):
     rough=.017*sin(17*u+v*5)+.013*sin(9*v+u*5)+.017*cos(14*v+3*u)
     return slope(u,v,o+h+rough+.035*sin(3*v)*sin(u*5))
    rows.append([surf(m*.099) for m in range(25)]+[slope(2.376,v,o-.037),slope(0,v,o-.037)])
   solid(rows,k)
  if snow:
   for j in range(9):cap(a*2.363,(j-4)*.437,.556,.188,.289,rand(.091,.219))
   for j in range(3):
    i=len(verts);icicles(0,0,.433,.72,7)
    relocate(i,(a*2.48,(j-1)*1.273,0),rz=pi/2)
  else:
   for j in range(162):
    u,v=rand(.042,2.369),rand(-1.973,1.973)
    x,y,z=slope(u,v,.206)
    h=rand(.074,.236)
    for m in range(3):
     tube(R.choice(['Sage','Reed','Bud','Olive']),[(x,y,z-.076,.023),(x+.013*m,y+.014,z+.036,.018),(x+rand(-.073,.078),y+rand(-.092,.1),z+h,.001)],4)
 timber((0,-2,2.037),(0,2,2.037),.089,k='BogOak')
 verts[:]=[(x,max(-2,min(y,2)),max(0,z)) for x,y,z in verts]
 export_model('Roof_Turf'+('_Snow' if snow else '')+'_400_01',walls,ground=False)
# Door leaf sized for the clear 160 cm reveal
for j in range(8):
 x=(j-3.5)*.197
 box('Madder',x,0,1.155,.195,.093,2.31)
for s in [-1,1]:
 for z in [.282,1.921]:
  beam('Iron',(-.81,s*.062,z),(.436,s*.062,z),.053)
  for j in range(6):
   x=-.716+.194*j
   disk('Bronze',(x,0,z),(x,s*.107,z),.019,8)
  for q in [-1,1]:stroke('Iron',[(.102,s*.071,z),(.214,s*.071,z+q*.111),(.397,s*.071,z+q*.103),(.436,s*.071,z)],.023,7)
 disk('Iron',(.544,0,1.181),(.544,s*.083,1.181),.098,8)
 hoop('Bronze',.544,s*.104,1.083,.091,.017)
beam('Chestnut',(-.649,.082,.314),(.664,.082,1.894),.104)
done('Door_LogBay_Madder_160_01',walls,'box')

for snow in [False,True]:
 for a in [-1,1]:
  x=1.206*a
  stone(x,-.516,0,.369,.376,.247,False)
  timber((x,-.516,.185),(x,-.516,2.526),.092,k='PineGrey')
  beam('BogOak',(x,-.534,1.954),(x,.103,2.529),.127)
  beam('Chestnut',(x,-.512,2.032),(.817*a,-.517,2.493),.116)
  wrap(x,-.516,.386,.134,6)
  wrap(x,-.516,2.236,.134,4)
  beam('Elm',(x,-.764,2.474),(x,.794,2.893),.141)
  if snow:drift(x,-.55,.282,.247,.111)
 timber((-1.482,-.516,2.404),(1.482,-.516,2.404),.068)
 for m in range(4):
  i=len(verts)
  box('BogOak',0,0,0,3.019,.404,.068)
  for j in range(13):
   box(R.choice(woodland),(j-6)*.232,rand(-.022,.022),.061,.229,.462,.072)
  if snow:
   for j in range(6):cap((j-2.5)*.49,0,.078,.317,.286,.148)
  relocate(i,(0,(m-1.5)*.366,2.768+(m-1.5)*.099),rx=.264)
 if snow:icicles(0,-.799,2.616,2.941,12)
 done('Porch_LogBay'+('_Snow' if snow else '')+'_01',walls,[[a*1.206,-.516,1.24,.249,.249,2.48] for a in [-1,1]]+[[0,0,2.666,2.963,1.497,.251]])
