"""Snap 400/200/100 cm, 400 high, 64 deep. Masonry may be viewed from both sides."""
walls='Architecture/Walls'
pillars='Architecture/Pillars'
floor='Architecture/Floors'
rubble='Debris/Stone'
def rock():
 return R.choice(['Rock','Slate','Rock','Granite','Basalt','Granite','Rock'])
def block(x,y,z,w,d,h,k=None,wear=1):
 t=min(.038,h*.16,d*.153,w*.078)
 c=[rand(.64,2.1)*t for i in range(4)]
 A=w*.5;B=d*.5
 contour=[(-A,-B+c[0]),(-A+c[0],-B),(A-c[1],-B),(A,-B+c[1]),(A,B-c[2]),(A-c[2],B),(-A+c[3],B),(-A,B-c[3])]
 pts=[]
 for i,(u,v) in enumerate(contour):
  U,W=contour[(i+1)%8]
  steps=ceil(hypot(U-u,W-v)/.122)
  for j in range(steps):
   pts.append((u+(U-u)*j/steps,v+(W-v)*j/steps,rand(.63,1.4)*t))
 def row(offset,Z):
  return [(x+u*(1-delta*offset/A)+rand(-.004,.004),y+v*(1-delta*offset/B)+rand(-.006,.006),z+Z+rand(-.007,.007)) for u,v,delta in pts]
 solid([row(wear,0),row(.061,t*1.14),row(.042,h-t*1.18),row(wear,h)],k or rock())
 # Recessed seams and spalled leading corners.
 if R.random()<.28*wear:
  a=rand(-.66,.56)*A
  tube('Basalt',[(x+a,y-B,z+h-.012,.009),(x+a+.021,y-B,z+h*.724,.008),(x+a-.027,y-B,z+h*.512,.006),(x+a+.031,y-B,z+h*.259,.0008)],5)
def course(x,w,z,h,d,n,k=None):
 left=x-w/2
 for j in range(n):
  right=x-w/2+(j+1)*w/n+(rand(-.201,.201)*w/n if j<n-1 else 0)
  block((left+right)*.5,0,z,right-left-.008,d+rand(-.031,.023),h-.006,k)
  left=right
def wall(x,w):
 box('Basalt',x,0,1.995,w-.058,.48,3.966)
 for i in range(10):
  course(x,w,i*.4,.4,.596 if 0<i<9 else .728,max(1,round(w/.761)+i%2),None if i not in (0,9) else 'Slate')
 for z in [.41,3.55]:course(x,w,z,.106,.689,max(1,round(w/1.056)),'Granite')
for w in [1,2,4]:
 wall(0,w)
 done('Wall_Ashlar_'+str(w*100)+'_01',walls,[[0,0,2,w,.65,4]])
def arch(r,h,n,d=0):
 for j in range(n):
  mid=pi*(j+.5)/n;top=j==n//2
  R1=r+(.483 if top else .345)
  D=.456 if top else .355
  def layer(y,b):
   step=pi*.5/n-.002-b/(r+.16)
   return [(k*cos(mid+t),y,h+k*sin(mid+t)) for k,t in [(r+b,step),(r+b,0),(r+b,-step),(R1-b,-step),(R1-b,0),(R1-b,step)]]
  solid([layer(-D,.032),layer(-D+.038,0),layer(D-.038,0),layer(D,.031)],'Granite' if top else rock())
  if not d:
   for s in [-1,1]:
    a=mid-pi*.42/n;b=mid+pi*.42/n
    stroke('Slate',[((r+.096)*cos(t),s*D,h+(r+.096)*sin(t)) for t in (a,mid,b)],.028,9)
 for s in [-1,1]:
  for j in range(6):block(s*(r+.18),0,h*j/6,.366,.726,h/6)
  block(s*(r+.209),0,h-.172,.427,.864,.17,'Granite')
  block(s*(r+.213),0,.014,.438,.887,.214,'Slate')
def passage(fill):
 arch(1.195,2.196,15)
 for s in [-1,1]:
  if fill:
   for j in range(10):
    z=j*.4
    x=sqrt(max(0,1.52**2-max(0,z-2.191)**2))
    w=max(.417,2-x)
    course(s*(2-w*.5),w,z,.4,.594,max(1,round(w/.57)))
   # Dark spandrel behind the voussoirs
   solid([[(s*x,y,z) for x,z in [(1.48,2.116),(1.975,2.116),(1.975,3.94),(0,3.94)]+[(1.461*cos(t*pi/32),2.186+1.461*sin(t*pi/32)) for t in range(16,-1,-1)]] for y in [-.241,.241]],'Basalt')
 for s in [-1,1]:
  hoop('Bronze',0,s*.457,3.598,.104,.014)
  box('Bronze',0,s*.459,3.595,.04,.034,.337)
  disk('Verdigris',(0,s*.462,3.598),(0,s*.481,3.598),.046,8)
