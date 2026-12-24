"""Web reel: a card that jumps away from the mouse, falls back onto it and shakes; with the hover on the slot around it, it lifts once and stays. Look: paper.py, a potter's table."""
from paper import *
S=start(); UI=os.path.join(os.path.dirname(os.path.abspath(__file__)),'ui-shycard'); NF=int(os.environ.get('SY_FRAMES','413'))
pic=lambda n,*a: tex(f'{UI}/{n}.png',*a); ease=smooth
cream=mat('cream',(.95,.89,.80),.5); cobalt=mat('cobalt',(.018,.075,.42),.12,coat=1.); cobm=mat('cobm',(.03,.10,.46),.4,coat=.3); navy=mat('navy',(.008,.022,.10),.35,coat=.4); milk=mat('milk',(.90,.86,.78),.18,coat=.9)
clay=mat('clay',(.62,.27,.13),.8); wood=mat('wood',(.72,.45,.24),.55); yolk=mat('yolk',(1.,.60,.07),.35,coat=.4); counter=mat('counter',(.86,.46,.27),.75,sheen=.2); mist=mat('mist',(.60,.67,.85),.55)
# --- when things happen (s), from the word times of the voice take
B=dict(shake=[0,2.35],hops=[(2.75,5.45),(7.4,8.15)],code=9.8,slot=10.6,lift=12.95)
W,H,CY=7.2,6.8,-1.25; UP=1.15                                   # card size, its centre, how far it jumps
def lift(t):
    "0 lying in the slot, 1 up; the shake is the card meeting and losing the mouse"
    a,b=B['shake']
    if a<=t<b: return .62*abs(math.sin(math.pi*3.4*(t-a)+.9))**.8+.06
    for a,b in B['hops']:
        if a<=t<b+.6: return ease(t,a,a+.3)-ease(t,b,b+.22)
    return spring(t,B['lift'],11,5.5)
def rise(t): return .12*ease(t,B['slot'],B['slot']+.4)      # the slot is named: it comes up a little, card and all
def paper_(X,Y,t):
    s=.5-Y/H; q=np.array([lift(max(0,t-.075*i/8)) for i in range(9)]); l=np.interp(s*8,np.arange(9),q)      # the lower edge follows a little later
    return X,CY+Y+UP*l-.12*l*s,.06+rise(t)+1.2*l+.5*(l-q[0])
def code(X,Y,t):
    a=B['code']+.55; k=max(0,t-a); s=X/10+.5
    return X,Y,.8*(1-ease(t,B['code'],a))*s**2+(.26*math.exp(-k*6)*abs(math.cos(k*13)) if t>a else 0)*np.clip((s-.7)/.3,0,1)**2
slab('page',9.6,14.4,.9,.36,pic('page'),cream,(0,.3,TABLE)); slot=slab('slot',7.6,7.2,.55,.10,pic('slot'),mist,(0,CY,.0),.04)
card=sheet('card',W,H,.42,.13,pic('card',.35,.4),cream,cream,paper_,NF,30,60); cod=sheet('code',10,3.0,.4,.14,pic('code',.35,.4),navy,navy,code,NF,60,40)
# the mouse pointer: a thick arrow, tip at the origin
A=[(0,0),(0,-2.05),(.47,-1.62),(.80,-2.38),(1.13,-2.24),(.81,-1.50),(1.46,-1.46)]
def arrow(name,g,z0,z1,m):
    c=Vector((.52,-1.25)); P=[c+(Vector(p)-c)*g for p in A]; n=len(P); v=[(p.x,p.y,z) for z in(z0,z1) for p in P]
    o=mesh(name,v,[tuple(range(n))[::1],tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],[m],smooth=False); bev(o,.07,4,30); return o
mouse=empty('mouse'); mouse.scale=(.8,)*3; arrow('rim',1.17,0,.30,milk).parent=mouse; arrow('body',.90,.10,.40,navy).parent=mouse
mesh('counter',[(-150,-150,TABLE),(150,-150,TABLE),(150,150,TABLE),(-150,150,TABLE)],[(0,1,2,3)],[counter],smooth=False)
# --- the potter's table
def pot(x,y,prof,m,s=1.,seg=160):
    o=lathe('pot',[(r*s,z*s) for r,z in prof],m=m,seg=seg); o.location=(x,y,TABLE); return o
JUG=[(0,0),(1.0,0),(1.15,.12),(1.75,1.3),(1.9,2.2),(1.6,3.2),(.95,4.0),(.85,4.5),(1.1,5.0),(1.0,5.02),(.75,4.5),(.8,4.0),(1.4,3.1),(1.7,2.2),(1.5,1.3),(.9,.3),(0,.3)]
BOWL=[(0,0),(.9,0),(.95,.25),(1.8,.9),(2.3,1.8),(2.2,1.84),(1.7,1.0),(.8,.42),(0,.38)]
pot(-4.2,-11.6,JUG,cobalt,.75); pot(3.9,-11.3,BOWL,milk,.95); pot(.4,-11.0,[(0,0),(.7,0),(.95,.5),(1.05,1.2),(.8,1.75),(.72,1.75),(.9,1.2),(.6,.3),(0,.25)],yolk,.8)
glz=mat('glaze',(.02,.085,.45),.05,coat=1.); g=lathe('dip',[(0,.92),(1.62,.92),(1.62,.94),(0,.95)],m=glz,seg=96); g.location=(3.9,-11.3,TABLE); g.scale=(.86,)*3
rng=np.random.default_rng(8)
for i in range(9):
    s=rng.uniform(.08,.26); o=rbox('crumb',2*s,1.6*s,1.1*s,.6*s,clay,.3*s,6); o.location=(rng.uniform(-6,6),rng.uniform(-12.4,-9.2),TABLE); o.rotation_euler=(0,0,rng.uniform(0,6))
light()
cam=camera(60)
SHOT=[(-3,1.0,-1.5,21.5,43,23,10,.8),(2.4,.9,-1.5,22.5,42,21,9,.75),(5.6,.6,-1.4,25.5,38,16,7,.6),(8.6,.5,-1.3,27.5,35,13,5,.55),(11.2,.1,-1.1,32.5,27,8,3,.5),(18,.05,-1.1,33,23,6,2,.45)]
for f in range(NF):
    t=f/FPS; shot(cam,f,SHOT,1)
    mouse.location=(1.15+.10*math.sin(2.1*t),CY-H/2+.95+.07*math.sin(3.3*t),.55+.25*lift(t)); mouse.rotation_euler=(.12,-.10,.05*math.sin(1.7*t))
    q=ease(t,B['code'],B['code']+.55); cod.location=(9*(1-q),5.4+1.2*(1-q),.4+2.4*(1-q)); cod.rotation_euler=(0,0,.4*(1-q)); cod.hide_render=t<B['code']
    slot.location.z=-.09+rise(t)
    key(cod,f,'location','rotation_euler','hide_render'); key(mouse,f,'location','rotation_euler'); key(slot,f,'location')
if __name__=='__main__': main(None,'shycard')
