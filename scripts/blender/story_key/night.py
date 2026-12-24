# ------------------------------------------------------------------ rain night: a soaked holdall set down under the board
water=mat('water',(1,1,1),0.); k=N(water); gb=k.n('ShaderNodeBsdfGlass',{'IOR':1.33,'Roughness':0.}); tr=k.n('ShaderNodeBsdfTransparent'); lp=k.n('ShaderNodeLightPath'); mx=k.n('ShaderNodeMixShader',{0:lp.outputs['Is Shadow Ray'],1:gb.outputs[0],2:tr.outputs[0]}); k.l(mx.outputs[0],k.t.nodes['Material Output'].inputs['Surface'])
def blobs(name,P,N_,R_,m,flat=.55,parent=None,seed=1):
    "many small drops as one mesh, flattened along the surface normal"
    import bmesh; b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=2,radius=1); v0=np.array([v.co[:] for v in b.verts]); f0=np.array([[v.index for v in f.verts] for f in b.faces]); b.free(); g=np.random.default_rng(seed); V=[];Fc=[]
    for i,(p,n,r) in enumerate(zip(P,N_,R_)):
        n=np.array(n)/np.linalg.norm(n); u=np.cross(n,(0,0,1.)); u=u/(np.linalg.norm(u)+1e-6) if np.linalg.norm(u)>.1 else np.array((1.,0,0)); w=np.cross(n,u); s=v0*(r*g.uniform(.85,1.1),r*g.uniform(.95,1.3),r*flat); V.append(np.array(p)+n*r*.12+s[:,:1]*u+s[:,1:2]*w+s[:,2:]*n); Fc.append(f0+i*len(v0))
    o=mesh(name,np.concatenate(V),np.concatenate(Fc).tolist(),[m],sharp=180); o.parent=parent; return o
def onmesh(o,n,seed,fn=lambda p,q:True):
    g=np.random.default_rng(seed); me=o.data; N0=len(me.vertices); co=np.empty(N0*3,'f4'); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); nn=np.empty(N0*3,'f4'); me.vertices.foreach_get('normal',nn); nn=nn.reshape(-1,3); P=[];Q=[]
    while len(P)<n:
        i=g.integers(N0)
        if fn(co[i],nn[i]): P.append(co[i]);Q.append(nn[i])
    return P,Q
P,Q=onmesh(keyo,190,5); g=np.random.default_rng(1); drops=blobs('kdrops',P,Q,np.clip(g.lognormal(-3.1,.5,190),.014,.085),water,.55,K)
low=(1.32,-.02,-6.90)
def tear(r=.13):  # hanging drop
    pr=[(0,.30),(.022,.24),(.05,.14),(.095,.03),(.118,-.06),(.105,-.14),(.06,-.195),(0,-.21)]; from scipy.interpolate import CubicSpline; c=CubicSpline(range(8),pr); p=[tuple(c(i)) for i in np.linspace(0,7,40)]; p=[(max(0,a),b) for a,b in p]; p[0]=(0,p[0][1]); p[-1]=(0,p[-1][1]); return lathe('tear',p,seg=48,m=water,sharp=180)
