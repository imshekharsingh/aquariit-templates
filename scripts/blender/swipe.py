"""Web reel: one swipe too many on a row of photos and the whole page slides away, back to the search; with the swipe contained the photos stop and the page stays. Look: paper.py, holiday things on a lilac table."""
from paper import *
S=start(); UI=os.path.join(os.path.dirname(os.path.abspath(__file__)),'ui-swipe'); NF=int(os.environ.get('SW_FRAMES','408'))
pic=lambda n,*a: tex(f'{UI}/{n}.png',*a); ease=smooth
cream=mat('cream',(.95,.92,.85),.5); teal=mat('teal',(.005,.18,.15),.35,coat=.4); deep=mat('deep',(.005,.05,.045),.35,coat=.4); sand=mat('sand',(.86,.66,.42),.55); coral=mat('coral',(.90,.17,.07),.3,coat=.6); counter=mat('counter',(.47,.40,.72),.75,sheen=.2); shell=mat('shell',(.95,.74,.62),.3,coat=.5); black=mat('black',(.03,.03,.035),.45,coat=.2); steel=mat('steel',(.78,.78,.80),.25,1.)
# --- when things happen (s), from the word times of the voice take
B=dict(leave=[-.35,1.15],home=[1.3,1.8],drag=[1.95,2.95],leave2=[4.45,6.1],home2=[8.75,9.32],code=10.1,tug=[12.2],arrow=(6.35,8.62),nudge=(7.45,8.15))
PW=8.7                                                          # from one photo to the next
def gone(t):
    "0 the page lies here, 1 it has slid off to the right"
    for a,b,c,d in((*B['leave'],*B['home']),(*B['leave2'],*B['home2'])):
        if a<=t<b: return ease(t,a,b)
        if b<=t<d: return 1-ease(t,c,d)
    return 0.
def row(t):
    "how many photos the row is pulled to the left; it steps to photo two while the page is out of sight"
    k=0. if t<B['home'][0]-.02 else 1-ease(t,*B['drag'])
    for a in B['tug']:
        q=t-a
        if 0<=q<1.3: k=-.16*(ease(q,0,.45) if q<.55 else math.exp(-6*(q-.55))*math.cos(12*(q-.55)))
    return k
def page(X,Y,t):
    s=(4.8-X)/9.6; q=np.array([gone(max(-.4,t-.16*i/8)) for i in range(9)]); g=np.interp(s*8,np.arange(9),q)      # the finger pulls the right side first
    v=np.interp(s*8,np.arange(9),np.array([max(0,gone(t-.16*i/8+.05)-gone(t-.16*i/8-.05)) for i in range(9)]))
    return X+13.5*g,Y-.8*g,.03+.9*np.sin(np.pi*np.clip(g,0,1))+1.6*v*np.sin(np.pi*s)
def photo(i):
    def fn(X,Y,t):
        x=X+(i-row(t))*PW; a,b,c=page(np.clip(x,-7,7),Y+PY,t); over=np.clip(np.abs(x)-4.8,0,None); return a+(x-np.clip(x,-7,7)),b,c+.16-.12*np.minimum(over,1)
    return fn
PY=3.55
def code(X,Y,t):
    a=B['code']+.55; k=max(0,t-a); s=X/10.4+.5
    return X,Y,.8*(1-ease(t,B['code'],a))*s**2+(.26*math.exp(-k*6)*abs(math.cos(k*13)) if t>a else 0)*np.clip((s-.7)/.3,0,1)**2
