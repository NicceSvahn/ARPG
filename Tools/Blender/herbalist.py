support=part.with_name('northern.py')
exec(compile(support.read_text(encoding="utf-8-sig"),str(support),'exec'))

common=part.with_name('pattern_common.py')
exec(compile(common.read_text(encoding="utf-8-sig"),str(common),'exec'))
shop='Props/Apothecary'
garden='Nature/Garden'
# Draw two pigment illustrations into the parchment at the actual print size.
def brush(x,y,a,l,w,c,point=False):
 r=int(2+max(l,w));x0=max(0,int(x)-r);y0=max(0,int(y)-r)
 q=img[y0:int(y)+r+1,x0:int(x)+r+1]
 v,u=np.mgrid[y0:y0+len(q),x0:x0+q.shape[1]]
 A=((u-x)*cos(a)+(v-y)*sin(a))/l;B=((v-y)*cos(a)-(u-x)*sin(a))/w
 d=(abs(A)**1.37+abs(B)**1.37 if point else A*A+B*B)
 q[d<1]=color(c)
def pen(p,q,w,c):
 x,y=p;u,v=q
 brush((x+u)/2,(y+v)/2,atan2(v-y,u-x),hypot(u-x,v-y)*.562+1,w,c)
def spray(p,a,L,n,fern):
 x,y=p
 for i in range(n):
  t=i/n
  q=(x+L/n*cos(a),y+L/n*sin(a))
  pen((x,y),q,6-4*t,'50402c')
  for s in [-1,1]:
   b=a+s*(1.106-t*.41)
   l=(84 if fern else 98)*(1-.57*t)*rand(.89,1.08)
   w=l*(.218 if fern else .438)
   u=x+cos(b)*l*.51;v=y+sin(b)*l*.51
   brush(u,v,b,l*.55,w,'3e402d',True)
   brush(u,v+1,b,l*.5,w*.81,R.choice(['6b743f','768153','495937','505e42']),True)
   pen((x,y),(x+cos(b)*l*.903,y+sin(b)*l*.903),1.82,'c1ac6d')
  x,y=q;a+=.029*sin(i*.61)
 if not fern:
  for j in range(14):
   u=x+sin(j*2.39)*sqrt(j)*11;v=y+cos(j*2.39)*sqrt(j)*11
   brush(u,v,0,20,16,'652f21')
   brush(u+1,v+2,0,16,14,'b44929')
   brush(u-6,v+7,0,5,3,'eca552')
def plate(k,fern):
 img[:]=color('cdb27c')
 d=np.minimum.reduce([X,1-X,Y,1-Y])
 paint((abs(d-.058)<.004)|(abs(d-.077)<.002),'794e30')
 for x in [69,955]:
  for y in [69,955]:
   brush(x,y,0,38,38,'7a3928',True)
   brush(x,y,0,19,19,'d99e46',True)
 for j in range(16):
  a=tau*j/16
  brush(512+305*cos(a),551+305*sin(a),a,14,7,'977d4c',True)
 paint(abs(np.hypot(X-.5,Y-.539)-.296)<.0022,'ae8d56')
 for j in range(8):
  x=491+j*6
  for i in range(5):
   q=x+(j-3.5)*7+rand(-19,19)
   pen((x,284-24*i),(q,260-24*i),5-.72*i,'63432d')
   x=q
 for a,l in [(.596,382),(2.55,403),(1.044,529),(2.048,503),(1.532,572)]:
  spray((512,279),a,l,17 if fern else 7,fern)
 for s in [-1,1]:
  for j in range(2):pen((512+s*77,139+9*j),(512+s*243,139+9*j),2,'71472c')
 brush(512,144,0,36,33,'7e3c2b')
 for a in range(6):brush(512+14*cos(a*pi/3),144+14*sin(a*pi/3),a*pi/3,10,5,'d6b471',True)
 shade=.933+wash+.063*field(17,21)+.026*fiber-.31*np.exp(-d*19)
 savepattern(k,img*shade[:,:,None],.14*wash+.04*fiber+.029*field(86,77))
