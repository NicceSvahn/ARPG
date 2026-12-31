support=part.with_name('northern.py')
exec(compile(support.read_text(encoding="utf-8-sig"),str(support),'exec'))

textiles='Decorations/Textiles'
toolshelf='Props/Weaving'
for key in ['LoomIndigo','LoomMadder','LoomReed','LoomLake']:
 mat=b.data.materials.new(key);mat.use_nodes=True
 node=mat.node_tree.nodes.new('ShaderNodeTexImage')
 node.image=b.data.images.load(str(out.parent/'Hearthside'/('T_'+key+'.png')))
 bs=mat.node_tree.nodes.get('Principled BSDF')
 bs.inputs['Roughness'].default_value=.84
 mat.node_tree.links.new(node.outputs['Color'],bs.inputs['Base Color'])
 mats[key]=mat;palette[key]=palette['Wine']

# Double-layer hanging cloth with gathered folds and weft fringe.
def hanging(k,w,z,h,bow,fringe=True):
 flat_uv[k]=(z-h/2,w,h,True)
 def point(u,v):
  sag=.039*sin(3.14*(u+.5))**2
  fold=sin(u*22+.77*sin(7*u)+v*.83)+.39*sin(43*u-v)
  return (u*w*(1-.038*v*v),bow*(fold*(.61+v*.49)-.65*v)-.011,z-v*(h-.029)-sag*(.32+.68*v)+.012*v*sin(18*u))
 rows=[]
 for j in range(41):
  row=[point((i-32)/64,j/40) for i in range(65)]
  rows.append(row+[(x,y+.012,t) for x,y,t in row[::-1]])
 solid(rows,k)
 for a in [-1,1]:
  stroke('Hem',[point(a*.5,j/40) for j in range(41)],.007)
 if fringe:
  for i in range(53):
   x,y,t=point((i-26)/52,1)
   L=rand(.066,.123)
   tube('Twine',[(x,y,t,.005),(x+.004,y,t-.025,.009),(x+rand(-.011,.011),y+.008,t-L,.004)],5)
for k,n,w,h in [('LoomMadder','Hearth',1.33,1.97),('LoomIndigo','Fjord',1.64,2.27),('LoomReed','Wheat',.694,2.18)]:
 z=h+.153
 hanging(k,w,z,h,.046)
 line('BogOak',(-w*.5-.168,0,z+.061),(w*.5+.168,0,z+.061),.036,14)
 for a in [-1,1]:
  x=a*(w*.5+.158)
  oval('Bronze',x,0,z+.061,.063,.064,.071)
  box('Iron',x-a*.072,.069,z+.061,.032,.193,.068)
  box('Iron',x-a*.072,.149,z+.061,.053,.024,.232)
  for d in [-.081,.081]:peg(x-a*.072,.138,z+.061+d,.011)
 for i in range(7):
  x=w*(i-3)*.153
  for s in [-.016,0,.016]:hoop('Hem',x+s,0,z+.033,.077,.011,18,True)
 done('Hanging_'+n+'_01',textiles)
def shuttle():
 for a in [-1,1]:
  solid([[(x,y,z) for y,z in [(a*r,-.021),(a*(r+.017),-.011),(a*(r+.017),.02),(a*r,.024)]] for x,r in [(-.261,0),(-.19,.028),(-.103,.045),(.111,.045),(.187,.032),(.263,0)]],'Chestnut')
  box('Elm',a*.198,0,.001,.079,.063,.036)
  nail(a*.2,0,.019)
 line('Iron',(-.181,0,0),(.181,0,0),.007)
 for j in range(19):hoop('Madder',-.098+.011*j,0,0,.022+.006*sin(j*.169),.008,12,True)
shuttle();export_model('Shuttle_Boat_01',toolshelf)
# Warp-weighted loom. Short lengths of loose warp descend into ceramic weights.
for a in [-1,1]:
 x=a*1.013
 beam('BogOak',(x,-.59,.07),(x,.59,.07),.134)
 timber((x,-.259,.102),(x,.15,2.228),.078,k='PineGrey')
 beam('Elm',(x,.476,.106),(x,-.062,1.123),.088)
 beam('Chestnut',(x,-.028,1.294),(x,-.352,1.302),.084)
 for t in [.235,1.311,1.93]:peg(x,-.37+t*.194,t)
 wrap(x,.099,1.952,.114,5)
line('Chestnut',(-1.166,.109,2.031),(1.166,.109,2.031),.09,16)
line('BogOak',(-1.103,-.203,.35),(1.103,-.203,.35),.051)
line('Break',(-1.073,-.282,1.381),(1.073,-.282,1.381),.043)
hanging('LoomLake',1.539,2.069,1.04,.011,False)
for j in range(14):
 x=(j-6.5)*.109
 y=-.202 if j%2 else -.341
 t=rand(.36,.531)
 for q in range(5):
  X=x+.021*(q-2)
  stroke('Twine' if j%4 else 'Straw',[(X,-.008,1.096),(X,-.084,.902),(x,y,t+.037)],.004,4)
 vessel('Tea' if j%3 else 'Pot',x,y,t-.136,.047,.149,[(0,.67),(.185,1),(.792,.772),(1,.429)],10)
 hoop('Twine',x,y,t+.013,.031,.007,10)
