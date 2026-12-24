"""Web reel: a menu rolls shut because the mouse crosses the gap under its button; an invisible bridge over the gap keeps it open. Look: paper.py, a tea table."""
from paper import *
S=start(); UI=os.path.join(os.path.dirname(os.path.abspath(__file__)),'ui-teagap'); NF=int(os.environ.get('TG_FRAMES','394'))
pic=lambda n,*a: tex(f'{UI}/{n}.png',*a); ease=smooth
cream=mat('cream',(.96,.92,.87),.5); plum=mat('plum',(.19,.012,.07),.35,coat=.4); deep=mat('deep',(.043,.012,.022),.35,coat=.4); counter=mat('counter',(.80,.47,.46),.75,sheen=.2); milk=mat('milk',(.95,.92,.87),.12,coat=1.); tea=mat('tea',(.42,.13,.02),.05,coat=1.); mint=mat('mint',(.16,.40,.16),.5); sugar=mat('sugar',(.95,.93,.90),.7); bridge=mat('bridge',(1.,.48,.20),.2,coat=1.)
# --- when things happen (s), from the word times of the voice take
B=dict(back=1.95,dip=4.0,back2=7.3,code=9.35,lay=10.0,cross=12.1)
BX,BY=-1.5,3.05; GAPY=BY-.75; MW,MH=7.6,4.5; MTOP=GAPY-1.0; MX=-.3      # the button, the gap under it, the menu
PT=[(-1,BY-.1),(-.35,BY-.1),(.45,GAPY-.45),(1.35,GAPY-.45),(B['back'],GAPY-.45),(B['back']+.5,BY-.1),(B['dip'],BY-.1),(B['dip']+1.6,GAPY-.45),(B['back2'],GAPY-.45),(B['back2']+.6,BY-.1),(B['cross'],BY-.1),(B['cross']+1.7,MTOP-.85),(60,MTOP-.85)]
def tip(t):
    i=max(k for k,p in enumerate(PT) if p[0]<=t); a,b=PT[i],PT[i+1]; return a[1]+(b[1]-a[1])*ease(t,a[0],b[0])
SHUT=[.42,B['dip']+1.45]; OPEN=[-9,B['back']+.35,B['back2']+.45]
def rolled(t):
    "0 rolled up, 1 open"
    a=max([x for x in OPEN if x<=t]); b=max([x for x in SHUT if x<=t],default=-99)
    if b>a: return 1-ease(t,b,b+.34)
    p=ease(t,a,a+.75); return p*(1.12-.12*p) if a>-9 else 1.
def menu(X,Y,t):
    s=MH/2-Y; p=rolled(t); u=p*MH; R=(.52-.36*min(1,p))+.02; a=np.clip(s-u,0,None)/R; r=R*(1-.03*np.minimum(a,18)); live=max(0,1-p)
    lift=.10*math.sin(t*2.4)*np.clip((s-3.4)/1.1,0,1)**2*(p>.99)
    return MX+X,MTOP-np.minimum(s,u)-r*np.sin(a),.12+R-r*np.cos(a)+lift+.02
def code(X,Y,t):
    a=B['code']+.55; k=max(0,t-a); s=X/10+.5
    return X,Y,.8*(1-ease(t,B['code'],a))*s**2+(.26*math.exp(-k*6)*abs(math.cos(k*13)) if t>a else 0)*np.clip((s-.7)/.3,0,1)**2
slab('page',9.6,15.6,.9,.36,pic('page'),cream,(0,-.3,TABLE)); button=slab('button',5.2,1.5,.45,.42,pic('button',.35,.4),plum,(BX,BY,.0))
mn=sheet('menu',MW,MH,.4,.10,pic('menu'),plum,plum,menu,NF,30,170); cod=sheet('code',10,3.8,.4,.14,pic('code',.35,.4),deep,deep,code,NF,60,40)
br=rbox('bridge',5.0,1.25,.13,.22,bridge,.05,seg=16)
A=[(0,0),(0,-2.05),(.47,-1.62),(.80,-2.38),(1.13,-2.24),(.81,-1.50),(1.46,-1.46)]
def arrow(name,g,z0,z1,m):
    c=Vector((.52,-1.25)); P=[c+(Vector(p)-c)*g for p in A]; n=len(P); v=[(p.x,p.y,z) for z in(z0,z1) for p in P]
    o=mesh(name,v,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],[m],smooth=False); bev(o,.07,4,30); return o
