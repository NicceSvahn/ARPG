"""Objects for a vault, an apothecary or an evening in the inn."""
loot='Props/Valuables'
potions='Props/Apothecary'
games='Props/Games'
def coin(x,y,z,k,a=0):
 i=len(verts)
 turned(k,0,0,0,[(0,.018),(.001,.02),(.004,.02),(.005,.019)],16)
 circle(k,0,0,.005,.015,.001,14)
 box('Bronze' if k=='Gold' else 'Iron',0,0,.005,.009,.009,.002,.001,.78)
 relocate(i,(x,y,z),rz=a)
coin(0,0,0,'Gold');done('Coin_Crown_01',loot)
for n in [0,1]:
 for j in range(7):
  x=.052*cos(j*1.04) if j<6 else 0
  y=.052*sin(j*1.04) if j<6 else 0
  for i in range(R.randint(3,14)):coin(x+rand(-.004,.003),y+rand(-.003,.003),.0056*i,['Gold','Silver'][n],rand(0,2))
 done('Coins_'+['Gold','Silver'][n]+'_01',loot)
for j in range(19):
 a=j*2.39;r=.245*sqrt(j/19)
 coin(r*cos(a),r*sin(a)*.58,.001,R.choice(['Gold','Silver','Bronze']),a)
done('Coins_Spill_01',loot)
def purse():
 solid([[((r+.005*cos(9*a))*cos(a),(.813*r+.007*sin(8*a))*sin(a),z+.003*sin(a*7)) for a in (i*tau/32 for i in range(32))] for z,r in [(.008,.051),(.032,.086),(.068,.087),(.136,.04),(.154,.034),(.181,.059),(.185,.049),(.155,.024)]],'Oxblood')
 for j in range(3):circle('Twine',0,0,.137+j*.005,.041,.004)
 for s in [-1,1]:
  stroke('Twine',[(0,-.041,.143),(s*.047,-.061,.158),(s*.067,-.058,.136),(s*.021,-.053,.127),(0,-.041,.143),(s*.044,-.074,.039)],.004)
  oval('Bronze',s*.044,-.074,.039,.008,.008,.012,10)
purse();done('Purse_Tied_01',loot)
def jewel(k,s):
 turned(k,0,0,0,[(0,.004*s),(.029*s,.034*s),(.034*s,.035*s),(.049*s,.021*s)],8)
for k,n in [('Garnet','Ruby'),('Verdigris','Jade'),('Mistglass','Frost')]:
 jewel(k,1)
 done('Gem_'+n+'_01',loot)
circle('Gold',0,0,0,.16,.012,32)
for j in range(22):
 a=tau*j/22
 oval('Bronze',.158*cos(a),.158*sin(a),0,.017,.017,.012,9)
disk('Gold',(0,-.195,-.013),(0,-.195,.012),.054,12)
i=len(verts);jewel('Garnet',1.142);relocate(i,(0,-.195,.001))
done('Pendant_Ruby_01',loot)
def chest(mode):
 for j in range(4):
  for s in [-1,1]:
   box(wood[j%4],0,s*.324,.126+j*.116,1.08,.063,.112)
   box(wood[j%4],s*.514,0,.126+j*.116,.059,.621,.112)
 box('Umber',0,0,.07,1.087,.708,.076)
 for z in [.064,.509]:
  for s in [-1,1]:
   box('Iron',0,s*.348,z,1.126,.05,.077)
   box('Iron',s*.541,0,z,.051,.723,.077)
 for s in [-1,1]:
  for t in [-1,1]:
   box('Iron',s*.397,t*.362,.279,.079,.031,.491,.007)
   box('Bronze',s*.526,t*.337,.06,.113,.11,.119)
   for z in [.135,.251,.42,.504]:rivets(s*.397,-.388,z,1,1,'Bronze')
  hoop('Iron',s*.566,0,.265,.093,.017,side=True)
  box('Bronze',s*.551,0,.357,.066,.132,.068)
 box('Bronze',0,-.374,.435,.194,.039,.177)
 disk('Ink',(0,-.389,.434),(0,-.401,.434),.022)
 box('Ink',0,-.398,.411,.026,.008,.046)
 start=len(verts)
 for j in range(11):
  t=pi*(j+.5)/11
  i=len(verts)
  box(wood[j%4],0,0,0,1.093,.101,.038,.007)
  relocate(i,(0,.337*cos(t),.549+.337*sin(t)),rx=t+pi/2)
 for s in [-1,1]:
  for d in [-.022,.022]:
   arc('Iron',(s*.396+d,0,.547),.352,.352,.027,'yz')
  for j in range(9):
   t=pi*(j+.5)/9
   line('Bronze',(s*.396,.36*cos(t),.547+.36*sin(t)),(s*.396,.381*cos(t),.547+.381*sin(t)),.014)
  solid([[(x,.339*cos(t*pi/20),.547+.339*sin(t*pi/20)) for t in range(21)] for x in [s*.491,s*.536]],'Umber')
  arc('Iron',(s*.54,0,.543),.345,.345,.027,'yz')
  box('Iron',0,s*.338,.554,1.129,.048,.045)
 if mode:
  relocate(start,(0,-.343,-.548));relocate(start,(0,.343,.548),rx=-1.87)
 if mode==2:
  box('Bronze',0,0,.451,.967,.571,.096)
  for j in range(350):
   x=rand(-.46,.46);y=rand(-.266,.26)
   disk(R.choice(['Gold','Gold','Bronze','Silver']),(x,y,.498),(x,y,rand(.512,.579)),.024,9)
  for j in range(18):
   i=len(verts);jewel(R.choice(['Mistglass','Garnet','Verdigris']),rand(.87,1.57));relocate(i,(rand(-.431,.439),rand(-.241,.25),.548),ry=rand(-.31,.397))
