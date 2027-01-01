"Sculpting with smooth distance fields -> meshes with exact normals. Points are (N,3) float32 arrays."
import numpy as np, bpy
from skimage.measure import marching_cubes
def rot(ax,deg):
    a=np.radians(deg); c,s=np.cos(a),np.sin(a)
    return {'x':np.array([[1,0,0],[0,c,-s],[0,s,c]]),'y':np.array([[c,0,s],[0,1,0],[-s,0,c]]),'z':np.array([[c,-s,0],[s,c,0],[0,0,1]])}[ax]
def ell(c,r,R=None):
    c=np.array(c,float); r=np.array(r if np.ndim(r) else (r,)*3,float)
    def f(p):
        q=p-c
        if R is not None: q=q@R
        k0=np.linalg.norm(q/r,axis=1); k1=np.linalg.norm(q/(r*r),axis=1)+1e-9; return k0*(k0-1)/k1
    return f
def cap(a,b,r0,r1=None):
    a,b=np.array(a,float),np.array(b,float); r1=r0 if r1 is None else r1; d=b-a; L=d@d
    def f(p):
        h=np.clip((p-a)@d/L,0,1); return np.linalg.norm(p-a-h[:,None]*d,axis=1)-(r0+(r1-r0)*h)
    return f
def torus(c,R0,r,R=None,s=(1,1,1)):
    c=np.array(c,float); s=np.array(s,float)
    def f(p):
        q=p-c
        if R is not None: q=q@R
        q=q/s; return np.hypot(np.hypot(q[:,0],q[:,1])-R0,q[:,2])-r
    return f
def rbox(c,h,r,R=None):
    c=np.array(c,float); h=np.array(h,float)-r
    def f(p):
        q=p-c
        if R is not None: q=q@R
        q=np.abs(q)-h; return np.linalg.norm(np.maximum(q,0),axis=1)+np.minimum(q.max(1),0)-r
    return f
def plane(n,d):
    n=np.array(n,float); n/=np.linalg.norm(n); return lambda p:p@n-d
def _smin(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*h*k/6
def U(k,*fs):
    def f(p):
        d=fs[0](p)
        for g in fs[1:]: d=_smin(d,g(p),k)
        return d
    return f
def sub(k,a,*bs):
    def f(p):
        d=a(p)
        for g in bs: d=-_smin(-d,g(p),k)
        return d
    return f
def inter(k,a,b): return lambda p:-_smin(-a(p),-b(p),k)
def off(a,o): return lambda p:a(p)-o
def mirror(f,ax=1):
    def g(p): q=p.copy(); q[:,ax]=np.abs(q[:,ax]); return f(q)
    return g
def sculpt(name,f,lo,hi,res,m=None,parent=None,lim=None):
    lo,hi=np.array(lo,float),np.array(hi,float); n=np.ceil((hi-lo)/res).astype(int)+1
    ax=[lo[i]+np.arange(n[i])*res for i in range(3)]
    # coarse pass first so only cells near the surface are evaluated finely
    st=4; G=np.full(n,1.,np.float32)
    c=[a[::st] for a in ax]; P=np.stack(np.meshgrid(*c,indexing='ij'),-1).reshape(-1,3); D=f(P).reshape([len(x) for x in c])
    big=np.repeat(np.repeat(np.repeat(D,st,0),st,1),st,2)[:n[0],:n[1],:n[2]]; G[:]=big
    I=np.argwhere(np.abs(big)<st*res*2.6)
    for s in range(0,len(I),400000):
        J=I[s:s+400000]; G[J[:,0],J[:,1],J[:,2]]=f(lo+J*res)
    v,t,_,_=marching_cubes(G,0.); v=lo+v*res
    e=res*.4; g=np.stack([f(v+np.eye(3)[i]*e)-f(v-np.eye(3)[i]*e) for i in range(3)],1); L=np.linalg.norm(g,axis=1,keepdims=True)+1e-9; g/=L
    for _ in range(2): d_=f(v)[:,None]/np.maximum(L/(2*e),.3); v=v-(d_ if lim is None else np.clip(d_,-lim*res,lim*res))*g      # project onto the true surface
    me=bpy.data.meshes.new(name); me.vertices.add(len(v)); me.vertices.foreach_set('co',v.astype(np.float32).ravel())
    t=t[:,::-1] if np.einsum('ij,ij->',np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]),g[t[:,0]])<0 else t
    me.loops.add(t.size); me.loops.foreach_set('vertex_index',t.ravel().astype(np.int32)); me.polygons.add(len(t)); me.polygons.foreach_set('loop_start',np.arange(0,t.size,3,dtype=np.int32))
    me.update(calc_edges=True); me.shade_smooth(); me.normals_split_custom_set_from_vertices(g)
    if m: me.materials.append(m)
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); o.parent=parent; return o
