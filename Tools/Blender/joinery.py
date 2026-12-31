support=part.with_name('northern.py')
exec(compile(support.read_text(encoding="utf-8-sig"),str(support),'exec'))

tools='Props/Carpentry'
work='Furniture/Workbenches'
def shaft(p,q,profile,k='Elm'):
 i=len(verts)
 v=V(q)-V(p)
 turned(k,0,0,0,[(v.length*t,r) for t,r in profile],14)
 rot=v.to_track_quat('Z','Y')
 verts[i:]=[tuple(V(p)+rot@V(vtx)) for vtx in verts[i:]]
def screw(x,y,z,length):
 line('BogOak',(x,y,z),(x,y+length,z),.039,14)
 stroke('Chestnut',[(x+.042*cos(.44*j),y+.00191*j,z+.042*sin(.44*j)) for j in range(int(length/.00191))],.009,5)
 disk('Elm',(x,y-.091,z),(x,y,z),.073,10)
 line('PineGrey',(x-.132,y-.06,z-.167),(x+.132,y-.06,z+.167),.019)
 for a in [-1,1]:oval('BogOak',x+a*.132,y-.06,z+a*.167,.033,.031,.034,10)
def chisel(w):
 shaft((-.207,0,.033),(-.012,0,.033),[(0,.023),(.086,.033),(.344,.029),(.719,.023),(.838,.027),(1,.015)],'Chestnut')
 disk('Bronze',(-.055,0,.033),(-.021,0,.033),.025,12)
 solid([[(x,-r,.021),(x,r,.021),(x,r,h),(x,-r,h)] for x,r,h in [(-.022,.013,.046),(.046,.015,.04),(.11,w,.038),(.182,w,.036),(.209,w,.023)]],'Iron')
 box('Silver',.204,0,.023,.013,2*w,.004,.001)
chisel(.031)
done('Chisel_Bevel_01',tools)
def plane():
 box('Elm',0,0,.052,.428,.121,.092,.012)
 box('BogOak',0,0,.012,.439,.126,.024,.007)
 for s in [-1,1]:
  box('PineGrey',0,s*.051,.089,.398,.022,.043)
  peg(-.057,s*.059,.062,.011)
  peg(.052,s*.059,.062,.011)
 box('Ink',0,0,.099,.098,.079,.011)
 solid([[(x,y,z),(x+.016,y,z),(x-.087,y,z+.145),(x-.103,y,z+.145)] for x,y,z in [(.031,-.037,.068),(.031,.037,.068)]],'Iron')
 line('Bronze',(-.023,-.067,.131),(-.023,.067,.131),.012)
 tube('Chestnut',[(-.143,0,.082,.026),(-.106,0,.12,.021),(-.143,0,.191,.021),(-.179,0,.214,.027),(-.202,0,.186,.018)],10)
 turned('Chestnut',.144,0,.086,[(0,.027),(.035,.019),(.062,.042),(.089,.035),(.102,.017)],16)
plane();done('Plane_Jack_01',tools)
def saw():
 for s in [-1,1]:
  shaft((s*.44,-.211,.031),(s*.44,.361,.031),[(0,.024),(.032,.036),(.186,.021),(.312,.032),(.508,.023),(.854,.031),(.931,.017),(1,.024)],'PineGrey')
  box('Iron',s*.436,-.131,.031,.052,.066,.059,.006)
  nail(s*.438,-.127,.059)
 beam('Elm',(-.451,.153,.032),(.451,.153,.032),.041)
 box('Iron',0,-.116,.032,.87,.073,.009,.002)
 for j in range(37):
  x=(j-18)*.022
  solid([[(x-.011,-.149,z),(x+.01,-.149,z),(x+.007,-.173,z)] for z in [.029,.035]],'Silver')
 for q in range(3):stroke('Twine',[(-.44,.324+q*.008,.032),(.018,.331,.033),(.44,.324+q*.008,.032)],.005)
 beam('BogOak',(-.071,.153,.061),(.07,.357,.031),.022)
 for s in [-1,1]:circle('Iron',s*.442,.152,.036,.032,.006,12)
saw();done('Saw_Frame_01',tools)
def auger():
 line('Elm',(-.221,0,.032),(.221,0,.032),.032,12)
 for s in [-1,1]:
  disk('Iron',(s*.163,0,.032),(s*.184,0,.032),.036,12)
 box('Iron',0,0,.032,.088,.071,.074,.011)
 line('Iron',(0,0,.032),(0,-.384,.032),.012)
 stroke('Iron',[(.023*cos(q*.36),-.18-q*.00183,.032+.023*sin(q*.36)) for q in range(119)],.009,5)
 tube('Iron',[(0,-.376,.032,.023),(0,-.427,.032,.001)],7)
