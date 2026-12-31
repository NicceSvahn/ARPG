support=part.with_name('northern.py')
exec(compile(support.read_text(encoding="utf-8-sig"),str(support),'exec'))
"""Norway spruce, pine snags and ground cover. Each branch has its own pitch, droop, needles and snow load."""
forest='Nature/Conifers'
floor='Nature/Understory'
fallen='Nature/Deadwood'
def bole(height,r,lean):
 def center(t):return V((lean*t*t+.029*sin(7*t),.055*sin(6*t),t*height))
 tube('Bark',[(*center(t),r*w) for t,w in [(0,1.411),(.032,1.115),(.094,1),(.246,.887),(.414,.746),(.611,.569),(.761,.398),(.907,.188),(1,.037)]],12)
 for j in range(7):
  a=j*tau/7;e=V((cos(a),sin(a),0))
  tube(R.choice(['Bark','BogOak']),[(*(center(.001)+r*e*rand(2.51,3.8)),.016),(*(center(.012)+1.58*r*e),.42*r),(*(center(.041)+r*.862*e),r*.392),(*(center(.089)+r*.711*e),.008)],6)
 return center
def frond(p,axis,cross,w,k,fall):
 # Toothed sprays follow the bough. Dark down-facing surfaces separate layers.
 up=V((0,0,1))
 rows=[]
 for t,r in [(0,.154),(.176,.732),(.324,1),(.46,.656),(.584,.835),(.711,.476),(.773,.546),(1,.009)]:
  q=p+axis*t-up*fall*t*t
  rows.append([tuple(q+w*r*(s*cross+up*h)) for s,h in [(-1,-.314),(-.193,.385),(.751,-.26),(0,-.719)]])
 solid(rows,k)
def snowpad(p,v,d,w):
 up=V((0,0,1))
 rows=[]
 for t,r in [(0,.431),(.205,.919),(.376,.722),(.518,1),(.722,.63),(.8,.637),(.974,.133)]:
  q=p+t*v+up*w*(.176+.201*sin(t*pi))
  rows.append([tuple(q+w*r*(d*x+up*y)) for x,y in [(-.972,-.191),(-.824,.318),(-.413,.573),(.228,.638),(.865,.286),(.913,-.115),(.136,-.417)]])
 solid(rows,'Snow')
def bough(p,a,L,slope,load,young):
 v=V((cos(a),sin(a),0));d=V((-sin(a),cos(a),0));up=V((0,0,1))
 end=L*v+up*(slope*L)
 r=rand(.126,.184)*L
 w=rand(.058,.096)*L
 sag=rand(.061,.21)*L*(1.223 if load else 1)
 mid=p+end*.584-up*sag*.478
 tip=p+end-up*sag*.604
 tube('BogOak',[(*p,w*.27),(*mid,w*.158),(*tip,.004)],5)
 k=R.choice(['Needle','Fir','Fir','Bud'] if young else ['Needle','Needle','Fir'])
 frond(p,end,d,r,k,sag)
 for j in range(3):
  t=.151+j*.224
  for s in [-1,1]:
   start=p+end*t-up*sag*(t*t+.046)
   extent=(1.03-t)*rand(.734,1.21)
   branch=extent*(v*(L*.622)+s*d*r*1.243)+up*(rand(-.093,.142)*L)
   frond(start,branch,d,r*extent*.659,R.choice([k,'Fir','Bud' if young else 'Needle']),L*rand(.167,.267))
   if j!=2:
    q=start+.56*branch-.067*L*up
    frond(q,branch*.56+up*.067*L,d,w*.683,'Fir',L*rand(.134,.297))
 if load:
  snowpad(p,tip-p,d,r*.945)
  if L>.89:
   for s in [-1,1]:
    q=p+.266*end
    snowpad(q,.466*end+d*s*r-up*.067*L,d,r*.594)
def spruce(h,spread,style,snow):
 r=h*.023
 lean=rand(-.041,.039)*h
 center=bole(h,r,lean)
 count=7 if h<4 else (11 if h<8 else 14)
 start=.26 if style=='Tall' else .142
 for i in range(count):
  t=i/count;z=start+t*(.96-start)
  radius=spread*(1-t**1.37)**1.11*(.866 if i==0 else 1)
  if style=='Wind':radius*=.871
  n=R.randint(5,8)
  for j in range(n):
   a=tau*j/n+i*2.39+rand(-.171,.171)
   L=radius*rand(.819,1.151)*(1+.367*cos(a) if style=='Wind' else 1)
   bough(center(z+rand(-.015,.015)),a,L,rand(-.135,.121)+t*.264,snow and R.random()>.19,t>.666)
 for j in range(14):
  t=rand(.069,start+.241);a=rand(0,tau)
  p=center(t);q=p+V((cos(a),sin(a),rand(-.6,.416)))*spread*rand(.17,.519)
  tube('Bark',[(*p,r*.192),(*q,.005)],6)
 for j in range(5):bough(center(.954),1.257*j,h*.034,1.05,snow,True)
 if snow:drift(.023,0,r*3.721,r*2.917,r*1.11)
