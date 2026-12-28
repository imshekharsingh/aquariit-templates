"One smooth skin round the points of a worked-out sauce (sauce.py)."
import numpy as np
def skin(X,lo,hi,h=.11,soft=1.25,level=.42,dx=.2):
    "one smooth closed skin round the points -> vertices, faces"
    from scipy.ndimage import gaussian_filter
    from skimage.measure import marching_cubes
    lo=np.array(lo,float); n=np.ceil((np.array(hi)-lo)/h).astype(int)+1; q=(X.astype('f8')-lo)/h; i=np.floor(q).astype(int); f=q-i; ok=((i>=1)&(i<n-2)).all(1); i,f=i[ok],f[ok]; G=np.zeros(n)
    for a in(0,1):
        for b in(0,1):
            for c in(0,1): np.add.at(G,(i[:,0]+a,i[:,1]+b,i[:,2]+c),np.abs(1-a-f[:,0])*np.abs(1-b-f[:,1])*np.abs(1-c-f[:,2]))
    G=gaussian_filter(G,soft*dx/2/h)/( (h/(dx/2))**3 ); G=gaussian_filter(np.minimum(G,1.),.8*dx/2/h)
    if G.max()<level: return None
    v,fa,_,_=marching_cubes(G,level); return (v*h+lo).astype('f4'),fa[:,::-1].astype('i4')
