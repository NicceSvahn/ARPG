"""Snap 400/200/100 cm, base pivot. Two-storey frame height 320 per course."""
walls='Architecture/Walls'
awn='Architecture/Trim'
doors='Architecture/Doors'
roofs='Architecture/Roofs'
win='Architecture/Windows'
stone=['Ash','Rock','Granite','Slate']
def panel(w,diagonal,window=False):
 box('Plaster',0,0,1.63,w-.045,.201,3.012)
 for i in range(3):
  n=round(w/.44)
  x=-w/2
  for j in range(n):
   u=(j+1)*w/n-w/2+(rand(-.116,.116) if j+1<n else 0)
   box(R.choice(stone),(x+u)/2,0,.115+i*.228,u-x-.007,rand(.335,.389),.228,.026)
   x=u
 for s in [-1,1]:
  x=s*(w/2-.09)
  box('Umber',x,0,1.93,.178,.296,2.52)
  box('Iron',x,0,.91,.182,.308,.085)
  for z in [.915,2.44,2.88]:rivets(x,-.151,z,1,1)
  if diagonal:
   beam('Elm',(s*(w*.5-.161),0,.821),(s*(w*.5-.675),0,1.647),.248,.119)
   beam('Chestnut',(s*(w*.5-.161),0,2.414),(s*(w*.5-.638),0,3.109),.248,.127)
 for z in [.749,2.441,3.11]:
  box('Elm',0,0,z,w,.263,.165)
  for j in range(ceil(w*2)):
   if z!=.749:box('Chestnut',(j+.5)*w/ceil(w*2)-w/2,0,2.771,.061,.225,.562)
 for j in range(1,round(w)):box('Chestnut',j-w/2,0,1.576,.103,.228,1.628)
def sash(x,y,z,glow):
 box('Umber',x,y,z,1.313,.133,1.502)
 box('Embers' if glow else 'Verdigris',x,y-.068,z,1.134,.028,1.327)
 for s in [-1,1]:
  for j in range(-4,5):
   a=max(-.56,-.661-j*.247);d=min(.56,.661-j*.247)
   if a<d:line('Iron',(x+a,y-.084,z+s*(a+j*.247)),(x+d,y-.084,z+s*(d+j*.247)),.013)
  box('Chestnut',x+s*.61,y-.068,z,.105,.107,1.474)
  box('Elm',x,y-.103,z+s*.716,1.492,.238,.126)
 box('Umber',x,y-.091,z,.064,.08,1.33)
 box('Chestnut',x,y-.091,z,1.17,.084,.067)
def shutter(x,y,z):
 for j in range(5):box(wood[j%4],x+(j-2)*.108,y,z,.105,.07,1.299,.011)
 for s in [-1,1]:
  box('Umber',x,y-.049,z+s*.44,.537,.052,.109)
  box('Iron',x,y-.083,z+s*.44,.565,.025,.048)
  rivets(x-.176,y-.098,z+s*.44,3,.18,'Bronze')
 beam('Elm',(x-.227,y-.05,z-.39),(x+.227,y-.05,z+.39),.082,.041)
for w in [1,2,4]:
 panel(w,w>1)
 done('Wall_Timber_'+str(w*100)+'_01',walls,'box')
for lit in [0,1]:
 sash(0,0,0,lit)
 done('Window_Lattice_'+('Warm' if lit else 'Dark')+'_01',win)
shutter(0,0,0)
done('Shutter_Oak_01',win)
panel(4,False)
sash(0,-.183,1.595,True)
for s in [-1,1]:shutter(s*.972,-.186,1.595)
done('Wall_Lattice_400_01',walls,[[0,0,1.6,4,.34,3.2]])
# Open central 160 cm, 247 cm clear height, supplied with three convex UCX colliders.
for s in [-1,1]:
 i=len(verts);panel(1.2,False);relocate(i,(s*1.4,0,0))
 box('Umber',s*.909,0,1.605,.216,.433,3.19)
 for z in [.29,2.294,2.798]:box('Iron',s*.909,0,z,.225,.457,.089)
 for j in range(3):rivets(.911*s,-.23,[.29,2.294,2.798][j],1,1,'Bronze')
box('Plaster',0,0,2.823,1.671,.243,.687)
for z in [2.568,3.11]:box('Elm',0,0,z,2.25,.362,.18)
for j in range(-3,4):box('Chestnut',j*.226,0,2.84,.086,.291,.436)
done('Wall_Passage_400_01',walls,[[s*1.4,0,1.6,1.2,.381,3.2] for s in [-1,1]]+[[0,0,2.839,1.587,.319,.718]])
for j in range(11):box(wood[j%3],(j-5)*.144,0,1.231,.142,.094,2.462,.011)
for z in [.28,1.233,2.23]:
 box('Umber',0,.072,z,1.549,.071,.156)
 box('Iron',-.196,-.066,z,1.154,.047,.107)
 rivets(-.671,-.091,z,5,.219,'Bronze')
 for s in [-1,1]:arc('Iron',(.417,-.071,z+.087*s),.114,.091,.022,'xz',s*1.5*pi,-s*pi/2)
