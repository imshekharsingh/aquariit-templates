"""Why jeans have small metal rivets (Turns Out). Moves are timed in state(), the camera in CK, the voice in snd_jeans_rivets.py. 1 unit = 1 cm.
The front of the jeans hangs in the x-z plane and faces +y; +x is on the left of the picture (the wearer's right, the side with the coin pocket).
Levi's covered the back pocket rivets in 1937 and dropped them by 1966 (levistrauss.com), so the story is told on a FRONT pocket.
    python jeans_rivets.py still 0,5.7,14.4 30 6      python jeans_rivets.py anim 0 686 16 0 8"""
from workbench import *
FPS_=24; END=28.6; e=lambda x,a,b: smooth(x,a,b)
bpy.data.objects['table'].hide_render=True
CREAM=mat('cream',(.90,.83,.68),.32,coat=.6,coat_r=.1); FOREST=mat('forest',(.012,.060,.040),.42,coat=.3); MARI=mat('mari',(1.,.50,.07),.55);  GLASS=mat('lens',(.01,.02,.02),.08,coat=1.); BRASS=mat('brass',(.95,.62,.25),.28,1.)
def denim(name,a,b,wear=(.50,.62,.80)):
    "twill: fine slanted lines of white and blue thread, laid on in centimetres; 'wear' pales the ridges"
    m=mat(name,a,.88,sheen=.25); k=N(m); uv=k.n('ShaderNodeSeparateXYZ',{'Vector':k.n('ShaderNodeUVMap',uv_map='uv').outputs[0]}); u,v=uv.outputs[0],uv.outputs[1]; vec=k.n('ShaderNodeUVMap',uv_map='uv').outputs[0]
    n=lambda sc,det=2.: k.n('ShaderNodeTexNoise',{'Vector':k.n('ShaderNodeMapping',{'Vector':vec,'Scale':sc}).outputs[0],'Scale':1.,'Detail':det}).outputs[0]
    ph=k.math('ADD',k.math('MULTIPLY',u,6.2),k.math('MULTIPLY',v,5.2)); calm=k.math('MAXIMUM',k.math('SUBTRACT',1.,k.math('MULTIPLY',k.n('ShaderNodeLayerWeight',{'Blend':.5}).outputs['Facing'],1.1)),.72)      # the weave calms down where the cloth turns away, or it reads as ribs
    tw=k.math('ADD',k.math('MULTIPLY',k.math('SINE',k.math('MULTIPLY',ph,6.2832)),k.math('MULTIPLY',calm,.55)),.5)
    fl=n((14.,3.,1.)); sl=n((5.,.35,1.)); f=k.math('ADD',k.math('MULTIPLY',tw,.42),k.math('ADD',k.math('MULTIPLY',fl,.34),k.math('MULTIPLY',sl,.34)))
    col=k.ramp(f,[(.28,a),(.62,b),(.92,wear)]); w=k.n('ShaderNodeAttribute',attribute_name='wear').outputs['Fac']; mx=k.n('ShaderNodeMix',data_type='RGBA'); k.l(k.math('MULTIPLY',w,k.math('ADD',.35,k.math('MULTIPLY',fl,.9))),mx.inputs[0]); k.l(col,mx.inputs[6]); mx.inputs[7].default_value=(*wear,1); k.l(mx.outputs[2],k.b.inputs['Base Color']); k.bump(k.math('ADD',tw,k.math('MULTIPLY',fl,.6)),.35,.02); return m
DEN=denim('denim',(.011,.038,.125),(.040,.105,.26),(.42,.55,.74)); BACKD=denim('back',(.16,.25,.40),(.36,.47,.62),(.70,.76,.82)); DARK=denim('dark',(.008,.026,.085),(.025,.07,.18),(.20,.28,.42))
def worn_copper():
    "old copper: a hammered face, brown in the hollows, rubbed bright on the high spots"
    m=mat('copper',(.5,.2,.1),.3,1.); k=N(m); co=k.n('ShaderNodeTexCoord').outputs['Object']; s=k.n('ShaderNodeSeparateXYZ',{'Vector':co}).outputs; r=k.math('SQRT',k.math('ADD',k.math('MULTIPLY',s[0],s[0]),k.math('MULTIPLY',s[1],s[1])))
    big=k.n('ShaderNodeTexNoise',{'Vector':co,'Scale':5.,'Detail':5.}).outputs[0]; fine=k.n('ShaderNodeTexNoise',{'Vector':co,'Scale':24.,'Detail':3.}).outputs[0]; dent=k.n('ShaderNodeTexVoronoi',{'Vector':co,'Scale':7.5},feature='SMOOTH_F1').outputs[0]
    ring=k.math('SUBTRACT',1.,k.math('MINIMUM',1.,k.math('MULTIPLY',k.math('ABSOLUTE',k.math('SUBTRACT',r,.375)),14.)))      # the groove inside the rim holds the dirt
    f=k.math('SUBTRACT',k.math('ADD',k.math('MULTIPLY',big,.75),k.math('MULTIPLY',fine,.3)),k.math('MULTIPLY',ring,.42)); k.l(k.ramp(f,[(.16,(.035,.014,.008)),(.42,(.27,.095,.042)),(.60,(.56,.23,.115)),(.78,(.80,.42,.25))]),k.b.inputs['Base Color']); k.l(k.math('SUBTRACT',.62,k.math('MULTIPLY',f,.55)),k.b.inputs['Roughness']); k.bump(k.math('ADD',k.math('MULTIPLY',dent,.8),k.math('MULTIPLY',fine,.16)),.38,.04); return m
