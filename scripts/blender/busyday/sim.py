"""Marbles rolling down a tilted board, seen from above: x right, y up the slope. Flat 2D physics, fixed seeds, so every machine makes the same film."""
import numpy as np
RB,RA=.27,.38                                   # visitor who looks, visitor who buys (too big for the holes)
SLOT,TOPF,NECK,DOOR=.47,6.2,2.7,1.02            # half width of the slot; funnel top and neck; the machine's door
HOLE=.335; HX=.84
def holes(y0=8.62,rows=3,dy=.68):
    return np.array([(x+(HX/2 if r%2 else 0),y0+r*dy) for r in range(rows) for x in np.arange(-4.2,4.21-(HX/2 if r%2 else 0),HX)])
SEG=np.array([[-4.7,TOPF,-SLOT,NECK],[4.7,TOPF,SLOT,NECK],[-SLOT,NECK,-SLOT,-1],[SLOT,NECK,SLOT,-1]])
def run(spawn,seconds,serve,plate=False,fps=24,sub=20,seed=1):
    """spawn: [(t,x,big)]; serve(k,t) -> seconds the machine needs for its k-th visitor, None = never again.
    returns pos[f,n,3], rot[f,n,4], served times, caught [(t,hole)]"""
    rng=np.random.default_rng(seed); n=len(spawn); T=np.array([s[0] for s in spawn]); big=np.array([s[2] for s in spawn],bool); r=np.where(big,RA,RB)
    p=np.array([[s[1],19.6] for s in spawn],float); v=np.zeros((n,2)); v[:,1]=-3.; v[:,0]=rng.normal(0,.5,n); z=r.copy(); vz=np.zeros(n); st=np.zeros(n,int)   # 0 waiting 1 rolling 2 in a hole 3 taken 4 gone
    q=np.tile([1.,0,0,0],(n,1)); q=rng.normal(size=(n,4)); q/=np.linalg.norm(q,axis=1)[:,None]
    H=holes(); P=[];Q=[];served=[];caught=[]; free=0.; k=0; dt=1/fps/sub; tgt=np.zeros((n,2))
    for f in range(int(seconds*fps)):
        for s in range(sub):
            t=f/fps+s*dt; st[(st==0)&(T<=t)]=1; a=np.where(st==1)[0]
            v[a,1]-=5.2*dt; v[a]*=1-.32*dt; old=p[a].copy(); p[a]+=v[a]*dt
            for _ in range(3):
                if len(a)>1:
                    d=p[a][:,None]-p[a][None]; L=np.sqrt((d**2).sum(-1))+1e-9; R=r[a][:,None]+r[a][None]; o=np.triu(R-L,1); I,J=np.where(o>0)
                    if len(I):
                        nn=d[I,J]/L[I,J][:,None]; w=o[I,J][:,None]*.5*nn*.9; np.add.at(p,a[I],w); np.add.at(p,a[J],-w)
                x,y=p[a].T; p[a,0]=np.clip(x,-4.62+r[a],4.62-r[a])
                for x0,y0,x1,y1 in SEG:
                    A=np.array([x0,y0]);B=np.array([x1,y1]);ab=B-A; u=np.clip(((p[a]-A)@ab)/(ab@ab),0,1); c=A+u[:,None]*ab; d=p[a]-c; nrm=np.array([-ab[1],ab[0]])/np.hypot(*ab); nrm*=np.sign(nrm[0])*(-1 if x0>0 else 1) if nrm[0] else 1
                    sd=(d*nrm).sum(1); m=(sd<r[a])&(u<1)&(u>0)&(sd>-1.2); p[a[m]]+=((r[a]-sd)[m])[:,None]*nrm
                p[a,1]=np.maximum(p[a,1],DOOR+r[a])
            nv=(p[a]-old)/dt; sp=np.hypot(*nv.T); hit=(np.abs(np.abs(p[a,0])-(4.62-r[a]))<1e-3); nv[hit,0]=-np.sign(p[a][hit,0])*rng.uniform(.25,1.1,hit.sum()); nv*=np.minimum(1,9/np.maximum(sp,1e-9))[:,None]; v[a]=nv
            # rolling
            w=np.c_[-v[a,1],v[a,0],np.zeros(len(a))]/r[a][:,None]; dq=np.c_[np.ones(len(a)),w*dt/2]; b=q[a]; w0,x0,y0,z0=dq.T; w1,x1,y1,z1=b.T
            b=np.c_[w0*w1-x0*x1-y0*y1-z0*z1,w0*x1+x0*w1+y0*z1-z0*y1,w0*y1-x0*z1+y0*w1+z0*x1,w0*z1+x0*y1-y0*x1+z0*w1]; q[a]=b/np.linalg.norm(b,axis=1)[:,None]
            if plate and len(a):
                d=np.sqrt(((p[a][:,None]-H[None])**2).sum(-1)); h=d.argmin(1); m=(d.min(1)<HOLE*.92)&~big[a]
                for i,hh in zip(a[m],h[m]): st[i]=2; tgt[i]=H[hh]; caught.append((t,int(hh)))
            c=st==2; vz[c]-=26*dt; z[c]+=vz[c]*dt; lim=HOLE-r+.0; d=tgt[c]-p[c]; p[c]+=d*min(1,18*dt); st[c&(z<-.72)]=4
            # the machine takes the visitor at its door
            m=[i for i in a if p[i,1]<DOOR+r[i]+.05 and abs(p[i,0])<SLOT]
            if m and t>=free:
                need=serve(k,t)
                if need is None: free=1e9
                else: i=m[0]; st[i]=3; served.append((t,int(i))); free=t+need; k+=1
            c=st==3; p[c,1]-=2.4*dt; st[c&(p[:,1]<-1.2)]=4
        pp=np.c_[p,z]; pp[(st==0)|(st==4)]=[0,60,-30]; P.append(pp.copy()); Q.append(q.copy())
    return np.array(P),np.array(Q),served,caught,big
def crowd(t0,t1,n,seed,every=11):
    rng=np.random.default_rng(seed); u=np.sort(rng.random(n)); t=t0+(t1-t0)*u**.8
    return [(float(a),float(rng.uniform(-4.1,4.1)),i%every==every//2) for i,a in enumerate(t)]