for j in range(3):
 chest(j)
 done('Chest_'+['Locked','Empty','Treasure'][j]+'_01',loot,[[0,0,.44,1.107,.712,.88]] if j==0 else [[0,0,.273,1.107,.711,.546],[0,.49,.898,1.081,.31,.698]])
def bottle(k):
 turned(k,0,0,0,[(0,.051),(.032,.083),(.093,.098),(.16,.069),(.186,.034),(.248,.032)],18)
 for z,r in [(.033,.081),(.138,.083),(.233,.036),(.25,.037)]:circle('Bronze',0,0,z,r,.006)
 turned('Cut',0,0,.24,[(0,.029),(.037,.034),(.043,.027)])
 for s in [-1,1]:
  stroke('Bronze',[(s*.03,-.013,.214),(s*.052,-.057,.154),(.016*s,-.098,.089)],.004)
 disk('Gold',(0,-.086,.092),(0,-.107,.092),.027,8)
 box('Iron',0,-.109,.091,.022,.006,.007)
 box('Iron',0,-.109,.091,.007,.006,.032)
for k,n in [('Garnet','Crimson'),('Mistglass','Frost'),('Verdigris','Bitter')]:
 bottle(k)
 done('Elixir_'+n+'_01',potions)
board('Elm',0,0,.032,1.031,.312,.061)
for j in range(5):
 i=len(verts);bottle(['Garnet','Verdigris','Mistglass'][j%3]);relocate(i,((j-2)*.193,0,.063),s=rand(.683,.994))
for s in [-1,1]:
 box('Chestnut',s*.469,0,.302,.074,.119,.162)
 box('Umber',s*.469,0,.178,.072,.247,.336)
 box('Iron',0,s*.114,.149,.998,.027,.036)
done('Rack_Elixirs_01',potions)
turned('Bronze',0,0,0,[(0,.139),(.038,.142),(.064,.119),(.183,.082),(.229,.113),(.271,.042),(.412,.03),(.42,.042),(.466,.041)])
stroke('Bronze',[(.322-.114*cos(a),.114*sin(a),.132+.182*a/(10*pi)) for a in (i*pi/12 for i in range(121))],.014)
for s in [-1,1]:line('Iron',(.322,s*.114,0),(.322,s*.114,.309),.012)
stroke('Bronze',[(0,0,.35),(.132,0,.488),(.198,0,.471),(.211,0,.314)],.014)
stroke('Bronze',[(.213,0,.132),(.205,0,.078),(.117,0,.036)],.013)
for z in [.091,.172,.208]:circle('Gold',0,0,z,.115 if z<.12 else (.087 if z<.2 else .104),.006)
done('Still_Copper_01',potions)
for z in [0,.372]:
 turned('Bronze',0,0,z,[(0,.142),(.019,.149),(.033,.133)])
for j in range(4):
 t=j*pi/2
 turned('Umber',.118*cos(t),.118*sin(t),.024,[(0,.022),(.061,.014),(.279,.014),(.362,.022)])
turned('Verdigris',0,0,.024,[(0,.062),(.043,.093),(.114,.064),(.168,.014),(.194,.014),(.267,.069),(.31,.094),(.356,.067)])
circle('Gold',0,0,.205,.018,.006)
done('Hourglass_01',potions)
def die():
 box('Ivory',0,0,0,.043,.043,.043,.005)
 for j in range(6):
  i=len(verts)
  for x,y in [[(0,0)],[(-1,-1),(1,1)],[(-1,-1),(1,1),(0,0)],[(s,t) for s in [-1,1] for t in [-1,1]],[(s,t) for s in [-1,1] for t in [-1,1]]+[(0,0)],[(s,t) for s in [-1,1] for t in [-1,0,1]]][j]:
   disk('Ink',(x*.011,y*.011,.021),(x*.011,y*.011,.022),.0032,9)
  relocate(i,rx=[0,pi/2,0,0,-pi/2,pi][j],ry=[0,0,pi/2,-pi/2,0,0][j])
die();done('Die_Bone_01',games)
for j in range(5):
 i=len(verts);die();relocate(i,(.061*cos(j*1.256),.062*sin(j*1.256),0),rx=j*pi/2,ry=j//2*pi/2,rz=rand(-1,1))
done('Dice_Thrown_01',games)
board('Umber',0,0,.024,.591,.591,.047)
for j in range(8):
 for m in range(8):
  x=.066*(j-3.5);y=.066*(m-3.5)
  box('Cut' if (j+m)%2 else 'Bark',x,y,.052,.065,.065,.011)
  if (j+m)%2 and j not in [3,4]:
   k='Ivory' if j<3 else 'Oxblood'
   disk(k,(x,y,.058),(x,y,.074),.024,16)
   circle(k,x,y,.074,.019,.003,14)
done('Board_Draughts_01',games)