hangd=tear(); hangd.parent=K; hangd.location=(0.02,0,-7.40); falld=tear(); falld.location=(0.02,HY,-11.3); falld.scale=(1.25,)*3
# rain on the door glass
g=np.random.default_rng(8); n=900; P=np.c_[g.uniform(-17,-10,n),np.full(n,3.25),g.uniform(-26,8,n)]; r=np.clip(g.lognormal(-2.3,.55,n),.03,.32); gdr=blobs('gdrops',P[:600],[(0,-1,0)]*600,r[:600],water,.5); gdr2=blobs('gdropr',P[600:]+(0,0,6),[(0,-1,0)]*300,r[600:]*1.25,water,.5,seed=4)
# shelf under the board
shelf=cham('shelf',-60,60,-24.4,-22.8,1.4,-15,.2,oak,.08)
can=mat('canvas',(.050,.060,.058),.75,0,sheen=.12); k=N(can); uvn=k.n('ShaderNodeTexCoord').outputs['UV']; a1=k.n('ShaderNodeTexWave',{'Vector':mapping(k,uvn,(86,34,1)),'Scale':3.2}).outputs['Fac']; a2=k.n('ShaderNodeTexWave',{'Vector':mapping(k,uvn,(86,34,1)),'Scale':3.2},bands_direction='Y').outputs['Fac']; o=objc(k); wn=k.n('ShaderNodeTexNoise',{'Vector':o,'Scale':.22,'Detail':5.,'Roughness':.6}).outputs[0]; wz=k.n('ShaderNodeMapRange',{'Value':wn,'From Min':.30,'From Max':.44}).outputs[0]
pz=k.n('ShaderNodeSeparateXYZ',{'Vector':o}).outputs[2]; wz=k.n('ShaderNodeMapRange',{'Value':k.math('ADD',wn,k.math('MULTIPLY',k.math('SUBTRACT',9.,pz),.035)),'From Min':.50,'From Max':.60}).outputs[0]      # soaked from below, a tide line near the rim
gn=k.n('ShaderNodeTexNoise',{'Vector':o,'Scale':22.,'Detail':2.}).outputs[0]; wr=k.n('ShaderNodeTexNoise',{'Vector':o,'Scale':1.1,'Detail':4.,'Roughness':.55}).outputs[0]; gl_=k.n('ShaderNodeMapRange',{'Value':wr,'From Min':.42,'From Max':.62}).outputs[0]
k.l(mixc(k,wz,(.120,.128,.112),(.014,.018,.018)),k.b.inputs['Base Color']); k.l(k.math('ADD',k.n('ShaderNodeMapRange',{'Value':wz,'To Min':.80,'To Max':.42}).outputs[0],k.math('MULTIPLY',gn,.12)),k.b.inputs['Roughness']); k.l(k.math('MULTIPLY',k.math('MULTIPLY',wz,gl_),.55),k.b.inputs['Coat Weight']); k.b.inputs['Coat Roughness'].default_value=.16; k.bump(k.math('ADD',k.math('MULTIPLY',gn,.35),wr),.8,.16)
lea=mat('strap',(.16,.070,.028),.62); k=N(lea); k.bump(k.n('ShaderNodeTexVoronoi',{'Vector':objc(k),'Scale':16.}).outputs[0],.5,.02); zipm=mat('zip',(.55,.45,.28),.35,1.); inner=mat('inner',(.05,.042,.034),.9)
BAG=empty('bagE')
def bag():
    import os; W,D,H=25.,10.5,10.6; nu,nv=168,56; U,V_=np.meshgrid(np.arange(nu)/nu,np.linspace(0,1,nv)); th=2*math.pi*U; e=.52
    cx=np.sign(np.cos(th))*np.abs(np.cos(th))**e; cy=np.sign(np.sin(th))*np.abs(np.sin(th))**e; w=W/2*(1+.07*np.sin(V_*math.pi)-.10*V_**3); d=D/2*(1+.16*np.sin(V_*math.pi*.95)-.22*V_**4); z=H*V_
    P=np.stack([cx*w,cy*d,z],-1).reshape(-1,3); R_=np.random.default_rng(4); P+=R_.normal(0,.035,P.shape); f=[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(nv-1) for i in range(nu)]
    o=mesh('bag',P,f,[can,inner],sharp=180); uv=o.data.uv_layers.new(); idx=np.array([l.vertex_index for l in o.data.loops]); uu=(idx%nu)/nu; uu=np.where((uu==0)&(np.arange(len(idx))%4%3!=0),1.,uu); uv.data.foreach_set('uv',np.c_[uu,(idx//nu)/nv].astype('f4').ravel())
    cache=f'{HERE}/bag.npy'      # made once by bagsim.py
    a=gaussian_filter(np.load(cache),(.7,.7,0),mode=('nearest','wrap','nearest')).reshape(-1,3); o.data.vertices.foreach_set('co',a.ravel()); o.data.update(); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.16; m.offset=0; m.material_offset=0; m=o.modifiers.new('ss','SUBSURF'); m.levels=1; m.render_levels=1; o.parent=BAG
    rim=a.reshape(nv,nu,3)[-1]; return o,rim,a.reshape(nv,nu,3)
bg_o,rim,BG=bag()
print('bag z',BG[:,:,2].max(),'rim',rim[:,2].min(),rim[:,2].max(),flush=True)
rm=BG[-1]; RT=float(rm[:,2].mean())
def rimpt(u,dz=0.,dn=0.):        # point on the bag mouth, u in 0..1 (front side is .5..1)
    i=(np.asarray(u)%1)*168; j=i.astype(int); f=(i-j)[...,None]; p=rm[j%168]*(1-f)+rm[(j+1)%168]*f; q=p.copy(); c=rm.mean(0); n=p-c; n[...,2]=0; n/=np.linalg.norm(n,axis=-1)[...,None]; q=q+n*dn; q[...,2]+=dz; return q
uu=np.linspace(0,1,170); rope_=curves('hem',[rimpt(uu,.0,.0)],.17,lea,BAG,3)
tp=[];
_f=rimpt(np.linspace(0,1,4001)); _s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(_f,axis=0),axis=1))]
for u in np.interp(np.arange(0,_s[-1],.21),_s,np.linspace(0,1,4001)): p=rimpt(np.array([u]),.22,-.12)[0]; tp.append(np.array([p,p+(0,0,.24)]))
curves('teeth',tp,.068,zipm,BAG,1); curves('tape',[rimpt(uu,.12,-.10)],.10,mat('tapem',(.02,.024,.022),.8),BAG,2)
def strap(name,P,w,th,m,up):     # flat webbing along a path, up = direction its flat side faces
    P,_=resample(P,.12); P,T,_,_=frames(P); V=[];F_=[]; n=len(P)
    for i in range(n):
        u=np.array(up(i/(n-1)),float); u=u-T[i]*(u@T[i]); u/=np.linalg.norm(u); s=np.cross(T[i],u)
        for a_,b_ in((-1,-1),(1,-1),(1,1),(-1,1)): V.append(P[i]+s*w/2*a_+u*th/2*b_)
    for i in range(n-1): F_+=[(i*4+q,i*4+(q+1)%4,(i+1)*4+(q+1)%4,(i+1)*4+q) for q in range(4)]
    o=mesh(name,V,F_+[(3,2,1,0),tuple((n-1)*4+q for q in range(4))],[m],sharp=40); bev(o,.05,3,40); o.parent=BAG
    st=[]; 
    for sd in(-1,1):
        for i in range(2,n-2,3): t_=T[i]; u=np.array(up(i/(n-1)),float); u=u-t_*(u@t_); u/=np.linalg.norm(u); s=np.cross(t_,u); q=P[i]+s*sd*(w/2-.16)+u*(th/2+.012); st.append(np.array([q-t_*.11,q+t_*.11]))
    curves(name+'s',st,.028,mat('thr',(.55,.40,.22),.8),BAG,1); return o