COPPER=worn_copper()
W0=27.
def width(z): return W0+0*z
def field(x,z):
    "the front of the jeans: a gentle body that turns away at the hip, a soft fold or two"
    x=np.asarray(x,float); z=np.asarray(z,float); q=np.clip(np.abs(x)/W0,0,1.)
    return -7.*q**4.5+.26*np.sin(x*.33+z*.10)*np.clip((-z-9)/12,0,1)+.16*np.sin(x*.9-z*.35+1.)*np.clip((-z-18)/8,0,1)
def grid(name,nx,nz,m,back=None,th=.10):
    v=[(0,0,0)]*(nx*nz); f=[(i*nx+j,i*nx+j+1,(i+1)*nx+j+1,(i+1)*nx+j) for i in range(nz-1) for j in range(nx-1)]; me=bpy.data.meshes.new(name); me.from_pydata(v,[],f)
    for x in (m,back or m): me.materials.append(x)
    me.uv_layers.new(name='uv'); me.attributes.new('wear','FLOAT','POINT'); me.shade_smooth(); o=link(bpy.data.objects.new(name,me)); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=th; q.offset=-1; q.material_offset=1 if back else 0; q.use_even_offset=False; return o
def setuv(o,U,V,wear=None):
    me=o.data; li=np.empty(len(me.loops),int); me.loops.foreach_get('vertex_index',li); uv=np.stack([U.ravel(),V.ravel()],1)[li]; me.uv_layers['uv'].data.foreach_set('uv',uv.astype('f').ravel()); me.attributes['wear'].data.foreach_set('value',(np.zeros(U.size) if wear is None else np.clip(wear,0,1).ravel()).astype('f'))
def setco(o,P): o.data.vertices.foreach_set('co',P.astype('f').ravel()); o.data.update()
def strip(name,X,Z,off,m,wear=None,th=.12,back=None):
    "a piece of cloth lying on the seat: X,Z grids (nz,nx), off = height over it"
    o=grid(name,X.shape[1],X.shape[0],m,back,th); setco(o,np.stack([X,field(X,Z)+off,Z],-1)); setuv(o,X,Z,wear); return o
