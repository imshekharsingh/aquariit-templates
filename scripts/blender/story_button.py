# "The wrong button": a wordless story film. Everything is driven by t (seconds), so any frame renders alone. 1 unit = 1 cm. x right, y up the coat, z out of the coat.
#   python scripts/blender/story_button.py anim 0 <frames> <samples> [part parts]   -> $BL_OUT/fr_story_button/f%04d.png  (BL_W, BL_H, BL_PCT)
#   python scripts/blender/story_button.py stills 1.0,4.5 <samples>                 -> $BL_OUT/s_<t>.png
import bpy, sys, os, math, time, numpy as np
from mathutils import Vector, Matrix, Euler
HERE=os.path.dirname(os.path.abspath(__file__))+'/story_button'; OUT=os.environ.get('BL_OUT','/tmp/w'); TEX=OUT+'/tex%d'%os.getpid(); FNT=HERE+'/'; FPS=24; DUR=32.0
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; C=S.collection.objects
R=lambda s: np.random.default_rng(s)
def ss(t,a,b): 
    u=min(1,max(0,(t-a)/(b-a))); return u*u*(3-2*u)
mix=lambda a,b,u: a+(b-a)*u
# ------------------------------------------------------------------ materials
class N:
    def __init__(s,name):
        s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.b=s.t.nodes['Principled BSDF']
    def n(s,k,ins={},**kw):
        x=s.t.nodes.new('ShaderNode'+k)
        for a,v in kw.items(): setattr(x,a,v)
        for a,v in ins.items():
            if hasattr(v,'is_output'): s.t.links.new(v,x.inputs[a])
            else: x.inputs[a].default_value=v
        return x
    def l(s,o,i): s.t.links.new(o,s.b.inputs[i] if isinstance(i,str) else i)
    def ramp(s,f,st):
        r=s.n('ValToRGB',{0:f}); e=r.color_ramp.elements
        while len(e)<len(st): e.new(.5)
        for q,(p,c) in zip(e,st): q.position=p; q.color=(*c,1)
        return r.outputs[0]
def pbr(name,col,rough=.5,**k):
    m=N(name); m.b.inputs['Base Color'].default_value=(*col,1); m.b.inputs['Roughness'].default_value=rough
    for a,v in k.items(): m.b.inputs[a.replace('_',' ')].default_value=v
    return m
def val(m,v):
    x=m.n('Value'); x.outputs[0].default_value=v; return x
OLD=[]      # value nodes that hold the age of the coat (0 new, 1 old)
def wool(name,tint=(1,1,1),bump=1.):
    m=N(name); uv=m.n('UVMap').outputs[0]
    c=m.n('TexImage',{0:uv}); c.image=bpy.data.images.load(HERE+'/wool-colour.jpg',check_existing=True)
    h=m.n('TexImage',{0:uv}); h.image=bpy.data.images.load(HERE+'/wool-height.png',check_existing=True); h.image.colorspace_settings.name='Non-Color'
    age=val(m,0); OLD.append(age.outputs[0]); pos=m.n('NewGeometry').outputs['Position']
    big=m.n('TexNoise',{0:pos,'Scale':.35,'Detail':4.}).outputs[0]
    t=m.n('Mix',{0:1.,6:c.outputs[0],7:(*tint,1)},data_type='RGBA',blend_type='MULTIPLY').outputs[2]
    worn=m.n('HueSaturation',{'Saturation':.9,'Value':2.1,'Color':t}).outputs[0]
    worn=m.n('Mix',{0:1.,6:worn,7:(1.,.91,.75,1)},data_type='RGBA',blend_type='MULTIPLY').outputs[2]
    f=m.n('Math',{0:m.n('MapRange',{0:big,1:.25,2:.7,3:.45,4:1.}).outputs[0],1:age.outputs[0]},operation='MULTIPLY').outputs[0]
    m.l(m.n('Mix',{0:f,6:t,7:worn},data_type='RGBA').outputs[2],'Base Color')
    b=m.n('Bump',{'Strength':1.,'Distance':.13*bump,'Height':h.outputs[0]}); m.l(b.outputs[0],'Normal')
    m.b.inputs['Roughness'].default_value=.95; m.b.inputs['Specular IOR Level'].default_value=.15
    m.b.inputs['Sheen Weight'].default_value=.25; m.b.inputs['Sheen Roughness'].default_value=.5; m.b.inputs['Sheen Tint'].default_value=(1,.9,.78,1)
    return m.m
def fibre(name,cols,rough=.7,trans=.0,spec=.2):
    m=N(name); r=m.n('HairInfo').outputs['Random']
    m.l(m.ramp(r,[(i/max(1,len(cols)-1),c) for i,c in enumerate(cols)]),'Base Color'); m.b.inputs['Roughness'].default_value=rough; m.b.inputs['Specular IOR Level'].default_value=spec
    m.b.inputs['Sheen Weight'].default_value=.2
    return m.m