# the browser's own idea: a back arrow slides in over the search page and nudges to the left
back=slab('arrow',2.6,2.6,1.299,.44,pic('arrow',.35,.4),teal)
slab('back',9.6,15.4,.9,.30,pic('back'),sand,(0,-.7,TABLE)); top=sheet('page',9.6,15.4,.9,.14,pic('page'),cream,cream,lambda X,Y,t: page(X,Y-.7,t),NF,60,90)
for i,n in enumerate(('one','two','three')): sheet(n,8.0,6.0,.5,.12,pic(n,.35,.4),cream,cream,photo(i),NF,50,60)
cod=sheet('code',10.4,3.8,.4,.14,pic('code',.35,.4),deep,deep,code,NF,60,40)
touch=lathe('touch',[(0,0),(.66,0),(.80,.10),(.80,.24),(.66,.36),(0,.38)],m=mat('touch',(.90,.17,.07),.15,trans=.35,ior=1.3,coat=1.),seg=72,bevel=.03)
mesh('counter',[(-150,-150,TABLE),(150,-150,TABLE),(150,150,TABLE),(-150,150,TABLE)],[(0,1,2,3)],[counter],smooth=False)
# --- things from a holiday
def at(o,x,y,z=0,rz=0): o.location=(x,y,TABLE+z); o.rotation_euler=(0,0,rz); return o
cm=empty('camera_'); at(cm,-5.6,9.4,0,.5); cm.scale=(.8,)*3
for o in(rbox('body',4.6,1.7,2.9,.5,coral,.12),lathe('ring',[(0,0),(1.15,0),(1.15,.9),(1.0,1.0),(.85,.7),(0,.7)],m=black,seg=96),lathe('glass',[(0,.72),(.5,.68),(.84,.6)],m=mat('lens',(.02,.03,.08),.03,coat=1.),seg=96),lathe('knob',[(0,0),(.38,0),(.38,.35),(.32,.4),(0,.4)],m=steel,seg=48),rbox('band',4.64,1.74,.9,.5,cream,.05)):
    o.parent=cm
    if o.name.startswith(('ring','glass')): o.rotation_euler=(math.pi/2,0,0); o.location=(.2,-.85,1.45)
    if o.name.startswith('knob'): o.location=(1.5,0,2.9)
    if o.name.startswith('band'): o.location=(0,0,1.0)
def scallop(x,y,s,rz,m):
    v=[];f=[];n,h=80,24
    for i in range(h+1):
        u=i/h
        for j in range(n+1):
            a=(j/n-.5)*2.5; r=u*(1.6+.05*math.cos(a*22)); v.append((r*math.sin(a)*s,r*math.cos(a)*s,s*(.62*math.sin(math.pi*min(1,u*.93+.07))**.8*math.cos(a*.9)+.07*u*math.cos(a*22))))
    for i in range(h):
        for j in range(n): f.append((i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j))
    return at(mesh('scallop',v,f,[m],sharp=180),x,y,.03,rz)
scallop(3.2,-11.4,1.0,-.4,shell); scallop(5.2,-10.0,.6,.7,cream)
rng=np.random.default_rng(3); stone=[cream,sand,mat('grey',(.42,.42,.50),.6),teal]
for i in range(7):
    s=rng.uniform(.18,.42); o=lathe('pebble',[(0,0),(.7*s,.02),(s,.3*s),(.7*s,.58*s),(0,.62*s)],m=stone[i%4],seg=40,sharp=180); at(o,rng.uniform(-6,6),rng.uniform(-12.5,-9.6),0,rng.uniform(0,6)); o.scale.y=rng.uniform(.65,1)
light()
cam=camera(60)
SHOT=[(-3,-1.1,.2,24,42,22,10,.75),(1.7,-1.0,.1,24.5,41,20,9,.7),(4.6,-.8,-.5,27.5,37,16,7,.6),(8.6,-.7,-.6,28.5,35,13,5,.55),(11.0,-.1,-.8,34.5,27,8,3,.5),(18,-.05,-.8,34.8,23,6,2,.45)]
for f in range(NF):
    t=f/FPS; shot(cam,f,SHOT)
    q=ease(t,B['code'],B['code']+.55); cod.location=(9*(1-q),-2.75+1.2*(1-q),.4+2.4*(1-q)); cod.rotation_euler=(0,0,-.4*(1-q)); cod.hide_render=t<B['code']
    g=gone(t); x,y,z=(float(v[0]) for v in page(np.array([-1.2-row(t)*PW*.5]),np.array([2.2]),t)); touch.location=(x,y,z+.35)
    key(cod,f,'location','rotation_euler','hide_render'); key(touch,f,'location')
    a,b=B['arrow']; q=ease(t,a,a+.55)*(1-ease(t,b,b+.4)); nudge=sum(max(0,math.sin(math.pi*min(1,max(0,(t-n)/.42)))) for n in B['nudge'])
    back.location=(-9+8.2*q-.55*nudge,-3.05,TABLE+.32); back.hide_render=q<.01; key(back,f,'location','hide_render')
if __name__=='__main__': main(None,'swipe')
