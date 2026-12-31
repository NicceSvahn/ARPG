"""Author projector masks and a Blender contact sheet. No scene dependencies."""
import bpy as b, numpy as np, random as R
from math import *
from pathlib import Path
out=Path(__file__).resolve().parents[2]/'SourceArt/Environment/BattleMarks'
out.mkdir(exist_ok=True,parents=True)
N=1024
Y,X=np.mgrid[0:N,0:N].astype('f')/N
def field(k):
 a=rng.uniform(-1,1,(k+1,k+1))
 u,v=X*k,Y*k
 x,y=u.astype(int),v.astype(int)
 u-=x;v-=y
 u*=u*(3-2*u);v*=v*(3-2*v)
 return ((1-u)*((1-v)*a[y,x]+v*a[y+1,x])+u*((1-v)*a[y,x+1]+v*a[y+1,x+1])).astype('f')
def start(name):
 global mask,U,V,rng,title,grain
 title=name
 R.seed(name)
 rng=np.random.default_rng(R.getrandbits(32))
 mask=np.zeros_like(X)
 def warp():
  return sum(field(f)*amp for f,amp in [(6,.013),(17,.005),(38,.002),(110,.0011),(282,.0007)])
 U=X+warp();V=Y+warp()
 grain=field(8)*.055+field(49)*.051+field(320)*.052
def dab(x,y,a,d=None,t=0,power=1,soft=.19,shape=2):
 d=d or a
 c,s=cos(t),sin(t)
 w=abs(c*a)+abs(s*d)+.028;h=abs(s*a)+abs(c*d)+.028
 if x+w<0 or y+h<0:return
 idx=np.s_[max(0,int(N*(y-h))):int(N*(y+h)),max(0,int(N*(x-w))):int(N*(x+w))]
 u=U[idx]-x;v=V[idx]-y
 rr=abs((u*c+v*s)/a)**shape+abs((v*c-u*s)/d)**shape
 np.maximum(mask[idx],power*np.clip((1-rr)/soft,0,1),out=mask[idx])
def spray(x,y,a,d,n,rad=.012,stretch=1):
 for j in range(n):
  t=rand(0,tau);r=R.random()**.69
  s=.0018+rad*R.random()**3
  dab(x+r*a*cos(t),y+r*d*sin(t),s*stretch,s,atan2(d*sin(t),a*cos(t)),rand(.65,1))
def save(name,m):
 h,w=m.shape[:2];im=b.data.images.new(name,w,h,alpha=False,float_buffer=True)
 im.colorspace_settings.name='Non-Color'
 im.pixels.foreach_set(np.dstack((m,m,m,np.ones((h,w)))).astype('f').ravel())
 im.filepath_raw=str(out/(name+'.png') if name.startswith('T_') else out.parents[1]/'Previews'/('Marks_Sheet.png'))
 im.file_format='PNG';im.save();b.data.images.remove(im)
plates=[]
def finish():
 m=np.clip(mask*(.945+grain)*np.clip((.477-np.maximum(abs(X-.5),abs(Y-.5)))*48,0,1),0,1)
 assert m.max()>.6
 save('T_'+title+'_Mask_01',m)
 plates.append(m.reshape(256,4,256,4).mean((1,3)))
rand=R.uniform
start('Blood_Pool')
dab(.49,.54,.32,.244,-.34)
for j in range(75):
 a=rand(0,tau);r=rand(.63,1)
 dab(.48+.309*r*cos(a),.52+.208*r*sin(a),rand(.03,.121),rand(.017,.086),a+rand(-.8,.8))
spray(.49,.53,.46,.39,134,.021)
finish()
start('Blood_Arc')
for j in range(152):
 u=rand(-1,1)
 x=.48+.385*u;y=.63-.32*u*u+u*.107
 dab(x,y+R.gauss(0,.021),rand(.004,.06),rand(.001,.012),atan(.28-1.6*u))
 spray(x,y,.082,.165,3,.006,1.9)