# ------------------------------------------------------------------ geometry helpers
def obj(name,v,f,mats,uv=None,smooth=True,angle=None):
    me=bpy.data.meshes.new(name); me.from_pydata(np.asarray(v).tolist(),[],f if isinstance(f,list) else f.tolist()); 
    for m in (mats if isinstance(mats,(list,tuple)) else [mats]): me.materials.append(getattr(m,'m',m))
    if uv is not None:
        l=me.uv_layers.new(); vi=np.empty(len(me.loops),'i'); me.loops.foreach_get('vertex_index',vi); l.data.foreach_set('uv',np.asarray(uv,'f')[vi].ravel())
    if smooth: me.shade_smooth()
    if angle: me.set_sharp_from_angle(angle=math.radians(angle))
    o=bpy.data.objects.new(name,me); C.link(o); return o
def hair(name,curves,rad,mat):
    """curves: list of (n,3) or array (k,n,3); rad: scalar or list per curve or per point"""
    sizes=[len(c) for c in curves]; P=np.concatenate([np.asarray(c,'f') for c in curves]) if not isinstance(curves,np.ndarray) else curves.reshape(-1,3).astype('f')
    h=bpy.data.hair_curves.new(name); h.add_curves(sizes); h.attributes['position'].data.foreach_set('vector',P.ravel())
    a=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT'); rr=np.empty(len(P),'f')
    if np.ndim(rad)==0: rr[:]=rad
    else:
        rad=np.asarray(rad,'f'); rr[:]=rad if len(rad)==len(P) else np.repeat(rad,sizes)
    a.data.foreach_set('value',rr); h.materials.append(getattr(mat,'m',mat)); o=bpy.data.objects.new(name,h); C.link(o); return o
class Sheet:
    """a cloth sheet given as a grid of points; can be sampled anywhere for fuzz, stitches and props"""
    def __init__(s,name,P,UV,mat):
        s.P=P; s.UV=UV; ny,nx=P.shape[:2]; g=np.arange(ny*nx).reshape(ny,nx)
        f=np.stack([g[:-1,:-1],g[:-1,1:],g[1:,1:],g[1:,:-1]],-1).reshape(-1,4); m=nx*3//5; sg=1 if np.cross(P[ny//2,m+1]-P[ny//2,m],P[ny//2+1,m]-P[ny//2,m])[2]>0 else -1
        if sg<0: f=f[:,::-1]
        s.o=obj(name,P.reshape(-1,3),f,mat,UV.reshape(-1,2)); 
        n=np.cross(np.gradient(P,axis=1),np.gradient(P,axis=0)); s.N=sg*n/np.maximum(np.linalg.norm(n,axis=-1,keepdims=True),1e-9)
        a=np.gradient(P,axis=1); s.A=a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-9)
    def at(s,i,j,A):   # i row, j column (floats)
        i0=np.clip(i.astype(int),0,A.shape[0]-2); j0=np.clip(j.astype(int),0,A.shape[1]-2); a=(i-i0)[:,None]; b=(j-j0)[:,None]
        return (A[i0,j0]*(1-a)+A[i0+1,j0]*a)*(1-b)+(A[i0,j0+1]*(1-a)+A[i0+1,j0+1]*a)*b
def smoothpath(pts,step=.03):
    from scipy.interpolate import PchipInterpolator, CubicSpline
    p=np.asarray(pts,float); d=np.r_[0,np.cumsum(np.maximum(np.linalg.norm(np.diff(p,axis=0),axis=1),1e-3))]
    c=CubicSpline(d,p); u=np.linspace(0,d[-1],400); q=c(u); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; n=max(5,int(L[-1]/step))
    return c(np.interp(np.linspace(0,L[-1],n),L,u))
def frames(p):
    T=np.gradient(p,axis=0); T/=np.maximum(np.linalg.norm(T,axis=1,keepdims=True),1e-9); a=np.array([.3,.2,.93]); U=np.empty_like(p); 
    u=np.cross(T[0],a); u/=np.linalg.norm(u)
    for i in range(len(p)):
        u=u-T[i]*u.dot(T[i]); u/=max(np.linalg.norm(u),1e-9); U[i]=u
    return T,U,np.cross(T,U)
