"""Why jeans have small metal rivets (Turns Out). Moves are timed in state(), the camera in CK, the voice in snd_jeans_rivets.py. 1 unit = 1 cm.
The jeans hang in the x-z plane and face +y.
    python jeans_rivets.py still 0,5.7,14.4 30 6      python jeans_rivets.py anim 0 686 16 0 8"""
from workbench import *
FPS_=24; END=28.6; e=lambda x,a,b: smooth(x,a,b)
bpy.data.objects['table'].hide_render=True
CREAM=mat('cream',(.90,.83,.68),.32,coat=.6,coat_r=.1); FOREST=mat('forest',(.012,.060,.040),.42,coat=.3); MARI=mat('mari',(1.,.50,.07),.55); COPPER=mat('copper',(1.,.36,.12),.24,1.); GLASS=mat('lens',(.01,.02,.02),.08,coat=1.); BRASS=mat('brass',(.95,.62,.25),.28,1.)
def denim(name,a,b,wear=(.50,.62,.80)):
    "twill: fine slanted lines of white and blue thread, laid on in centimetres; 'wear' pales the ridges"
    m=mat(name,a,.88,sheen=.25); k=N(m); uv=k.n('ShaderNodeSeparateXYZ',{'Vector':k.n('ShaderNodeUVMap',uv_map='uv').outputs[0]}); u,v=uv.outputs[0],uv.outputs[1]; vec=k.n('ShaderNodeUVMap',uv_map='uv').outputs[0]
    n=lambda sc,det=2.: k.n('ShaderNodeTexNoise',{'Vector':k.n('ShaderNodeMapping',{'Vector':vec,'Scale':sc}).outputs[0],'Scale':1.,'Detail':det}).outputs[0]
    ph=k.math('ADD',k.math('MULTIPLY',u,6.2),k.math('MULTIPLY',v,5.2)); calm=k.math('MAXIMUM',k.math('SUBTRACT',1.,k.math('MULTIPLY',k.n('ShaderNodeLayerWeight',{'Blend':.5}).outputs['Facing'],1.6)),.08)      # the weave calms down where the cloth turns away, or it reads as ribs
    tw=k.math('ADD',k.math('MULTIPLY',k.math('SINE',k.math('MULTIPLY',ph,6.2832)),k.math('MULTIPLY',calm,.55)),.5)
    fl=n((14.,3.,1.)); sl=n((5.,.35,1.)); f=k.math('ADD',k.math('MULTIPLY',tw,.42),k.math('ADD',k.math('MULTIPLY',fl,.34),k.math('MULTIPLY',sl,.34)))
    col=k.ramp(f,[(.28,a),(.62,b),(.92,wear)]); w=k.n('ShaderNodeAttribute',attribute_name='wear').outputs['Fac']; mx=k.n('ShaderNodeMix',data_type='RGBA'); k.l(k.math('MULTIPLY',w,k.math('ADD',.35,k.math('MULTIPLY',fl,.9))),mx.inputs[0]); k.l(col,mx.inputs[6]); mx.inputs[7].default_value=(*wear,1); k.l(mx.outputs[2],k.b.inputs['Base Color']); k.bump(k.math('ADD',tw,k.math('MULTIPLY',fl,.6)),.35,.02); return m
