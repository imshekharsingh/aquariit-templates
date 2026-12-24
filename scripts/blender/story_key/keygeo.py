"solid shapes as distance fields -> smooth worn meshes; ropes, knitting"
from keylib import *
from scipy.ndimage import gaussian_filter
from skimage.measure import marching_cubes
class F:  # sdf helpers on arrays
    @staticmethod
    def su(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
    @staticmethod
    def ss(a,b,k): return -F.su(-a,b,k)          # a minus b
    @staticmethod
    def box(x,y,z,c,h,r):
        q=[np.abs(p-o)-(e-r) for p,o,e in zip((x,y,z),c,h)]; return np.sqrt(sum(np.maximum(p,0)**2 for p in q))+np.minimum(np.maximum(np.maximum(q[0],q[1]),q[2]),0)-r
    @staticmethod
    def cyl(rad,a,ra,h,r):                      # rounded cylinder: radial distance, axial offset
        q0=rad-(ra-r); q1=np.abs(a)-(h-r); return np.sqrt(np.maximum(q0,0)**2+np.maximum(q1,0)**2)+np.minimum(np.maximum(q0,q1),0)-r
def solid(name,fn,lo,hi,h,m,sig=.05,noise=0,seed=1):
    ax=[np.arange(a,b+h,h,dtype='f4') for a,b in zip(lo,hi)]; x,y,z=np.meshgrid(*ax,indexing='ij'); d=fn(x,y,z).astype('f4')
    if noise:
        R=np.random.default_rng(seed); q=gaussian_filter(R.standard_normal(d.shape).astype('f4'),.13/h); d+=q/q.std()*noise; q=gaussian_filter(R.standard_normal(d.shape).astype('f4'),.035/h); d+=q/q.std()*noise*.3
    v,f,_,_=marching_cubes(d,0.); occ=np.clip(.5-d/(2*h),0,1); c=gaussian_filter(occ,sig/h)-.5; c2=gaussian_filter(occ,3.2*sig/h)-.5
    from scipy.ndimage import map_coordinates
    k=map_coordinates(c,v.T,order=1); k2=map_coordinates(c2,v.T,order=1); p=v*h+np.array(lo)
    me=bpy.data.meshes.new(name); me.vertices.add(len(p)); me.vertices.foreach_set('co',p.astype('f4').ravel())
    f=f[:,::-1]; n=len(f); me.loops.add(n*3); me.loops.foreach_set('vertex_index',f.ravel().astype('i4')); me.polygons.add(n); me.polygons.foreach_set('loop_start',np.arange(0,n*3,3,dtype='i4')); me.update(calc_edges=True); me.validate()
    a=me.color_attributes.new('curv','FLOAT_COLOR','POINT'); C=np.stack([np.clip(-k*4.2,0,1),np.clip(k*5,0,1),np.clip(k2*3.2,0,1),np.ones_like(k)],1); a.data.foreach_set('color',C.astype('f4').ravel())
    me.materials.append(m); me.shade_smooth(); o=link(bpy.data.objects.new(name,me)); print(name,len(p),'verts',flush=True); return o
def frames(P,cyc=False):
    P=np.array(P,float); T=np.gradient(P,axis=0) if not cyc else np.roll(P,-1,0)-np.roll(P,1,0); T/=np.linalg.norm(T,axis=1)[:,None]
    u=np.cross(T[0],(0,.3,1.)) ; u/=np.linalg.norm(u); U=[u]
    for i in range(1,len(P)): w=U[-1]-T[i]*(U[-1]@T[i]); U.append(w/np.linalg.norm(w))
    U=np.array(U); return P,T,U,np.cross(T,U)
def resample(P,step):
    P=np.array(P,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; from scipy.interpolate import CubicSpline
    t=np.linspace(0,s[-1],max(4,int(s[-1]/step))); return CubicSpline(s,P)(t),t
def curves(name,L,r,m,parent=None,res=2,rad=None):
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=res; c.use_fill_caps=True
    for i,p in enumerate(L):
        s=c.splines.new('POLY'); s.points.add(len(p)-1); s.points.foreach_set('co',np.c_[p,np.ones(len(p))].astype('f4').ravel()); s.use_smooth=True
        if rad is not None: s.points.foreach_set('radius',np.asarray(rad[i],'f4'))
    c.materials.append(m); o=link(bpy.data.objects.new(name,c)); o.parent=parent; return o
def rope(name,P,R,m,mf,parent=None,strands=3,yarns=6,lay=1.1,step=.035,fuzz=60,seed=2,flen=.16):
    P,s=resample(P,step); P,T,U,V=frames(P); rs=R*.52; ry=R*.30; L=[]; g=np.random.default_rng(seed); env=1+0*s
    for i in range(strands):
        a=2*math.pi*(s/lay+i/strands); C=P+rs*(np.cos(a)[:,None]*U+np.sin(a)[:,None]*V)
        N1=np.cos(a)[:,None]*U+np.sin(a)[:,None]*V; N2=np.cross(T,N1)
        for j in range(yarns):
            b=-2*math.pi*(s/(lay*.55)+j/yarns)+g.normal(0,.12); w=ry*(1+.05*np.interp(s,np.linspace(0,s[-1],30),g.normal(0,1,30)))
            L.append(C+(w*np.cos(b))[:,None]*N1+(w*np.sin(b))[:,None]*N2)
        L.append(C)
    o=curves(name,L,R*.215,m,parent,1)
    n=int(fuzz*s[-1]); H=[]
    for q in range(n):
        i=g.integers(2,len(P)-2); a=g.random()*6.28; d=math.cos(a)*U[i]+math.sin(a)*V[i]; tt=T[i]*g.normal(0,1.2)+d*g.random()*.9+g.normal(0,.3,3); l=flen*g.random()**1.5+.03; c=g.normal(0,.5,3)
        H.append(np.array([P[i]+d*R*.92+tt*l*k/5+c*l*(k/5)**2 for k in range(6)]))
    if H: curves(name+'f',H,R*.018+.0012,mf,parent,0)
    return o
def knit(name,S,nu,nv,m,mf,parent=None,yr=.036,ply=2,amp=.055,fuzz=900,seed=4,rib=None,cols=None,pts=14):
    """real stockinette: every row is one yarn of interlocking loops on the surface S(u,v)->(point, normal); u 0..1 around, v 0..1 rows"""
    g=np.random.default_rng(seed); L={}
    for r in range(nv):
        th=np.linspace(0,2*math.pi*nu,nu*pts+1); 
        u=(th+ .95*np.sin(2*th))/(2*math.pi*nu)+(0 if rib is None or not rib(r) else (.13*np.sin(2*math.pi*np.linspace(0,1,len(th))*4+r*.55)+.08*np.sin(2*math.pi*np.linspace(0,1,len(th))*9+r*.9+2))/nu); hh=-np.cos(th)*.92; v=(r+.5+hh*.80+.03*np.interp(th,np.linspace(0,th[-1],nu),g.normal(0,1,nu)))/nv
        dep=-np.cos(2*th)*.5*amp*1.25; 
        if rib is not None and rib(r): dep=dep+np.where(np.floor(th/(2*math.pi)+.25)%2==0,  .50,-.50)*amp*(1+.2*np.sin(th/7.3+r))
        p,n=S(u%1.0,np.clip(v,-.02,1.02)); C=p+n*dep[:,None]; C,T,U,V=frames(C); s=np.arange(len(C))*.62
        L.setdefault(cols(r) if cols else 0,[])
        for q in range(ply): a=s+math.pi*2*q/ply; L[cols(r) if cols else 0].append(C+yr*.55*(np.cos(a)[:,None]*U+np.sin(a)[:,None]*V))
    for k,l in L.items(): curves(f'{name}{k}',l,yr*.62,m[k] if isinstance(m,(list,tuple)) else m,parent,1)
    H=[]
    for q in range(fuzz):
        p,n=S(np.array([g.random()]),np.array([g.random()])); d=n[0]+g.normal(0,.9,3); l=.04+.11*g.random()**2; c=g.normal(0,.9,3)
        H.append(np.array([p[0]+n[0]*amp*.7+d*l*k/5+c*l*(k/5)**2 for k in range(6)]))
    curves(name+'fz',H,.0022,mf,parent,0)