def side(u,j): return BG[j,int(u*168)%168]
for nm,ul,ur,drop in(('sf',.655,.845,1.),):      # front handle: up from the belly, over the lip, lying slumped down the front
    A=[side(ul,j)+(0,-.22,0) for j in(8,20,32,44)]; B_=[side(ur,j)+(0,-.22,0) for j in(44,32,20,8)]; a0,b0=A[-1],B_[0]
    M=[a0+(.25,-.35,1.2),a0+(1.3,-1.1,1.5),(a0+b0)/2+(-.4,-1.75,.45),b0+(-1.5,-1.2,1.4),b0+(-.3,-.4,1.1)]; strap('strapf',A+M+B_,1.35,.22,lea,lambda f:(0,-1,.25))
# a rolled wool blanket and the pair of shoes in the open mouth
bl1=yarnm('blk1',(.62,.49,.33),(.50,.38,.24),.9,.4,5); bl2=yarnm('blk2',(.30,.17,.075),(.22,.12,.05),.9,.4,5)
for m in(bl1,bl2):
    k=N(m); o=objc(k); w1=k.n('ShaderNodeTexWave',{'Vector':o,'Scale':3.4,'Distortion':.6}).outputs['Fac']; w2=k.n('ShaderNodeTexNoise',{'Vector':o,'Scale':7.,'Detail':4.}).outputs[0]; k.bump(k.math('ADD',k.math('MULTIPLY',w1,.6),k.math('ADD',w2,k.n('ShaderNodeTexNoise',{'Vector':o,'Scale':3.,'Detail':3.}).outputs[0])),.9,.10)