def yarn(path,r,seed=0,plies=3,nf=26,pitch=None,fr=None,stray=5.,cut=(0,1),ns=None):
    """a real thread: plies twisted round each other, each made of twisted fibres, and a few stray ends"""
    g=R(seed); p=smoothpath(path,r*.33); T,U,V=frames(p); s=np.arange(len(p))*r*.33; pitch=pitch or r*7.5; fr=fr or r*.115
    out=[];rad=[]; pr=r*.52; ph0=g.uniform(0,6.3)
    for k in range(plies):
        a=ph0+2*np.pi*k/plies+2*np.pi*s/pitch; c=p+(r-pr)*1.05*(np.cos(a)[:,None]*U+np.sin(a)[:,None]*V)
        for q in range(nf):
            rr=pr*math.sqrt((q+.5)/nf)*.98; b=q*2.39996-2*np.pi*s/(pitch*.62)+.25*np.sin(s/r*1.3+q); wob=1+.10*np.sin(s/r*.9+q*1.7)
            out.append(c+(rr*wob)[:,None]*(np.cos(b)[:,None]*U+np.sin(b)[:,None]*V)); rad.append(fr*g.uniform(.8,1.25))
    n=len(p); i0=int(round(cut[0]*n)); i1=int(round(cut[1]*n))
    if i1-i0<4: return [],[]
    if (i0,i1)!=(0,n): out=[c[i0:i1] for c in out]
    for q in range(ns or int(s[-1]*stray)):
        i=min(n-1,int(g.random()*n)); m=9; L=g.uniform(1.5,5)*r; an=g.uniform(0,6.3); d=np.cos(an)*U[i]+np.sin(an)*V[i]; u=np.linspace(0,1,m)[:,None]
        bend=g.normal(0,.6,3); out.append(p[i]+d*r*.8+T[i]*u*L*g.choice([-1,1])+d*u*L*g.uniform(.1,.7)+bend*L*u*u*.7) if i0<=i<i1 else None; rad.append(fr*.45) if i0<=i<i1 else None
    return out,rad
class Bag:
    def __init__(s): s.c=[]; s.r=[]
    def add(s,cr): s.c+=cr[0]; s.r+=cr[1]; return s
    def make(s,name,mat): return hair(name,s.c,s.r,mat)
def lathe(prof,n=128):
    P=np.array(prof,float); a=np.linspace(0,2*np.pi,n,endpoint=False); v=[];f=[]; m=len(P)
    for r,z in P: v+=[(r*math.cos(q),r*math.sin(q),z) for q in a]
    for i in range(m-1):
        for j in range(n): f.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    f.append(tuple(range(n))[::-1]); f.append(tuple((m-1)*n+j for j in range(n))); return v,f
def rnd(pts,rad,k=5):   # round the corners of a 2D polyline
    out=[pts[0]]
    for a,b,c,q in zip(pts[:-2],pts[1:-1],pts[2:],rad):
        a,b,c=map(np.array,(a,b,c)); d1=a-b; d2=c-b; q1=min(q,np.linalg.norm(d1)*.48,np.linalg.norm(d2)*.48); A=b+d1/np.linalg.norm(d1)*q1; B=b+d2/np.linalg.norm(d2)*q1
        for u in np.linspace(0,1,k+1): out.append(tuple((1-u)**2*A+2*u*(1-u)*b+u*u*B))
    return out+[pts[-1]]
# ------------------------------------------------------------------ the coat
E1=2.75; E2=4.3; BRK=1.0; SP=6.4                    # panel edges, lapel break, button spacing
def wav(x,seed,s): 
    g=R(seed); return sum(g.uniform(.4,1)/(k+1)*np.sin(x*(k+1)*s+g.uniform(0,6.3)) for k in range(4))
def fold(x,y):                                        # the lie of the heavy cloth: long soft folds and a pucker at every button
    z=.28*np.sin(.16*x+.10*y+.6)+.16*np.sin(-.21*x+.17*y+1.9)+.07*np.sin(.5*x+.33*y)+.035*np.sin(1.1*x-.5*y+wav(y,3,.3))
    for k,(bx,by,a) in enumerate([(0,0,1.5),(0,SP,.7),(0,2*SP,.7),(0,-SP,.7),(0,3*SP,.7)]):
        dx=x-bx; dy=y-by; q=np.hypot(dx,dy)+1e-6; th=np.arctan2(dy,dx)
        z=z-.16*a*np.exp(-(q/.8)**2)+.05*a*np.exp(-((q-1.9)/1.3)**2)*np.cos(5*th+k*1.3+1.2*np.sin(th))
    return z
def seam(d,s,pitch=.42):                               # topstitch line: cloth pulled down at the thread, puffed between stitches
    return -.075*np.exp(-(d/.085)**2)*(1.05+.35*np.cos(2*np.pi*s/pitch))-.02*np.exp(-(d/.3)**2)
