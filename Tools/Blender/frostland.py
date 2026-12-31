support=part.with_name('northern.py')
exec(compile(support.read_text(encoding="utf-8-sig"),str(support),'exec'))
N=1024
Y,X=np.mgrid[0:N,0:N].astype('f')/N
rng=np.random.default_rng(59)
def field(n,m):
 a=rng.uniform(-1,1,(n,m))
 u,v=X*n,Y*m
 i=u.astype(int);j=v.astype(int)
 u-=i;v-=j
 u*=u*(3-2*u);v*=v*(3-2*v)
 return ((1-u)*((1-v)*a[i,j]+v*a[i,(j+1)%m])+u*((1-v)*a[(i+1)%n,j]+v*a[(i+1)%n,(j+1)%m])).astype('f')
def color(code):return np.array(list(bytes.fromhex(code)),dtype='f')/255.
def paint(m,c):
 if isinstance(m,np.ndarray) and m.dtype==bool:img[m]=color(c)
 else:img[:]+=m[:,:,None]*(color(c)-img)
def savepattern(key,base,height):
 dx=(np.roll(height,1,1)-np.roll(height,-1,1))*.51
 dy=(np.roll(height,-1,0)-np.roll(height,1,0))*.51
 z=1/np.sqrt(1+dx*dx+dy*dy)
 for n,data in [('',base),('_Normal',np.dstack((.5+.5*dx*z,.5+.5*dy*z,.5+.5*z)))]:
  name='T_'+key+n
  im=b.data.images.new(name,N,N,alpha=False,float_buffer=True)
  im.colorspace_settings.name='Non-Color'
  im.pixels.foreach_set(np.dstack((np.clip(data,0,1),np.ones_like(X))).astype('f').ravel())
  im.file_format='PNG';im.filepath_raw=str(out/(name+'.png'));im.save()
 mat=b.data.materials.new(key);mat.use_nodes=True
 node=mat.node_tree.nodes.new('ShaderNodeTexImage')
 node.image=b.data.images.load(str(out/('T_'+key+'.png')))
 bs=mat.node_tree.nodes.get('Principled BSDF')
 bs.inputs['Roughness'].default_value=.84
 mat.node_tree.links.new(node.outputs['Color'],bs.inputs['Base Color'])
 mats[key]=mat;palette[key]=palette['Wine']
img=np.zeros((N,N,3),dtype='f')
wash=field(8,9)*.061+field(38,51)*.034+field(341,192)*.067
fiber=np.sin(tau*X*237)*np.cos(tau*Y*221)
ground='Architecture/Floors'
def noise(x,y,n,m):
 a=rng.uniform(-1,1,(n,m))
 u,v=(x%1)*n,(y%1)*m
 i,j=np.floor(u).astype(int),np.floor(v).astype(int)
 u-=i;v-=j
 u*=u*(3-2*u);v*=v*(3-2*v)
 return ((1-u)*((1-v)*a[i%n,j%m]+v*a[i%n,(j+1)%m])+u*((1-v)*a[(i+1)%n,j%m]+v*a[(i+1)%n,(j+1)%m])).astype('f')
def mix(a,c,f):
 f=np.clip(f,0,1)[:,:,None]
 return a*(1-f)+c*f
def icecracks():
 # Periodic distance to the edges of neighboring ice plates
 p=X*6+field(7,7)*.14+field(67,63)*.024
 q=Y*6+field(7,7)*.14+field(67,63)*.024
 U=np.floor(p).astype(int);W=np.floor(q).astype(int)
 sites=rng.uniform(.09,.91,(6,6,2))
 d1=np.full_like(X,12.);d2=d1.copy()
 for x in [-1,0,1]:
  for y in [-1,0,1]:
   j=sites[(U+x)%6,(W+y)%6]
   d=np.hypot((U+x+j[:,:,0])-p,(W+y+j[:,:,1])-q)
   d2=np.minimum(np.maximum(d1,d),d2);d1=np.minimum(d1,d)
 return np.exp(-83*(d2-d1))