for x in [-.802,.802]:
 stroke('Twine',[(x,.122,2.129),(x,-.29,1.37),(x,-.306,1.221)],.009)
board('Elm',0,-.335,1.235,2.178,.207,.039)
i=len(verts);shuttle();relocate(i,(.542,-.37,1.277),rz=.119)
done('Loom_WarpWeighted_01','Furniture/Workbenches',[[0,0,1.111,2.145,.676,2.222]])
# Small tools and coloured wool
def bobbin(x,y,z,k,h=.214):
 vessel('PineGrey',x,y,z,.073,h,[(0,.88),(.042,1),(.097,.941),(.135,.429),(.841,.429),(.89,.979),(.969,1),(1,.84)],16)
 for j in range(17):
  circle(k,x,y,z+h*(.158+.041*j),.051+.006*sin(j*.275),.009,16)
 disk('Umber',(x,y,z+h),(x,y,z+h+.002),.017,10)
bobbin(0,0,0,'Woad')
done('Bobbin_Indigo_01',toolshelf)
for j in range(3):
 y=(j-1)*.211;z=.112+.18*j
 board('Elm',0,y,z,1.069,.207,.047)
 for a in [-1,1]:
  box('BogOak',.455*a,y,z*.5,.082,.132,z)
  nail(.455*a,y,z+.024)
 for m in range(5):
  if j==1 and m==2:continue
  bobbin((m-2)*.179,y,z+.024,['Woad','Madder','Sage','Straw','Twine'][(m+j)%5],rand(.172,.25))
done('Rack_DyedThread_01',toolshelf,'box')
def yarn(k,x,y,z,r):
 oval(k,x,y,z,r,r*.86,r*.9,16)
 for j in range(3):
  i=len(verts)
  for m in range(7):
   v=(m-3)*.094
   hoop(k,0,r*v,0,r*(.991-v*v*.43),.051*r,20)
  relocate(i,(x,y,z),rx=j*.962,ry=j*.57,rz=j*.89)
yarn('Madder',0,0,0,.084)
stroke('Madder',[(.054+.17*t,-.062-.11*t-.026*sin(t*7),-.082+.094*max(0,1-4*t)**2) for t in [i/30 for i in range(31)]],.005)
export_model('Yarn_Madder_01',toolshelf)
for j in range(26):
 a=tau*j/26
 stroke('Reed',[(r*cos(a),r*sin(a),z) for r,z in [(.211,.012),(.296,.125),(.314,.244)]],.011)
for j in range(15):
 z=.013+j*.016
 circle('Reed' if j%3 else 'Straw',0,0,z,min(.315,.211+.69*z,.267+.214*z),.01,30)
disk('Reed',(0,0,0),(0,0,.023),.217,26)
for j,k in enumerate(['Madder','Sage','Straw','Woad','Hem','Twine']):
 a=tau*j/6;yarn(k,.19*cos(a),.19*sin(a),.216,.099)
yarn('Woad',0,0,.259,.123)
for s in [-1,1]:
 line('Break',(.039,0,.212),(.173*s,.086,.557),.009)
 oval('Elm',.173*s,.086,.557,.019,.019,.022,10)
done('Basket_Yarn_01',toolshelf,'round')

def scissors():
 for s in [-1,1]:
  i=len(verts)
  hoop('Bronze',-.126,0,0,.043,.008,22)
  relocate(i,(0,s*.044,.012*s),rx=pi/2)
  beam('Bronze',(-.092,s*.039,.011*s),(-.012,0,.007*s),.014)
  solid([[(x,y+w,z),(x,y-w,z),(x,y-w,z+.006),(x,y+w,z+.006)] for x,y,z,w in [(-.041,.014*s,.005*s,.011),(0,0,.005*s,.018),(.064,-.017*s,.005*s,.014),(.21,-.035*s,.005*s,.001)]],'Silver')
 disk('Iron',(0,0,-.013),(0,0,.022),.013,10)
