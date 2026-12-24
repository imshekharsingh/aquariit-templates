"""Web reel: three buttons sit at three heights because one card has more to say; with margin-top: auto each drops to the bottom and they land in one line. Look: paper.py, a desk with rulers and pencils."""
from paper import *
S=start(); UI=os.path.join(os.path.dirname(os.path.abspath(__file__)),'ui-lineup'); NF=int(os.environ.get('LU_FRAMES','386'))
pic=lambda n,*a: tex(f'{UI}/{n}.png',*a); ease=smooth
cream=mat('cream',(.95,.93,.88),.5); lilac=mat('lilac',(.78,.70,.93),.5); violet=mat('violet',(.10,.028,.54),.35,coat=.4); night=mat('night',(.024,.012,.07),.35,coat=.4); olive=mat('olive',(.33,.37,.15),.75,sheen=.2); yolk=mat('yolk',(1.,.62,.10),.35,coat=.4); wood=mat('wood',(.82,.60,.36),.5); lead=mat('lead',(.05,.05,.06),.4); rub=mat('rub',(.95,.42,.40),.55); steel=mat('steel',(.75,.75,.78),.25,1.)
# --- when things happen (s), from the word times of the voice take
B=dict(code=9.2,drop=11.75,hop=[5.8,13.2])
CX=(-3.05,0,3.05); CW,CH,CY=2.8,6.4,-.45; TOP=CY+CH/2; HEAD,STEP=1.42,.74; FLOOR=CH-1.12-.22      # card tops; the first line of words, the next one; the lowest place for a button
# every line of words is a strip: card, place, when it drops in; lifts away at LIFT and drops in again
LIFT=1.75; WORDS=[(0,0,-9,-9),(1,0,-9,-9),(1,1,-.16,3.0),(1,2,.22,3.55),(1,3,.60,4.1),(2,0,-9,-9),(2,1,.42,3.3)]
FALL=.17
def strip(k,t):
    "0 up in the air, 1 lying on its card"
    a,b=WORDS[k][2:]
    if a<-1: return 1.
    if t<LIFT: return min(1,max(0,(t-a)/FALL))**2
    return 1-ease(t,LIFT,LIFT+.35) if t<b else min(1,(t-b)/FALL)**2
def seat(i,t):
    "how far below the card's top the button sits: under its words, or at the bottom once the margin is auto"
    k=HEAD+STEP+.20
    for n,(c,p,a,b) in enumerate(WORDS):
        if c==i and p:
            if t<LIFT: q=t-a-FALL*.8
            elif t<b: k+=STEP*(1-ease(t,LIFT+.1,LIFT+.5)); continue
            else: q=t-b-FALL*.8
            k+=STEP*(0 if q<0 else 1-math.exp(-13*q)*math.cos(20*q))
    a=B['drop']+.17*i
    if t>=a: q=t-a; T=.32; k0=k; k=k0+(FLOOR-k0)*min(1,(q/T)**2)-(0 if q<T else .34*math.exp(-7*(q-T))*abs(math.sin(13*(q-T))))
    return k
HOP=.52; RB=.46
def ball(t):
    "a ball hops over the three buttons: down and up the broken stairs, then level along the row. Its place, or None when it isn't there"
    for a in B['hop']:
        u=(t-a)/HOP
        if -1<=u<3:
            i=math.floor(u); w=u-i; pt=lambda j:(-7.4 if j<0 else 7.4 if j>2 else CX[j],TOP-seat(min(2,max(0,j)),t)-.56+(.2 if 0<=j<=2 else 1.2))
            (x0,y0),(x1,y1)=pt(i),pt(i+1); return x0+(x1-x0)*w,y0+(y1-y0)*w,.62+RB+4*1.5*w*(1-w),-(x0+(x1-x0)*w)/RB
def code(X,Y,t):
    a=B['code']+.55; k=max(0,t-a); s=X/9+.5
    return X,Y,.8*(1-ease(t,B['code'],a))*s**2+(.26*math.exp(-k*6)*abs(math.cos(k*13)) if t>a else 0)*np.clip((s-.7)/.3,0,1)**2