auger();done('Auger_Hand_01',tools)
def square():
 box('BogOak',-.206,0,.017,.067,.42,.033,.006)
 box('Bronze',-.176,0,.017,.01,.418,.034,.003)
 box('Iron',.028,.168,.017,.525,.077,.009,.002)
 for i in range(22):
  box('Ink',-.156+i*.02,.144,.022,.002,.023 if i%5==0 else .012,.002,.0005)
 for y in [.148,.19]:nail(-.203,y,.033)
square();done('Square_Joiner_01',tools)
def shavings():
 for j in range(33):
  r=rand(.011,.029);x=rand(-.304,.322);y=rand(-.191,.191);a=rand(0,tau)
  i=len(verts)
  rows=[]
  for t in range(R.randint(9,24)):
   q=t*.476
   rows.append([(q*.006+(r+h)*cos(q),v+.0019*q,r+.002+(r+h)*sin(q)) for h,v in [(0,-.011),(.002,-.011),(.002,.011),(0,.011)]])
  solid(rows,R.choice(['Break','PineGrey','Straw']))
  relocate(i,(x,y,0),rz=a)
shavings();done('Shavings_Plane_01','Debris/Wood')
def bench(dressed):
 for s in [-1,1]:
  for a in [-1,1]:
   timber((s*.851,a*.316,0),(s*.851,a*.316,.842),.076,k='Chestnut')
   peg(s*.851,a*.398,.703)
  beam('BogOak',(s*.851,-.441,.754),(s*.851,.441,.754),.137)
  beam('Elm',(-.966,s*.316,.239),(.966,s*.316,.239),.103)
  box('PineGrey',s*1.133,0,.879,.093,.953,.142)
  for a in [-1,1]:nail(s*1.133,a*.33,.952)
 for j in range(5):board('Elm',0,(j-2)*.178,.879,2.184,.176,.139)
 for j in range(10):disk('Bark',(-.965+.178*j,-.321,.949),(-.965+.178*j,-.321,.953),.021,8)
 box('Chestnut',-.711,-.557,.767,.566,.103,.341,.021)
 screw(-.711,-.65,.763,.319)
 for a in [-1,1]:line('Elm',(-.711+.216*a,-.613,.721),(-.711+.216*a,-.35,.721),.035)
 if dressed:
  board('Break',-.347,-.068,.996,1.42,.253,.086)
  for fn,p,t in [(plane,(-.459,-.068,1.039),0),(shavings,(.012,.224,.95),.11),(square,(.766,.161,.952),-.134),(lambda:chisel(.026),(.623,-.245,.949),.321)]:
   i=len(verts);fn();relocate(i,p,rz=t)
  box('PineGrey',-.711,-.478,.817,.364,.051,.77)
 for j in range(3):board('PineGrey',0,(j-1)*.177,.301,1.746,.164,.044)
 done('Bench_Joiner'+('_Busy' if dressed else '')+'_01',work,[[0,0,.477,2.341,.924,.954],[-.711,-.578,.696,.564,.292,.526]])
bench(False)
bench(True)

# Pole lathe. Treadle, two turns round the blank and a bent spring pole above.
for s in [-1,1]:
 x=s*.834
 timber((x,-.477,.059),(x,.511,.059),.063,k='BogOak')
 timber((x,0,.106),(x,0,1.167),.085,k='PineGrey')
 for t in [-1,1]:
  beam('Elm',(x,t*.319,.123),(x,0,.66),.089)
  beam('Chestnut',(-1.026,t*.084,.775),(1.026,t*.084,.775),.123)
 for z in [.493,.78,1.027]:peg(x,-.139,z,.023)
 box('BogOak',s*.572,0,.982,.153,.177,.41)
 line('Iron',(s*.701,0,1.075),(s*.427,0,1.075),.027,10)
 wrap(s*.572,0,.893,.115,5)
shaft((-.471,0,1.075),(.471,0,1.075),[(0,.068),(.123,.067),(.16,.104),(.21,.105),(.273,.061),(.476,.033),(.626,.057),(.666,.093),(.7,.093),(.74,.054),(.8,.061),(1,.061)],'Break')
for x in [-.322,-.28,.133,.182]:hoop('PineGrey',x,0,1.075,.096,.008,19,True)
for x in [-.403,.309]:beam('Elm',(x,-.098,.81),(x,-.243,1.021),.053)
line('Iron',(-.484,-.243,1.025),(.37,-.243,1.025),.029)
timber((-.84,.319,.113),(-.84,.319,2.533),.064,k='Elm')
tube('PineGrey',[(-1.047,.318,2.42,.053),(-.689,.322,2.547,.05),(-.312,.247,2.583,.042),(.019,.132,2.554,.027),(.383,-.079,2.398,.022)],9)
wrap(-.84,.319,2.439,.093,7)
beam('Elm',(-.814,-.329,.043),(.537,-.329,.193),.077)
board('Chestnut',.377,-.328,.223,.341,.227,.044)
stroke('Twine',[(.376,-.078,2.395)]+[(.389-.006*j/10,-.071*cos(tau*j/24),1.075+.071*sin(tau*j/24)) for j in range(61)]+[(.39,.068,.608),(.41,-.321,.243)],.009,6)
done('Lathe_Treadle_01',work,[[0,0,.597,1.941,.522,1.194],[-.834,.321,1.287,.157,.171,2.568]])
def horse(x):
 for s in [-1,1]:
  for t in [-1,1]:beam('PineGrey',(x+t*.184,s*.531,.022),(x+t*.109,s*.101,.763),.088)
  beam('BogOak',(x-.221,s*.384,.249),(x+.221,s*.384,.249),.078)
 beam('Chestnut',(x,-.522,.761),(x,.522,.761),.132)
 for y in [-.381,.381]:nail(x,y,.828)
