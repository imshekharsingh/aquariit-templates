"""Web reel: a card that jumps away from the mouse, falls back onto it and shakes; with the hover on the slot around it, it lifts once and stays. Look: paper.py, a potter's table."""
from paper import *
S=start(); UI=os.path.join(os.path.dirname(os.path.abspath(__file__)),'ui-shycard'); NF=int(os.environ.get('SY_FRAMES','413'))
pic=lambda n,*a: tex(f'{UI}/{n}.png',*a); ease=smooth
C=colours(); cream=mat('cream',(.95,.89,.80),.5); cobalt=mat('cobalt',(.018,.075,.42),.12,coat=1.); cobm=mat('cobm',(.03,.10,.46),.4,coat=.3); navy=mat('navy',(.008,.022,.10),.35,coat=.4); milk=mat('milk',(.90,.86,.78),.18,coat=.9)
clay=mat('clay',(.62,.27,.13),.8); wood=mat('wood',(.72,.45,.24),.55); yolk=mat('yolk',(1.,.60,.07),.35,coat=.4); counter=mat('counter',(.86,.46,.27),.75,sheen=.2); mist=mat('mist',(.60,.67,.85),.55)
# --- when things happen (s), from the word times of the voice take
B=dict(shake=[0,2.35],hops=[(2.75,5.45),(7.4,8.15)],code=9.8,slot=10.6,lift=12.95)
W,H,CY=7.2,6.8,-.85; UP=1.0                                   # card size, its centre, how far it jumps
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
    return X,CY+Y+UP*l-.12*l*s,.06+rise(t)+np.maximum(0,1.2*l+.5*(l-q[0]))
def code(X,Y,t):
    a=B['code']+.55; k=max(0,t-a); s=X/10+.5
    return X,Y,.8*(1-ease(t,B['code'],a))*s**2+(.26*math.exp(-k*6)*abs(math.cos(k*13)) if t>a else 0)*np.clip((s-.7)/.3,0,1)**2
slab('page',9.6,15.6,.9,.36,pic('page'),C['slate'],(0,-.3,TABLE)); slot=slab('slot',7.6,7.2,.55,.10,pic('slot'),C['slate'],(0,CY,.0),.04)
card=sheet('card',W,H,.42,.13,pic('card',.6,.04),C['butter'],C['butter'],paper_,NF,30,60); cod=sheet('code',10,3.0,.4,.14,pic('code',.35,.4),C['white'],C['verm'],code,NF,60,40)
# the mouse pointer: a thick arrow, tip at the origin
A=[(0,0),(0,-2.05),(.47,-1.62),(.80,-2.38),(1.13,-2.24),(.81,-1.50),(1.46,-1.46)]
def arrow(name,g,z0,z1,m):
    c=Vector((.52,-1.25)); P=[c+(Vector(p)-c)*g for p in A]; n=len(P); v=[(p.x,p.y,z) for z in(z0,z1) for p in P]
    o=mesh(name,v,[tuple(range(n))[::1],tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],[m],smooth=False); bev(o,.07,4,30); return o
mouse=empty('mouse'); mouse.scale=(.72,)*3; arrow('rim',1.17,0,.30,C['ink']).parent=mouse; arrow('body',.90,.10,.40,C['white']).parent=mouse
mesh('counter',[(-150,-150,TABLE),(150,-150,TABLE),(150,150,TABLE),(-150,150,TABLE)],[(0,1,2,3)],[C['night']],smooth=False)
# --- the potter's table
def pot(x,y,prof,m,s=1.,seg=160):
    o=lathe('pot',[(r*s,z*s) for r,z in prof],m=m,seg=seg); o.location=(x,y,TABLE); return o
JUG=[(0,0),(1.0,0),(1.15,.12),(1.75,1.3),(1.9,2.2),(1.6,3.2),(.95,4.0),(.85,4.5),(1.1,5.0),(1.0,5.02),(.75,4.5),(.8,4.0),(1.4,3.1),(1.7,2.2),(1.5,1.3),(.9,.3),(0,.3)]
pot(-6.6,8.0,JUG,cobalt,.75).name="vase"
dark(-1)
cam=camera(60)
SHOT=[(-3,.7,-1.1,24,42,22,10,.75),(2.4,.65,-1.1,24.5,41,20,9,.7),(5.6,.5,-1.1,27,37,16,7,.6),(8.6,.4,-1.0,28.5,35,13,5,.55),(10.8,.15,-.9,34,27,8,3,.5),(18,.1,-.9,34.5,23,6,2,.45)]
for f in range(NF):
    t=f/FPS; shot(cam,f,SHOT,1)
    mouse.location=(1.15+.10*math.sin(2.1*t),CY-H/2+.95+.07*math.sin(3.3*t),.55+.25*lift(t)); mouse.rotation_euler=(.12,-.10,.05*math.sin(1.7*t))
    q=ease(t,B['code'],B['code']+.55); cod.location=(9*(1-q),6.0+1.2*(1-q),.4+2.4*(1-q)); cod.rotation_euler=(0,0,.4*(1-q)); cod.hide_render=t<B['code']
    slot.location.z=-.09+rise(t)
    key(cod,f,'location','rotation_euler','hide_render'); key(mouse,f,'location','rotation_euler'); key(slot,f,'location')
if __name__=='__main__': main(None,'shycard')