BL=empty('blkE',BAG); 
def roll():
    L=8.6; ns=420; nx=90; t=np.linspace(0,2*math.pi*3.4,ns); V=[];g=np.random.default_rng(6); lump=gaussian_filter(g.normal(0,1,(ns,nx)),(9,7)); lump/=lump.std()
    for i in range(ns):
        r=.45+t[i]/(2*math.pi)*.60
        for j in range(nx): x=(j/(nx-1)-.5)*(L+min(1,t[i]/9)*(.45*math.sin(t[i]*.8)+.25*math.sin(t[i]*2.3+1))); rr=r+.085*lump[i,j]+.05*math.sin(x*1.3); V.append((x,rr*math.cos(t[i])*1.06,rr*math.sin(t[i])*.92))
    f=[(i*nx+j,i*nx+j+1,(i+1)*nx+j+1,(i+1)*nx+j) for i in range(ns-1) for j in range(nx-1)]; X=[(j/(nx-1)-.5)*L for i in range(ns-1) for j in range(nx-1)]; ix=[1 if (abs(abs(x)-2.9)<.40 or abs(abs(x)-2.1)<.16) else 0 for x in X]
    o=mesh('blanket',V,f,[bl1,bl2],ix,sharp=180); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.42; m.offset=0; m=o.modifiers.new('b','BEVEL'); m.width=.16; m.segments=3; o.parent=BL
    g=np.random.default_rng(7); H=[]
    for q in range(9000): a=g.random()*6.28; x=g.uniform(-.5,.5)*L; r=2.55; p=np.array((x,r*math.cos(a)*1.06,r*math.sin(a)*.92)); n=np.array((0,math.cos(a),math.sin(a)))+g.normal(0,.8,3); l=.03+.09*g.random()**2; H.append(np.array([p+n*l*k_/4+g.normal(0,.02,3) for k_ in range(5)]))
    curves('blf',H,.0045,wfz,BL,0)
roll(); BL.location=(-.9,1.5,RT+.9); BL.rotation_euler=(.4,math.radians(-3),math.radians(-14))
def twin(n,loc,rot,sc=1.05): E=shoe(n); E.parent=BAG; E.location=loc; E.rotation_euler=[math.radians(a) for a in rot]; E.scale=(sc,)*3; return E
twin('pa',(-6.9,-3.4,RT-.5),(4,10,30)); twin('pb',(-2.9,-3.5,RT-.7),(-6,14,48))
# rain beads on canvas and leather
P,Q=onmesh(bg_o,3400,9,lambda p,n:p[2]>2); g=np.random.default_rng(3); blobs('bdrops',P,Q,np.clip(g.lognormal(-2.35,.55,3400),.03,.30),water,.5,BAG)
# water dripping off the strap, and what has run off on to the shelf
sp_=np.array([v.co[:] for v in bpy.data.objects['strapf'].data.vertices]); g=np.random.default_rng(12); DR=[]
for x_ in(-5.6,-2.7,.4,3.1):
    near=sp_[np.abs(sp_[:,0]-x_)<.25]; near=near[near[:,2]>3] if (near[:,2]>3).any() else near; q_=near[near[:,2].argmin()]; e=tear(); e.parent=BAG; e.location=(q_[0],q_[1]-.02,q_[2]-.20); e.scale=(g.uniform(1.1,1.7),)*3; DR.append(e)
pud=mat('puddle',(.012,.011,.010),.03,0,spec=1.,coat=1.,coat_r=.01)
def puddle(cx,cy,rx,ry,sd):
    g=np.random.default_rng(sd); a=np.linspace(0,2*math.pi,161)[:-1]; r=1+sum(g.normal(0,.13/k_**.6)*np.sin(k_*a+g.random()*6.3) for k_ in range(2,8)); V=[(cx,cy,-22.735)]; n=len(a); Fc=[]
    for rr,z in((.90,-22.735),(.965,-22.745),(.99,-22.77),(1.,-22.80)): V+=[(cx+rx*q*rr*math.cos(t),cy+ry*q*rr*math.sin(t),z) for q,t in zip(r,a)]
    Fc=[(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+j*n+i,1+(j+1)*n+i,1+(j+1)*n+(i+1)%n,1+j*n+(i+1)%n) for j in range(3) for i in range(n)]; return mesh('puddle',V,Fc,[pud],sharp=180)
PUD=[puddle(1.,-12.8,8.,1.7,2),puddle(-8.,-11.,2.6,2.0,5)]
BAG.scale=(.86,.86,.72); BAG.location=(5.0,-8.,-22.1)
shelf.location.z=.7
for p_ in PUD: p_.location.z=.7; BAG.rotation_euler=(0,0,math.radians(8))
