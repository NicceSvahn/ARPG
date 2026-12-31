woodland=['BogOak','BogOak','PineGrey','Bark','Umber']
stones=['Slate','Rock','Silverstone','Granite','Slate','Basalt']
for key,ref,c in [('Snow','Ash','e1edf6'),('Ice','Silverstone','99bfce'),('BogOak','Elm','584338'),('PineGrey','Elm','796451'),('Break','Elm','b38b62')]:
 tint(key,ref,c)
# Clip buried drift skirts to the contact plane, retaining a shallow bedding layer.
export_model=done
def done(*args,**kwargs):
 global verts
 verts=[(x,y,.003*z if z<0 else z) for x,y,z in verts]
 export_model(*args,**kwargs)
def cap(x,y,z,w,d,h,angle=0,sharp=.58):
 # Drift with a compressed blue shadow under its lip and a windward bulge.
 seed=rand(0,6.28)
 N=32 if w>.52 else 20
 def step(t):return copysign(abs(t)**sharp,t)
 def ringrow(r,q):
  row=[]
  for j in range(N):
   a=tau*j/N
   k=1+.057*cos(5*a+seed)+.036*sin(9*a+seed)
   X=w*(step(cos(a))*r*k+.061*q)
   Y=d*(step(sin(a))*r*k+.169*q)
   Z=h*(q+.085*cos(3*a+seed)*r+.063*sin(a*7-seed)*r+.135*sin(a)*r)
   row.append((x+X*cos(angle)-Y*sin(angle),y+X*sin(angle)+Y*cos(angle),z+Z))
  return row
 solid([ringrow(r,q) for r,q in [(.75,-.175),(.97,.071),(1,.286),(.88,.604),(.621,.821),(.254,.978),(.069,1)]],'Snow')
def icicles(x,y,z,w,n=5):
 for j in range(n):
  X=x+w*rand(-.5,.5);Y=y+rand(-.009,.009);h=rand(.062,.291);r=rand(.012,.036)
  tube('Ice',[(X,Y,z,r),(X+.007,Y,z-h*.21,r*.693),(X+.009,Y+.003,z-h,.001)],7)
def stone(x,y,z,w,d,h,top=True,k=None):
 # Separate broken corners with continuous vertical fracture planes.
 A=w/2;B=d/2;t=min(.079,w*.141,h*.177,d*.151)
 a,c,f,g=[rand(.61,1.87)*t for _ in range(4)]
 path=[(-A,-B+a),(-A+a,-B),(.18*A,-B-.016),(A-c,-B),(A,-B+c),(A,B-f),(A-f,B),(-A+g,B),(-A,B-g)]
 def layer(v,q):
  return [(x+X*(1-q*t/A)+rand(-.012,.011),y+Y*(1-q*t/B)+rand(-.013,.014),z+v+rand(-.014,.016)) for X,Y in path]
 solid([layer(0,.71),layer(t,.047),layer(h-t,.037),layer(h,.987)],k or R.choice(stones))
 if top:
  cap(x,y,z+h-.042,w*rand(.493,.59),d*.557,rand(.103,.203),sharp=.424)
  if R.random()<.297:icicles(x,y-B,z+h+.014,w*.61,3)
 if R.random()<.49:
  X=x+rand(-.225,.206)*w
  tube('Basalt',[(X,y-B,z+h-.023,.014),(X+.04,y-B-.01,z+h*.66,.011),(X-.034,y-B-.01,z+h*.5,.006),(X-.076,y-B,z+.021,.001)],5)
def drift(x,y,L,D,h):
 cap(x,y,.002,L,D,h)
 for j in range(6):
  a=j*2.39;r=rand(.61,.871)
  cap(x+L*r*cos(a),y+D*r*sin(a),.006,L*rand(.129,.324),D*rand(.216,.414),h*rand(.25,.68))
def shards(x,y,n,r):
 for j in range(n):
  a=j*2.39;rad=r*sqrt(R.random());w=rand(.051,.192)
  X=x+rad*cos(a);Y=y+rad*.66*sin(a)
  lump(R.choice(stones),X,Y,w*.423,w,w*.712,w*.568)
  if j%3:cap(X,Y,w*.786,w*.833,w*.611,w*.372)
def timber(p,q,r,broken=False,snow=False,k=None):
 # Individual shaft fibres continue into the ragged end.
 a=V(p);v=V(q)-a;L=v.length
 rot=v.to_track_quat('Z','Y')
 k=k or R.choice(woodland)
 def world(x,y,z):return tuple(a+rot@V((x,y,z)))
 points=[]
 for j in range(24):
  t=j*tau/24
  def edge(f):return copysign(abs(f)**.32,f)*r
  points.append((edge(cos(t))+rand(-.004,.004),edge(sin(t))+rand(-.003,.003),rand(.02,.237) if broken else rand(0,.012)))
 solid([[world(X*m,Y*m,z-j*min(L*.68,loss)) for X,Y,loss in points] for m,z,j in [(.91,0,0),(1,.017,0),(.975,L*.46,0),(.963,L,1)]],k)
 if broken:
  for i in range(9):
   X=rand(-.71,.71)*r;Y=rand(-.71,.71)*r
   tube(R.choice(['Break','PineGrey',k]),[(*world(X,Y,L*.67),r*.263),(*world(X,Y,L-.057),r*.184),(*world(X*1.38,Y*1.4,L+rand(.016,min(.183,r*1.584))),.001)],4)
 if snow:
  n=max(1,int(L/.49))
  for j in range(n):
   t=(j+.5)/n
   if broken and j==n-1:continue
   X,Y,Z=a+v*t
   cap(X,Y,Z+r*.721,L/n*.629,r*1.14,rand(.066,.126),atan2(v.y,v.x),.497)

for key,(ref,c) in json.loads(support.with_name('northern.json').read_text(encoding='utf-8-sig')).items():tint(key,ref,c)

def wrap(x,y,z,r,n=5):
 for i in range(n):
  circle('Twine',x,y,z+.013*i,r,.009,14)
def peg(x,y,z,r=.018):
 disk('Iron',(x,y,z),(x,y-.024,z),r,8)