# the cloth behind the pocket and the side of the leg
zz=np.linspace(0,-46,300); X=np.repeat(np.linspace(-W0,W0,420)[None],300,0); Z=np.repeat(zz[:,None],420,1)
strip('body',X,Z,0*X,DEN,wear=.14+.14*np.exp(-((np.abs(X)-9.5)/6)**2-((Z+22)/9)**2))
def band(name,path,w,h,m=DEN):
    P=np.array(path,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; Nn=np.stack([-T[:,1],T[:,0]],1); a=np.linspace(-1,1,17); X=P[:,None,0]+Nn[:,None,0]*a*w/2; Z=P[:,None,1]+Nn[:,None,1]*a*w/2; s=np.arange(len(P))[:,None]*np.hypot(*np.diff(P,axis=0).T).mean()
    strip(name,X,Z,h*np.clip(1-np.abs(a)**6,0,1)*np.ones_like(X)+.05*np.sin(s*2.1)*(np.abs(a)**2),m,wear=(.25+.75*np.abs(a)**4)*(.45+.45*np.sin(s*3.3+a*2)),th=.05)
line=lambda p,q,n=160: np.stack([np.linspace(p[0],q[0],n),np.linspace(p[1],q[1],n)],1)
# waistband with belt loops, its overlapped end and the button
zz=np.linspace(4.2,-.15,40); X=np.repeat(np.linspace(-1,1,420)[None]*W0,40,0); Z=np.repeat(zz[:,None],420,1); q=(Z-2.02)/2.2; strip('waist',X,Z,.10+.34*np.clip(1-np.abs(q)**8,0,1),DEN,wear=.10+.75*np.abs(q)**10+.18*np.sin(X*1.7)*np.abs(q)**4,th=.35)
X=np.repeat(np.linspace(-14.,1.9,200)[None],40,0); Z=np.repeat(zz[:,None],200,1); a=np.clip((1.9-X)/.35,0,1); strip('waist2',X,Z,.50+.22*np.clip(1-np.abs(q[:,:1])**8,0,1)*a**.5,DEN,wear=.10+.75*np.abs(q[:,:1])**10+.6*np.exp(-((1.9-X)/.16)**2),th=.3)
def loop(x):
    zz=np.linspace(5.0,-1.0,60); X=x+np.repeat(np.linspace(-.62,.62,13)[None],60,0); Z=np.repeat(zz[:,None],13,1); a=(X-x)/.62; strip('loop',X,Z,.52+.30*np.clip(1-((Z-2.)/3.)**8,0,1)+.05*(1-a**4),DEN,wear=.15+.7*a**6,th=.16)
for x in(5.4,-5.4,18.6): loop(x)
# ---- stitches: little slanted lengths of thread, one mesh for each seam
def cap_mesh(n=8,k=5):
    v=[];f=[]
    for i in range(k+1):
        t=i/k*2-1; r=max(.02,(1-abs(t)**3.2))**.5
        for j in range(n): a=2*math.pi*j/n; v.append((t,r*math.cos(a),r*math.sin(a)))
    for i in range(k):
        for j in range(n): f.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    return np.array(v),f
CV,CF=cap_mesh()
def stitchmesh(name,n,m=MARI): return mesh(name,[(0,0,0)]*(n*len(CV)),[tuple(i+q*len(CV) for i in f) for q in range(n) for f in CF],[m],sharp=180)
def laystitch(o,C,T,Nn,L=.17,r=.052,sc=None):
    B=np.cross(Nn,T); s=np.ones(len(C)) if sc is None else sc; s=s[:,None,None]
    P=C[:,None]+s*(T[:,None]*CV[None,:,0:1]*L+B[:,None]*CV[None,:,1:2]*r*1.15+Nn[:,None]*CV[None,:,2:3]*r); setco(o,P)
def seamline(name,p,q,off,gap=.46,xz=None):
    P=np.array([p,q],float) if xz is None else np.array(xz,float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; s=np.arange(gap/2,d[-1],gap); g=lambda t: np.stack([np.interp(t,d,P[:,0]),np.interp(t,d,P[:,1])],-1)
    f3=lambda t: (lambda c: np.stack([c[:,0],field(c[:,0],c[:,1])+off,c[:,1]],-1))(g(t)); C=f3(s); T=f3(s+.05)-f3(s-.05); T/=np.linalg.norm(T,axis=1)[:,None]; laystitch(stitchmesh(name,len(s)),C,T,np.tile([0,1.,0],(len(s),1)))
for z in(3.75,.32): seamline('sw',(2.4,z),(24,z),.47); seamline('sw',(-13,z),(1.5,z),.76)
seamline('sw',(1.5,.4),(1.5,3.7),.76)
for x in(5.4,-5.4,18.6):
    for z in(4.55,-.55):
        for dz in(-.12,.12): seamline('bar',(x-.5,z+dz),(x+.5,z+dz),.80 if z>0 else .62,gap=.30)
# the fly: one edge folded over the other, with its curved double row
zz=np.linspace(0,-20,160); X=np.repeat(np.linspace(-7.,.45,90)[None],160,0); Z=np.repeat(zz[:,None],90,1); strip('fly',X,Z,.34*np.clip((X+7)/1.5,0,1)**.5+.05*np.exp(-((X-.2)/.25)**2),DEN,wear=.14+.8*np.exp(-((X-.45)/.14)**2),th=.2)
for w in(3.6,4.2): a=np.linspace(0,math.pi/2,40); seamline('sf',0,0,.42,xz=np.r_[[(-w,-.3)],np.stack([-w*np.cos(a),-13.-(w+1.4)*np.sin(a)],1)])
# ---- the front pocket. Its mouth is a scoop from the waistband (IX) down to the side seam (SX,SZ); the front panel hangs below it
IX,SX,SZ=7.4,17.,-7.6; TH_=np.linspace(0,math.pi/2,240); EX,EZ=IX+(SX-IX)*(1-np.cos(TH_)),SZ*np.sin(TH_)
def edge(x,z):
    "distance to the scoop, and how far along it (0 waistband .. 1 side seam)"
    x,z=np.asarray(x,float),np.asarray(z,float); D=(x.ravel()[:,None]-EX)**2+(z.ravel()[:,None]-EZ)**2; i=D.argmin(1); return np.sqrt(D[np.arange(len(i)),i]).reshape(x.shape),(i/239.).reshape(x.shape)
band('side',line((SX+.45,-.1),(SX+.45,-46),400),1.0,.24); seamline('ss',(SX+1.25,-.4),(SX+1.25,-24),.10)
RA,RB=(16.02,-8.42),(6.75,-1.05)      # where the two rivets sit
class Panel:
    def __init__(s):
        xs=np.r_[np.linspace(.2,IX,46)[:-1],EX[::2]]; zt=np.r_[np.zeros(45),EZ[::2]]; rr=np.linspace(0,1,210)[:,None]**1.7; s.X=np.repeat(xs[None],210,0); s.Z=zt+(-46-zt)*rr; s.o=grid('panel',len(xs),210,DEN,BACKD,.13); s.E=edge(s.X,s.Z); d=s.E[0]
        setuv(s.o,s.X+3.7,s.Z+1.3,wear=.16+.75*np.exp(-(d/.13)**2)+.32*np.exp(-((d-1.25)/.14)**2)*(.6+.4*np.sin(s.X*3+s.Z*2))+.55*np.exp(-((SX-s.X)/.13)**2)+.22*np.exp(-((s.X-11)/4)**2-((s.Z+16)/6)**2))
        c=xs>9.; strip('under',s.X[:120][:,c],s.Z[:120][:,c]-.04,.035+0*s.X[:120][:,c],DARK,wear=0*s.X[:120][:,c],th=.02)      # cloth the sun never reached
        P=[];Q=[];K=[]
        for ins in(.32,.98):      # two rows along the scoop
            nx,nz=-np.sin(TH_)*abs(SZ)**0,0; dx,dz=np.gradient(EX),np.gradient(EZ); l=np.hypot(dx,dz); px,pz=EX+dz/l*ins,EZ-dx/l*ins; k=(pz<.1)&(px<SX-.25); px,pz=px[k],pz[k]; d=np.r_[0,np.cumsum(np.hypot(np.diff(px),np.diff(pz)))]; t=np.arange(.3,d[-1],.40); g=lambda t:np.stack([np.interp(t,d,px),np.interp(t,d,pz)],1); P.append(g(t)); Q.append(g(t+.05)-g(t)); Q[-1][-1]=Q[-1][-2]; K+=[1]*len(t)
        for ins in(.32,.92): z=np.arange(SZ-.35,-40,-.40); P.append(np.stack([0*z+SX-ins,z],1)); Q.append(np.stack([0*z,0*z-.05],1)); K+=[0]*len(z)
        s.P,s.Q,s.K=np.concatenate(P),np.concatenate(Q),np.array(K); s.n=len(s.P); s.st=stitchmesh('ps',s.n); s.q=np.random.default_rng(3).random((s.n,6)); s.EP={}; s.top=None; s.pk=(1.,1.); s.lie=1.55; s.pad=0.      # pad = room for the phone's own movement while the shutter is open; lie = how far the ripped corner folds over; less leaves it standing off the cloth
    def surf(s,x,z,E,open_,curl,pull=0.,land=False):
        "the cloth in front of the pocket. open_ = how far the mouth gapes, curl = length of the ripped-off corner, pull = load on the corner, pk = how hard each rivet pinches the cloth"
        d,a=E; ro=np.hypot(x-SX,z-SZ); ph=np.arctan2(z-SZ,x-SX); X=x+0.; Z=z+0.
        y=field(x,z)+.17+.10*np.clip(1-((d-.65)/.68)**6,0,1)+open_*np.exp(-d/2.8)*np.clip(4*a*(1-a),0,1)
        y=y+pull*(.30*np.exp(-(ro/2.4)**2)+.17*np.sin(ph*8.)*np.exp(-((ro-2.3)/1.4)**2)); Z=Z-pull*.16*np.exp(-(ro/4.)**2)
        for (rx,rz),pk in zip((RA,RB),s.pk):      # the cloth is squeezed flat under the rivet and puckers round it
            if pk>0: r=np.hypot(x-rx,z-rz); f=np.arctan2(z-rz,x-rx); y=y+pk*(-.13*np.exp(-(r/.52)**4)+.075*np.exp(-((r-.80)/.24)**2)*(1+.9*np.sin(7*f+1.))+.03*np.exp(-((r-1.35)/.4)**2)*np.sin(7*f+1.))
        if s.top is not None:      # the cloth lies over the thing pushed in
            cx,hw,foot,yf=s.top; wu=np.clip((hw+1.4-np.abs(x-cx))/1.35,0,1); wv=np.clip((z-foot+3.)/2.8,0,1); w=wu*wu*(3-2*wu)*wv*wv*(3-2*wv); y=y+w*np.maximum(0,yf(z)-y)
        if curl>.01 and not land:
            u,v=x-SX,z-SZ; A=np.array([-.55*curl,.02]); B=np.array([0,-1.2*curl]); t=(B-A)/np.linalg.norm(B-A); n=np.array([-t[1],t[0]]); n=n if n[0]>0 else -n; d=(u-A[0])*n[0]+(v-A[1])*n[1]; R=.26+.05*curl; fm=1.+min(s.lie,curl*.42); D=np.maximum(d,0); f=np.minimum(D/R,fm); ex=np.maximum(0,D-R*fm); du=R*np.sin(f)+ex*np.cos(fm); dy=R*(1-np.cos(f))+ex*np.sin(fm); k=d>0; X=np.where(k,X-n[0]*D+n[0]*du,X); Z=np.where(k,Z-n[1]*D+n[1]*du,Z); y=np.where(k,y+dy,y)
            if k.any(): xk,zk=X[k],Z[k]; yl=s.surf(xk,zk,edge(xk,zk),open_,0.,pull,True)[...,1]; y[k]=np.maximum(y[k],yl+.16*np.minimum(1.,D[k]/R)+.10*np.clip(f[k]-1.4,0,1))      # the flap lies on the cloth, never through it
        return np.stack([X,y,Z],-1)
    def slack(s,open_,pull):
        "how much longer the cloth is than its shadow, counted sideways from the middle of the phone at one height, and evened out, so the weave never bends into rings"
        if not hasattr(s,'gx'):
            s.gx,s.gz=np.linspace(0,17.4,175),np.linspace(.2,-46.2,233); s.GX,s.GZ=np.meshgrid(s.gx,s.gz); s.GE=edge(s.GX,s.GZ); bl=lambda g,w:(lambda k:k/k.sum(1,keepdims=True))(np.exp(-((g[:,None]-g[None])/w)**2)); s.bx,s.bz=bl(s.gx,.45),bl(s.gz,2.2)
            u=np.clip(s.X/.1,0,173.999); v=np.clip((.2-s.Z)/.2,0,231.999); s.iu,s.iv=u.astype(int),v.astype(int); s.fu,s.fv=u-s.iu,v-s.iv; s.mid=int(round(10.75/.1))
        y=s.surf(s.GX,s.GZ,s.GE,open_,0.,pull)[...,1]@s.bx.T; q=np.hypot(.1,np.diff(y,axis=1))-.1; c=np.concatenate([0*y[:,:1],np.cumsum(q,1)],1); c=s.bz@(c-c[:,s.mid:s.mid+1]); u,v,a,b=s.iu,s.iv,s.fu,s.fv
        return (c[v,u]*(1-a)+c[v,u+1]*a)*(1-b)+(c[v+1,u]*(1-a)+c[v+1,u+1]*a)*b
    def at(s,p,*a): x,z=np.array([p[0],p[0]+.3,p[0]]),np.array([p[1],p[1],p[1]+.3]); q=s.surf(x,z,edge(x,z),*a); n=-np.cross(q[1]-q[0],q[2]-q[0]); return q[0],n/np.linalg.norm(n)
    def set(s,t,open_=.1,curl=0.,pull=0.,snap=None):
        P=s.surf(s.X,s.Z,s.E,open_,curl,pull); setco(s.o,P); flat=P if curl<=.01 else s.surf(s.X,s.Z,s.E,open_,0.,pull)
        # the weave follows the slope of the cloth, so it is not stretched thin beside the phone
        ex=s.slack(open_,pull); me=s.o.data
        if not hasattr(s,'li'): s.li=np.empty(len(me.loops),int); me.loops.foreach_get('vertex_index',s.li)
        me.uv_layers['uv'].data.foreach_set('uv',np.stack([(s.X+3.7+ex).ravel(),(s.Z+1.3).ravel()],1)[s.li].astype('f').ravel()); h=.03; R=np.stack([-s.Q[:,1],s.Q[:,0]],1)/np.hypot(*s.Q.T)[:,None]*h; F=[]
        for j,dp in enumerate((0*s.Q,s.Q,-s.Q,R,-R)):
            p=s.P+dp; s.EP.setdefault(j,edge(p[:,0],p[:,1])); F.append(s.surf(p[:,0],p[:,1],s.EP[j],open_,curl,pull))
        C=F[0]; T=F[1]-F[2]; T/=np.linalg.norm(T,axis=1)[:,None]; Nn=np.cross(F[3]-F[4],T); Nn/=np.linalg.norm(Nn,axis=1)[:,None]; Nn=np.where((Nn[:,1:2]<0)&(curl<.01),-Nn,Nn); C=C+Nn*.035; sc=np.ones(s.n)
        if snap is not None:      # the side stitches go one after another from the corner down
            u,v=s.P[:,0],s.P[:,1]-SZ; m=(s.K==0)&(v>-6.2); a=np.clip(t-np.where(m,snap(-v)+.03*s.q[:,5],1e9),0,9); go=a>0; sp=(s.q[:,:3]-[.35,0.,.25])*[7.,9.,9.]; C0=np.stack([u,field(u,s.P[:,1])+.35,s.P[:,1]],-1); C=np.where(go[:,None],C0+sp*a[:,None]-np.array([0,0,17.])*(a**2)[:,None],C); w=(6+9*s.q[:,3])*a; T=np.where(go[:,None],np.stack([np.cos(w)*np.cos(s.q[:,4]*6),np.sin(w),np.cos(w)*np.sin(s.q[:,4]*6)],-1),T); Nn=np.where(go[:,None],np.cross(T,[.3,.5,.81]),Nn); Nn/=np.linalg.norm(Nn,axis=1)[:,None]; sc=np.where(go,np.clip(1.5-a*1.6,0,1),1.)
        laystitch(s.st,C,T,Nn,sc=sc)
PR=Panel()
class Fray:
    "loose threads along a torn edge: one row on the flap, one on the cloth it tore from"
    def __init__(s,n=150,k=6):
        r=np.random.default_rng(8); s.n,s.k=n,k; s.q=np.sort(r.uniform(.05,7.2,n)); s.L=np.where(r.random(n)<.12,r.uniform(.7,1.25,n),r.uniform(.16,.50,n)); s.b=r.normal(0,.55,n); s.c=r.normal(0,.5,n); s.up=r.uniform(.02,.22,n); s.r=r.uniform(.013,.024,n)
        f=[(i*k*4+j*4+a,i*k*4+j*4+(a+1)%4,i*k*4+(j+1)*4+(a+1)%4,i*k*4+(j+1)*4+a) for i in range(n) for j in range(k-1) for a in range(4)]; s.o=mesh('fray',[(0,0,0)]*(n*k*4),f,[FRAY,FRAYB],sharp=180); pick=np.repeat(r.random(n)<.38,(k-1)*4); s.o.data.polygons.foreach_set('material_index',pick.astype('i'))
    def set(s,open_,curl,pull):
        g=np.clip((1.2*curl-s.q-.1)/.6,0,1); t=np.linspace(0,1,s.k)[None]; l=(s.L*g)[:,None]; x=SX-.06+l*t; z=SZ-s.q[:,None]+l*(s.b[:,None]*t+s.c[:,None]*t*t); P=PR.surf(x,z,edge(x,z),open_,curl,pull); P[...,1]+=.07+(s.up*g)[:,None]*t*t
        a=np.arange(4)*math.pi/2; w=(s.r*np.where(g>0,1,0))[:,None]*(1-.55*t); O=np.stack([np.cos(a)*.3,np.sin(a),np.cos(a)],-1); setco(s.o,P[:,:,None]+w[:,:,None,None]*O[None,None])
FRAY=mat('fray',(.74,.79,.84),.85,sheen=.3); FRAYB=mat('frayb',(.10,.20,.40),.85,sheen=.3); FR=Fray(); FR.o.hide_render=True
# the coin pocket on the cloth behind, with its own two rivets
CXZ=(10.1,15.3,-2.75); X=np.repeat(np.linspace(CXZ[0],CXZ[1],70)[None],60,0); Z=np.repeat(np.linspace(CXZ[2],-9.5,60)[:,None],70,1); q=np.minimum(np.minimum(X-CXZ[0],CXZ[1]-X),CXZ[2]-Z); strip('coin',X,Z,.12+.05*np.clip(q/.2,0,1),DEN,wear=.16+.75*np.exp(-(q/.10)**2),th=.10)
for a,b in(((10.3,-3.0),(15.1,-3.0)),((10.3,-3.5),(15.1,-3.5)),((10.4,-3.9),(10.4,-5.4)),((15.0,-3.9),(15.0,-7.2))): seamline('cs',a,b,.24,gap=.40)
# ---- rivets
def rivet(name,sc=1.):
    "a flat hammered cap with a raised rim, about a centimetre across"
    g=empty(name); o=lathe(name+'c',[(0,0),(.47,0),(.515,.03),(.52,.075),(.49,.118),(.445,.130),(.405,.112),(.375,.086),(.33,.090),(.18,.098),(0,.100)],m=COPPER,seg=96); bev(o,.008,2,30); o.rotation_euler=(-math.pi/2,0,0); o.scale=(sc,)*3; o.parent=g; return g
RV={'a':rivet('rva'),'b':rivet('rvb')}
for x in(CXZ[0]+.42,CXZ[1]-.42): o=rivet('rc%d'%x,.80); o.location=(x,float(field(x,-3.25))+.30,-3.25)
BT=rivet('button',1.75); BT.location=(.1,float(field(0,2.05))+.78,2.05)
POST=lathe('post',[(0,-.5),(.17,-.5),(.17,.50),(.14,.56),(0,.56)],m=COPPER,seg=48); POST.rotation_euler=(-math.pi/2,0,0)
def rput(k,up=0.,sq=1.,spin=0.,show=True,pull=0.,open_=.1):
    c,n=PR.at(RA if k=='a' else RB,open_,0.,pull); o=RV[k]; rim=[PR.surf(*(lambda q:(q[0],q[1],edge(*q)))((np.array([(RA if k=='a' else RB)[0]+.42*sx]),np.array([(RA if k=='a' else RB)[1]]))),open_,0.,pull)[0,1] for sx in(-1,1)]; o.location=(c[0],max(c[1]+.05,(rim[0]+rim[1])/2+.05,max(rim)-.05)+up,c[2]); o.rotation_euler=(math.asin(max(-1,min(1,n[2])))*.6,spin,-.45*math.asin(max(-1,min(1,n[0])))); o.scale=(1+.25*(1-sq),max(.05,sq),1+.25*(1-sq)); [setattr(x,'hide_render',not show) for x in o.children_recursive]
# ---- things for the pocket
PHM=mat('phone',(.010,.075,.050),.28,coat=.7,coat_r=.12); COIN=mat('coin',(.80,.52,.20),.30,1.)      # dark, so the white words stay clear while it passes behind them
def phone():
    g=empty('phone'); b=rbox('pb',7.0,13.6,.78,1.15,PHM,.16,12); b.parent=g; b.rotation_euler=(-math.pi/2,0,0); b.location=(0,0,0); f=rbox('pf',7.06,13.66,.34,1.17,CREAM,.05,12); f.parent=g; f.rotation_euler=(-math.pi/2,0,0); f.location=(0,.22,0)
    m=rbox('pc',2.5,2.4,.22,.72,PHM,.08,10); m.rotation_euler=(-math.pi/2,0,0); m.location=(1.8,.73,5.3); m.parent=g
    for dx,dz in((-.55,.55),(.55,.0),(-.55,-.55)): c=lathe('ln',[(0,0),(.46,0),(.46,.14),(.40,.17),(0,.17)],m=GLASS,seg=64); c.rotation_euler=(-math.pi/2,0,0); c.location=(1.8+dx,0.93,5.3+dz); c.parent=g; q=lathe('lr',[(.43,0),(.54,0),(.54,.17),(.50,.20),(.43,.20)],m=BRASS,seg=64); q.rotation_euler=(-math.pi/2,0,0); q.location=c.location; q.parent=g
    return g
PH=phone()
def coin(): g=empty('coin'); o=lathe('cc',[(0,0),(.88,0),(.95,.03),(.95,.17),(.88,.20),(.80,.16),(0,.16)],m=COIN,seg=96); bev(o,.01,2,30); o.rotation_euler=(-math.pi/2,0,0); o.location=(0,-.1,0); o.parent=g; return g
CO=coin()
PX,MZ=10.75,-6.      # where the phone goes in, and the height its depth is counted from
def drop(o,d,tilt=0.):
    "d = how far the phone's foot is below MZ. It leans out over the waistband until it is nearly in"
    h=13.6; k=1-e(d,5.8,9.6); ln=.15*k; zc=MZ-d+h/2; y=.27+1.05*k; o.location=(PX,y+float(field(PX,-8)),zc); o.rotation_euler=(-ln,tilt,0); yy=o.location.y; PR.top=(PX,3.6+6*abs(tilt),zc-h/2-3*abs(tilt),lambda z: yy+ln*(z-zc)+.97+PR.pad) if d>-3.2 else None
def haze():
    "the picture's empty space is sage; metal sees a dark room with two bright windows, so it reads as metal"
    w=S.world.node_tree; N_,l=w.nodes,w.links.new; out=next(n for n in N_ if n.type=='OUTPUT_WORLD'); old=out.inputs[0].links[0].from_socket; lp=N_.new('ShaderNodeLightPath')
    def back(c,s=1.): b=N_.new('ShaderNodeBackground'); b.inputs[0].default_value=(*c,1); b.inputs[1].default_value=s; return b
    def mix(f,a,b): m=N_.new('ShaderNodeMixShader'); l(f,m.inputs[0]); l(a,m.inputs[1]); l(b,m.inputs[2]); return m.outputs[0]
    tc=N_.new('ShaderNodeTexCoord'); sx=N_.new('ShaderNodeSeparateXYZ'); l(tc.outputs['Generated'],sx.inputs[0]); a=N_.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; l(sx.outputs[0],a.inputs[0]); a.inputs[1].default_value=.55; l(sx.outputs[2],a.inputs[2]); mr=N_.new('ShaderNodeMath'); mr.operation='MULTIPLY_ADD'; l(a.outputs[0],mr.inputs[0]); mr.inputs[1].default_value=.5; mr.inputs[2].default_value=.5
    r=N_.new('ShaderNodeValToRGB'); l(mr.outputs[0],r.inputs[0]); el=r.color_ramp.elements; el[0].position=.0; el[0].color=(.10,.09,.08,1); el[1].position=1.; el[1].color=(.5,.52,.5,1)
    for p,c in((.40,.10),(.46,.95),(.53,1.),(.57,.16),(.66,.12),(.72,1.8),(.82,1.8),(.87,.3)): q=el.new(p); q.color=(c,c*.97,c*.92,1)
    g=back((1,1,1),1.5); l(r.outputs[0],g.inputs[0]); l(mix(lp.outputs['Is Camera Ray'],mix(lp.outputs['Is Glossy Ray'],old,g.outputs[0]),back((.30,.43,.30)).outputs[0]),out.inputs[0])
CUTS=[0,7.0,16.9,22.6,30.,33.]      # the last one is the film's first shot
FULL=9.6   # how deep the phone sits
def push(t,t0,deep=FULL,d0=-9.,T=.62):
    "a drop into the pocket with a small bounce"
    x=(t-t0)/T
    return d0+(deep-d0)*min(1,max(0,x))**2 if x<1 else deep-1.1*math.exp(-5*(t-t0-T))*abs(math.sin(11*(t-t0-T)))
def state(t):
    PR.top=None; PR.lie=1.55; FR.o.hide_render=True; n=max(i for i in range(5) if t>=CUTS[i]); vis=lambda o,k:[setattr(x,'hide_render',not k) for x in[o]+list(o.children_recursive)]
    vis(CO,False); POST.hide_render=True; PR.pk=(1.,1.); hitf=lambda q,k=9.,w=30.: math.exp(-k*(t-q))*math.cos(w*(t-q)) if t>q else 0; sw=lambda q: math.exp(-4.5*(t-q))*abs(math.cos(13*(t-q))) if t>q else 0
    op=lambda d,b=.10: b+.75*e(d,-4,0)*(1-.55*e(d,2,9))
    if n==0:
        # your phone drops into your pocket and springs out, the camera goes to the rivets, and they jump off
        ta,tb,tc=-9.,-9.,.15; d=push(t,tc,FULL,-9.5) if t<2.3 else FULL-(FULL+19)*e(t,2.3,2.95); d-=(.8*math.sin((t-1.75)/.34*math.pi) if 1.75<t<2.09 else 0); drop(PH,d,.05*math.exp(-3*max(0,t-tc-.62))); pull=.9*max(0,hitf(tc+.62))+.5*max(0,hitf(1.92))+.25*e(d,0,8); go=[]
        for i,(k,q) in enumerate((('a',ta),('b',tb))):
            up=0; off=t-(5.02-.12*i); go.append(1. if q<t and off<0 else max(0,1-off*7) if off>=0 else 0.); PR.pk=tuple(go+[0.])[:2]; rput(k,up+(off*13-5*off*off if off>0 else 0)*1.2,1-.45*max(0,hitf(q)),t*9*(t<q)+(off*8 if off>0 else 0),off<1.1,pull,op(d))
            if off>0: RV[k].location.z+=off*2.2-14*off*off; RV[k].location.x+=(1 if k=='a' else -1)*off*2.5
        PR.set(t,op(d)+.05*math.sin(t*1.7),0.,pull); vis(PH,d>-18.9)
    if n==1:
        PR.pk=(0.,0.)
        for k in RV: rput(k,show=False)
        d=push(t,7.15,FULL,-15.); d=d if t<9.6 else FULL-1.7*e(t,9.6,10.2)+1.7*e(t,10.25,10.7); d=d if t<11.3 else FULL-1.9*e(t,11.3,11.9)+2.5*e(t,12.0,12.35)
        cur=2.6*e(t,13.1,14.9)+3.4*e(t,15.05,15.5)+(.10*math.sin((t-15.)*5)*math.exp(-1.2*(t-15.)) if t>15 else 0); pull=.35*e(d,0,8)+sum(sw(y) for y in(7.77,10.7,12.35))*.9
        drop(PH,d,.07*e(cur,1,4)); PR.set(t,op(d),cur,pull*(1-.7*e(cur,0,3)),snap=lambda q:13.12+.33*q-.05*np.maximum(0,q-5.3)*3); FR.set(op(d),cur,pull*(1-.7*e(cur,0,3))); FR.o.hide_render=cur<.1; vis(PH,True)
    if n==2:
        # the post comes through, the cap goes on; then the same hard push
        tp,tc=17.35,18.45; heal=1-e(t,16.9,17.25); h=max(0,hitf(tc,8,28)); d=push(t,19.6,FULL,-15.,.6); d=d if t<21.2 else FULL-1.8*e(t,21.2,21.7)+2.2*e(t,21.75,22.05); pull=.3*e(d,0,8)+(sw(20.2)+sw(22.05))*.9; drop(PH,d); PR.pk=(e(t,tc-.02,tc+.05),1.)
        rput('a',9.*(1-e(t,17.7,tc)) if t<tc else 0,1-.45*h,(tc-t)*7*(t<tc),True,pull,op(d)); rput('b',0,1,0,True,pull,op(d)); PR.set(t,op(d),1.9*heal,pull-.5*h)
        c,_=PR.at(RA,.1,0.,0.); POST.location=(c[0],c[1]-1.0+1.0*e(t,tp,tp+.3),c[2]); POST.hide_render=not(tp<t<tc); vis(PH,d>-14.9)
    if n==4:
        # the film opens here: your phone goes in, and a pocket held by thread alone rips at the corner
        u=t-30.; PR.pk=(0.,0.); PR.lie=1.05; [rput(k,show=False) for k in RV]; d=push(u,.15,FULL,-9.5)
        cur=2.8*e(u,.86,1.12)+3.2*e(u,1.14,1.5)+(.12*math.sin((u-1.5)*6)*math.exp(-1.4*(u-1.5)) if u>1.5 else 0); pull=.35*e(d,0,8)+.9*sw(30.77)
        drop(PH,d,.07*e(cur,1,4)); PR.set(t,op(d),cur,pull*(1-.7*e(cur,0,3)),snap=lambda q:30.78+.05*q); FR.set(op(d),cur,pull*(1-.7*e(cur,0,3))); FR.o.hide_render=cur<.1; vis(PH,d>-14.9)
    if n==3:
        # the phone goes in, and two hard tugs that the corner shrugs off
        tk=23.0; f=min(1,max(0,(t-tk)/.55)); z=8.-9.6*f*f; CO.scale=(1,.55,1); CO.location=(12.7,float(field(12.7,-3))+1.3-1.27*e(f,.80,1.),z if f<1 else -1.6-2.7*e(t,tk+.55,tk+.85)); CO.rotation_euler=(9*(1-f),0,.6*(1-f)); vis(CO,False)      # no coin: one thing at a time (24 Dec)
        d=push(t,22.85,FULL,-17.)      # in before the words come, so nothing passes behind them
        for i in range(2):
            q=25.3+.8*i
            if q<t<q+.5: d-=1.5*math.sin((t-q)/.5*math.pi)
        d-=1.2*e(t,26.95,27.25)-.8*e(t,27.25,27.5)-.4*e(t,27.5,END+.3)      # a last small tug, then it sinks back until the film ends
        pl=.3*e(d,0,8)+.8*sw(23.47)+.6*sum(sw(25.8+.8*i) for i in range(2))+.3*sw(27.5); drop(PH,d); [rput(k,0,1,0,True,pl,op(d)) for k in RV]; PR.set(t,op(d),0,pl); vis(PH,d>-16.9)
    return n
# camera: position, aim, lens, focus, softness, roll
CK={0:[(0,(15.5,32,-2.5),(11.4,0,-5.4),46,(12,.8,-6.),.34,-3),(1.6,(12.5,32.5,-2.8),(11.4,0,-6.0),46,(12,.8,-7.),.34,-1),(2.35,(12.,31.,-3.2),(11.8,0,-6.5),46,(12,.8,-7.),.34,0),(3.25,(17.2,14.,-8.1),(14.0,0,-9.5),48,(16.,.2,-8.4),.28,-2),(5.7,(17.8,12.8,-8.),(14.2,0,-9.6),49,(16.,.2,-8.4),.24,-4)],
 1:[(7.0,(5.,34,-1.),(11.2,0,-6.2),45,(11,.8,-7.),.4,2),(8.4,(9.,31,-2.),(11.9,0,-6.0),46,(12,.8,-7.),.4,1),(10.5,(16.,25,-3.5),(13.4,0,-4.7),48,(15,.8,-7.6),.32,0),(14.6,(18.5,22,-4.),(14.2,0,-6.0),50,(16,1.,-8.4),.32,-1),(16.9,(17.,25,-4.),(13.6,0,-6.4),48,(15,1.3,-8.6),.34,-1)],
 2:[(16.9,(20.,12.5,-7.4),(15.6,0,-9.),52,(16.,.3,-8.4),.24,-3),(18.7,(19.5,13.,-7.6),(15.2,0,-9.),51,(16.,.3,-8.4),.24,-2),(20.2,(17.,25,-4.),(13.4,0,-5.6),48,(15,.8,-8.),.32,-1),(22.6,(13.,31,-3.),(11.8,0,-6.0),46,(14,.8,-8.),.34,0)],
 3:[(22.6,(16.,33,1.),(11.8,0,-1.2),46,(12.6,.4,-4.),.36,-1),(24.4,(12.,36,.5),(10.6,0,-1.6),45,(12.6,.8,-6.),.4,0),(END,(5.,37,-.5),(9.6,0,-1.8),45,(13,.8,-7.),.45,1)],
 4:[(30.,(16.,31.,-5.),(12.0,0,-8.2),46,(14,.8,-7.5),.34,-2),(33.,(15.,28.5,-5.4),(12.4,0,-8.6),46,(15,1.,-8.4),.34,-1)]}
KS={n:[spline([k[0] for k in K],[np.ravel(k[i]) for k in K]) for i in range(1,7)] for n,K in CK.items()}
def camera_(t,n): p,g,l,f,a,r=[k(t) for k in KS[n]]; view(p,g,float(l[0]),f,float(a[0]),float(r[0]))
MOV=[PH,CO,POST,CAM]+list(RV.values())
FILM=[(0, 30.), (2.9, 2.9), (5.6, 7.0)]      # (second of the film, second of the scene's own clock): the film leaves out what the story doesn't need; 653 frames, 27.2 s
def clock(f): u=f/FPS_; a,b=[x for x in FILM if u>=x[0]-1e-6][-1]; return b+u-a
def frame(f,pct,spp,path_):
    for o in MOV+[cd]: o.animation_data_clear()
    S.frame_set(f); T=clock(f); n=max(i for i in range(5) if T>=CUTS[i]-1e-6); PR.pad=0.; ys=[]
    for d in(-1,1): state(max(CUTS[n],min(CUTS[n+1]-1e-3,T+d*.25/FPS_))); ys.append(PH.location.y)
    PR.pad=1.5*abs(ys[1]-ys[0])      # the cloth clears the phone wherever it is while the shutter is open
    for d in(-1,1):
        g=f+d*.25; t=max(CUTS[n],min(CUTS[n+1]-1e-3,T+d*.25/FPS_)); state(t); camera_(t,n)
        for o in MOV:
            if d<0 and o in RV.values() and (n==3 or n==2 and T>19.): continue      # a rivet in the cloth stays with the cloth, which is drawn once for each frame
            key(o,g,'location'); key(o,g,'rotation_quaternion' if o.rotation_mode=='QUATERNION' else 'rotation_euler')
        cd.dof.keyframe_insert('focus_distance',frame=g); cd.dof.keyframe_insert('aperture_fstop',frame=g); cd.keyframe_insert('lens',frame=g)
    S.frame_set(f); S.render.resolution_percentage=pct; S.cycles.samples=spp; S.render.filepath=path_; q=time.time(); bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-q,1),flush=True)
if __name__=='__main__':
    light((-.45,-.62,-.64)); area('front',(-22,34,16),(6,0,-9),16,5200,(1,.95,.90)); bg.inputs[0].default_value=(.86,.92,.90,1); haze(); bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'; S.render.use_motion_blur=True; S.render.motion_blur_shutter=.3
    a=sys.argv[1:]; base=os.environ.get('BL_OUT','/tmp/w')
    if a[0]=='still': fr=[round(float(x)*FPS_) for x in a[1].split(',')]; pct,spp,o=int(a[2]),int(a[3]),f'{base}/still'
    else: p,m=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); fr=range(int(a[1])+p,int(a[2]),m); pct,spp,o=int(os.environ.get('BL_PCT','100')),int(a[3]),f'{base}/fr_jeans_rivets'
    os.makedirs(o,exist_ok=True)
    for f in fr:
        path_=f'{o}/f{f:04d}.png'
        if not os.path.exists(path_): frame(f,pct,spp,path_)
