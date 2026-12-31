"""Travellers' supplies, watch posts, shelter and lighting."""
lan='Lighting/Lanterns'
fire='Lighting/Hearth'
shelter='Props/Camp'
def lantern(x=0,y=0,z=0,s=1,k='Embers'):
 t=len(verts)
 turned('Iron',0,0,0,[(0,.139),(.02,.146),(.036,.122),(.066,.115),(.071,.136),(.081,.116)],8)
 turned(k,0,0,0,[(.073,.099),(.136,.117),(.289,.106),(.324,.087)],8)
 for j in range(8):
  a=j*tau/8
  stroke('Iron',[(r*cos(a),r*sin(a),h) for r,h in [(.114,.077),(.126,.135),(.119,.292),(.111,.334)]],.009)
 for h,r in [(.103,.116),(.268,.121),(.31,.119)]:circle('Bronze',0,0,h,r,.007,8)
 turned('Iron',0,0,.316,[(0,.149),(.019,.151),(.104,.061),(.135,.057),(.146,.073),(.159,.033)],8)
 for h,r in [(.343,.141),(.449,.067)]:circle('Bronze',0,0,h,r,.007,8)
 hoop('Iron',0,0,.529,.069,.009,side=True)
 relocate(t,(x,y,z),s=s)
for k,tag in [('Embers','Amber'),('Mistglass','Mist'),('Verdigris','Dark')]:
 lantern(k=k)
 done('Lantern_'+tag+'_01',lan)
lantern(0,-.268,0)
box('Umber',0,.198,.655,.14,.124,.766)
box('Iron',0,-.061,.766,.072,.69,.062)
beam('Iron',(0,.154,.417),(0,-.23,.751),.043)
chain((0,-.268,.748),(0,-.268,.579),3,.042)
for h in [.352,.953]:rivets(0,.134,h,1,1,'Bronze')
done('Lantern_Bracket_01',lan)
for n in [1,2]:
 box('Elm',0,0,1.482,.181,.181,2.964)
 for z in [.189,.61,2.068,2.613,2.861]:box('Iron',0,0,z,.208,.208,.102)
 turned('Iron',0,0,2.957,[(0,.146),(.057,.147),(.14,.071),(.313,.002)],8)
 for j in range(n):
  s=1-j*2
  box('Umber',s*.415,0,2.651,.948,.124,.139)
  beam('Chestnut',(s*.058,0,2.128),(s*.552,0,2.586),.099)
  box('Iron',s*.732,0,2.65,.095,.152,.162)
  rivets(s*.732,-.081,2.65,1,0,'Bronze')
  chain((s*.735,0,2.57),(s*.735,0,2.31),4,.047)
  lantern(s*.735,0,1.589,1.251)
 done('LampPost_'+('Single' if n==1 else 'Double')+'_01',lan,[[0,0,1.47,.201,.2,2.94]])
def ironbowl(hot,height):
 turned('Iron',0,0,0,[(0,.241),(.049,.252),(.092,.187),(.131,.093),(height-.16,.062),(height-.082,.154),(height,.178)],12)
 for h,r in [(.074,.224),(height-.119,.122),(height,.181)]:circle('Bronze',0,0,h,r,.013,12)
 for j in range(13):
  a=tau*j/13
  tube('Iron',[(r*cos(a),r*sin(a),height+h,w) for r,h,w in [(.126,-.046,.026),(.309,.101,.027),(.37,.259,.023),(.341,.309,.016),(.375,.393,.001)]])
 for r,h in [(.304,.082),(.373,.243)]:circle('Iron',0,0,h+height,r,.024,26)
 turned('Basalt',0,0,height,[(0,.151),(.136,.297),(.217,.331)])
 for j in range(64):
  a=j*2.39;r=rand(.018,.304)
  lump('Embers' if hot and j%4==0 else R.choice(['Basalt','Slate','Ink']),r*cos(a),r*sin(a),height+.248-r*.119,.074,.061,.071)
for tag,state,h in [('Low',True,.321),('Watch',True,.931),('Spent',False,.931)]:
 ironbowl(state,h);done('Brazier_'+tag+'_01',fire,'round')
def logpiece(p,q,r,k='Bark'):
 disk(k,p,q,r,12)
 v=(V(q)-V(p)).normalized()
 for x,t in [(p,-.006),(q,.006)]:
  disk('Cut',x,V(x)+v*t,r*.827,12)
  disk('Elm',V(x)+v*t,V(x)+v*1.14*t,r*.43,9)