for n,h,w in [('Sapling',2.52,.782),('Broad',5.81,1.781),('Tall',9.36,2.127),('Wind',6.73,1.653)]:
 for snow in [0,1]:
  R.seed('Spruce'+n+str(snow))
  spruce(h,w,n,snow)
  done('Spruce_'+n+('_Snow' if snow else '')+'_01',forest,[[0,0,h*.251,h*.046,h*.046,h*.502]] if h>3 else '')
for snowy in [False,True]:
 for j in range(10):
  a=j*2.39
  bough(V((.179*cos(a),.179*sin(a),.423)),a,rand(.486,.883),rand(-.184,.29),snowy,True)
 for j in range(6):bough(V((0,0,.487)),tau*j/6,.438,.762,snowy,True)
 for j in range(5):line('Bark',(0,0,0),(.169*cos(j),.169*sin(j),.434),.028)
 if snowy:drift(0,-.077,.54,.477,.123)
 done('Juniper_'+('Snow' if snowy else 'Heath')+'_01',floor)
for snowy in [False,True]:
 center=bole(4.932,.196,-.36)
 for j in range(20):
  a=2.39*j;p=center(rand(.187,.94))
  v=V((cos(a),sin(a),rand(-.421,.36)))*rand(.29,1.177)
  tube('BogOak',[(*p,.046),(*(p+.42*v),.026),(*(p+v),.007)],6)
  if j%2:
   t=p+.421*v
   tube('BogOak',[(*t,.021),(*(t+v*.296+V((0,0,.229))),.003)],5)
  if snowy and v.length>.654:cap(*(p+.31*v+V((0,0,.027))),.243,.056,.059,a)
 p=center(1)
 for j in range(5):
  q=p+V((rand(-.076,.067),rand(-.066,.054),rand(.111,.32)))
  tube('Break',[(*center(.971),.025),(*q,.001)],4)
 if snowy:drift(0,.044,.824,.723,.224)
 done('Snag_'+('Rime' if snowy else 'Dry')+'_01',fallen,[[0,0,1.36,.391,.391,2.72]])
def stump(r,h):
 for j in range(7):
  a=j*tau/7
  tube('Bark',[(r*2.163*cos(a),r*2.163*sin(a),.016,.016),(r*1.31*cos(a),r*1.31*sin(a),.074,r*.399),(r*.78*cos(a),r*.78*sin(a),h*.773,r*.211)],7)
 turned('Bark',0,0,0,[(0,r*1.243),(.069,r*1.197),(.263,r),(h,r*.919)],18)
 disk('Break',(0,0,h-.031),(0,0,h+.009),r*.831,18)
 for j in range(5):circle('PineGrey',0,0,h+.009,r*(.173+j*.135),.003,22)
 for j in range(17):
  a=j*tau/17
  tube(R.choice(['BogOak','Bark']),[(r*1.158*cos(a),r*1.158*sin(a),0,.054),(r*cos(a),r*sin(a),.183,.037),(r*.894*cos(a),r*.894*sin(a),h+.011,.019)],6)
for s in [0,1]:
 stump(.316,.456)
 if s:cap(.046,-.036,.429,.273,.263,.162);drift(.169,.268,.651,.423,.172)
 done('Stump_Forest_'+('Snow' if s else 'Cut')+'_01',fallen,'round')
for j in range(2):
 tube('Bark',[(-1.706,0,.261,.232),(-.982,.007,.246,.211),(.319,.021,.233,.181),(1.691,.089,.174,.132)],13)
 disk('Break',(-1.71,0,.261),(-1.696,0,.261),.182)
 for k in range(11):
  x=rand(-1.49,1.489)
  tube('BogOak',[(x,0,.23,.053),(x+.165,rand(-.373,.367),rand(.182,.729),.012)],6)
 if j:
  cap(-.912,.012,.421,.859,.193,.18)
  cap(.679,.061,.356,.781,.152,.117)
  drift(.472,-.121,1.781,.412,.162)
 else:
  for k in range(11):lump('LichenGrey',rand(-1.489,.067),-.036,.421,.198,.136,.066)
 done('Log_Fallen_'+('Frost' if j else 'Moss')+'_01',fallen,[[0,0,.219,3.376,.391,.439]])