for filled in [0,1]:
 passage(filled)
 done(('Wall_Portal_400' if filled else 'Arch_Vault_320')+'_01',walls,[[s*(1.59 if filled else 1.386),0,1.102,.822 if filled else .392,.74,2.204] for s in [-1,1]]+[[0,0,3.681,3.975 if filled else 1.666,.651,.58]]+[[s*(1.45 if filled else 1.24),0,2.791,1.057 if filled else .61,.65,1.171] for s in [-1,1]])
for w in [2,4]:
 for j in range(2):course(0,w,j*.339,.339,.529,round(w/.68)+j)
 course(0,w,.678,.161,.638,round(w/.79),'Granite')
 done('Parapet_Ashlar_'+str(w*100)+'_01',walls,'box')
for j in range(8):
 t=j*.378
 m=6-int(j*.69)
 course(-2+m*.31,m*.62,t,.378,.66,m)
for j in range(29):lump(rock(),rand(.357,1.997),rand(-.652,.624),.082,rand(.068,.211),rand(.056,.179),rand(.042,.194))
done('Wall_Collapsed_400_01',walls,[[-.16,0,.291,3.68,.64,.582],[-.784,0,1.073,2.43,.64,.965],[-1.385,0,2.046,1.221,.64,.976]])
def pier(broken):
 for z,w,h,k in [(0,1.327,.197,'Basalt'),(.186,1.191,.185,'Rock'),(.351,1.062,.116,'Slate')]:
  block(0,0,z,w,w,h,k)
 for j in range(4 if broken else 8):
  turned(rock(),0,0,.465+j*.378,[(0,.433),(.036,.466),(.31,.459),(.365,.429)],16)
 for j in range(8):
  a=(j+.5)*pi/4
  x=.411*cos(a);y=.411*sin(a)
  h=rand(.981,1.741) if broken else 2.946
  turned('Granite' if j%2 else 'Slate',x,y,.461,[(0,.145),(.086,.145),(.13,.109),(.185,.106),(.2,.129),(.224,.125),(.267,.091),(h-.124,.088),(h,.129)],12)
  for z in [.632,.756]:circle('Basalt',x,y,z,.114,.016,12)
 if not broken:
  for z,w,h,k in [(3.413,1.066,.197,'Basalt'),(3.606,1.226,.229,'Rock'),(3.805,1.391,.19,'Slate')]:block(0,0,z,w,w,h,k)
  for j in range(4):
   i=len(verts)
   for s in [-1,1]:
    arc('Granite',(s*.151,-.513,3.211),.151,.179,.037)
    tube('Rock',[(s*.344,-.421,2.906,.013),(s*.261,-.477,3.134,.061),(s*.362,-.526,3.421,.081)])
   hoop('Bronze',0,-.522,3.306,.083,.012)
   relocate(i,rz=j*pi/2)
 else:
  for j in range(16):lump(rock(),rand(-.239,.24),rand(-.212,.211),1.955,.122,.129,rand(.047,.154))
for b1 in [False,True]:
 pier(b1)
 done('Pillar_Fluted_'+('Ruin' if b1 else '400')+'_01',pillars,'round')
for j in range(3):
 n=[6,19,46][j]
 for i in range(n):
  t=i*2.39;r=(1-i/n)**.76*(.246+.185*j)
  w=rand(.072,.234)*(1+j*.21)
  lump(rock(),r*cos(t),r*sin(t)*.67,.59*w+.012*i,w,w*.721,w*.686)
 if j:lump('Slate',0,0,.148*j,.33*j,.213*j,.181*j)
 done('Rubble_'+['Edge','Heap','CaveIn'][j]+'_01',rubble,'round' if j==2 else '')
for w in [2,4]:
 for j in range(round(w/.5)):
  i=len(verts);course(0,w,0,.188,.488,round(w/.792)+j%2)
  relocate(i,(0,(j+.5)*.5-w/2,0))
 box('Basalt',0,0,.066,w-.017,w-.017,.116)
 done('Paving_Ashlar_'+str(w*100)+'_01',floor,[[0,0,.092,w,w,.184]])
for j in range(8):
 i=len(verts);course(0,4,.162*j,.162,.369,5+j%2)
 relocate(i,(0,(j-3.5)*.361,0))
 for s in [-1,1]:block(s*1.855,(j-3.5)*.361,0,.359,.358,.162*(j+1)+.247,'Basalt')
 box('Slate',0,(j-3.5)*.361,.081*(j+1),3.657,.359,.152*(j+1))
done('Stairs_Catacomb_400_01','Architecture/Stairs',[[0,(i-3.5)*.361,.081*(i+1),4,.36,.162*(i+1)] for i in range(8)]+[[s*1.86,0,.775,.34,2.9,1.55] for s in [-1,1]])