scissors()
export_model('Shears_Tailor_01',toolshelf)
flat_uv['LoomLake']=(0,.466,.466,False)
disk('LoomLake',(0,0,.013),(0,0,.02),.211,64)
for r in [.206,.224]:circle('Elm',0,0,.018,r,.011,56)
box('Bronze',0,.221,.018,.069,.023,.027)
line('Iron',(-.063,.227,.018),(.062,.227,.018),.005)
line('Silver',(-.138,-.054,.024),(-.043,.061,.031),.002)
stroke('Madder',[(-.044,.059,.03),(-.019,.098,.029),(.037,.082,.026),(.067,.041,.023)],.003)
done('Hoop_Embroidery_01',toolshelf)
def bolt(k,w,r):
 line(k,(-w*.5,0,r),(w*.5,0,r),r,36)
 for s in [-1,1]:
  disk('Elm',(w*.5*s,0,r),((w*.5+.023)*s,0,r),.039,12)
  stroke('Hem',[((w*.5+.002)*s,(.041+.00047*j)*cos(.19*j),r+(.041+.00047*j)*sin(.19*j)) for j in range(int((r-.041)/.00047))],.003,5)
  for j in [-1,0,1]:hoop('Twine',w*s*.317+j*.01,0,r,r+.002,.006,32,True)
bolt('Woad',1.216,.127)
done('Bolt_Woad_01',textiles)
for j,k in enumerate(['Madder','Sage','Straw']):
 i=len(verts);bolt(k,1.31-j*.102,.119)
 relocate(i,(rand(-.064,.04),[-.123,.123,0][j],.211 if j==2 else 0))
done('Bolts_Stacked_01',textiles,'box')
# Paddle and woad dye vat. Wood staves lean outwards and leave the rim exposed.
for i in range(28):
 a=tau*i/28
 def edge(t,r,z):return (cos(a+t)*r,sin(a+t)*r,z)
 solid([[edge(t,r+d,z) for t,d in [(-.111,0),(.111,0),(.111,-.046),(-.111,-.046)]] for z,r in [(0,.407),(.342,.477),(.683+rand(-.012,.011),.511)]],R.choice(woodland))
for z,r in [(.084,.426),(.231,.455),(.57,.502),(.629,.509)]:
 circle('Iron',0,0,z,r,.022,36)
disk('Woad',(0,0,.497),(0,0,.534),.461,40)
for j in range(4):oval('Woad',-.209+j*.099,-.164,.531,.078,.147,rand(.037,.093),14)
line('Elm',(.163,.19,.508),(.543,.378,1.24),.029)
oval('Break',.543,.378,1.24,.043,.043,.054)
for j in range(8):
 x=(j-3.5)*.032
 stroke('Woad',[(x,-.238,.546),(x,-.426,.698+.012*sin(j)),(x,-.522,.705+.012*sin(j)),(x,-.574,.55),(x,-.54,.293+.033*sin(.61*j))],.026)
done('Vat_Woad_01',toolshelf,'round')
for a in [-1,1]:
 x=1.38*a
 beam('Elm',(x,-.512,.06),(x,.512,.06),.122)
 timber((x,0,.092),(x,0,1.984),.067)
 for s in [-1,1]:beam('Chestnut',(x,s*.376,.109),(x,0,.733),.075)
 wrap(x,0,1.64,.089,8)
line('PineGrey',(-1.572,0,1.814),(1.572,0,1.814),.056,14)
for i,k in enumerate(['Woad','Madder','Sage','Twine']):
 x=(i-1.5)*.642
 h=rand(1.19,1.665)
 def drape(u,t):
  a=min(pi,max(0,t*11+pi/2))
  y=.088*cos(a)+(.029+.023*abs(t))*sin(u*15+t*2)+.066*t*t
  z=1.805+.081*sin(a)-max(0,abs(t)-.143)*(h if t>0 else 1.261)+.024*sin(u*6+t)
  return (x+u*.284,y,z)
 rows=[]
 for j in range(53):
  t=j/26-1
  row=[drape(m/32-1,t) for m in range(65)]
  rows.append(row+[(X,Y+.008,Z-.004) for X,Y,Z in row[::-1]])
 solid(rows,k)
 for a in [-1,1]:
  for off in [.842,.921]:
   stroke('Hem',[drape(m/32-1,a*off) for m in range(65)],.009,6)
done('Rack_DyedLinen_01',toolshelf,[[0,0,.97,2.911,.267,1.94]])
# A footed yarn swift with diagonal bracing
for j in range(3):
 i=len(verts)
 beam('Chestnut',(0,0,.201),(.357,0,.051),.077)
 relocate(i,rz=j*tau/3)
post(0,0,.117,1.199,.068)
for j in range(6):
 i=len(verts)
 beam('PineGrey',(0,0,.521),(.377,0,.884),.041)
 beam('Elm',(0,0,1.241),(.377,0,.884),.041)
 line('Elm',(.369,0,.727),(.369,0,1.036),.018)
 peg(.371,-.026,.886)
 relocate(i,rz=tau*j/6)
for j in range(15):
 stroke('Madder',[(.392*cos(tau*m/6),.392*sin(tau*m/6),.794+j*.012+.016*sin(m*tau/3+j*.421)) for m in range(7)],.009)
done('Swift_Skein_01',toolshelf,'round')
