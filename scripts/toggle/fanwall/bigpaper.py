"""A thin sheet of paper taped to a wall, and the wind that takes it: position-based cloth, stiff in its plane, soft in bending. paper.py <out.npy>"""
import numpy as np,sys,time
X0,X1,Z0,Z1=-34.,34.,1.,82.; NX,NZ=40,48; F=75; SUB=8; IT=22; WALL=-.09
def run(seed=2):
    rng=np.random.default_rng(seed); gx,gz=np.meshgrid(np.linspace(X0,X1,NX),np.linspace(Z0,Z1,NZ)); P=np.stack([gx,np.full_like(gx,WALL),gz],-1); Q=P.copy(); dt=1/30/SUB; out=[]
    def pairs(di,dj):          # independent sets, so each can be solved at once
        a=[];
        for c in range(2 if abs(di)+abs(dj)<=2 else 4): a.append(c)
        return a
    cons=[]
    for di,dj,k in((0,1,1.),(1,0,1.),(1,1,.9),(1,-1,.9),(0,2,.10),(2,0,.10),(0,4,.05),(4,0,.05)):
        i,j=np.mgrid[0:NZ,0:NX]; ok=(i+di<NZ)&(j+dj<NX)&(j+dj>=0); i,j=i[ok],j[ok]; key=((i//max(di,1))%2 if di else (j//max(abs(dj),1))%2)
        for c in(0,1):
            m=key==c; a=(i[m]*NX+j[m]); b=((i[m]+di)*NX+j[m]+dj); cons.append((a,b,np.linalg.norm(P.reshape(-1,3)[a]-P.reshape(-1,3)[b],axis=1),k))
    pin0=P[-1,1].copy(); pin1=P[-1,-2].copy(); ph=rng.uniform(0,6.28,8)
    for f in range(F):
        for s in range(SUB):
            t=f/30+s*dt; gust=min(1,max(0,t/.45))**1.5
            nx=np.cross(np.gradient(P,axis=1),np.gradient(P,axis=0)); n=nx/(np.linalg.norm(nx,axis=2,keepdims=True)+1e-9)
            w=np.stack([np.full(P.shape[:2],1.),-.09-.10*np.sin(9*t+P[...,2]*.16+ph[0])-.07*np.sin(15.*t-P[...,2]*.3+ph[1]),.05+.07*np.sin(3*t+ph[2])*np.ones(P.shape[:2])],-1)*300*gust
            lee=np.clip((WALL-P[...,1])/3.,0,1)                                   # wind only works on what stands off the wall
            edge=np.exp(-(P[...,0]*0+np.linspace(0,1,NX)[None])/.10)*np.exp(-((np.linspace(0,1,NZ)[:,None]-.22)/.35)**2)
            v=(P-Q)/dt; rel=w-v; pn=(rel*n).sum(-1,keepdims=True); acc=n*pn*np.abs(pn)*.028*np.maximum(lee,.0)[...,None]+rel*.35*lee[...,None]; acc[...,1]-=gust*edge*260*(1-.6*lee); acc[...,2]-=420.*(.25+.75*lee)*.55
            N=P+(P-Q)*.996+np.clip(acc,-5200,5200)*dt*dt; Q=P; P=N; R=P.reshape(-1,3)
            for _ in range(IT):
                for a,b,L,k in cons:
                    d=R[b]-R[a]; l=np.linalg.norm(d,axis=1)+1e-9; c=(d*((l-L)/l*.5*k)[:,None]); R[a]+=c; R[b]-=c
                np.minimum(P[...,1],WALL,out=P[...,1]); fl_=-17.-60*np.clip((P[...,0]-6)/16,0,1)-60*np.clip((P[...,2]-46)/14,0,1); np.maximum(P[...,1],fl_,out=P[...,1])
                if t<.50: P[-1,0:3]+= (np.stack([np.linspace(X0,X1,NX)[0:3],np.full(3,WALL),np.full(3,Z1)],-1)-P[-1,0:3])
                if t<.72: P[-1,-3:]+= (np.stack([np.linspace(X0,X1,NX)[-3:],np.full(3,WALL),np.full(3,Z1)],-1)-P[-1,-3:])
        out.append(P.astype('f4').copy())
    return np.array(out)
if __name__=='__main__':
    t=time.time(); a=run(); np.save(sys.argv[1],a); print(round(time.time()-t,1),'s; ends at x',a[-1,...,0].min(), 'stretch',np.linalg.norm(a[60,:,1:]-a[60,:,:-1],axis=-1).max()/(68/39))
    for f in(5,10,15,20,25,30,35,40,50,60,74): print(f,'x %.0f..%.0f y %.0f..%.0f z %.0f..%.0f'%tuple(q for i in(0,1,2) for q in(a[f,...,i].min(),a[f,...,i].max())))
