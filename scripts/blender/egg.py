"""Web reel: a long message squeezes the round profile photo into an egg; with flex-shrink: 0 the photo stands firm and the words take a second line. Look: paper.py, a breakfast table."""
from paper import *
S=start(); UI=os.path.join(os.path.dirname(os.path.abspath(__file__)),'ui-egg'); NF=int(os.environ.get('EG_FRAMES','437'))
pic=lambda n,*a: tex(f'{UI}/{n}.png',*a); ease=smooth
cream=mat('cream',(.96,.93,.86),.5); sky=mat('sky',(.55,.76,.88),.5); red=mat('red',(.85,.10,.045),.4,coat=.3); navy=mat('navy',(.012,.018,.052),.35,coat=.4); counter=mat('counter',(.93,.66,.22),.75,sheen=.2); shell=mat('shell',(.93,.78,.62),.42,coat=.1); milk=mat('milk',(.94,.92,.88),.15,coat=.9); blue=mat('blue',(.10,.36,.52),.15,coat=.9); wood=mat('wood',(.80,.56,.33),.5)
# --- when things happen (s), from the word times of the voice take
B=dict(push=[-.8,.85],off=[1.9,2.5],push2=[2.7,5.6],off2=[7.15,7.75],code=8.7,push3=[10.4,10.9],off3=[12.15,12.75],two=[13.0,13.7])
D,LX,RY=3.2,-4.25,1.55; THIN=.42; GAP=.28                      # the photo's width, the wall on its left, the row's height on the page, how thin it gets
def edge(t):
    "left end of the long message: far right, or pressed against the photo"
    far=5.6; hit=LX+D+GAP; deep=LX+D*THIN+GAP
    for (a,b),(c,d) in((B['push'],B['off']),(B['push2'],B['off2'])):
        if t<d:
            if t<a: return far
            if t<c: u=ease(t,a,b)**1.3; return far+(deep-far)*u+.10*math.exp(-7*max(0,t-b))*math.sin(22*max(0,t-b))*(t>b)
            return deep+(far-deep)*ease(t,c,d)
    a,b=B['push3']; c,d=B['off3']
    if t<a: return far
    if t<b: u=(t-a)/(b-a); return far+(hit-far)*u*u
    if t<c: k=t-b; return hit+.9*math.exp(-6*k)*abs(math.sin(11*k))
    return hit+.02+(far-hit)*ease(t,c,d)
def width(t):
    "the photo's width, 1 = round: whatever the message leaves, then it swings back"
    w=min(1.,(edge(t)-GAP-LX)/D)
    for c,d in(B['off'],B['off2']):
        q=t-c-.12
        if 0<q<1.6 and w>=.999: w=1+.09*math.exp(-6*q)*math.sin(24*q)
    q=t-B['push3'][1]
    if q>0: w=1-.035*math.exp(-9*q)*math.sin(30*q)
    return w
def face(X,Y,t):
    w=width(t); u=X/D+.5; sq=max(0,1-w)
    return LX+u*D*w,RY+Y*(1+.04*sq),.13+sq*1.15*np.sin(np.pi*u)*np.sqrt(np.clip(1-(2*Y/D)**2,0,1))+.02      # squeezed, it bulges up
def strip(X,Y,t):
    s=X+8.5; e=edge(t); v=(edge(t+.03)-edge(t-.03))/.06; press=max(0,1-width(t)) if t<B['code'] else 0
    return e+s,RY+Y,.14+.05*np.abs(v)**.5*np.sin(s*1.5+t*14)*np.exp(-s*.12)*.8+press*.55*np.exp(-((s-1.6)/1.0)**2)+.03
def two(X,Y,t):
    a,b=B['two']; k=max(0,t-b); u=ease(t,a,b); s=X/5.6+.5
    return X+LX+D+GAP+2.8+7*(1-u)+.10*math.exp(-7*k)*abs(math.sin(13*k))*(t>b),RY+Y,.16+1.1*(1-u)*s+(.2*math.exp(-6*k)*abs(math.cos(12*k)) if t>b else 0)*np.clip((s-.6)/.4,0,1)**2
def code(X,Y,t):
    a=B['code']+.55; k=max(0,t-a); s=X/9+.5
    return X,Y,.8*(1-ease(t,B['code'],a))*s**2+(.26*math.exp(-k*6)*abs(math.cos(k*13)) if t>a else 0)*np.clip((s-.7)/.3,0,1)**2
slab('page',9.6,14.4,.9,.36,pic('page'),cream,(0,.3,TABLE)); rbox('wall',.16,3.0,.42,.07,navy,.05).location=(LX-.16,RY,0)
ph=sheet('face',D,D,D/2-.001,.26,pic('face',.3,.6),red,red,face,NF,40,60); st=sheet('strip',17,2.6,.5,.16,pic('strip'),sky,sky,strip,NF,150,24); tw=sheet('two',5.6,4.4,.6,.16,pic('two'),sky,sky,two,NF,40,60)
cod=sheet('code',9,2.4,.4,.14,pic('code',.35,.4),navy,navy,code,NF,60,40)
mesh('counter',[(-150,-150,TABLE),(150,-150,TABLE),(150,150,TABLE),(-150,150,TABLE)],[(0,1,2,3)],[counter],smooth=False)
# --- breakfast
cup=lathe('cup',[(0,0),(.95,0),(1.0,.1),(.5,.4),(.45,.8),(1.0,1.3),(1.25,2.1),(1.18,2.14),(.9,1.45),(0,1.1)],m=blue,seg=128); cup.location=(-3.4,-9.6,TABLE)
E=[(1.12*math.sin(a)*(1+.13*math.cos(a+.0)*-1),1.42*(-math.cos(a))+1.42) for a in np.linspace(0,math.pi,60)]; E[0]=(0,E[0][1]); E[-1]=(0,E[-1][1])
egg=lathe('egg',E,m=shell,seg=128,sharp=180); egg.location=(-3.4,-9.6,TABLE+1.25)
pl=lathe('plate',[(0,0),(1.8,0),(2.0,.1),(3.0,.42),(3.05,.5),(2.95,.52),(1.9,.2),(0,.16)],m=milk,seg=160); pl.location=(3.4,-11.4,TABLE)
g2=lathe('egg2',E,m=shell,seg=128,sharp=180); g2.location=(2.4,-11.0,TABLE+1.25); g2.rotation_euler=(0,1.45,.5)
light(); cam=camera(60)
SHOT=[(-3,-2.5,.3,20.5,44,24,11,.85),(2.4,-2.3,.2,21.5,43,22,10,.8),(6.8,-1.5,-.2,25,38,17,7,.65),(9.6,-1.1,-.3,27,35,14,6,.6),(12.6,0,-.2,32,26,8,3,.5),(18,0,-.2,32.5,23,6,2,.45)]
for f in range(NF):
    t=f/FPS; shot(cam,f,SHOT); q=ease(t,B['code'],B['code']+.55); cod.location=(9*(1-q),5.6+1.2*(1-q),.4+2.4*(1-q)); cod.rotation_euler=(0,0,-.4*(1-q)); cod.hide_render=t<B['code']
    tw.hide_render=t<B['two'][0]; st.hide_render=edge(t)>5.5
    key(cod,f,'location','rotation_euler','hide_render'); key(tw,f,'hide_render'); key(st,f,'hide_render')
if __name__=='__main__': main(None,'egg')