DEN=denim('denim',(.011,.038,.125),(.040,.105,.26),(.42,.55,.74)); BACKD=denim('back',(.16,.25,.40),(.36,.47,.62),(.70,.76,.82)); DARK=denim('dark',(.008,.026,.085),(.025,.07,.18),(.20,.28,.42))
W0=17.9
def width(z): return W0+2.*np.sin(np.clip(-z/20,0,1)*math.pi/2)-.0011*np.clip(-z-20,0,60)**2
def field(x,z):
    "the seat of the jeans: a gentle body that curls away at the hips, a soft fold or two"
    x=np.asarray(x,float); z=np.asarray(z,float); w=width(z); q=np.clip(np.abs(x)/w,0,1.)
    return -5.5*q**5+.30*np.sin(x*.33+z*.10)*np.clip((-z-5)/12,0,1)+.18*np.sin(x*.9-z*.35+1.)*np.clip((-z-14)/8,0,1)-.35*np.exp(-(x/1.1)**2)*np.clip((-z-3)/4,0,1)-np.clip((-z-37)/5,0,1)*6*np.exp(-np.abs(x/(.5+.07*np.clip(-z-37,0,60)))**1.6)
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
# the seat
zz=np.linspace(0,-80,420); ss=np.linspace(-1,1,300); X=np.stack([ss*width(z) for z in zz]); Z=np.repeat(zz[:,None],300,1)
strip('seat',X,Z,0*X,DEN,wear=.16+.30*np.exp(-((np.abs(X)-9.5)/6)**2-((Z+18.6)/9)**2))
# the back seam and the V-shaped yoke: raised folded bands with worn ridges
def band(name,path,w,h,m=DEN):
    P=np.array(path,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; Nn=np.stack([-T[:,1],T[:,0]],1); a=np.linspace(-1,1,17); X=P[:,None,0]+Nn[:,None,0]*a*w/2; Z=P[:,None,1]+Nn[:,None,1]*a*w/2; s=np.arange(len(P))[:,None]*np.hypot(*np.diff(P,axis=0).T).mean()
    strip(name,X,Z,h*np.clip(1-np.abs(a)**6,0,1)*np.ones_like(X)+.05*np.sin(s*2.1)*(np.abs(a)**2),m,wear=(.25+.75*np.abs(a)**4)*(.45+.45*np.sin(s*3.3+a*2)),th=.05)
line=lambda p,q,n=160: np.stack([np.linspace(p[0],q[0],n),np.linspace(p[1],q[1],n)],1)
band('seam',line((0,-10.),(0,-39),300),1.3,.22)
for sg in(1,-1): band('yoke%d'%sg,line((0,-10.0),(sg*18.5,-8.7)),1.2,.20)
# waistband with belt loops
zz=np.linspace(4.2,-.15,40); X=np.repeat(np.linspace(-1,1,300)[None]*W0,40,0); Z=np.repeat(zz[:,None],300,1); q=(Z-2.02)/2.2; strip('waist',X,Z,.10+.34*np.clip(1-np.abs(q)**8,0,1),DEN,wear=.10+.75*np.abs(q)**10+.18*np.sin(X*1.7)*np.abs(q)**4,th=.35)
def loop(x):
    zz=np.linspace(5.0,-1.0,60); X=x+np.repeat(np.linspace(-.62,.62,13)[None],60,0); Z=np.repeat(zz[:,None],13,1); a=(X-x)/.62; strip('loop',X,Z,.52+.30*np.clip(1-((Z-2.)/3.)**8,0,1)+.05*(1-a**4),DEN,wear=.15+.7*a**6,th=.16)
for x in(0,-11.5,12.2): loop(x)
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
for d in(-.36,.36): seamline('st',(d,-10.6),(d,-38.6),.24)
for sg in(1,-1):
    for d in(-.30,.30): seamline('sy',(sg*.7,-9.95+d),(sg*18.3,-8.715+d),.22)
for z in(3.75,.32): seamline('sw',(-17.4,z),(17.4,z),.47)
for x in(0,-11.5,12.2):
    for z in(4.55,-.55):
        for dz in(-.12,.12): seamline('bar',(x-.5,z+dz),(x+.5,z+dz),.80 if z>0 else .62,gap=.30)
# ---- the patch pockets
NS,NR=85,95; SS=np.linspace(-1,1,NS); RR=np.linspace(0,1,NR); S_,R_=np.meshgrid(SS,RR)
def pmap(s,r):
    "s across -1..1, r down 0..1 -> centimetres (u,v) inside the pocket"
    u=s*(7.-.75*r); vb=-15.6+3.0*np.abs(s)**1.3; return u,r*vb
class Pocket:
    def __init__(s,x,z,name):
        s.x,s.z,s.top=x,z,None; s.o=grid(name,NS,NR,DEN,BACKD,.13); u,v=pmap(S_,R_); s.u,s.v=u,v; ed=np.minimum(np.minimum(1-np.abs(S_),(1-R_)*1.9),R_*2+.0); setuv(s.o,u+x*1.7,v+3.1,wear=.20+.75*np.exp(-(ed/.018)**2)+.30*np.exp(-((R_*15.6-1.75)/.13)**2)*(.6+.4*np.sin(u*3))+.24*np.exp(-((u-.4)/4)**2-((v+8)/5)**2))
        # hidden, darker cloth under the pocket, never faded by the sun
        k=.985; strip(name+'d',s.x+u*k,s.z+v*k-.05,.035+0*u,DARK,wear=0*u,th=.02)
        # stitches: (s,r) of the two rows around the sides and foot, and the two rows of the hem
        P=[];K=[]
        for ins,row in((.32,0),(.85,1)):
            path=[(1,r) for r in np.linspace(.0,1,200)]+[(t,1) for t in np.linspace(1,-1,200)]+[(-1,r) for r in np.linspace(1,0,200)]; q=np.array([pmap(np.array(a),np.array(b)) for a,b in path],float); c=np.array([0,-7.]); 
            q[:,0]=np.sign(q[:,0])*np.maximum(0,np.abs(q[:,0])-ins*np.clip(1.,0,1)); foot=np.arange(600); q[200:400,1]+=ins*1.05; q[:200,1]=np.maximum(q[:200,1],q[200,1]); q[400:,1]=np.maximum(q[400:,1],q[399,1]); d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; t=np.arange(.35,d[-1]-.3,.46); P.append(np.stack([np.interp(t,d,q[:,0]),np.interp(t,d,q[:,1])],1)); K+= [0]*len(t)
        for v0 in(-1.55,-.35): t=np.arange(-6.5,6.6,.46); P.append(np.stack([t,0*t+v0],1)); K+=[1]*len(t)
        s.P=np.concatenate(P); s.K=np.array(K); s.n=len(s.P); s.st=stitchmesh(name+'s',s.n)
        rr=np.random.default_rng(3); s.q=rr.random((s.n,6))
    def surf(s,u,v,g,open_,curl,sway=0.,pull=0.):
        "front face of the pocket cloth. g = bulge over the thing inside, open_ = how far the mouth gapes, curl = length of the ripped-off corner"
        sn=np.clip(np.abs(u)/(7.-.75*np.clip(-v/15.6,0,1)),0,1); x=s.x+u; z=s.z+v; edge=np.clip((1-sn)/.34,0,1); edge=edge*edge*(3-2*edge); bot=np.clip((v+15.6-3.0*sn**1.3)/3.2,0,1); bot=bot*bot*(3-2*bot)
        y=field(x,z)+.17+.10*np.clip(1-((v+.95)/.98)**6,0,1)+open_*np.exp(np.minimum(v,0)/3.2)*np.clip(1-sn**2.2,0,1)
        y=y+.05*np.sin(v*2.4+u*.4)*np.exp(-((1-sn)/.10)**2)*np.clip(-v/2,0,1)+pull*.55*np.exp(-((7-np.abs(u))/2.2)**2-(v/2.5)**2)*(1-.0*sn)
        # stress folds that run from the corners when the pocket is loaded
        y=y+pull*.20*np.exp(-((np.abs(u)-5.2)/1.8)**2-((v+2.2)/2.0)**2)*np.sin((np.abs(u)*.8-v*1.0)*3.0); z=z-pull*.20*np.exp(-((np.abs(u)-3)/5)**2)*np.exp(v/3)
        if s.top is not None:      # the cloth lies over the thing pushed in: hw = half its width, foot = its lower end, y = its front face
            hw,foot,yt=s.top; wu=np.clip((6.85-np.abs(u))/(6.85-hw-.15),0,1); wv=np.clip((v-foot+3.)/2.8,0,1); w=wu*wu*(3-2*wu)*wv*wv*(3-2*wv); y=y+w*np.maximum(0,yt-y)
        if curl>.01:
            A=np.array([7.02-curl*.80,.02]); B=np.array([7.02,-curl]); t=(B-A)/np.linalg.norm(B-A); n=np.array([-t[1],t[0]]); n=n if n[0]>0 else -n; d=(u-A[0])*n[0]+(v-A[1])*n[1]; R=.55+.13*curl; fm=1.0+min(1.35,curl*.33); D=np.maximum(d,0); f=np.minimum(D/R,fm); ex=np.maximum(0,D-R*fm); du=R*np.sin(f)+ex*np.cos(fm); dy=R*(1-np.cos(f))+ex*np.sin(fm); k=d>0; x=np.where(k,x-n[0]*D+n[0]*du,x); z=np.where(k,z-n[1]*D+n[1]*du,z); y=np.where(k,y+dy,y)
        return np.stack([x,y,z],-1)
    def set(s,t,g=0.,open_=.1,curl=0.,pull=0.,snap=None):
        f=lambda u,v: s.surf(u,v,g,open_,curl,0.,pull); setco(s.o,f(s.u,s.v)); u,v=s.P[:,0],s.P[:,1]; h=.03; C=f(u,v); T1=f(u+h,v)-f(u-h,v); T2=f(u,v+h)-f(u,v-h); Nn=np.cross(T1,T2); Nn/=np.linalg.norm(Nn,axis=1)[:,None]; Nn*=-1; Nn=np.where((Nn[:,1:2]<0)&(curl<.01),-Nn,Nn)
        # the thread runs along its row
        e_=(s.K==0)&(v>-12.4)&(np.abs(u)>4.5); T=np.where((e_)[:,None],T2,T1); foot=(s.K==0)&~e_; q=.62*np.sign(u); T=np.where(foot[:,None],T1+T2*(q*np.abs(u/7)**.3)[:,None],T); T/=np.linalg.norm(T,axis=1)[:,None]; C=C+Nn*.035; sc=np.ones(s.n)
        if snap is not None:
            # side stitches go one after another from the corner down
            m=(s.K==0)&(u>4.5)&(v>-9.); tt=np.where(m,snap(-v)+.03*s.q[:,5],1e9); a=np.clip(t-tt,0,9); go=a>0; sp=(s.q[:,:3]-[.35,0.,.25])*[7.,9.,9.]; C0=np.stack([s.x+u,field(s.x+u,s.z+v)+.35,s.z+v],-1); C=np.where(go[:,None],C0+sp*a[:,None]-np.array([0,0,17.])*(a**2)[:,None],C); w=(6+9*s.q[:,3])*a; T=np.where(go[:,None],np.stack([np.cos(w)*np.cos(s.q[:,4]*6),np.sin(w),np.cos(w)*np.sin(s.q[:,4]*6)],-1),T); Nn=np.where(go[:,None],np.cross(T,[.3,.5,.81]),Nn); Nn/=np.linalg.norm(Nn,axis=1)[:,None]; sc=np.where(go,np.clip(1.5-a*1.6,0,1),1.)
        laystitch(s.st,C,T,Nn,sc=sc)
PR=Pocket(9.6,-11.,'pr'); PL=Pocket(-9.6,-11.,'pl')
# ---- rivets
def rivet(name):
    g=empty(name); o=lathe(name+'c',[(0,0),(.66,0),(.70,.05),(.68,.13),(.60,.19),(.47,.215),(.42,.19),(.36,.19),(.31,.235),(.18,.285),(0,.30)],m=COPPER,seg=96); bev(o,.012,2,30); o.rotation_euler=(-math.pi/2,0,0); o.parent=g; return g
RV={k:rivet('rv%s%d'%k) for k in(('r',1),('r',-1),('l',1),('l',-1))}
POST=lathe('post',[(0,-.5),(.23,-.5),(.23,.66),(.19,.72),(0,.72)],m=COPPER,seg=48); POST.rotation_euler=(-math.pi/2,0,0)
def rput(k,up=0.,sq=1.,spin=0.,show=True,pull=0.,g=0.,tilt=0.):
    p=PR if k[0]=='r' else PL; s=k[1]; c=p.surf(np.array([s*6.22]),np.array([-.78]),g,.1,0.,0.,pull)[0]; o=RV[k]; o.location=(c[0],c[1]+.02+up,c[2]); o.rotation_euler=(tilt,spin,0); o.scale=(1+.25*(1-sq),max(.05,sq),1+.25*(1-sq)); [setattr(x,'hide_render',not show) for x in o.children_recursive]
# ---- things for the pocket
PHM=mat('phone',(.010,.075,.050),.28,coat=.7,coat_r=.12); TAN=mat('tan',(.42,.19,.07),.5,coat=.15)      # dark, so the white words stay clear while it passes behind them
def phone():
    g=empty('phone'); b=rbox('pb',7.0,13.6,.95,1.15,PHM,.16,12); b.parent=g; b.rotation_euler=(-math.pi/2,0,0); b.location=(0,0,0); f=rbox('pf',7.06,13.66,.42,1.17,CREAM,.05,12); f.parent=g; f.rotation_euler=(-math.pi/2,0,0); f.location=(0,.26,0)
    m=rbox('pc',2.5,2.4,.22,.72,PHM,.08,10); m.rotation_euler=(-math.pi/2,0,0); m.location=(-1.8,.90,5.3); m.parent=g
    for dx,dz in((-.55,.55),(.55,.0),(-.55,-.55)): c=lathe('ln',[(0,0),(.46,0),(.46,.14),(.40,.17),(0,.17)],m=GLASS,seg=64); c.rotation_euler=(-math.pi/2,0,0); c.location=(-1.8+dx,1.10,5.3+dz); c.parent=g; q=lathe('lr',[(.43,0),(.54,0),(.54,.17),(.50,.20),(.43,.20)],m=BRASS,seg=64); q.rotation_euler=(-math.pi/2,0,0); q.location=c.location; q.parent=g
    return g
PH=phone()
def wallet():
    g=empty('wallet'); a=rbox('wa',8.6,9.6,.62,.7,TAN,.22,10); b=rbox('wb',8.6,9.6,.62,.7,TAN,.22,10); 
    for o,y in((a,0),(b,.60)): o.rotation_euler=(-math.pi/2,0,0); o.location=(0,y,0); o.parent=g
    return g
WL=wallet()
def drop(o,p,d,tilt=0.,h=13.6,dx=0.): "d = how far the thing's foot is below the mouth of the pocket"; z=p.z-d+h/2; o.location=(p.x+dx,float(field(p.x,min(0,z-h/3)))+.32+.9*max(0,1-d/3.)*(d<3),z); o.rotation_euler=(-.10*max(0,1-max(d,0)/4),tilt,0); p.top=(TH[o.name][0]+7.*abs(tilt)+abs(dx),-d-4.*abs(tilt),o.location.y+TH[o.name][1]) if d>-3.2 else None
TH={'phone':(3.6,1.10),'wallet':(4.4,1.36)}
def inside(d): "how much the cloth stands out over a thing pushed in by d"; return 1.30*e(d,-.6,5.)
def haze(): w=S.world.node_tree; out=next(n for n in w.nodes if n.type=='OUTPUT_WORLD'); old=out.inputs[0].links[0].from_socket; b=w.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value=(.30,.43,.30,1); b.inputs[1].default_value=1.; lp=w.nodes.new('ShaderNodeLightPath'); mx=w.nodes.new('ShaderNodeMixShader'); w.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]); w.links.new(old,mx.inputs[1]); w.links.new(b.outputs[0],mx.inputs[2]); w.links.new(mx.outputs[0],out.inputs[0])
CUTS=[0,7.0,16.9,22.6,END]
FULL=10.0   # how deep the phone sits
def push(t,t0,deep=FULL,d0=-9.,T=.62):
    "a drop into the pocket with a small bounce"
    x=(t-t0)/T
    return d0+(deep-d0)*min(1,max(0,x))**2 if x<1 else deep-1.1*math.exp(-5*(t-t0-T))*abs(math.sin(11*(t-t0-T)))
