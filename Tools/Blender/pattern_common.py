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