finish()
start('Blood_Wall')
spray(.502,.682,.403,.229,365,.013,1.56)
for j in range(28):
 x=rand(.187,.812);y=rand(.56,.78);h=rand(.041,.51)*(.92-abs(x-.5))
 r=rand(.004,.014)
 dab(x,y,rand(.009,.038),rand(.009,.05))
 dab(x,y-h*.5,r,h*.61)
 dab(x,y-h*1.065,r*1.36,r*1.94)
finish()
start('Blood_Drag')
for j in range(175):
 x=R.choice([.355,.605])+R.gauss(0,.061);y=rand(.26,.7)
 dab(x,y,rand(.001,.016),rand(.065,.326),.05,rand(.32,.89),.8)
for j in range(33):dab(rand(.24,.74),rand(.71,.81),rand(.01,.058),rand(.03,.13),.2)
spray(.49,.525,.391,.46,132,.009,1.8)
finish()
start('Blood_Trail')
for j in range(21):
 y=rand(.096,.921);x=.47+.16*sin(8*y)+rand(-.106,.108)
 r=rand(.009,.036)
 dab(x,y,r,r*1.27)
 spray(x,y,.11,.08,9,.006)
finish()
start('Blood_Spray')
spray(.355,.394,.275,.267,350,.017,1.75)
for j in range(180):
 t=rand(.22,1.16);r=rand(.034,.65);s=rand(.002,.009)
 dab(.3+r*cos(t),.322+r*sin(t),s*(1+4*r),s,t)
finish()
for k in ['Blood','Mud']:
 start(k+'_Boots')
 for j in range(4):
  s=(-1)**j
  x=.5+.09*s;y=.144+.235*j;t=-s*.18
  def boot(u,v,w,h,p=.95):dab(x+u*cos(t)-v*sin(t),y+u*sin(t)+v*cos(t),w,h,t,p,.44,3)
  boot(0,-.071,.041,.032)
  boot(0,.045,.048,.067)
  for a in range(7):boot(rand(-.036,.036),rand(-.081,.095),.005,.014,1)
  spray(x,y,.102,.136,39,.006)
 mask*=np.clip(.77+field(75)*.59+field(249)*.36-.38*Y,0,1)
 finish()
start('Blood_Hand')
dab(.466,.392,.159,.178,.58,.97,.45)
for i,(x,y) in enumerate([(.201,.502),(.347,.807),(.493,.864),(.643,.805),(.756,.694)]):
 a=.369+.069*i;t=atan2(y-.464,x-a);d=hypot(y-.464,x-a)
 for u in [.33,.68,.94]:dab(a+(x-a)*u,.464+(y-.464)*u,d*.216+.009,.043-i*.002,t)
for i in range(28):dab(rand(.367,.576),.24,.006,rand(.065,.202),.06,rand(.42,.88))
mask*=np.clip(.86+field(84)*.34+field(197)*.26,0,1)
finish()
start('Soot_Blast')
dab(.5,.5,.386,.36,soft=1)
for j in range(94):
 a=rand(0,tau)
 dab(.5+.18*cos(a),.5+.18*sin(a),rand(.091,.29),rand(.005,.057),a,rand(.23,.89),1)
mask*=np.clip(.88+field(19)*.32+field(91)*.27,0,1)
finish()
start('Soot_Plume')
for j in range(86):
 y=rand(.133,.852)
 dab(.5+R.gauss(0,y*.106),y,.042+y*.098,rand(.1,.236),rand(-.24,.24),1.04-y,1)
mask*=np.clip(.89+field(16)*.16+field(94)*.19,0,1)
finish()
start('Mud_Wheel')
for x in [.24,.76]:
 for i in range(38):
  y=.08+i*.023
  dab(x,y,.061,.014,.15,rand(.38,.93),.47,4)
  spray(x,y,.141,.07,13,.012)
mask*=np.clip(.88+field(31)*.42+field(128)*.42,0,1)
finish()
save('Sheet',np.vstack([np.hstack(plates[i:i+4]) for i in (8,4,0)]))