def state(t):
    PR.top=PL.top=None
    n=max(i for i in range(4) if t>=CUTS[i]); vis=lambda o,k:[setattr(x,'hide_render',not k) for x in[o]+list(o.children_recursive)]
    vis(WL,n==3); POST.hide_render=True
    if n==0:
        # rivets land, the phone drops in and springs out, the rivets jump off
        ta,tb,tc=.16,1.05,1.75; hit=lambda q: math.exp(-9*(t-q))*math.cos(30*(t-q)) if t>q else 0
        d=push(t,tc,FULL,-17.) if t<3.6 else FULL-(FULL+17)*e(t,3.6,4.35); d+=(.7*math.sin((t-2.95)/.34*math.pi) if 2.95<t<3.29 else 0); drop(PH,PR,d,.05*math.exp(-3*max(0,t-tc-.62))); pull=.9*hit(tc+.62)*(t>tc+.62)+.5*hit(3.12)*(t>3.12)+.25*e(d,0,8)
        for i,(k,q) in enumerate(((('r',-1),ta),(('r',1),tb))):
            up=6.*max(0,1-(t/q))**1.3 if t<q else 0; off=t-(5.55-.25*i); u2=off*13-5*off*off if off>0 else 0; rput(k,up+(u2 if off>0 else 0)*1.2,1-.45*max(0,hit(q)),t*9*(t<q)+(off*8 if off>0 else 0),off<1.1,pull,inside(d)); 
            if off>0: RV[k].location.z+=off*2.2-14*off*off; RV[k].location.x+=(1 if k[1]>0 else -1)*off*2.5
        for k in(('l',1),('l',-1)): rput(k,show=t<5.55)
        PR.set(t,inside(d),.12+.7*e(d,-4,0)*(1-.5*e(d,2,9))+.06*math.sin(t*1.7),0.,pull); PL.set(t,0,.12); vis(PH,d>-16.9)
    if n==1:
        for k in RV: rput(k,show=False)
        d=push(t,7.15,FULL,-14.); d=d if t<9.6 else FULL-7*e(t,9.6,10.2)+7*e(t,10.25,10.7); d=d if t<11.3 else FULL-8*e(t,11.3,11.9)+8.8*e(t,12.0,12.35); yank=[7.77,10.7,12.35]
        cur=3.2*e(t,13.1,14.9)+3.0*e(t,15.05,15.5)+(.10*math.sin((t-15.)*5)*math.exp(-1.2*(t-15.)) if t>15 else 0); pull=.35*e(d,0,8)+sum(math.exp(-4.5*(t-y))*abs(math.cos(13*(t-y))) for y in yank if t>y)*.8
        drop(PH,PR,d,-.10*e(cur,1,5),dx=.5*e(cur,1,5)); PR.set(t,inside(d),.12+.75*e(d,-4,0)*(1-.4*e(d,2,9)),cur,pull*(1-.7*e(cur,0,3)),snap=lambda q:13.12+.33*q-.05*np.maximum(0,q-5.3)*3); PL.set(t,0,.12); vis(PH,True)
    if n==2:
        # the post comes through, the cap goes on; then the same hard push
        tp,tc=17.35,18.45; heal=1-e(t,16.9,17.25); h=t-tc; hit=math.exp(-8*h)*math.cos(28*h) if h>0 else 0
        d=push(t,19.6,FULL,-14.,.6); d=d if t<21.2 else FULL-7*e(t,21.2,21.7)+7.6*e(t,21.75,22.05); pull=.3*e(d,0,8)+sum(math.exp(-4.5*(t-y))*abs(math.cos(13*(t-y))) for y in(20.2,22.05) if t>y)*.9
        drop(PH,PR,d)
        for k in RV: rput(k,show=False)
        rput(('r',1),9.*(1-e(t,17.7,tc))**1.0 if t<tc else 0,1-.45*max(0,hit),(tc-t)*7*(t<tc),True,pull,inside(d)); rput(('r',-1),0,1,0,True,pull,inside(d)); PR.set(t,inside(d),.12+.7*e(d,-4,0)*(1-.5*e(d,2,9)),2.2*heal,pull-.5*max(0,hit)); PL.set(t,0,.12)
        c=PR.surf(np.array([6.22]),np.array([-.78]),0,.1,0,0,0)[0]; POST.location=(c[0],c[1]-1.0+1.0*e(t,tp,tp+.3),c[2]); POST.hide_render=not(tp<t<tc); vis(PH,d>-13.9)
    if n==3:
        d=push(t,22.7,FULL,-14.); dl=push(t,23.75,7.6,-14.); sw=lambda q: math.exp(-4*(t-q))*abs(math.cos(12*(t-q))) if t>q else 0
        for i in range(3):
            q=25.1+.62*i
            if q<t<q+.5: d-=1.6*math.sin((t-q)/.5*math.pi); 
            if q+.3<t<q+.8: dl-=1.3*math.sin((t-q-.3)/.5*math.pi)
        drop(PH,PR,d); drop(WL,PL,dl,h=9.6); pr=.3*e(d,0,8)+.8*sw(23.32); pl=.3*e(dl,0,6)+.8*sw(24.37)
        for k in RV: rput(k,0,1,0,True,pr if k[0]=='r' else pl,inside(d) if k[0]=='r' else inside(dl))
        PR.set(t,inside(d),.12+.6*e(d,-4,0)*(1-.5*e(d,2,9)),0,pr); PL.set(t,inside(dl),.12+.7*e(dl,-4,0)*(1-.5*e(dl,2,7)),0,pl); vis(PH,d>-13.9); vis(WL,dl>-13.9)
    return n