def panel(name,edge,side,mat,inner,uvo,step=.06):
    """side=+1: cloth to the left of its edge. The edge rolls round and goes back under."""
    r=.2; L=inner; s=np.r_[np.arange(0,L,step), L+np.linspace(0,np.pi*r,10), L+np.pi*r+np.linspace(.1,1.2,5)]; y=np.arange(-14,27,step); s2,Y=np.meshgrid(s,y)
    a=np.clip((s2-L)/r,0,np.pi); under=np.clip(s2-L-np.pi*r,0,None); X=np.where(s2<L,s2-L,r*np.sin(a)-under)      # 0 at the start of the roll
    Z=np.where(s2<L,0,-r*(1-np.cos(a))); x=edge-r+X if side>0 else edge+r-X; x=x+.05*wav(Y,8+side,.5)
    d=np.where(s2<L,L-s2,0); top=np.where(s2<L,1,np.clip(1-a/np.pi,0,1))
    z=Z+fold(x,Y)*1.+seam(d-.62,Y)*(s2<L)+.05*np.exp(-((d-.25)/.25)**2)*(s2<L)
    P=np.stack([x,Y,z],-1); UV=np.stack([(s2*side)/16+uvo[0],Y/16+uvo[1]],-1); return Sheet(name,P,UV,mat)
W1=wool('wool',(.68,.755,.90)); W3=wool('patchwool',(1.0,.62,.36))
left=panel('left',E1,1,W1,15.,(.03,.11)); right=panel('right',E2,-1,W1,17.,(.41,.37))
def lapel(mat):
    nv=300; v=np.linspace(0,1,nv); V=v*17.; th=.17; Lw=7.2*np.clip(V/11.5,0,None)**.86; Lw=np.minimum(Lw,7.2+0*V)+.02
    nu=130; u=np.linspace(0,1,nu); rows=[]; uvs=[]
    for k in range(nv):
        w=Lw[k]; y=BRK+V[k]*1.0; x0=E2+.02+.035*V[k]; r1=min(.34,w*.45+.02)
        # outline of the section: under -> round the roll -> across the top -> round the outer edge -> back under
        A=np.linspace(-np.pi*.5,np.pi*.5,26); sec=[(x0+r1-r1*np.cos(a),r1+r1*np.sin(a)) for a in A]
        X1=np.linspace(x0+r1,x0+w+r1,82)[1:]; q=(X1-x0-r1)/max(w,.05); q=np.clip(q,0,1); top=2*r1*(1-q)**1.5+(.20+.10*np.sin(V[k]*.5+1))*(1-(1-q)**1.5)+.05*np.sin(q*5+V[k]*.4)*q
        d=x0+w+r1-X1; top=top+seam(d-.55,V[k])*min(1,w/1.5)+.03*np.exp(-((d-.2)/.2)**2); sec+=list(zip(X1,top))
        e=np.linspace(0,np.pi,14)[1:]; sec+=[(x0+w+r1+th*.8*np.sin(a),sec[-1][1]-th*.8*(1-np.cos(a))) for a in e]
        sec+=[(x0+w+r1-.3-.0*b,top[-1]-th*1.7) for b in range(1)]; sec=np.array(sec); sec[:,1]+=fold(sec[:,0],np.full(len(sec),y))+.02
        L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(sec,axis=0),axis=1))]; rows.append(np.stack([sec[:,0],np.full(len(sec),y),sec[:,1]],-1)); a=math.radians(17); uu=L; vv=np.full(len(sec),V[k])
        uvs.append(np.stack([(uu*math.cos(a)-vv*math.sin(a))/16+.6,(uu*math.sin(a)+vv*math.cos(a))/16+.2],-1))
    return Sheet('lapel',np.array(rows),np.array(uvs),mat)
