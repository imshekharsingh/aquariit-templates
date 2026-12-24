"""Web reel: a menu slams open in one frame and kicks the button away; a grid row that grows from 0fr to 1fr rolls it out. Look: paper.py, an ice cream counter."""
from paper import *
S=start(); UI=os.path.join(os.path.dirname(os.path.abspath(__file__)),'ui-scoop'); NF=int(os.environ.get('SC_FRAMES','461'))
pic=lambda n,*a: tex(f'{UI}/{n}.png',*a); ease=smooth
cream=mat('cream',(.93,.87,.76),.5); rasp=mat('rasp',(.62,.018,.07),.38,coat=.35); wafer=mat('wafer',(.86,.50,.20),.6); dark=mat('dark',(.034,.008,.024),.35,coat=.4); pist=mat('pist',(.36,.50,.16),.55); counter=mat('counter',(.33,.45,.34),.7,sheen=.2)
# --- when things happen (s), from the word times of the voice take
B=dict(open=[.08,2.56,5.42,8.95],shut=[1.75,4.9,7.16,10.0],code=11.45,roll=14.85,rolled=16.5)
W,MH,TOP=8.0,3.9,2.2; REST=TOP-.98; OPEN=TOP-MH-.98       # menu width, height and top edge; where the button waits, closed and open
def slammed(t):
    "how long the menu has been standing open after a slam, or None"
    return next((t-a for a,b in zip(B['open'],B['shut']) if a<=t<b),None)
def rolled(t): p=ease(t,B['roll'],B['rolled']); return p*(1.25-.25*p)
def jolt(t,k=7,w=34):
    "shake left over from the last slam or slap shut"
    return sum(g*math.exp(-k*(t-a))*math.sin(w*(t-a)) for g,at in((1,B['open']),(.45,B['shut'])) for a in at if t>=a and t-a<1.5)
def stiff(X,Y,t):
    k=slammed(t); k=0 if k is None else k; s=MH/2-Y; q=math.exp(-6*k)
    return X,TOP-s,.14+.34*q*abs(math.cos(24*k))*(s/MH)**1.5+.05*q*np.sin(s*3+k*30)
def soft(X,Y,t):
    s=MH/2-Y; u=rolled(t)*MH; R=(.60-.42*rolled(t))*(.15+.85*ease(t,B['roll'],B['roll']+.2)); a=np.clip(s-u,0,None)/R; r=R*(1-.03*np.minimum(a,18))
    k=max(0,t-B['rolled']); tail=np.clip((s-3)/2.2,0,1)**2*(.42*math.exp(-5*k)*abs(math.cos(10*k)) if k>0 else 0)
    lift=.22*np.sin(np.pi*np.clip(s/max(u,.3),0,1))*(1-ease(t,B['rolled']-.4,B['rolled']+.2))*(a<=0)
    return X,TOP-np.minimum(s,u)-r*np.sin(a),.14+R-r*np.cos(a)+tail+lift
def front(t): u=rolled(t)*MH; return TOP-u-(.60-.42*rolled(t))*(.15+.85*ease(t,B['roll'],B['roll']+.2))
def code(X,Y,t):
    a=B['code']+.55; k=max(0,t-a); s=X/10+.5
    return X,Y,.8*(1-ease(t,B['code'],a))*s**2+(.26*math.exp(-k*6)*abs(math.cos(k*13)) if t>a else 0)*np.clip((s-.7)/.3,0,1)**2
