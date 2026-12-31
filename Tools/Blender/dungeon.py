"""Ironwork, gaol furniture, traps and vault fittings."""
jail='Props/Prison'
gate='Architecture/Gates'
def studs(x,y,z,n,pitch):
 for j in range(n):
  X=x+j*pitch
  disk('Bronze',(X,y,z),(X,y-.021,z),.026,9)
def spike(x,y,z,h,r=.05,k='Tool'):
 turned(k,x,y,z,[(0,r*.65),(.15*h,r),(.82*h,r*.27),(h,.001)],6)
def strap(x,y,z,w):
 box('Iron',x,y,z,w,.049,.103,.012)
 studs(x-w*.43,y-.024,z,5,w*.215)
def lock(x,y,z,s=1):
 t=len(verts)
 arc('Tool',(0,0,.115),.067,.109,.016)
 box('Iron',0,0,.058,.18,.082,.14)
 for a in [-.003,.115]:box('Bronze',0,0,a,.185,.092,.018)
 disk('Ink',(0,-.041,.071),(0,-.044,.071),.019)
 box('Ink',0,-.043,.05,.017,.005,.038)
 relocate(t,(x,y,z),s=s)
lock(0,0,0)
done('Padlock_Iron_01',jail)
circle('Iron',0,0,0,.064,.007)
for j in range(4):
 t=len(verts)
 circle('Bronze',0,0,0,.024,.006)
 disk('Tool',(0,-.02,0),(0,-.149,0),.007)
 for y in [-.04,-.051,-.109]:disk('Bronze',(0,y,0),(0,y-.007,0),.01)
 for y in [-.119,-.135]:box('Bronze',.013,y,0,.028,.011,.013)
 a=-.89+j*.58
 relocate(t,(.065*sin(a),-.065*cos(a),.011),rz=a)
done('Keys_Warden_01',jail)
for i in [1,2]:
 chain((0,0,0),(0,0,1.8),22)
 if i==2:
  hoop('Iron',0,0,.025,.07,.018,side=True)
  tube('Tool',[(0,0,.012,.024),(0,0,-.155,.028),(.052,0,-.219,.025),(.111,0,-.207,.021),(.136,0,-.147,.013),(.123,0,-.074,.001)],10)
 done(['','Chain_Hanging_01','Hook_Butcher_01'][i],jail)
for s in [-1,1]:
 x=s*.48
 box('Iron',x,0,1.2,.19,.045,.26)
 studs(x-.05,-.023,1.28,2,.1);studs(x-.05,-.023,1.12,2,.1)
 hoop('Tool',x,-.065,1.2,.068,side=True)
 h=.32+s*.145
 chain((x,-.124,1.19),(x,-.124,h+.078),round((1.11-h)/.071))
 for y in [-.164,-.124,-.084]:hoop('Iron',x,y,h,.077,.022)
 box('Bronze',x+.079,-.124,h,.044,.123,.064)
done('Manacles_Wall_01',jail)
oval('Iron',0,0,.133,.132,.132,.132)
hoop('Tool',.132,0,.132,.041,.013)
chain((.163,0,.127),(.265,.015,.04),2)
chain((.265,.015,.04),(.68,.1,.041),6)
circle('Iron',.76,.11,.04,.08,.026)
done('Shackle_Ball_01',jail)

for j in range(16):
 a=j*tau/16
 stroke('Iron',[(r*cos(a),r*sin(a),z) for r,z in [(.475,.073),(.475,1.44),(.42,1.614),(.282,1.76),(.083,1.84)]],.018)
 for z in [.098,1.426]:
  line('Bronze',(.475*cos(a),.475*sin(a),z),(.522*cos(a),.522*sin(a),z),.023)
for z,r in [(.08,.47),(.61,.47),(1.41,.47),(1.74,.301),(1.84,.086)]:circle('Tool',0,0,z,r,.038)
disk('Umber',(0,0,0),(0,0,.082),.48)
circle('Iron',0,0,.023,.47,.029)
hoop('Iron',0,0,1.929,.103,.025)
chain((0,0,2.025),(0,0,2.665),7)
lock(0,-.494,.418)
done('Cage_Gibbet_01',jail,'round')
for s in [-1,1]:
 x=s*1.04
 box('Elm',x,0,.825,.154,.212,1.65)
 box('Chestnut',x,0,.082,.24,.8,.164)
 for d in [-1,1]:beam('Umber',(x,d*.334,.132),(x,0,.55),.098)
 for z in [.69,1.41,1.59]:box('Iron',x,0,z,.17,.224,.069)