for k,n in [('PrintFern','Fern'),('PrintRowan','Rowan')]:
 plate(k,n=='Fern')
 flat_uv[k]=(.614,.851,1.071,True)
 box('BogOak',0,0,.614,.972,.064,1.19)
 box(k,0,-.038,.614,.842,.014,1.064,.003)
 for s in [-1,1]:
  for m,d in [('Elm',.062),('Bronze',.013)]:
   x=.422+d*.5
   box(m,s*x,-.05,.614,d,.053,1.078+2*d)
   box(m,0,-.05,.614+s*(.532+d*.5),.847,.053,d)
  for t in [-1,1]:peg(.451*s,-.072,.614+.564*t,.014)
 done('Print_Botanical_'+n+'_01','Decorations/Paintings')
# Field journal with raised leather spine, uneven page blocks and ribbon markers
for s,k in [(-1,'PrintFern'),(1,'PrintRowan')]:
 i=len(verts)
 box('Madder',0,0,.029,.354,.459,.048)
 for j in range(6):
  box(R.choice(['Paper','Bone','Ivory']),0,rand(-.004,.004),.059+.011*j,.33,.432,.012,.005)
 for j in range(2):
  box('Bronze',s*.136,(-1)**j*.199,.045,.066,.054,.021)
 relocate(i,(s*.177,0,0),ry=-s*.12)
 for m in range(3):box('Wine',s*.021,0,.079+m*.004,.013,.456,.013)
 flat_uv[k]=(0,.339,.431,False,s*.193)
 i=len(verts)
 box(k,0,0,.129,.327,.422,.012,.003)
 relocate(i,(s*.177,0,0),ry=-s*.12)
stroke('Wine',[(0,.16,.13),(.006,-.209,.133),(.022,-.242,.034),(.081,-.32,.017)],.012)
done('Book_Herbal_01',shop)

def chest(wide,high):
 w=.334*wide+.134;h=.221*high+.235
 for s in [-1,1]:
  for a in [-1,1]:post(s*(w/2-.091),a*.19,0,.187,.062,k='Chestnut')
  box('BogOak',s*(w/2-.041),0,(h+.143)*.5,.087,.518,h-.123)
  for t in [.241,h-.091]:
   box('Bronze',s*(w/2-.037),-.271,t,.042,.022,.111)
   peg(s*(w/2-.037),-.282,t,.013)
 box('Umber',0,.218,(h+.143)*.5,w-.133,.053,h-.116)
 box('BogOak',0,0,.171,w+.031,.566,.074)
 planktop(0,0,h,w+.073,.592,3)
 for j in range(high):
  z=.321+j*.221
  box('BogOak',0,0,z-.111,w-.083,.494,.021)
  for m in range(wide):
   x=(m-(wide-1)/2)*.334
   pull=.171 if j==high-2 and m==1 else rand(0,.009)
   k=R.choice(['Elm','Chestnut','Chestnut','PineGrey'])
   y=-.257-pull
   box(k,x,y,z,.323,.053,.198,.011)
   box('Bronze',x,y-.031,z+.036,.136,.013,.067,.007)
   box('Paper',x,y-.042,z+.036,.114,.008,.044,.002)
   for a in [-1,1]:
    box('BogOak',x+a*.153,-.014-pull,z,.021,.452,.185)
    peg(x+a*.113,y-.026,z-.019,.009)
   peg(x,y-.039,z-.031,.021)
   hoop('Bronze',x,y-.064,z-.058,.033,.007,18)
   disk(['Madder','Woad','Sage','Chestnut'][j%4],(x,y-.045,z+.035),(x,y-.05,z+.035),.017,6)
   if pull>.1:
    box('Elm',x,-.013-pull,z-.084,.302,.451,.026)
    for t in range(13):
     lump(R.choice(['Sage','Olive','Reed']),x+rand(-.102,.102),y+rand(.061,.144),z+rand(-.029,.042),.044,.027,.02)
chest(5,6)
done('Cabinet_HerbDrawers_01','Furniture/Cabinets','box')
def weight(x,y,z,r):
 vessel('Bronze',x,y,z,r,r*1.72,[(0,.986),(.109,1),(.689,.697),(.79,.318),(.813,.555),(.946,.541),(1,.272)],12)
 circle('Gold',x,y,z+r*.259,r*.942,.004,12)