mouse=empty('mouse'); mouse.scale=(.8,)*3; arrow('rim',1.17,0,.30,milk).parent=mouse; arrow('body',.90,.10,.40,deep).parent=mouse
mesh('counter',[(-150,-150,TABLE),(150,-150,TABLE),(150,150,TABLE),(-150,150,TABLE)],[(0,1,2,3)],[counter],smooth=False)
# --- a cup of tea
cup=empty('cup'); cup.location=(-3.3,-9.9,TABLE)
for o in(lathe('saucer',[(0,0),(1.4,0),(2.5,.38),(2.55,.46),(2.45,.48),(1.4,.14),(0,.12)],m=milk,seg=160),lathe('bowl',[(0,.12),(.8,.12),(1.45,.9),(1.7,1.75),(1.62,1.78),(1.36,.95),(.7,.3),(0,.26)],m=plum,seg=160),lathe('drink',[(0,1.42),(1.50,1.42),(1.50,1.44),(0,1.45)],m=tea,seg=96),tube('ear',[(1.52+.62*math.sin(a),0,1.12+.42*math.cos(a)) for a in np.linspace(.1,2.9,20)],.11,plum)): o.parent=cup
cup.rotation_euler=(0,0,.6)
for x,y,r in((3.0,-10.4,.3),(4.0,-10.9,.9)): o=rbox('cube',.95,.95,.95,.12,sugar,.08); o.location=(x,y,TABLE); o.rotation_euler=(0,0,r)
def leaf(x,y,r,s):
    v=[];f=[]
    for i in range(21):
        u=i/20; w=.42*math.sin(math.pi*u**.8)
        for j in range(9): k=(j-4)/4; v.append((u*2*s,w*k*s*1.3,s*(.16*abs(k)+.25*math.sin(math.pi*u)*.6)))
    for i in range(20):
        for j in range(8): f.append((i*9+j,(i+1)*9+j,(i+1)*9+j+1,i*9+j+1))
    o=mesh('leaf',v,f,[mint],sharp=180); o.modifiers.new('s','SOLIDIFY').thickness=.04; o.location=(x,y,TABLE+.03); o.rotation_euler=(0,0,r)
leaf(1.0,-9.6,.5,.8); leaf(.9,-9.7,2.0,.65); leaf(5.0,-9.2,1.9,.6); leaf(-5.6,8.6,.9,.9); leaf(-5.7,8.5,2.2,.7)
light(); cam=camera(60)
SHOT=[(-3,-1.1,.2,25,42,22,10,.75),(2.6,-1.05,.2,25.5,41,20,9,.7),(6.8,-.9,-.1,27.5,37,16,7,.6),(9.2,-.7,-.1,29,34,13,5,.55),(11.6,-.15,-.2,34.5,27,8,3,.5),(18,-.1,-.2,34.8,23,6,2,.45)]
for f in range(NF):
    t=f/FPS; shot(cam,f,SHOT); y=tip(t); over=ease(t,B['lay'],B['lay']+.5)
    # the rolled-up menu slides under the mouse and lifts it (1.15)
    dip=max(0,1-abs(y-(GAPY-.45))/.5)*(1-over)                 # it drops into the gap until the bridge is there
    mouse.location=(-.55+.05*math.sin(2*t),y,.62-.34*dip+.10*over*(y<GAPY)+1.15*(1-min(1,rolled(t)))); mouse.rotation_euler=(.12-.25*dip,-.10,.04*math.sin(1.7*t))
    br.location=(BX,GAPY-.48+2.0*(1-over)*0,.03+2.2*(1-over)); br.rotation_euler=(.5*(1-over),0,0); br.hide_render=t<B['lay']
    q=ease(t,B['code'],B['code']+.55); cod.location=(9*(1-q),6.0+1.2*(1-q),.42+2.4*(1-q)); cod.rotation_euler=(0,0,-.4*(1-q)); cod.hide_render=t<B['code']
    key(cod,f,'location','rotation_euler','hide_render'); key(br,f,'location','rotation_euler','hide_render'); key(mouse,f,'location','rotation_euler')
if __name__=='__main__': main(None,'teagap')