slab('page',9.6,15.6,.9,.36,pic('page'),cream,(0,-.3,TABLE))
for i,n in enumerate(('one','two','three')): slab(n,CW,CH,.45,.20,pic(n),lilac,(CX[i],CY,-.10))
buy=[slab('buy',2.32,1.12,.36,.40,pic('buy',.35,.4),violet) for _ in CX]; cod=sheet('code',9,2.4,.4,.14,pic('code',.35,.4),night,night,code,NF,60,40)
line=[slab('words',2.44,.62,.16,.13,pic(f'w{c}{p}',.4,.3),cream,b=.03) for c,p,_,_ in WORDS]
mesh('counter',[(-150,-150,TABLE),(150,-150,TABLE),(150,150,TABLE),(-150,150,TABLE)],[(0,1,2,3)],[olive],smooth=False)
# --- pencils, a rubber, clips
def pencil(x,y,rz,m):
    o=empty('pencil'); o.location=(x,y,TABLE+.34); o.rotation_euler=(0,0,rz)
    for q in(lathe('shaft',[(0,0),(.34,0),(.34,5.2),(.33,5.25),(.10,6.1),(0,6.1)],m=m,seg=6,sharp=20),lathe('tip',[(0,5.95),(.13,5.98),(.02,6.4),(0,6.4)],m=lead,seg=24),lathe('band',[(.35,-.5),(.37,-.45),(.37,0),(.35,.05)],m=steel,seg=48),lathe('rubber',[(0,-1.0),(.28,-1.0),(.33,-.94),(.33,-.45),(0,-.45)],m=rub,seg=48)): q.parent=o; q.rotation_euler=(0,math.pi/2,0)
pencil(-7.4,6.6,.95,yolk); pencil(1.4,-10.9,.12,violet)
e=rbox('eraser',1.9,1.1,.7,.2,rub,.1); e.location=(-3.4,-10.6,TABLE); e.rotation_euler=(0,0,-.35)
light(); cam=camera(60)
SHOT=[(-3,-1.05,-.5,25,42,22,10,.75),(2.4,-1.0,-.5,25.5,41,20,9,.7),(6.0,-.7,-.6,28,37,16,7,.6),(8.8,-.3,-.5,29.5,34,13,5,.55),(11.0,0,-.1,34,27,8,3,.5),(18,0,-.1,34.4,23,6,2,.45)]
hopper=lathe('ball',[(RB*math.sin(a),-RB*math.cos(a)) for a in np.linspace(0,math.pi,40)],m=yolk,seg=64)
for f in range(NF):
    t=f/FPS; shot(cam,f,SHOT); q=ease(t,B['code'],B['code']+.55); cod.location=(9*(1-q),5.85+1.2*(1-q),.42+2.4*(1-q)); cod.rotation_euler=(0,0,-.4*(1-q)); cod.hide_render=t<B['code']; key(cod,f,'location','rotation_euler','hide_render')
    for i,o in enumerate(buy):
        s=seat(i,t); v=(seat(i,t+.03)-seat(i,t-.03))/.06; o.location=(CX[i],TOP-s-.56,.22+.08*min(1,abs(v)/6)); o.rotation_euler=(.05*np.clip(v/6,-1,1),0,0); key(o,f,'location','rotation_euler')
    for k,o in enumerate(line):
        c,p=WORDS[k][:2]; d=strip(k,t); o.location=(CX[c],TOP-HEAD-STEP*p-.31+.5*(1-d),.03+3.4*(1-d)); o.rotation_euler=(-.35*(1-d),0,.12*(1-d)*(1 if k%2 else -1)); o.hide_render=d<.02; key(o,f,'location','rotation_euler','hide_render')
    p=ball(t); hopper.hide_render=p is None
    if p: hopper.location=p[:3]
    key(hopper,f,'location','hide_render')
if __name__=='__main__': main(None,'lineup')
