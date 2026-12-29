"""A thick sauce that is worked out as a real fluid with a yield point (it holds like a solid until it is pushed hard enough): the material point method
on the processor (taichi), then one smooth skin per picture. Used by ketchup.py. 1 unit = 1 cm, seconds, g = 981.
    s=Sauce(lo,hi,dx); s.wall(sdf,stick); s.fill(points); s.run(seconds,fps,out,every step: source / yield / gravity)"""
import numpy as np, os, time
os.environ.setdefault("TI_SKIP_VERSION_CHECK","ON"); import taichi as ti
ti.init(arch=ti.cpu,default_fp=ti.f32,random_seed=3,log_level=ti.ERROR)

@ti.data_oriented
class Sauce:
    def __init__(s,lo,hi,dx=.2,cap=700000,rho=1.1,sound=420.,shear=9e3):
        s.dx=dx; s.lo=np.array(lo,'f'); s.n=tuple(int(round((b-a)/dx)) for a,b in zip(lo,hi)); s.cap=cap; s.rho=rho; s.K=rho*sound**2; s.mu=shear; s.vol=(dx/2)**3; s.dt=.32*dx/(sound+130.)
        s.x=ti.Vector.field(3,ti.f32,cap); s.v=ti.Vector.field(3,ti.f32,cap); s.C=ti.Matrix.field(3,3,ti.f32,cap); s.be=ti.Matrix.field(3,3,ti.f32,cap); s.J=ti.field(ti.f32,cap); s.N=ti.field(ti.i32,())
        s.gv=ti.Vector.field(3,ti.f32,s.n); s.gm=ti.field(ti.f32,s.n); s.sd=ti.field(ti.f32,s.n); s.sn=ti.Vector.field(3,ti.f32,s.n); s.stick=ti.field(ti.f32,s.n); s.org=ti.Vector(list(map(float,lo))); s.sd.fill(9.)
        s.ys=ti.field(ti.f32,()); s.eta=ti.field(ti.f32,()); s.g=ti.Vector.field(3,ti.f32,()); s.hold=ti.field(ti.f32,()); s.hold[None]=.35; s.drop=ti.field(ti.i32,()); s.drop[None]=0; s.grip=ti.field(ti.f32,()); s.grip[None]=1.; s.ys[None]=300.; s.eta[None]=60.; s.g[None]=[0,0,-981.]
    def nodes(s): return np.stack(np.meshgrid(*[s.lo[i]+np.arange(s.n[i])*s.dx for i in range(3)],indexing='ij'),-1).reshape(-1,3).astype('f')
    def wall(s,*parts):
        "parts: (distance function, how much it holds on: 0 slides, 1 sticks); solid where the distance is below zero"
        P=s.nodes(); D=np.full(len(P),9.,'f'); K=np.zeros(len(P),'f')
        for f,k in parts: d=f(P).astype('f'); m=d<D; D[m]=d[m]; K[m]=k
        D=D.reshape(s.n); g=np.stack(np.gradient(D,s.dx),-1); g/=np.linalg.norm(g,axis=-1,keepdims=True)+1e-6; s.sd.from_numpy(D); s.sn.from_numpy(g.astype('f')); s.stick.from_numpy(K.reshape(s.n)); s.D=D
    def fill(s,X,V=(0,0,0)):
        a=s.N[None]; k=min(len(X),s.cap-a)
        if k<=0: return 0
        s._add(a,k,X[:k].astype('f'),ti.Vector(list(map(float,V)))); s.N[None]=a+k; return k
    @ti.kernel
    def _add(s,a:ti.i32,k:ti.i32,X:ti.types.ndarray(),V:ti.types.vector(3,ti.f32)):
        for i in range(k): p=a+i; s.x[p]=[X[i,0],X[i,1],X[i,2]]; s.v[p]=V; s.C[p]=ti.Matrix.zero(ti.f32,3,3); s.be[p]=ti.Matrix.identity(ti.f32,3); s.J[p]=1.
    @ti.kernel
    def step(s):
        dt,dx=s.dt,s.dx; inv=1./dx; pm=s.vol*s.rho
        for I in ti.grouped(s.gm): s.gm[I]=0.; s.gv[I]=ti.Vector.zero(ti.f32,3)
        for p in range(s.N[None]):
            if s.J[p]<=0.: continue      # it has left the picture
            q=(s.x[p]-s.org)*inv; b=ti.cast(q-.5,ti.i32); f=q-ti.cast(b,ti.f32); w=[.5*(1.5-f)**2,.75-(f-1.)**2,.5*(f-.5)**2]
            # the pressure keeps its volume; the shape keeps a small stretch until it passes the yield point, then it flows
            pr=s.K*(s.J[p]-1.)
            if pr>0.: pr*=s.hold[None]      # it holds together when it is pulled, so a stream stretches instead of crumbling
            B=s.be[p]; dev=B-ti.Matrix.identity(ti.f32,3)*(B.trace()/3.); st=dev*s.mu+ti.Matrix.identity(ti.f32,3)*pr*s.J[p]
            A=-dt*s.vol*4.*inv*inv*st+pm*s.C[p]
            for i,j,k in ti.static(ti.ndrange(3,3,3)):
                o=ti.Vector([i,j,k]); d=(ti.cast(o,ti.f32)-f)*dx; W=w[i][0]*w[j][1]*w[k][2]; s.gv[b+o]+=W*(pm*s.v[p]+A@d); s.gm[b+o]+=W*pm
        for I in ti.grouped(s.gm):
            if s.gm[I]>0.:
                v=s.gv[I]/s.gm[I]+dt*s.g[None]; d=s.sd[I]
                if d<dx*.5:
                    n=s.sn[I]; vn=v.dot(n)
                    if vn<0.: v-=vn*n
                    k=s.stick[I]*s.grip[None]
                    if d<0.: v*=1.-k
                    else: v*=1.-.5*k
                for a in ti.static(range(3)):
                    if I[a]<3 and v[a]<0.: v[a]=0.
                    if I[a]>s.n[a]-4 and v[a]>0.: v[a]=0.
                s.gv[I]=v
        for p in range(s.N[None]):
            if s.J[p]<=0.: continue      # it has left the picture
            q=(s.x[p]-s.org)*inv; b=ti.cast(q-.5,ti.i32); f=q-ti.cast(b,ti.f32); w=[.5*(1.5-f)**2,.75-(f-1.)**2,.5*(f-.5)**2]; v=ti.Vector.zero(ti.f32,3); C=ti.Matrix.zero(ti.f32,3,3)
            for i,j,k in ti.static(ti.ndrange(3,3,3)):
                o=ti.Vector([i,j,k]); d=(ti.cast(o,ti.f32)-f)*dx; W=w[i][0]*w[j][1]*w[k][2]; g=s.gv[b+o]; v+=W*g; C+=4.*inv*inv*W*g.outer_product(d)
            s.v[p]=v; s.C[p]=C; s.x[p]+=dt*v
            if s.drop[None]>0 and s.x[p][2]<s.org[2]+4.*dx: s.J[p]=0.; continue
            for a in ti.static(range(3)): s.x[p][a]=ti.math.clamp(s.x[p][a],s.org[a]+2.5*dx,s.org[a]+(s.n[a]-3.5)*dx)
            tr=C.trace(); s.J[p]=ti.math.clamp(s.J[p]*(1.+dt*tr),.7,1.06)
            F=ti.Matrix.identity(ti.f32,3)+dt*C; B=F@s.be[p]@F.transpose(); B/=ti.max(B.determinant(),1e-6)**(1./3.)
            I1=B.trace()/3.; dev=B-ti.Matrix.identity(ti.f32,3)*I1; tau=s.mu*dev.norm(); y=s.ys[None]
            if tau>y:
                k=s.mu*dt*2./ti.max(s.eta[None],1e-3); new=(tau+k*y)/(1.+k); dev*=new/tau; B=dev+ti.Matrix.identity(ti.f32,3)*I1; B/=ti.max(B.determinant(),1e-6)**(1./3.)
            s.be[p]=B
    def run(s,T,fps,out,each=None,log=1):
        os.makedirs(out,exist_ok=True); m=int(np.ceil(1/fps/s.dt)); s.dt=1/fps/m; t=0.; a=time.time()
        for f in range(int(round(T*fps))+1):
            X=s.x.to_numpy()[:s.N[None]]; X=X[s.J.to_numpy()[:len(X)]>0]; np.save(f'{out}/p{f:04d}.npy',X.astype('f2'))
            if log and f%10==0: print('sauce',f,len(X),round(time.time()-a,1),'fast',round(float(np.abs(s.v.to_numpy()[:s.N[None]]).max()) if len(X) else 0),flush=True)
            for i in range(m):
                if each and i%8==0: each(s,t,8*s.dt)
                s.step(); t+=s.dt
