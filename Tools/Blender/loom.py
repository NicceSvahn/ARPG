"""Loom patterns and pigment panels. Generate albedo and tangent-space textures in Blender."""
common=Path(__file__).with_name('pattern_common.py')
exec(compile(common.read_text(encoding="utf-8-sig"),str(common),'exec'))
def rug(key,inks,shape):
 a,c,d,e,g=inks
 img[:]=color(a)
 x=abs(2*X-1);y=abs(2*Y-1)
 u=x if shape!=2 else np.hypot(x,y)
 v=y if shape!=2 else u
 B=np.maximum(u,v)
 for r,t,k in [(.978,.017,e),(.939,.023,d),(.851,.128,c),(.777,.029,d),(.736,.014,g),(.702,.017,e)]:
  paint(abs(B-r)<t*.5,k)
 def saw(z):return abs(2*(z%1)-1)
 if shape==2:
  p=saw(np.arctan2(Y-.5,X-.5)*16/pi)
 else:p=saw(np.where(x>y,y*12,x*8))
 paint((p+abs(B-.849)*14)<.89,e)
 paint((p+abs(B-.849)*14)<.42,g)
 if shape==1:
  y=saw(3*Y+.5)
 if shape==2:
  theta=np.arctan2(Y-.5,X-.5)
  f=B+.114*np.cos(8*theta)
  for r,k in [(.544,d),(.51,e),(.448,c),(.426,g),(.351,a)]:paint(f<r,k)
  paint(B<.234,d);paint(B<.206,c)
  paint(abs(B-.164)<.008,e)
 else:
  radius=np.maximum(x,y)+.48*np.minimum(x,y)
  for r,k in [(.662,c),(.637,e),(.588,d),(.532,g),(.493,a),(.433,c),(.388,d),(.322,e),(.281,g),(.231,a)]:
   paint((radius<r)&(B<.69),k)
  for r in [.336,.514]:
   paint((abs(x+y-r)<.014)&(B<.64),e)
  paint((abs(x-.531)+abs(y-.524)<.098)&(B<.7),d)
  paint((abs(x-.531)+abs(y-.524)<.063)&(B<.7),c)
 paint((x+y<.134)&(B<.7),e)
 ridge=img.mean(axis=2)
 savepattern(key,img*(.92+wash+fiber*.092+.046*np.sin(tau*Y*193))[:,:,None],fiber*.17+ridge*.323+wash)
rug('LoomMadder',['672f29','302927','a57142','d4b37a','263f43'],0)
rug('LoomReed',['3f5145','262e30','af874a','dfc395','77352a'],1)
rug('LoomLake',['253848','17252c','b79257','c5b88a','576e70'],2)
rug('LoomIndigo',['2a3e48','181d28','747f7c','c5b995','903d2a'],0)
def landscape(key,night,castle):
 # Pigment silhouettes, distant ridges, lakes and wind-cut reflections.
 l=field(7,4);j=field(23,9);bark=field(47,331)
 u=X+.0016*bark+.0012*field(41,81)
 v=Y+.004*bark+.006*field(31,143)
 dusk,sky,lit,peaks,woods,near,ink=(['947260','23344b','f2ce86','545366','27394b','1a2e33','141f2b'] if night else ['ebc380','576e79','fff4ce','8c867c','50626a','284244','172d36'])
 img[:]=color(dusk)
 paint(np.clip((v-.43)*1.69+.077*l+.064*j,0,1),sky)
 sx=.31 if castle else .649
 q=np.hypot((u-sx)*1.55,v-.693)
 paint(.42*np.exp(-q*6),lit);paint(q<.069,lit)
 for n,k in enumerate([peaks,woods,near]):
  ridge=.491-.066*n+abs(.48-u)*(.438-.037*n)+.05*np.sin(10*u+n*3)+.023*np.cos(23*u)+l*.052+j*.036
  if not n:paint(v<ridge+.037,lit)
  paint(v<ridge,k)
 lake=.396-.033*l+.017*j
 paint(v<lake,sky)
 paint(np.clip((.46-v)*1.94,0,.79)*(v<lake),near)
 paint((v<lake)&(abs(u-sx)<.051+.068*bark)&(bark>.24),dusk)
 def poly(points,k):
  inside=np.zeros_like(X,dtype=bool)
  for t,(x,y) in enumerate(points):
   a,p=points[t-1]
   if p!=y:inside^=((v>p)!=(v>y))&(u<(x-a)*(v-p)/(y-p)+a)
  paint(inside,k)
 if castle:
  poly([(.423,.337),(.539,.438),(.682,.438),(.893,.351),(.746,.322),(.513,.323)],ink)
  for x,h,w in [(.551,.519,.096),(.636,.597,.063),(.702,.536,.071),(.748,.476,.066)]:
   paint((abs(u-x)<w/2)&(v>.372)&(v<h),ink)
   poly([(x-w*.68,h),(x,h+w*1.53),(x+w*.68,h)],ink)
   for t in range(2):paint((abs(u-x+.014-.029*t)<.005)&(v>h-.052)&(v<h-.026),lit)
 else:
  for x,y,z in [(.369,.277,.133),(.654,.336,.076)]:
   poly([(x-z*.69,y),(x+z*.66,y),(x+z*.421,y-z*.194),(x-.361*z,y-z*.194)],ink)
   poly([(x,y+.018),(x,y+z),(x+.476*z,y+.048)],dusk)
   paint((abs(u-x)<.003)&(v>y)&(v<y+z*1.09),ink)
 paint(v<.103+.139*np.abs(u-.518)+l*.043+j*.031,ink)
 for n in range(19):
  x=rand(.013,.263) if n%2 else rand(.809,.991)
  y=rand(.059,.153);h=rand(.243,.713)
  t=(v-y)/h
  w=(1-t)*h*(.089+.053*np.sin(41*t)+.028*bark)
  paint((t>0)&(t<1)&(abs(u-x)<w),ink)
 for n in range(6):
  x=rand(.35,.746);y=rand(.751,.881);w=rand(.011,.026)
  poly([(x-w,y),(x,y-.006),(x+w,y+.011),(x,y-.016)],ink)
 patina=.89+wash+.063*bark-.44*((X-.5)**2+(Y-.5)**2)
 savepattern(key,img*patina[:,:,None],bark*.122+wash+.096*fiber)
landscape('PanelWatch',True,True)
landscape('PanelFerry',False,False)