lap=lapel(W1)
# lining seen in the gap: dark walnut satin
lm=pbr('lining',(.040,.018,.010),.75,Specular_IOR_Level=.08); x,y=np.meshgrid(np.linspace(-2,12,140),np.linspace(-14,27,300)); z=-.55+.18*np.sin(x*1.5+y*.35)+.10*np.sin(2.9*x-.22*y+1)
Sheet('lining',np.stack([x,y,z],-1),np.stack([x/16,y/16],-1),lm)
# ------------------------------------------------------------------ fuzz: loose wool fibres on every surface in view
FC=[(.38,.41,.45),(.28,.30,.33),(.16,.175,.20),(.48,.49,.49),(.045,.047,.055),(.22,.23,.25)]
fz=fibre('fuzz',FC,.8); fz2=fibre('fuzzold',[(.62,.56,.47),(.5,.45,.38),(.36,.32,.27)],.9); fzp=fibre('fuzzpatch',[(.30,.19,.10),(.2,.12,.065),(.42,.28,.16)],.9)
def fuzz(sh,name,n,mat,seed,ylim=(-10,17),L=(.10,.42),lift=.10,rad=.0021,keep=None,m=8):
    g=R(seed); ny,nx=sh.P.shape[:2]; A=np.linalg.norm(np.cross(sh.P[1:,:-1]-sh.P[:-1,:-1],sh.P[:-1,1:]-sh.P[:-1,:-1]),axis=-1); yc=sh.P[:-1,:-1,1]; A=A*((yc>ylim[0])&(yc<ylim[1]))
    if keep is not None: A=A*keep(sh.P[:-1,:-1])
    n=int(n*A.sum()); k=np.searchsorted(np.cumsum(A.ravel())/A.sum(),g.random(n)); i,j=np.unravel_index(np.minimum(k,A.size-1),A.shape); i=i+g.random(n); j=j+g.random(n)
    p=sh.at(i,j,sh.P); nn=sh.at(i,j,sh.N); a=sh.at(i,j,sh.A); b=np.cross(nn,a); th=g.uniform(0,2*np.pi,n)[:,None]; d=np.cos(th)*a+np.sin(th)*b; e=np.cross(nn,d)
    ln=g.uniform(*L,n)*np.where(g.random(n)<.08,1.5,1); up=lift*np.abs(g.normal(0,1,n))*np.where(g.random(n)<.12,2.4,1); cu=g.normal(0,1.6,n); w=g.uniform(0,6.3,n); fq=g.uniform(4,11,n)
    u=np.linspace(0,1,m); q=np.empty((n,m,3),'f'); x=np.zeros((n,3))
    for k in range(m):
        h=(up*np.sin(np.pi*min(u[k]*1.0,1)*.72)+.012)[:,None]; an=(cu*u[k]+.55*np.sin(fq*u[k]+w)-.55*np.sin(w))[:,None]
        if k: x=x+(np.cos(an)*d+np.sin(an)*e)*(ln/(m-1))[:,None]
        q[:,k]=p+x+nn*h
    rr=np.repeat(rad*g.uniform(.7,1.3,n),m)*np.tile(np.linspace(1.1,.55,m),n); return hair(name,q,rr,mat)
FD=float(os.environ.get('FUZZ','230'))
fuzz(left,'fzL',FD,fz,1,keep=lambda P:P[...,0]>-9.5); fuzz(right,'fzR',FD*.8,fz,2,ylim=(-9,15),keep=lambda P:(P[...,0]<13)&((P[...,1]<BRK+4)|(P[...,0]>9))); fuzz(lap,'fzP',FD*.9,fz,3,ylim=(-9,16))
# ------------------------------------------------------------------ stitching
cot=fibre('darkthread',[(.030,.022,.016),(.055,.040,.028),(.085,.062,.042)],.6); cream=fibre('cream',[(.82,.70,.50),(.90,.80,.61),(.72,.58,.38),(.93,.85,.69)],.65,spec=.25)
def topstitch(sh,col,ylo,yhi,name,pitch=.42):
    B=Bag(); y=sh.P[:,0,1]; c=0
    for s0 in np.arange(ylo,yhi,pitch):
        i=np.interp(s0+np.linspace(-.02,pitch*.80,6),y,np.arange(len(y))); j=np.array([col(q) for q in i]); p=sh.at(i,j,sh.P); n=sh.at(i,j,sh.N); lift=np.array([-.07,.028,.05,.05,.028,-.07])[:,None]
        B.add(yarn(p+n*lift,.034,int(c),nf=7,stray=1.5)); c+=1
    return B.make(name,cot)
nxl=left.P.shape[1]; topstitch(left,lambda i:(15.-.62)/.06,-9,16,'ts1'); topstitch(right,lambda i:(17.-.62)/.06,-9,BRK-.2,'ts2')
def lapcol(i):
    row=lap.P[int(min(i,len(lap.P)-1))]; k=26+81-1; d=row[k,0]-row[:k+1,0]; return np.interp(-.55,-d[26:],np.arange(26,k+1))
topstitch(lap,lapcol,BRK+1.6,BRK+13.5,'ts3')
def surf(x,y,sh=None):  # top of the left panel (or any sheet) at x,y
    P=(sh or left).P; i=int(np.argmin(abs(P[:,0,1]-y))); k=P.shape[1]-16 if sh is None else P.shape[1]-15; return float(np.interp(x,P[i,:k,0],P[i,:k,2]) if P[i,0,0]<P[i,k-1,0] else np.interp(x,P[i,:k,0][::-1],P[i,:k,2][::-1]))
def buttonhole(y,name):
    x0=E2+.95; x1=x0+2.1; B=Bag(); g=R(int(y*10)+99); pts=[]
    for q in np.linspace(0,1,64):
        if q<.42: pts.append((mix(x1,x0+.25,q/.42),.055,0,1))
        elif q<.58: a=(q-.42)/.16*np.pi*1.5-np.pi*.25; pts.append((x0+.12-.17*math.sin(a+.0),.17*math.cos(a),-math.sin(a),math.cos(a)))
        else: pts.append((mix(x0+.25,x1,(q-.58)/.42),-.055,0,-1))
    zz=lambda x,yy: surf(x,yy,right)
    for k,(x,dy,nx,ny) in enumerate(pts):
        j=g.uniform(-.02,.02); a=np.array([x,y+dy,zz(x,y+dy)-.10]); b=np.array([x+nx*.05,y+dy+ny*.05,zz(x,y+dy)+.075]); c=np.array([x+nx*(.24+j),y+dy+ny*(.24+j),zz(x+nx*.24,y+dy+ny*.24)+.05]); d=c+np.array([nx*.03,ny*.03,-.11])
        B.add(yarn([a,b,c,d],.030,k,nf=6,stray=2.))
    B.make(name,cot); v=[(x+nx*.0,y+dy,zz(x,y)+.045) for x,dy,nx,ny in pts]; obj(name+'slit',v,[tuple(range(len(v)))],pbr('slit',(.002,.0015,.001),1.),smooth=False)
