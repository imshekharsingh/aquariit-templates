"""Foil that runs off a roll: a strip worked out as a few long chains side by side (gravity, stiffness, table, roll, itself), then joined into one sheet. Plain numpy, the same on every machine."""
import numpy as np
DS=.42
def chain(roll,length,T,fps=24,seed=0,tug=None,n=345,sub=12,it=36):
    """roll(t) -> centre y, z, radius. length(t) = foil that has left the roll. Returns [picture][node] = y,z with node 0 = the free end; nodes still on the roll sit at its lip."""
    r=np.random.RandomState(seed); w=r.rand(6)*6.28; P=np.zeros((n,2)); y,z,R=roll(0); out=[]; h=1/fps/sub
    m0=max(4,int(length(0)/DS)); a=np.arange(n)*DS
    lip=lambda t: np.array([roll(t)[0]-.3*roll(t)[2],roll(t)[1]+.95*roll(t)[2]])
    q=lip(0); k=np.arange(m0)[::-1]; s=k*DS; P[:]=q; P[:m0,0]=q[0]-s*.62+1.1*np.sin(s*.55+w[0]*.25); P[:m0,1]=np.maximum(.1,q[1]+s*.75*np.exp(-s/9)*1.3-np.maximum(0,s-8)*.42+.7*np.sin(s*.8+w[1]*.2)); V=np.zeros_like(P); V[:m0,0]=-30*(s/s.max())-10; V[:m0,1]=20*np.sin(np.pi*s/s.max())
    for f in range(int(T*fps)+2):
        out.append(P.copy())
        for u in range(sub):
            t=(f+u/sub)/fps; m=max(4,min(n-1,int(length(t)/DS))); Q=P.copy(); V[:m,1]-=981*.13*h; air=np.exp(-h*(2.2+1.2*np.sin(a[:m]*.25+w[2]))); V[:m]*=air[:,None]; V[:m,0]+=h*70*np.sin(a[:m]*.33+w[3]+t*4)*(P[:m,1]>.6)
            if tug: V[:3]+=np.array(tug(t))*h
            P[:m]+=V[:m]*h; L=lip(t); P[m:]=L; y,z,R=roll(t)
            for i in range(it):
                P[m]=L; w0=np.ones(m+1); w0[m]=0
                for b in (0,1):
                    d=P[b+1:m+1:2]-P[b:m:2][:len(P[b+1:m+1:2])]; l=np.linalg.norm(d,axis=1)+1e-9; wa=w0[b:m:2][:len(l)]; wb=w0[b+1:m+1:2]; c=(d*((l-DS)/l/np.maximum(wa+wb,1e-9))[:,None]); P[b:m:2][:len(l)]+=c*wa[:,None]; P[b+1:m+1:2]-=c*wb[:,None]
                if i%3==0:      # stiff: a bend opens again
                    d=P[4:m+1]-P[:m-3]; l=np.linalg.norm(d,axis=1)+1e-9; g=np.minimum(0,l-DS*3.3)/l*.22; c=d*g[:,None]; P[:m-3]+=c; P[4:m+1]-=c
                P[:m,1]=np.maximum(P[:m,1],.05)
                d=P[:m]-(y,z); l=np.linalg.norm(d,axis=1)+1e-9; k=(l<R+.12)&(np.arange(m)<m-5); P[:m][k]=np.array((y,z))+d[k]/l[k][:,None]*(R+.12)
            D=P[:m,None]-P[None,:m]; l=np.sqrt((D**2).sum(2))+1e-9; ij=np.abs(np.subtract.outer(np.arange(m),np.arange(m))); k=(l<.5)&(ij>5); c=np.where(k,(.5-l)/l*.25,0)[:,:,None]*D; P[:m]+=c.sum(1).clip(-.15,.15); P[:m,1]=np.maximum(P[:m,1],.05)
            V=(P-Q)/h; g=(P[:,1]<.09); V[g,0]*=np.exp(-h*16); s_=np.linalg.norm(V,axis=1); V*=np.minimum(1,110/np.maximum(s_,1e-6))[:,None]; V[m:]=0
    return np.array(out)
