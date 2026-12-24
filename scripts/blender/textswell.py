"""Web reel: you turn the phone sideways and the words swell until they push each other off the screen; text-size-adjust: 100% keeps them as they were. Look: paper.py."""
from paper import *
S=start(); UI=os.path.join(os.path.dirname(os.path.abspath(__file__)),'ui-textswell'); NF=int(os.environ.get('TS_FRAMES','434'))
pic=lambda n,*a: tex(f'{UI}/{n}.png',*a); ease=smooth; C=colours()
# --- when things happen (s), from the word times of the voice take
B=dict(turns=[(-.3,.4,1),(2.35,3.05,-1),(4.4,5.1,1),(13.35,14.0,-1),(14.6,15.3,1)],swell=[.2,5.4],calm=[2.3],code=11.1,fix=12.75,shove=[1.25,6.3,8.5,9.15],slip=7.05)
CY,Z=1.35,.02; PH=.36
def side(t):
    "0 upright, 1 on its side"
    v=0.
    for a,b,d in B['turns']: v+=d*ease(t,a,b)
    return v
def big(i,t):
    "how much the words have grown: 0 as written, 1 swollen; each pops a little after the one above"
    v=0.
    for a in B['swell']:
        q=t-a-.09*i; v+=0 if q<0 else 1-math.exp(-8*q)*math.cos(13*q)
    for a in B['calm']: v-=ease(t,a,a+.4)
    q=t-B['fix']-.11*i; v-=0 if q<0 else 1-math.exp(-9*q)*math.cos(12*q)
    return max(-.2,v)
def shove(i,t):
    "one more push that runs down the lines and springs back"
    return sum(.17*math.exp(-3.2*q)*math.sin(8*q) for a in B['shove'] if (q:=t-a-.10*i)>0)
phone=slab('phone',5.6*1.12,9.8*1.0,.95,PH,pic('phone'),C['slate'],(0,CY,TABLE+.03),.10); desk()
rim=rbox('rim',5.6*1.12+.34,9.8+.34,.30,1.08,C['ink'],.10,seg=24,z0=TABLE)
words=[slab(f'w{i}',4.7,1.2,.26,.16,pic(f'w{i}',.5,.1),C['butter'] if i==0 else C['slate'],b=.03) for i in range(4)]
cod=codecard(f'{UI}/code.png',10,2.4,B['code'],NF,C)
dark(-1); cam=camera(60)
SHOT=[(-3,-.2,-.25,28.5,34,13,6,.6),(3.0,-.2,-.25,28.8,33,12,5.5,.6),(8.5,-.15,-.1,30,31,10,4.5,.55),(11.0,-.1,0,31,29,9,4,.5),(12.6,0,.2,33.5,25,7,3,.5),(18,0,.2,33.8,21,5,2,.45)]
for f in range(NF):
    t=f/FPS; shot(cam,f,SHOT); place(cod,f,x=.5,y=5.5,z=2.7); s=side(t); up=math.sin(math.pi*min(1,max(0,s)))
    for o,z in((phone,TABLE+.03),(rim,0)): o.location=(0,CY,z+.9*up); o.rotation_euler=(0,0,-math.pi/2*s); key(o,f,'location','rotation_euler')
    y=[2.9-1.45*i for i in range(4)]; g=[1+(.5*big(i,t)+shove(i,t))*s for i in range(4)]; gap=[(1.24*k+.10) for k in g]; Y=1.85+.0
    for i,o in enumerate(words):
        lx=-4.45+2.35*g[i]; ly=2.6-sum(gap[:i])-.6*g[i]                                       # lying: from the left edge, one under the other
        x,yy=0+(lx-0)*s,y[i]+(ly-y[i])*s; o.location=(x,CY+yy,Z+.9*up+.10*i*max(0,big(i,t))*s); o.scale=(g[i],g[i],1); q=max(0,t-B['slip']); tip=(1-math.exp(-5*q)*math.cos(9*q))*(1-ease(t,B['fix']+.1,B['fix']+.5)) if i==3 else 0; o.location.x+=.55*tip; o.location.z-=.12*tip; o.rotation_euler=(0,0,-.10*tip); key(o,f,'location','scale','rotation_euler')      # the last line is pushed over the edge
if __name__=='__main__': main(None,'textswell')