for q in(0,-SP): buttonhole(q-.1,f'bh{q}')
# ------------------------------------------------------------------ buttons
def horn(name,c0,c1,c2,seed,other=None):
    m=N(name); p=m.n('TexCoord').outputs['Object']; mp=m.n('Mapping',{0:p,1:(seed*3.1,seed*1.7,0),3:(.8,1.7,1.)}).outputs[0]
    wv=m.n('TexNoise',{0:mp,'Scale':.9,'Detail':7.,'Roughness':.62,'Distortion':1.6}).outputs[0]
    fine=m.n('TexNoise',{0:m.n('Mapping',{0:p,3:(1.4,5.5,1.)}).outputs[0],'Scale':1.6,'Detail':5.,'Distortion':.5}).outputs[0]
    f=m.n('Math',{0:wv,1:m.n('Math',{0:fine,1:.16},operation='MULTIPLY').outputs[0]},operation='ADD').outputs[0]
    col=m.ramp(f,[(.42,c0),(.60,c1),(.78,c2),(.92,c1)]); ro=m.n('MapRange',{0:fine,1:.3,2:.7,3:.22,4:.42}).outputs[0]
    if other is not None:      # cloudy buffalo horn: soft smoky patches, no grain, light goes in at the rim
        cl=m.n('TexNoise',{0:m.n('Mapping',{0:p,1:(1.7,.4,0),3:(.55,.8,.5),2:(0,0,.6)}).outputs[0],'Scale':.95,'Detail':1.5,'Roughness':.4,'Distortion':.7}).outputs[0]
        w=val(m,0.); other.append(w.outputs[0]); col=m.n('Mix',{0:w.outputs[0],6:col,7:m.ramp(cl,[(.32,(.022,.014,.010)),(.47,(.070,.040,.022)),(.60,(.165,.098,.050)),(.74,(.30,.20,.11))])},data_type='RGBA').outputs[2]
        ro=m.n('Mix',{0:w.outputs[0],2:ro,3:.2}).outputs[0]
    m.l(col,'Base Color'); m.l(ro,'Roughness')
    m.l(m.n('Bump',{'Strength':.2 if other is None else .06,'Distance':.01,'Height':fine}).outputs[0],'Normal'); m.b.inputs['Coat Weight'].default_value=.25; m.b.inputs['Coat Roughness'].default_value=.18; m.b.inputs['Subsurface Weight'].default_value=.08; m.b.inputs['Subsurface Radius'].default_value=(.2,.08,.03)
    return m.m
def button(name,rad,th,mat,holes,hr,hd,rim,dish,big=1.):
    """dished disc with a rounded rim, real holes with a softened lip"""
    prof=rnd([(.02,0),(rad*.80,0),(rad,th*.34),(rad*.985,th*.80),(rad-rim*.45,th),(rad-rim,th*.93),(rad-rim*1.55,th-dish),(.02,th-dish*1.12)],[th*.3,th*.3,th*.2,th*.22,th*.2,th*.35],7)
    v,f=lathe(prof,160); o=obj(name,v,f,mat)
    for k in range(holes):
        a=2*math.pi*k/holes+math.pi/4; c=(hd*math.cos(a),hd*math.sin(a)); zt=th-dish*1.10
        q=[(hr,-.2),(hr,zt-hr*.55)]+[(hr*(1+.55*(1-math.cos(b))),zt-hr*.55+hr*.62*math.sin(b)) for b in np.linspace(.15,1.45,6)]+[(hr*1.75,zt+.4)]
        cv,cf=lathe(q,40); co=obj('cut',[(x+c[0],y+c[1],z) for x,y,z in cv],cf,mat); m=o.modifiers.new('b','BOOLEAN'); m.object=co; m.operation='DIFFERENCE'; m.solver='EXACT'; bpy.context.view_layer.update()
        d=o.evaluated_get(bpy.context.evaluated_depsgraph_get()); me=bpy.data.meshes.new_from_object(d); o.modifiers.clear(); o.data=me; bpy.data.objects.remove(co)
    o.data.shade_smooth(); o.data.set_sharp_from_angle(angle=math.radians(38)); return o
