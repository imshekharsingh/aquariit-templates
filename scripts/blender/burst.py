"""Web reel: a photo grows when you point at it and spills over the round corners and the words; with overflow: clip it grows behind the card's edge. Look: paper.py, a cat's corner of the table."""
from paper import *
S=start(); UI=os.path.join(os.path.dirname(os.path.abspath(__file__)),'ui-burst'); NF=int(os.environ.get('BU_FRAMES','391'))
pic=lambda n,*a: tex(f'{UI}/{n}.png',*a); ease=smooth
cream=mat('cream',(.95,.93,.87),.5); pale=mat('pale',(.70,.86,.80),.5); deep=mat('deep',(.004,.045,.04),.35,coat=.4); honey=mat('honey',(1.,.56,.14),.4,coat=.3); counter=mat('counter',(.22,.52,.47),.75,sheen=.2); wool=mat('wool',(.85,.14,.07),.8,sheen=.4); milk=mat('milk',(.95,.92,.87),.14,coat=1.); grey=mat('grey',(.55,.56,.60),.8,sheen=.4); pink=mat('pink',(.95,.45,.42),.5)
# --- when things happen (s), from the word times of the voice take
B=dict(up=[-.25,3.45,11.75],down=[2.0,8.4,99],more=[6.45,7.6],code=9.95,frame=10.75)
CY=-.35; PW,PH,PY=6.6,4.8,CY+1.0; BIG=.42                      # the card's centre, the photo, how much it grows
def grown(t):
    for a,b in zip(B['up'],B['down']):
        more=1+.11*sum(spring(t,x,9,5) for x in B['more'] if a<x<=t)      # and a bit more on "the corners", "all of it"
        if a<=t<b+1.1: return more*(spring(t,a,9,5) if t<b else math.exp(-9*(t-b))*(1+9*(t-b)))      # shrinks back without dipping into its card
    return 0.
def clipped(t): return ease(t,B['frame'],B['frame']+.45)
def photo(X,Y,t):
    g=grown(t); k=1+BIG*g; c=clipped(t); x,y=X*k,Y*k; free=1-c; lag=.10*g*(1-g)*4
    if c>0: x,y=x*(1-c)+np.clip(x,-PW/2,PW/2)*c,y*(1-c)+np.clip(y,-PH/2,PH/2)*c      # what is past the edge stays behind it
    return x,PY+y,.10+free*(.9*g+.35*g*((X/PW*2)**2+(Y/PH*2)**2)*.5+lag*np.sin(X*1.4+t*9))
def code(X,Y,t):
    a=B['code']+.55; k=max(0,t-a); s=X/9+.5
    return X,Y,.8*(1-ease(t,B['code'],a))*s**2+(.26*math.exp(-k*6)*abs(math.cos(k*13)) if t>a else 0)*np.clip((s-.7)/.3,0,1)**2
slab('page',9.6,15.6,.9,.36,pic('page'),cream,(0,-.3,TABLE)); slab('card',7.6,7.6,.6,.30,pic('card'),pale,(0,CY,-.24))
ph=sheet('photo',PW,PH,.55,.12,pic('photo',.3,.5),honey,honey,photo,NF,60,60); cod=sheet('code',9,2.4,.4,.14,pic('code',.35,.4),deep,deep,code,NF,60,40)
def ring(w,h,r,wd,ht,m):
    "a rounded frame, the edge the photo grows behind"
    o=rbox('frame',w+2*wd,h+2*wd,ht,r+wd,m,.05,seg=24); i=rbox('hole',w-.06,h-.06,ht*4,r,m,0,seg=24); i.location.z=-ht; b=o.modifiers.new('cut','BOOLEAN'); b.operation='DIFFERENCE'; b.object=i; b.solver='EXACT'; o.modifiers.move(len(o.modifiers)-1,0); i.hide_render=True; i.hide_set(True); i.parent=o; return o
fr=ring(PW,PH,.55,.30,.34,honey)
A=[(0,0),(0,-2.05),(.47,-1.62),(.80,-2.38),(1.13,-2.24),(.81,-1.50),(1.46,-1.46)]
def arrow(name,g,z0,z1,m):
    c=Vector((.52,-1.25)); P=[c+(Vector(p)-c)*g for p in A]; n=len(P); v=[(p.x,p.y,z) for z in(z0,z1) for p in P]
    o=mesh(name,v,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],[m],smooth=False); bev(o,.07,4,30); return o