board('BogOak',0,0,.029,.454,.187,.051)
for j in range(5):weight(-.163+.089*j,0,.054,.051-j*.008)
done('Weights_Brass_01',shop)
def balance():
 vessel('Bronze',0,0,0,.149,.793,[(0,.947),(.053,1),(.081,.566),(.118,.322),(.167,.157),(.812,.122),(.831,.246),(.88,.138),(1,.118)],16)
 for z,r in [(.048,.146),(.144,.028),(.655,.035)]:circle('Gold',0,0,z,r,.007)
 hoop('Bronze',0,0,.703,.117,.012)
 peg(0,-.021,.705,.032)
 i=len(verts)
 beam('Bronze',(-.417,0,0),(.417,0,0),.026)
 for a in [-1,1]:
  stroke('Gold',[(0,0,.081),(a*.217,0,.011),(a*.366,0,.009),(a*.396,0,.04)],.009)
 relocate(i,(0,0,.703),ry=.109)
 for a in [-1,1]:
  x=.411*a;z=.702-.046*a
  hoop('Iron',x,0,z-.024,.029,.007,14)
  for j in range(3):
   t=tau*j/3
   line('Bronze',(x,0,z-.043),(x+.155*cos(t),.155*sin(t),z-.41),.005,5)
  vessel('Bronze',x,0,z-.477,.161,.071,[(0,.326),(.44,.77),(.918,1),(1,.96),(.29,.437)],24)
  circle('Gold',x,0,z-.409,.161,.007)
  if a==1:weight(x,0,z-.453,.041)
balance()
done('Balance_Herb_01',shop)
def jar(k,x,y,z,h):
 r=.298*h
 vessel(k,x,y,z,r,h,[(0,.878),(.073,.93),(.153,.866),(.239,.955),(.648,1),(.729,.783),(.746,.671),(.794,.671),(.812,.805),(.841,.801),(.894,.386),(.967,.235),(1,.119)],18)
 for q,d in [(.101,.902),(.713,.842),(.813,.807)]:circle('Bronze',x,y,z+h*q,r*d,.006,18)
 for j in range(7):
  a=j*tau/7
  tube('Gold',[(x+cos(a)*r*.971,y+sin(a)*r*.971,z+h*.329,.003),(x+cos(a)*r*.983,y+sin(a)*r*.983,z+h*.458,r*.143),(x+cos(a)*r*.999,y+sin(a)*r*.999,z+h*.584,.002)],5)
jar('Woad',0,0,0,.356)
done('Jar_Gilt_01',shop)
for s in [-1,1]:
 box('Elm',s*.69,0,.399,.06,.293,.795)
 box('BogOak',s*.635,.137,.401,.076,.042,.875)
for j in range(2):
 z=.099+j*.392
 board('Chestnut',0,0,z,1.506,.337,.044)
 line('Bronze',(-.708,-.147,z+.135),(.708,-.147,z+.135),.012)
 for m in range(6):
  if j==1 and m==3:continue
  jar(['Woad','Madder','Pot','Sage'][(m+j)%4],.216*(m-2.5),-.017,z+.022,rand(.218,.338))
done('Shelf_HerbJars_01','Furniture/Shelves','box')
def press():
 for z in [.036,.239]:
  board('Elm',0,0,z,.616,.411,.069)
 for m in range(9):box(R.choice(['Paper','Bone','Twine']),0,rand(-.013,.013),.079+m*.015,.448,.382,.014,.003)
 for a in [-1,1]:
  for s in [-1,1]:
   x,y=a*.266,s*.159
   line('Iron',(x,y,.028),(x,y,.347),.012,8)
   circle('Bronze',x,y,.281,.026,.008,14)
   beam('Bronze',(x-.038,y,.308),(x+.038,y,.308),.018)
 for j in range(4):stroke('Sage',[(.095*j-.178,-.174,.116+j*.014),(.121*j-.19,-.281,.107+j*.014),(.116*j-.173,-.31,.1+j*.014)],.006)
press()
done('Press_Herbarium_01',shop)

def sprig(p,h,a,k,flower=None):
 e=V((cos(a),sin(a),0));up=V((0,0,1))
 def point(t):return V(p)+h*(t*up+(.267*t+.264*t*t)*e)
 tube('Fir' if k!='Reed' else 'Reed',[(*point(t),h*r) for t,r in [(0,.019),(.479,.013),(1,.006)]],5)
 for j in range(7):
  t=.294+.086*j;b=a+2.39*j
  v=V((cos(b),sin(b),.384))*h*(.417-.256*t);w=V((-sin(b),cos(b),0))*h*.073
  solid([[tuple(point(t)+v*q+w*dx*r+up*h*(dz*r+.074*sin(pi*q))) for dx,dz in [(-1,0),(0,.031),(1,0),(0,-.013)]] for q,r in [(0,.034),(.36,1),(.67,.744),(1,.029)]],k)
 if flower:
  for m in range(6):
   t=m*2.39
   c=point(.827+.036*m)+V((cos(t),sin(t),0))*h*.056
   vessel(flower,*c,h*.047,h*.093,[(0,.35),(.537,1),(1,.616)],5)