# camera: position, aim, lens, focus, softness, roll
CK={0:[(0,(18.6,14.,-9.7),(15.3,0,-10.9),50,(15.8,.4,-11.8),.24,-4),(.45,(18.2,15.,-9.6),(15.0,0,-11.),50,(15.8,.4,-11.8),.24,-4),(1.9,(16.5,32,-9.),(11.2,0,-13.0),46,(12,.8,-12.6),.34,-3),(4.2,(7.5,33.5,-5.5),(11.0,0,-13.0),46,(12,.8,-12.6),.34,1),(5.5,(15.5,20.5,-10.2),(14.0,0,-11.4),48,(15.8,.4,-11.8),.28,-2),(7.0,(18.5,15.5,-10.),(15.2,0,-10.8),49,(15.8,.3,-11.8),.24,-4)],
 1:[(7.0,(4.,34,-3.5),(10.8,0,-13.2),45,(10,.8,-12.6),.4,2),(8.4,(7.5,30,-5.),(11.6,0,-13.0),46,(12,.8,-12.6),.4,1),(10.5,(14.0,22,-8.),(13.7,0,-12.4),49,(15,1.,-12.4),.32,0),(14.6,(16.5,20,-8.),(13.9,0,-12.4),53,(15,1.2,-12.6),.32,-1),(16.9,(15.,25,-7.),(12.6,0,-13.1),48,(14,1.5,-13.1),.34,-1)],
 2:[(16.9,(21.,15,-9.),(15.4,0,-11.7),52,(15.8,.5,-11.8),.24,-3),(18.7,(20.,16.5,-8.6),(15.0,0,-11.9),51,(15.6,.5,-11.8),.24,-2),(22.6,(13.5,33,-6.),(11.2,0,-13.0),46,(14,.8,-12.6),.34,0)],
 3:[(22.6,(5.,70,-3.),(.6,0,-13.),31,(0,1,-12.6),.6,-1),(END,(-3.,66,-4.),(0,0,-13.1),30.5,(0,1,-12.6),.6,1)]}
KS={n:[spline([k[0] for k in K],[np.ravel(k[i]) for k in K]) for i in range(1,7)] for n,K in CK.items()}
def camera_(t,n): p,g,l,f,a,r=[k(t) for k in KS[n]]; view(p,g,float(l[0]),f,float(a[0]),float(r[0]))
MOV=[PH,WL,POST,CAM]+list(RV.values())
def frame(f,pct,spp,path_):
    for o in MOV+[cd]: o.animation_data_clear()
    S.frame_set(f)
    for d in(-1,1):
        g=f+d*.25; n=max(i for i in range(4) if f/FPS_>=CUTS[i]); t=max(CUTS[n],min(CUTS[n+1]-1e-3,g/FPS_)); state(t); camera_(t,n)
        for o in MOV: key(o,g,'location'); key(o,g,'rotation_quaternion' if o.rotation_mode=='QUATERNION' else 'rotation_euler')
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
