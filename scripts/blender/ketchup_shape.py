"The ketchup bottle's outline and the inside of its glass: (radius, distance from the mouth)."
import numpy as np
OUT=[(1.30,0),(1.34,.05),(1.34,.35),(1.30,.45),(1.28,1.7),(1.42,1.85),(1.42,2.1),(1.34,2.25),(1.45,3.6),(1.85,5.6),(2.5,7.8),(2.95,9.6),(3.05,10.6),(3.05,18.2),(2.9,18.7),(2.5,18.95),(0,18.95)]
INN=[(0,18.6),(2.4,18.6),(2.75,18.3),(2.85,17.9),(2.85,10.6),(2.75,9.7),(2.3,7.9),(1.65,5.7),(1.25,3.6),(1.14,2.2),(1.12,.05),(1.16,0)]
def smoothprof(P,n=8):
    from scipy.interpolate import PchipInterpolator
    P=np.array(P,float); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; g=np.unique(np.r_[np.linspace(0,L[-1],len(P)*n),L]); return [tuple(p) for p in PchipInterpolator(L,P)(g)]