def pot(k):
 vessel('Pot',0,0,0,.199,.292,[(0,.671),(.108,.696),(.774,.938),(.797,1),(.958,1),(1,.9),(.868,.875)],22)
 circle('Tea',0,0,.241,.199,.009,22)
 disk('Umber',(0,0,.251),(0,0,.265),.173)
 for j in range(11):
  t=j*2.39
  sprig((.101*cos(t),.101*sin(t),.26),rand(.277,.533),t,k,'Ivory' if k=='Sage' else 'Wine')
for k in ['Sage','Bud']:
 pot(k);done('Herbs_Potted_'+('Sage' if k=='Sage' else 'Heather')+'_01',garden)
def bunch(k,f):
 for j in range(7):sprig((0,0,0),rand(.387,.561),j*2.39,k,f)
 wrap(0,0,.069,.049,5)
 hoop('Twine',0,0,-.049,.066,.007)
bunch('Sage','FlaxGold')
export_model('Bundle_Yarrow_01',shop)
for s in [-1,1]:
 beam('BogOak',(s*.897,0,.765),(s*.897,.287,.765),.073)
 box('PineGrey',s*.897,.276,.648,.087,.07,.521)
 beam('Elm',(s*.897,.249,.463),(s*.897,0,.744),.049)
line('Elm',(-1.049,0,.768),(1.049,0,.768),.041,12)
for j,(k,f) in enumerate([('Sage','FlaxGold'),('Bud','Wine'),('Reed',None),('Olive','Ivory'),('Sage','FlaxGold')]):
 i=len(verts);bunch(k,f);relocate(i,((j-2)*.376,0,.709),rx=pi,ry=rand(-.14,.134))
done('Rack_HangingHerbs_01',shop)
def bed(snow):
 for s in [-1,1]:
  for a in [-1,1]:
   timber((s*1.234,a*.613,-.01),(s*1.234,a*.613,.527),.071)
   if snow:cap(s*1.234,a*.613,.524,.096,.091,.058)
  for j in range(3):
   z=.069+j*.132
   box(R.choice(woodland),0,s*.591,z,2.447,.066,.133)
   box(R.choice(woodland),s*1.22,0,z,.062,1.173,.133)
   for a in [-1,1]:peg(a*1.23,s*.688,z)
 box('Umber',0,0,.173,2.386,1.123,.338)
 for m in range(4):
  x=(m-1.5)*.576
  if m<3:box('PineGrey',x+.288,0,.344,.046,1.177,.131)
  for j in range(3):
   y=(j-1)*.349
   for q in range(4):
    a=1.57*q+rand(-.302,.303)
    sprig((x+.05*cos(a),y+.06*sin(a),.326),rand(.192,.424) if not snow else rand(.133,.287),a,'Reed' if snow else ['Sage','Fir','Olive','Bud'][m],None if snow else ['FlaxGold',None,'Ivory','Wine'][m])
   if snow:cap(x,y,.328,.354,.267,rand(.098,.166))
 done('Bed_Herb'+('_Snow' if snow else '')+'_01',garden,'box')
bed(False);bed(True)
# Weathered copper watering vessel with a pierced rose
vessel('Verdigris',0,0,0,.213,.44,[(0,.896),(.099,1),(.71,.931),(.867,.743),(.928,.511),(1,.499),(.985,.433),(.819,.426)],24)
for h,r in [(.031,.212),(.314,.199),(.438,.111)]:circle('Bronze',0,0,h,r,.013)
tube('Verdigris',[(.139,0,.092,.063),(.292,0,.183,.043),(.569,0,.566,.021),(.615,0,.617,.068)],12)
line('Bronze',(.612,0,.614),(.623,0,.631),.069,16)
for j in range(12):
 a=tau*j/12
 p=V((.625+.043*cos(a)*.807,.043*sin(a),.634-.043*cos(a)*.589))
 line('Ink',p,p+V((.003,0,.004)),.006,5)
stroke('Bronze',[(-.139,0,.111),(-.301,0,.123),(-.387,0,.256),(-.319,0,.402),(-.137,0,.372)],.021)
arc('Bronze',(0,0,.359),.176,.273,.018,'yz')
done('Can_Watering_01',garden)