def groundtile(k,base,h):
 savepattern(k,base,h)
 flat_uv[k]=(0,4.,4.,False)
 # Perfectly flush walkable plane. Pivot is the top centre.
 box('Basalt',0,0,-.071,4,4,.132,.007)
 solid([[(-2,-2,t),(2,-2,t),(2,2,t),(-2,2,t)] for t in [-.027,0]],k)
 export_model(k+'_400_01',ground,[[0,0,-.066,4,4,.132]],False)
 ledger['SM_'+k+'_400_01']['top_pivot']=True
a=field(6,5);broad=field(4,4)
f=field(192,127);grain=field(537,529)
coarse=field(31,39)+.32*field(93,87)
dr=Y+.084*broad+.027*field(13,11)
wind=noise(X,dr,7,44)
shade=.081*a+.041*wind+.032*coarse+.041*grain
h=1.84*broad+.69*a+.22*wind+.14*coarse+.076*grain
snow=color('cad5db')*(1+shade)[:,:,None]
groundtile('SnowDune',snow,h)
soil=color('594739')*(1+a*.191+f*.23+grain*.19+coarse*.167)[:,:,None]
def crust(factor):
 q=factor+.083*f+.049*grain
 c=mix(soil,color('707684'),(q+.089)*6.32)
 c=mix(c,snow,q*5.61)
 return c,h*.65+np.clip(q*5.18,0,1)*1.03+.126*f+.117*grain
c,H=crust(.082+a*.32+broad*.495+coarse*.19)
groundtile('SnowThaw',c,H)
c,H=crust((abs(X-.5)-.168)*2.12+.071*a+.063*coarse+.041*broad)
dist=abs(abs(X-.5+.013*field(1,4)+.003*coarse)-.161)
ruts=np.exp(-(dist/.021)**2)
c=mix(c,color('352e2a')*(1+grain*.164)[:,:,None],ruts)
groundtile('SnowWagon',c,H-1.715*ruts)
crack=icecracks()
ice=color('567381')*(1+.147*coarse+.073*f+.169*wind+.028*grain+.233*a)[:,:,None]
ice=mix(ice,color('c1e0e9'),crack*.96)
mask=np.clip((.47+broad*.718+a*.66+coarse*.21)*1.391,0,1)
groundtile('SnowIce',mix(ice,snow,mask),h*mask*.814+mask*.492-.248*crack)
c,H=crust(.373+a*.24+broad*.341+.146*coarse)
def needle(x,y,l,t,k):
 # Local wrapped stamps avoid a line at the edges of adjacent tiles.
 r=int(l*1.17)+3
 xx,yy=int(N*x),int(N*y)
 j,i=np.mgrid[-r:r+1,-r:r+1]
 d=abs(i*sin(t)-j*cos(t))+.071*abs(i*cos(t)+j*sin(t))
 alpha=np.clip(1.63-d,0,1)
 idx=((j+yy)%N,(i+xx)%N)
 c[idx]=c[idx]*(1-alpha[:,:,None])+alpha[:,:,None]*color(k)
 H[idx]+=.21*alpha
for j in range(132):
 x=rand(0,1);y=rand(0,1)
 for i in range(R.randint(4,21)):
  needle(x+rand(-.031,.032),y+rand(-.031,.031),rand(4,11),rand(0,tau),R.choice(['534733','706444','414839','392e28','836242']))
groundtile('SnowNeedles',c,H)
c,H=crust(.026+a*.429+broad*.345+.088*coarse)
stone=color('53545b')*(1+coarse*.091+grain*.112)[:,:,None]
q=abs((X*7+.5*(Y*10).astype(int))%1-.5)*2
v=abs((Y*10)%1-.5)*2
pave=np.clip((.977-np.maximum(q,v)+f*.029+coarse*.031)*16,0,1)
cover=np.clip(.544+broad*.934+.38*a+coarse*.168,0,1)
groundtile('SnowCauseway',mix(mix(soil,stone,pave),snow,cover),pave*(1-cover)*.691+cover+h*.597)