horse(0);done('Horse_Saw_01',tools,'box')
for x in [-.886,.886]:horse(x)
for j in range(3):board(R.choice(woodland),.067*j,(j-1)*.243,.881,2.836+.164*j,.236,.102)
i=len(verts);saw();relocate(i,(-.456,-.068,.932),rz=.268)
done('Horses_Cutting_01',work,[[0,0,.87,3.126,.822,.14]]+[[x,0,.405,.386,1.014,.811] for x in [-.886,.886]])
def timberpile(snow):
 for s in [-1,1]:
  for j in range(4):beam('Chestnut',(s*1.193,-.614,.055+.284*j),(s*1.193,.616,.055+.284*j),.081)
 for j in range(4):
  for m in range(4):
   for t in range(3):
    i=len(verts)
    w=rand(3.073,3.807)
    board(R.choice(['PineGrey','Break','Elm','PineGrey']),0,0,.131+j*.284+t*.067,w,.263,.066)
    relocate(i,(rand(-.073,.073),(m-1.5)*.274,0),rz=rand(-.007,.007))
 for s in [-1,1]:
  for j in range(3):
   stroke('Twine',[(s*.975+.018*j,y,z) for y,z in [(-.544,.073),(-.573,1.127),(-.54,1.17),(.54,1.17),(.574,1.13),(.548,.071),(-.544,.073)]],.011)
 if snow:
  cap(0,0,1.131,1.728,.577,.247,sharp=.327)
  drift(.986,-.58,.879,.411,.241)
 done('Stack_Sawn'+('_Snow' if snow else '')+'_01','Props/Storage',[[0,0,.58,3.477,1.116,1.16]])
timberpile(False);timberpile(True)
# Tool wall, with a saw hung from twin pegs and chisels held behind a lip.
for j in range(6):board('Elm',0,(j-2.5)*.184,.042,2.136,.182,.066)
for s in [-1,1]:
 box('BogOak',s*.985,0,.091,.092,1.123,.067)
 for y in [-.427,.427]:nail(s*.985,y,.127)
for x in [-.827,-.186]:
 line('PineGrey',(x,.16,.073),(x,.16,.245),.021)
i=len(verts);saw();relocate(i,(-.502,.039,.127))
for j in range(5):
 i=len(verts);chisel(.014+.005*j);relocate(i,(.233+.132*j,.086,.084),rz=-pi/2)
box('BogOak',.504,.014,.15,.712,.047,.034)
for x in [.158,.849]:
 box('Chestnut',x,.014,.123,.038,.053,.092)
 nail(x,.014,.177)
relocate(0,rx=pi/2)
export_model('Rack_Joiner_01',tools)
# Lockable toolbox with a nested tray and iron strap hinges.
def toolbox(opened):
 for s in [-1,1]:
  box('Chestnut',s*.427,0,.18,.043,.423,.35)
  box('Elm',0,s*.207,.18,.82,.039,.35)
  for a in [-1,1]:
   box('Iron',a*.341,s*.231,.176,.045,.018,.349)
   for z in [.046,.315]:peg(a*.341,s*.235,z,.009)
 board('BogOak',0,0,.037,.881,.407,.066)
 box('Bronze',0,-.244,.316,.081,.017,.106)
 if opened:
  board('PineGrey',0,0,.222,.811,.373,.039)
  i=len(verts);plane();relocate(i,(-.097,.092,.243))
  i=len(verts);chisel(.021);relocate(i,(.087,-.092,.236),rz=.159)
 i=len(verts)
 board('PineGrey',0,-.213,.037,.91,.467,.068)
 for s in [-1,1]:
  box('Iron',s*.347,-.209,.069,.043,.445,.018)
  for y in [-.063,-.351]:nail(s*.347,y,.078)
  line('Iron',(s*.344-.067,0,0),(s*.344+.067,0,0),.021)
 stroke('Chestnut',[(-.122,-.206,.051),(-.104,-.206,.144),(.104,-.206,.144),(.122,-.206,.051)],.026)
 relocate(i,(0,.213,.354),rx=-1.884 if opened else 0)
 done('Toolbox_'+('Open' if opened else 'Latched')+'_01',tools,[[0,0,.188,.891,.429,.376]])
toolbox(False);toolbox(True)