# Stock halves with real paired cutouts
for s in [-1,1]:
 rows=[]
 for x,r in [(-.951,0),(-.594,.079),(0,.148),(.594,.079),(.951,0)]:
  for a in ([0] if not r else [pi*(1-i/16) for i in range(17)]):
   rows.append([(x+r*cos(a),y,1.094+s*h) for y,h in [(-.076,.016+r*sin(a)),(.076,.016+r*sin(a)),(.076,.23),(-.076,.23)]])
 solid(rows,'Chestnut' if s>0 else 'Elm')
 for x in [-.825,.825]:
  box('Iron',x,-.08,1.094+s*.124,.107,.033,.212)
  studs(x,-.097,1.094+s*.124,1,1)
lock(.825,-.128,.951)
done('Stocks_Pillory_01',jail,'box')
for i in range(13):
 x=(i-6)*.2
 box('Iron',x,0,1.762,.06,.073,2.96)
 t=len(verts);spike(0,0,0,.35,.078);relocate(t,(x,0,.339),rx=pi)
for z in [.429,1.01,2.23,2.99]:
 box('Tool',0,0,z,2.53,.1,.089)
 studs(-1.2,-.051,z,13,.2)
done('Gate_Portcullis_01',gate,'box')
for j in range(10):
 x=(j-4.5)*.177
 disk('Iron',(x,0,.023),(x,0,2.4),.026,10)
 for z in [.51,1.73]:turned('Tool',x,0,z,[(-.06,.029),(-.02,.049),(.02,.049),(.06,.029)],10)
for z in [.06,.51,1.73,2.34]:strap(0,0,z,1.8)
for x in [-.86,.86]:box('Iron',x,0,1.2,.08,.094,2.4)
box('Tool',.61,-.033,1.077,.29,.081,.345)
lock(.61,-.113,.97)
done('Gate_Cell_01',gate,'box')
for j in range(11):box('Iron',(j-5)*.11,0,0,.04,1.21,.06)
for s in [-1,1]:
 box('Tool',s*.614,0,0,.086,1.32,.091)
 for d in [.24,.614]:
  box('Tool',0,s*d,0,1.235,.084,.093)
  for x in [-.53,-.21,.21,.53]:nail(x,s*d,.048)
done('Grate_Floor_01','Architecture/Floors','box')
for z in [.06,.145]:circle('Iron',0,0,z,.64,.043)
for j in range(-5,6):
 x=j*.112;y=sqrt(.64**2-x*x)
 box('Tool',x,0,.128,.045,2*y,.059)
for y in [-.27,.27]:box('Iron',0,y,.098,1.194,.058,.064)
done('Grate_Cistern_01','Architecture/Floors','round')
for n in [0,1]:
 for j in range(6):
  board(wood[j%4],0,(j-2.5)*.243,.074,1.52,.24,.128)
  for i in range(6):
   x=(i-2.5)*.245;y=(j-2.5)*.243
   turned('Iron',x,y,.131,[(0,.066),(.023,.071),(.035,.05)],10)
   if n:spike(x,y,.151,.64,.055)
 for x in [-.728,.728]:box('Iron',x,0,.077,.078,1.51,.154)
 done('Trap_Spikes_'+('Raised' if n else 'Flush')+'_01','Props/Traps','box')
for j in range(2):
 arc('Iron',(0,0,0),.34,.34,.031,'xy',pi,j*pi)
 for i in range(12):
  a=(i+.5)*pi/12+j*pi
  spike(.34*cos(a),.34*sin(a),0,.1,.035)
box('Tool',0,0,0,.8,.071,.047)
for x in [-.362,.362]:disk('Bronze',(x,0,-.04),(x,0,.043),.047)
disk('Tool',(0,0,0),(0,0,.052),.117)
circle('Bronze',0,0,.052,.095,.006)
chain((.393,0,.01),(.782,0,.014),6)
done('Trap_Jaw_01','Props/Traps')
for j in range(5):board('Elm',0,(j-2)*.191,.752,2.34,.188,.105)
for x in [-.91,.91]:
 for s in [-1,1]:
  y=.411*s
  box('Chestnut',x,y,.428,.14,.14,.856)
  box('Iron',x,y,.734,.155,.154,.15)
  hoop('Iron',x,y,.864,.071,.017)
  chain((x,y,.88),(x*.72,y*.72,.839),4,.047)
  hoop('Tool',x*.69,y*.67,.85,.063,.017)
 disk('Umber',(x,-.634,.578),(x,.634,.578),.105)
 circle('Twine',x,.395,.853,.079,.011)
for s in [-1,1]:box('Umber',0,.394*s,.57,2.24,.148,.221)
wheel(.91,-.662,.578,.334,False)
done('Rack_Stretching_01',jail,'box')