box('Iron',.602,-.061,1.179,.191,.054,.279)
hoop('Bronze',.599,-.145,1.123,.097,.016)
disk('Bronze',(.6,-.076,1.214),(.6,-.16,1.214),.033)
done('Door_Ironbound_160_01',doors,'box')
for z in [.075,3.098]:
 box('Elm',0,0,z,.302,.302,.15)
box('Umber',0,0,1.6,.234,.234,3.2)
for z in [.28,.38,2.977,2.854]:
 box('Iron',0,0,z,.258,.258,.079)
 rivets(-.06,-.13,z,2,.119,'Bronze')
for s in [-1,1]:
 beam('Chestnut',(0,0,2.358),(s*.705,0,3.117),.185,.163)
box('Elm',0,0,3.112,1.643,.221,.173)
done('Post_Braced_320_01','Architecture/Beams',[[0,0,1.6,.269,.269,3.2]])
def gable():
 solid([[(-2,y,0),(2,y,0),(0,y,1.604)] for y in [-.081,.081]],'Plaster')
 box('Elm',0,0,.093,4,.22,.186)
 for j in range(-4,5):
  h=1.61-.332*abs(j)
  box('Umber',.413*j,0,h*.5,.128,.218,h)
 for s in [-1,1]:
  beam('Chestnut',(s*1.941,0,.063),(0,0,1.613),.221,.157)
  beam('Elm',(s*.784,0,.163),(s*.051,0,1.032),.238,.099)
gable();done('Gable_Timber_400_01',roofs)
def rooftop(w,d,slope,n,m):
 for s in [-1,1]:
  angle=atan2(slope,w/2)
  i=len(verts)
  box('Umber',0,0,0,hypot(slope,w/2),d,.106)
  relocate(i,(s*w/4,0,slope/2+.065),ry=s*angle)
  for j in range(n):
   x=(j+.55)*w/(2*n)
   for l in range(m+(j%2)):
    a=max(-d/2,(l-(j%2)*.5)*d/m-d/2);b1=min(d/2,a+d/m if l or j%2==0 else a+.5*d/m)
    start=len(verts)
    box(R.choice(['Umber','Chestnut','Bark','Elm','Chestnut']),0,0,0,hypot(slope,w/2)/n+rand(.031,.083),b1-a-.004,.063,.012)
    relocate(start,(s*x,(a+b1)/2,slope-x*slope*2/w+rand(.164,.181)),ry=s*(angle+.119))
  for t in [-1,1]:beam('Chestnut',(s*w*.49,t*(d/2-.096),.015),(0,t*(d/2-.096),slope+.038),.193,.174)
  box('Umber',s*(w/2-.084),0,.029,.145,d,.147)
 box('Elm',0,0,slope+.226,.175,d,.157)
 for j in range(5):box('Iron',0,(j-2)*d*.23,slope+.229,.193,.068,.168)
rooftop(4.44,4,1.793,9,16)
done('Roof_Shingles_400_01',roofs)
rooftop(4.44,2,1.793,9,8)
done('Roof_Shingles_200_01',roofs)
for z in range(12):
 for i in range(2):
  j=len(verts)
  box(R.choice(stone),0,(i-.5)*.368,0,.738,.364,.194,.019)
  relocate(j,(0,0,.098+z*.195),rz=pi/2*(z%2))
for z in [1.971,2.336]:box('Rock',0,0,z,.878,.878,.136)
for s in [-1,1]:
 turned('Pot',.198*s,0,2.39,[(0,.174),(.052,.182),(.091,.141),(.346,.125),(.361,.154),(.427,.151),(.428,.102),(.021,.098)])
 disk('Ink',(.198*s,0,2.425),(.198*s,0,2.436),.114)
done('Chimney_Double_01',roofs,'box')
for j in range(14):
 x=(j-6.5)*.271
 box('Chestnut' if j%2 else 'Umber',x,0,0,.266,1.28,.071,.013)
for x in [-1.742,0,1.742]:
 beam('Elm',(x,.533,-.801),(x,-.561,-.061),.124)
 box('Elm',x,.535,-.431,.142,.144,.86)
 box('Chestnut',x,0,-.091,.141,1.23,.145)
relocate(0,rx=.352)
done('Awning_Shop_01',awn)
for w in [2,4]:
 for j in range(round(5*w)):
  x=(j+.5)*.2-w*.5
  box(wood[j%4],x,0,.144,.198,1.392,.069,.009)
  for s in [-1,1]:nail(x,s*.532,.178)
 for s in [-1,1]:box('Umber',0,s*.532,.056,w,.149,.112)
 done('Boardwalk_'+str(w*100)+'_01','Architecture/Floors','box')
for j in range(5):
 for i in range(4):
  box(R.choice(stone),(i-1.5)*.46,.304*(j-2),.081+.08*j,.456,.303,.16*(1+j),.017)
done('Steps_Stone_5Rise_01','Architecture/Stairs',[[0,.304*(i-2),.08*(i+1),1.84,.302,.16*(i+1)] for i in range(5)])
