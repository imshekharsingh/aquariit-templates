# single-stroke cursive "hello" as a smooth path (x right, y up)
import numpy as np
from scipy.interpolate import splprep,splev
P=[(-.25,.05),(.1,.35),(.42,1.1),(.55,1.75),(.42,1.98),(.27,1.7),(.24,1.0),(.22,.02),(.3,.45),(.52,.78),(.72,.62),(.72,.2),(.85,.02),(1.08,.2),(1.36,.5),(1.4,.76),(1.22,.8),(1.12,.45),(1.24,.08),(1.5,.06),(1.78,.45),(2.06,1.2),(2.12,1.8),(1.97,1.97),(1.84,1.6),(1.84,.6),(1.95,.06),(2.18,.12),(2.42,.55),(2.68,1.3),(2.72,1.82),(2.57,1.97),(2.45,1.6),(2.45,.6),(2.56,.06),(2.8,.1),(3.0,.42),(3.2,.74),(3.42,.78),(3.2,.74),(3.05,.4),(3.2,.05),(3.5,.08),(3.64,.40),(3.60,.66),(3.42,.80),(3.34,.70),(3.46,.60),(3.75,.62),(4.1,.74),(4.5,.98)]
def path(n=900):
    p=np.array(P); p[:,0]+=p[:,1]*.12
    q,_=splprep(p.T,s=0.004,k=3); u=np.linspace(0,1,6000); x=np.array(splev(u,q)).T
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(x,axis=0).T))]; s=np.linspace(0,d[-1],n)
    return np.c_[np.interp(s,d,x[:,0]),np.interp(s,d,x[:,1])],d[-1]
if __name__=='__main__':
    from PIL import Image,ImageDraw
    x,L=path(); print(L); im=Image.new('RGB',(1200,600),'white'); ImageDraw.Draw(im).line([(80+220*a,520-220*b) for a,b in x],fill='navy',width=14,joint='curve'); im.save('hello.png')