H1=[(.0035,.0025,.002),(.013,.0068,.004),(.060,.026,.010)]
BR=1.32
def sewn(o,hd,th,dish,mat,seed,pat,r,nf=9,plies=3,lift=.02,layers=1):
    """thread in button space: for each (a,b) a stitch up through hole a, over, down hole b"""
    B=Bag(); top=th-dish*1.1; n=len(H4)
    for k,(a,b,off) in enumerate(pat):
        A=np.array(H4[a])*hd; D=np.array(H4[b])*hd; u=(D-A)/np.linalg.norm(D-A); w=np.array([-u[1],u[0]])*off; z=top+r*1.05+lift*k
        p=[(*(A+w*.5),-.25),(*(A+w*.6),top-.12),(*(A+u*.10+w),z),(*((A+D)/2+w*1.15),z+r*.5),(*(D-u*.10+w),z),(*(D+w*.6),top-.12),(*(D+w*.5),-.25)]; B.add(yarn(p,r,seed+k,nf=nf,plies=plies))
    h=B.make('th_'+o.name,mat); h.parent=o; return h
H4=[(math.cos(math.pi/4+k*math.pi/2),math.sin(math.pi/4+k*math.pi/2)) for k in range(4)]
NEAT=[(0,1,.05),(0,1,-.05),(3,2,.05),(3,2,-.05)]
def dark(name,x,y,rot,seed,mat=None,sew=True,**k):
    o=button(name,BR,.36,mat or horn('horn'+name,*H1,seed),4,.135,.40,.30,.13); 
    if sew:
        sewn(o,.40,.36,.13,cot,seed*10,NEAT,.055,nf=9)
    o.location=(x,y,surf(x,y)+.20); o.rotation_euler=(math.radians(2),math.radians(-2),rot); return o
HORN=[]; B1=dark('b1',0,SP,.12,1,mat=horn('hornb1',*H1,1,other=HORN)); B2=dark('b2',0,2*SP,-.2,2); B0=dark('b0',0,-SP,.05,3); B3=dark('b3',0,3*SP,.3,5)
# the red one: too large, glossy, crooked
rm=N('red'); p=rm.n('TexCoord').outputs['Object']; q=rm.n('TexNoise',{0:p,'Scale':2.2,'Detail':3.}).outputs[0]; rm.l(rm.ramp(q,[(.3,(.34,.003,.006)),(.7,(.46,.005,.008))]),'Base Color')
scr=rm.n('TexNoise',{0:rm.n('Mapping',{0:p,3:(1.,26.,1.)}).outputs[0],'Scale':3.,'Detail':4.}).outputs[0]; rm.l(rm.n('MapRange',{0:scr,1:.35,2:.75,3:.16,4:.34}).outputs[0],'Roughness')
for a,v in {'Coat Weight':.5,'Coat Roughness':.09,'Subsurface Weight':.12}.items(): rm.b.inputs[a].default_value=v
rm.b.inputs['Subsurface Radius'].default_value=(.4,.05,.03)
RR=1.72; RED=button('red',RR,.50,rm,4,.21,.50,.36,.17); RZ=math.radians(24)
def redstitches():
    top=.50-.187; r=.088; hd=.50; L=[]
    def st(a,b,off,h,sag=0.):
        A=np.array(H4[a])*hd; D=np.array(H4[b])*hd; u=(D-A)/np.linalg.norm(D-A); w=np.array([-u[1],u[0]])
        L.append([(*(A+w*off*.5),-.25),(*(A+w*off*.7),top-.13),(*(A+u*.09+w*off),top+r+h*.8),(*((A+D)/2+w*(off+sag)),top+r*1.35+h),(*(D-u*.09+w*off*.8),top+r+h*.8),(*(D+w*off*.6),top-.13),(*(D+w*off*.5),-.25)])
    st(0,1,.05,0); st(0,1,-.10,.03,-.05); st(1,2,.04,.05); st(3,2,-.06,.02,-.10); st(0,2,.02,.17,.10); st(1,3,-.05,.26,-.06); st(3,0,.07,.04,.12)
    # the beginner's mistake: the last stitches go over the rim and into the wool
    for a,ang,rr,h in((1,128,2.12,.0),(3,-39,2.30,.03),(3,-52,2.18,.0)):
        A=np.array(H4[a])*hd; e=np.array([math.cos(math.radians(ang)),math.sin(math.radians(ang))])
        L.append([(*A,-.2),(*A,top-.1),(*(A+e*.16),top+r*1.2+h),(*(e*(RR-.45)),.50+r*.8+h),(*(e*(RR-.12)),.50+r*.55+h),(*(e*(RR+.06)),.30),(*(e*(RR+.17)),.02),(*(e*rr),-.17),(*(e*(rr+.1)),-.55)])
    return L
