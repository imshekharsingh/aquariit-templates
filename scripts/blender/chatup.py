"""Web reel: a chat opens on last week's messages and you drag all the way down to today; column-reverse opens it on the newest one. Look: paper.py."""
from paper import *
S=start(); UI=os.path.join(os.path.dirname(os.path.abspath(__file__)),'ui-chatup'); NF=int(os.environ.get('CH_FRAMES','394'))
pic=lambda n,*a: tex(f'{UI}/{n}.png',*a); ease=smooth; C=colours()
# --- when things happen (s), from the word times of the voice take
B=dict(first=(.1,1.15),pull=[(2.62,3.2),(3.38,3.82),(3.96,4.85)],reset=7.15,code=9.55,flip=11.5,flipped=12.85)
W,H=8.2,21.5; L=3.55; MY=-.35; Z=.18; END=H-2*L                    # the long strip of messages; half of what shows; how far down the newest is
a,b,c=B['pull']; KS=spline([0,*B['first'],a[0],a[1],b[0],b[1],c[0],c[1],B['reset'],B['reset']+.55,B['flip'],B['flipped'],40],[END,END,0,0,4.8,4.8,9.8,9.8,END,END,0,0,END,END])
def scroll(t): return float(KS(t))
def strip(X,Y,t):
    s=(H/2-Y)-scroll(t)-L; y=s.copy(); z=np.full_like(X,Z); v=min(4.5,abs(scroll(t+.03)-scroll(t-.03))/.06)
    for side in(-1,1):
        out=side*s-L; wound=out>0; R=.26+.042*max(.01,float(out.max())); g=np.clip(out,0,None)/R; r=R*(1-.018*np.minimum(g,22))
        y=np.where(wound,side*(L+r*np.sin(g)),y); z=np.where(wound,Z+R-r*np.cos(g),z)
    flat=np.abs(s)<L; room=np.clip((L-np.abs(s))/1.1,0,1)
    return X,MY-y,z+flat*room*(.05*v*np.exp(-((y-1)/1.8)**2)+.018*v*np.sin(y*2.2-t*9))
slab('page',9.6,15.6,.9,.36,pic('page'),C['slate'],(0,-.3,TABLE)); desk()
sheet('chat',W,H,.12,.06,pic('chat',.6,.05),C['peach'],C['peach'],strip,NF,30,420)
touch=finger(); cod=codecard(f'{UI}/code.png',10,3.0,B['code'],NF,C)
dark(); cam=camera(60)
SHOT=[(-3,-1.5,-.35,28,39,18,8,.7),(2.6,-1.4,-.35,28.2,38,17,7.5,.65),(6.8,-.9,-.5,28.8,36,15,6.5,.6),(9.2,-.6,-.4,29.6,34,13,5,.55),(11.6,-.15,-.1,34.5,27,8,3,.5),(18,-.1,-.1,34.8,23,6,2,.45)]
def down(t): return max(ease(t,a-.2,a)*(1-ease(t,b,b+.25)) for a,b in B['pull'])
for f in range(NF):
    t=f/FPS; shot(cam,f,SHOT); place(cod,f,y=6.3,z=.7)
    d=down(t); i=max([k for k,(a,b) in enumerate(B['pull']) if t>=a-.3],default=0); a,b=B['pull'][i]; touch.location=(2.6,-2.6+(scroll(t)-scroll(a))*.95,Z+.10+1.2*(1-d)); touch.scale=(.78*d+.001,)*3; key(touch,f,'location','scale')
if __name__=='__main__': main(None,'chatup')