for i in range(4):
 for j in range(6-i):
  x=(j-(5-i)/2)*.191;z=.102+i*.169
  logpiece((x,rand(-.49,-.332),z),(x,.42,z),rand(.091,.11),R.choice(['Elm','Chestnut','Bark']))
done('Logs_Stack_01',shelter,'box')
for j in range(5):logpiece((rand(-.489,-.362),-j*.113,.058),(.413,-j*.112,.058),.057)
for j in range(4):logpiece((-.368,-.051-j*.113,.156),(.373,-.054-j*.112,.156),.057)
for x in [-.24,.24]:
 for k in range(3):arc('Twine',(x+.015*k,-.223,.108),.277,.124,.011,'yz',tau)
done('Firewood_Bound_01',shelter)
for hot in [0,1]:
 for j in range(16):
  a=tau*j/16
  lump(R.choice(['Slate','Rock','Ash','Basalt']),.589*cos(a),.589*sin(a),.119,.143,.152,rand(.084,.183))
 disk('Basalt',(0,0,.009),(0,0,.066),.495,24)
 for j in range(51):
  a=tau*j/51;r=rand(.014,.431)
  lump('Embers' if hot and j%4==1 else 'Ink',r*cos(a),r*sin(a),.1,.07,.07,.057)
 for j in range(5):
  a=j*tau/5
  disk('Basalt',(.484*cos(a),.484*sin(a),.099),(.049*sin(a),-.049*cos(a),.241),.072,9)
 done('Campfire_'+('Embers' if hot else 'Ash')+'_01',fire)
def canvas():
 for s in [-1,1]:
  disk('Elm',(0,s*1.654,0),(0,s*1.654,2.352),.056,13)
  for t in [-1,1]:
   line('Pine',(s*1.77,t*1.865,0),(s*1.802,t*1.881,.256),.046,9)
   line('Twine',(s*1.802,t*1.881,.189),(0,t*1.654,2.24),.012)
 disk('Umber',(0,-1.815,2.172),(0,1.815,2.172),.063)
 for s in [-1,1]:
  def slope(u,v):
   a=(u+1)*.5
   return s*(1.412*a-.058*sin(a*pi)*(1-v*v)),1.623*v,2.219-2.161*a-.093*(1-v*v)+.031*a*sin(v*15)
  i=len(faces)
  surface(slope,19,43,'Tea')
  for f,k in zip(faces[i:],ids[i:]):face(f[::-1],k)
  for z in [-1,-.974,.973,1,0]:
   stroke('Hem',[slope(j/16-1,z) for j in range(33)],.018)
  for u in [-.996,.882,1]:stroke('Hem',[slope(u,j/24-1) for j in range(49)],.02)
  for v in [-1,1]:line('Twine',slope(1,v),(s*1.802,v*1.88,.17),.014)
canvas()
done('Tent_Ridge_01',shelter,[[s*1.131,0,.525,.633,3.221,1.05] for s in [-1,1]]+[[0,s*1.651,1.162,.117,.117,2.324] for s in [-1,1]])
def roll(k):
 disk(k,(-.369,0,.133),(.369,0,.133),.133,22)
 for x in [-.246,.239]:disk('Oxblood',(x-.026,0,.133),(x+.026,0,.133),.139)
 for s in [-1,1]:
  stroke('Hem',[(s*.37,.009*a*cos(a),.133+.009*a*sin(a)) for a in (i*.216 for i in range(69))],.005)
roll('Sage')
done('Bedroll_Packed_01',shelter)
roll('Wine')
solid([[(x*.384,y,.067+.056*cos(a)+.008*sin(y*13)+.008*cos(x*8)) for a in [tau*i/36 for i in range(36)] for x in [copysign(abs(sin(a))**.35,sin(a))]] for y in [j*.069 for j in range(28)]],'Sage')
for s in [-1,1]:stroke('Hem',[(s*.34,j*.069,.115+.009*sin(j*.069*13)) for j in range(28)],.008)
oval('Tea',0,1.614,.144,.364,.201,.077)
done('Bedroll_Open_01',shelter)
for i in range(8):
 a=tau*i/8
 line('Elm',(.33*cos(a),.33*sin(a),0),(.295*cos(a),.295*sin(a),1.01),.023)
for z in [.056,.957]:circle('Umber',0,0,z,.312,.023)
for j in range(18):
 a=j*.391;b1=a+(-1)**j*.697
 stroke('Twine',[(.313*cos(a),.313*sin(a),.958),(.314*cos(b1),.314*sin(b1),.054)],.01)
turned('Oxblood',0,0,0,[(.048,.302),(.536,.263),(.984,.289)],18)
disk('Tea',(0,0,.954),(0,0,1.007),.304,24)
done('Drum_March_01',shelter)