slab('page',9.6,15.6,.9,.36,pic('page'),cream,(0,-.3,TABLE))
field=slab('field',W,1.4,.42,.36,pic('field',.35,.4),cream,(0,TOP+.95,.1)); button=slab('button',W,1.5,.5,.46,pic('button',.35,.4),rasp)
hard=sheet('hard',W,MH,.4,.12,pic('menu'),cream,cream,stiff,NF,30,40); easy=sheet('easy',W,MH,.4,.10,pic('menu'),cream,cream,soft,NF,40,160)
cod=sheet('code',10,4.0,.4,.14,pic('code',.35,.4),dark,dark,code,NF,60,120)
touch=lathe('touch',[(0,0),(.66,0),(.80,.10),(.80,.24),(.66,.36),(0,.38)],m=mat('touch',(.62,.018,.07),.15,trans=.35,ior=1.3,coat=1.),seg=72,bevel=.03)
mesh('counter',[(-150,-150,TABLE),(150,-150,TABLE),(150,150,TABLE),(-150,150,TABLE)],[(0,1,2,3)],[counter],smooth=False)
# --- sprinkles on the ice cream counter: they show the jolt
rng=np.random.default_rng(4)
SP=[]; hue=[rasp,cream,pist,wafer]
for i in range(14):
    side=rng.choice([-1,1]); x=side*rng.uniform(5.2,6.4); y=rng.uniform(-9,9)
    o=tube('sprinkle',[(-.26,0,0),(.26,0,0)],.09,hue[i%4],seg=12); o.data.use_fill_caps=True; o.location=(x,y,TABLE+.09); o.rotation_euler=(0,0,rng.uniform(0,3.1)); SP.append((o,rng.uniform(.5,1.),o.rotation_euler.z,rng.uniform(-4,4)))
def hop(t,g):
    "height of a loose sprinkle after the last slam"
    a=max([q for q in B['open'] if q<=t],default=None)
    if a is None: return 0.,0.
    k=t-a; T=.42*g; return (max(0,3.2*g*(k/T)*(1-k/T)),min(k/T,1)) if k<T*1 else (.35*g*max(0,math.sin(math.pi*min(1,(k-T)/(.4*T)))),1.)
light()
cam=camera(60)
SHOT=[(-3,-.9,-.5,24.5,42,22,10,.75),(2.4,-.85,-.5,25,41,20,9,.7),(6.5,-.6,-.5,27.5,37,16,7,.6),(10,-.5,-.3,29,34,13,5,.55),(12.2,-.25,.1,34.5,27,8,3,.5),(20,-.2,.1,34.8,23,6,2,.45)]
TAPS=[*B['open'],*B['shut'],B['roll']-.05]
for f in range(NF):
    t=f/FPS; j=jolt(t); shot(cam,f,SHOT)
    k=slammed(t); press=max(math.exp(-((t-q)/.07)**2) for q in TAPS)
    hard.hide_render=k is None; easy.hide_render=t<B['roll']; cod.hide_render=t<B['code']
    if t>=B['roll']: y=min(REST,front(t)-.16-.75); z,tilt=.02,.05*math.sin(math.pi*ease(t,B['roll'],B['rolled']))
    elif k is not None: y=OPEN-.55*math.exp(-9*k)*math.cos(26*k); z=.02+.5*math.exp(-8*k)*abs(math.sin(19*k)); tilt=.05*math.exp(-6*k)*math.sin(22*k)
    else: y,z,tilt=REST,.02+.12*abs(j),.02*j
    button.location=(0,y,z); button.rotation_euler=(.6*tilt,0,tilt*.5); field.location.z=.1-.09*press
    away=min(1,min(abs(t-q) for q in TAPS)/.5); touch.location=(2.9+.5*away,TOP+.75-.25*away,.50+1.1*ease(away,0,1)-.06*press)
    gone=ease(t,B['roll']+.1,B['roll']+.6); touch.location.x+=6*gone; touch.location.z+=1.5*gone; aside=ease(t,B['code']-.5,B['code'])*(1-ease(t,B['roll']-.7,B['roll']-.35)); touch.scale=(.78*(1-aside)+.001,)*3; key(touch,f,'scale')
    q=ease(t,B['code'],B['code']+.55); cod.location=(9*(1-q),5.95+1.2*(1-q),.42+2.4*(1-q)); cod.rotation_euler=(0,0,-.4*(1-q))
    for o in(hard,easy,cod): key(o,f,'hide_render')
    for o in(button,field,touch,cod): key(o,f,'location')
    for o in(button,cod): key(o,f,'rotation_euler')
    for o,g,r0,sp in SP:
        h,turn=hop(t,g); o.location.z=TABLE+.09+h; o.rotation_euler=(0,.6*math.sin(math.pi*min(1,turn)) if turn<1 else 0,r0+sp*.3*turn); key(o,f,'location','rotation_euler')
if __name__=='__main__': main(None,'scoop')