mouse=empty('mouse'); mouse.scale=(.72,)*3; arrow('rim',1.17,0,.30,milk).parent=mouse; arrow('body',.90,.10,.40,deep).parent=mouse
mesh('counter',[(-150,-150,TABLE),(150,-150,TABLE),(150,150,TABLE),(-150,150,TABLE)],[(0,1,2,3)],[counter],smooth=False)
# --- a ball of wool and a felt mouse
rng=np.random.default_rng(6)
def ball(x,y,r):
    o=empty('ball'); o.location=(x,y,TABLE+r); core=lathe('core',[(0,-r*.94),*[(r*.94*math.sin(a),-r*.94*math.cos(a)) for a in np.linspace(.1,3.04,30)],(0,r*.94)],m=wool,seg=64,sharp=180); core.parent=o
    for k in range(46):
        n=Vector(rng.normal(size=3)).normalized(); u=n.orthogonal().normalized(); w=n.cross(u); h=rng.uniform(-.55,.55)*r; q=math.sqrt(r*r-h*h)
        c=tube('yarn',[tuple(n*h+(u*math.cos(a)+w*math.sin(a))*q) for a in np.linspace(0,2*math.pi,48,endpoint=False)],.085,wool,seg=8,cyc=True); c.parent=o
    return o
ball(-6.0,8.3,1.45); tube('tail',[(-5.2+.9*i,7.4-.0*i+.55*math.sin(i*1.1)-1.0,TABLE+.09) for i in np.linspace(-1.6,.1,14)],.085,wool,seg=8)
fm=empty('felt'); fm.location=(3.3,-10.7,TABLE); fm.rotation_euler=(0,0,.5)
b=lathe('body',[(0,-1.5),*[(1.0*math.sin(a)**.8,-1.5*math.cos(a)) for a in np.linspace(.15,3.0,30)],(0,1.55)],m=grey,seg=64,sharp=180); b.parent=fm; b.rotation_euler=(0,math.pi/2,0); b.scale=(.72,1,1); b.location=(0,0,.66)
for y in(-.62,.62): e=lathe('ear',[(0,0),(.42,.02),(.46,.08),(0,.05)],m=pink,seg=40); e.parent=fm; e.location=(.55,y,1.1); e.rotation_euler=(.5*(1 if y<0 else -1),-.5,0)
tube('string',[(-1.4-.35*i,.35*math.sin(i*.9),.12) for i in np.linspace(0,7,24)],.06,pink,seg=8).parent=fm
light(); cam=camera(60)
SHOT=[(-3,-.7,-.4,24,42,22,10,.75),(2.8,-.65,-.4,24.8,41,20,9,.7),(7.0,-.4,-.5,28,37,16,7,.6),(9.0,-.3,-.4,29.5,34,13,5,.55),(11.2,0,-.1,34,27,8,3,.5),(18,0,-.1,34.4,23,6,2,.45)]
for f in range(NF):
    t=f/FPS; shot(cam,f,SHOT); g=grown(t); c=clipped(t)
    away=max(ease(t,b0-.35,b0)*(1-ease(t,a1-.7,a1-.05)) for b0,a1 in((B['down'][0],B['up'][1]),(B['down'][1],B['up'][2])))
    mouse.location=(1.9+2.0*away,PY-1.0-2.0*away,.62+(1-c)*1.25*max(0,g)*(1-away)+.05); mouse.rotation_euler=(.12,-.10,.04*math.sin(1.7*t))
    fr.location=(0,PY,.10+3.2*(1-c)); fr.rotation_euler=(.35*(1-c),0,0); fr.hide_render=t<B['frame']
    q=ease(t,B['code'],B['code']+.55); cod.location=(9*(1-q),5.85+1.2*(1-q),.42+2.4*(1-q)); cod.rotation_euler=(0,0,-.4*(1-q)); cod.hide_render=t<B['code']
    key(cod,f,'location','rotation_euler','hide_render'); key(fr,f,'location','rotation_euler','hide_render'); key(mouse,f,'location','rotation_euler')
if __name__=='__main__': main(None,'burst')