RST=redstitches()
def loosened(k,lam):          # every loop stands up and leans its own way
    p=np.array(RST[k],float); n=len(p); u=np.linspace(0,1,n); w=np.sin(np.pi*u)**1.2; g=R(400+k); a=g.uniform(0,6.3); h=(.55 if k<7 else .42)*g.uniform(.7,1.25)
    p[:,2]+=lam*h*w; p[:,0]+=lam*.32*math.cos(a)*w; p[:,1]+=lam*.32*math.sin(a)*w; return p
def threadbag(lam=0.,cuts=None,skip=()):
    B=Bag()
    for k in range(len(RST)):
        c=(0,1) if cuts is None else cuts[k]
        if k in skip or c[1]-c[0]<.02: continue
        B.add(yarn(loosened(k,lam) if lam else RST[k],.088,k if k<7 else 13+k,nf=24,fr=.0085,cut=c,ns=11))
    return B
RT=threadbag().make('redthread',cream); RT.parent=RED
DYN=bpy.data.objects.new('dyn',bpy.data.hair_curves.new('dyn')); C.link(DYN)
def setdyn(o,bag):            # thread that is moving: its hair is made again for this frame
    old=o.data; h=bpy.data.hair_curves.new('d')
    if bag.c:
        h.add_curves([len(c) for c in bag.c]); P=np.concatenate([np.asarray(c,'f') for c in bag.c]); h.attributes['position'].data.foreach_set('vector',P.ravel()); a=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT'); a.data.foreach_set('value',np.repeat(np.asarray(bag.r,'f'),[len(c) for c in bag.c])); h.materials.append(cream)
    o.data=h; bpy.data.hair_curves.remove(old)
# the loose tail with a clumsy knot, lying on the wool
def onwool(xy,h,sh=None): return [(x,y,surf(x,y,sh)+k) for (x,y),k in zip(xy,h)]
kx,ky=-1.62,-1.72; TAILP=(onwool([(-1.0,-1.1),(-1.35,-1.45),(kx,ky),(-2.0,-2.15),(-2.55,-2.2),(-2.95,-2.7),(-2.7,-3.25),(-3.05,-3.7)],[.0,.12,.16,.11,.10,.14,.10,.12]))
a=np.linspace(0,4.4*np.pi,26); KNOTP=[(kx+(.17+.02*math.sin(q*1.7))*math.cos(q),ky+.17*math.sin(q)*.8,surf(kx,ky)+.17+.10*math.sin(q*.5+.4)+.05*math.cos(q)) for q in a]
def tailbag(u=1.):            # pulled out from under the button; the knot closes when the end has passed it
    B=Bag(); B.add(yarn(TAILP,.088,77,nf=24,fr=.0085,cut=(0,u),ns=34)); k=ss(u,.45,.9)
    if k>0: B.add(yarn(KNOTP,.080,78,nf=22,fr=.0085,cut=(0,k),ns=12))
    return B
TAIL=tailbag().make('tail',cream)
class Grow:
    """hair that can grow and go: every point has a moment (0..1) at which it appears"""
    def __init__(s,o,seed=0,key=None,soft=.25):
        a=o.data.attributes['radius'].data; s.o=o; s.r=np.empty(len(a),'f'); a.foreach_get('value',s.r); n=len(o.data.curves); sz=np.array([c.points_length for c in o.data.curves]); s.k=np.repeat(R(seed).random(n) if key is None else np.asarray(key),sz).astype('f'); s.e=soft; s.v=1.
    def set(s,v):
        v=float(min(1,max(0,v))); s.o.hide_render=v<=0
        if abs(v-s.v)<1e-4 or v<=0: return
        s.v=v; s.o.data.attributes['radius'].data.foreach_set('value',s.r*np.clip((v*(1+s.e)-s.k)/s.e,0,1)); s.o.data.update_tag()
def fadeable(m):              # a value that dissolves the material
    t=m.node_tree; out=next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL'); src=out.inputs[0].links[0].from_socket; x=t.nodes.new('ShaderNodeMixShader'); tr=t.nodes.new('ShaderNodeBsdfTransparent'); v=t.nodes.new('ShaderNodeValue'); v.outputs[0].default_value=1.
    t.links.new(v.outputs[0],x.inputs[0]); t.links.new(tr.outputs[0],x.inputs[1]); t.links.new(src,x.inputs[2]); t.links.new(x.outputs[0],out.inputs[0]); return v.outputs[0]
Z00=surf(0,0)
def redpose(dx=0,dy=0,dz=0,tilt=(4,-5),rz=0.):
    RED.location=(.25+dx,-.12+dy,Z00+.30+dz); RED.rotation_euler=(math.radians(tilt[0]),math.radians(tilt[1]),RZ+rz)
redpose()
exec(compile(open(HERE+'/props.py').read(),'props.py','exec'))
exec(compile(open(HERE+'/story.py').read(),'story.py','exec'))
