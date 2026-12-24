"""Web reel: scroll a timetable sideways and the station names roll away; position: sticky keeps the first column. Look: paper.py."""
from paper import *
S=start(); UI=os.path.join(os.path.dirname(os.path.abspath(__file__)),'ui-timetable'); NF=int(os.environ.get('TT_FRAMES','418')); C=colours()
pic=lambda n,*a: tex(f'{UI}/{n}.png',*a)
ease=smooth
# --- when things happen (s), from the word times of the voice take
B=dict(q=7.7,fix=9.25,lift=10.6,pin=11.3,code=11.95,slide=12.9)      # q: "the nine fifteen", lift: "first column", pin: "sticky", slide: "stay put"
# --- the timetable: one long sheet wound on two rolls. scroll(t) = how far it has moved to the left
L=4.05; NAME=3.8; TW,TH=12.0,6.15; TY=-.35; Z=.16
KS=spline([0,1.35,1.75,2.3,2.6,5.7,B['fix'],B['fix']+.95,B['slide'],B['slide']+2.4,40],[.9,3.75,3.75,0,0,3.75,3.75,0,0,2.95,2.95])      # gone; back; one slow pull across; back for the fix; the slide under the names
def scroll(t): return float(KS(t))
def table(X,Y,t):
    s=X+TW/2-scroll(t)-L; x=s.copy(); z=np.full_like(X,Z); v=min(4.5,abs(scroll(t+.03)-scroll(t-.03))/.06)
    for side in(-1,1):
        out=side*s-L; wound=out>0; R=.34+.055*max(.01,float(out.max())); a=np.clip(out,0,None)/R; r=R*(1-.022*np.minimum(a,18))
        x=np.where(wound,side*(L+r*np.sin(a)),x); z=np.where(wound,Z+R-r*np.cos(a),z)
    flat=np.abs(s)<L; room=np.clip((L-np.abs(s))/1.1,0,1)
    z=z+flat*room*(.055*v*np.exp(-((x-1.2)/1.7)**2)+.02*v*np.sin(x*2.2-t*9))        # pulled paper lifts and ripples
    return x,Y+TY,z
# --- the names column lifts off the table, settles, and stays
def names(X,Y,t):
    up=ease(t,B['lift'],B['lift']+.4)*(1-ease(t,B['pin']-.15,B['pin']+.25)); s=X/NAME+.5
    wave=up*(.55*s**2+.16*np.sin(s*5+t*5)); push=.05*np.clip((s-.6)/.4,0,1)**2*(1+math.sin(t*2.6))
    return X-L+NAME/2,Y+TY,Z+.03+.14*ease(t,B['lift'],B['lift']+.25)+up*.75+wave+push
def code(X,Y,t):
    a=B['code']+.55; k=max(0,t-a); s=X/8.8+.5
    return X,Y,.8*(1-ease(t,B['code'],a))*s**2+(.26*math.exp(-k*6)*abs(math.cos(k*13)) if t>a else 0)*np.clip((s-.7)/.3,0,1)**2
# --- the page and its sheets
page=slab('page',9.2,13.8,.9,.36,pic('page'),C['white'],(0,-.4,TABLE))
tab=sheet('tab',TW,TH,.12,.05,pic('tab'),C['butter'],C['butter'],table,NF,280,30)
nam=sheet('names',NAME,TH,.2,.09,pic('names'),C['butter'],C['verm'],names,NF,40,200)
cod=sheet('code',8.8,3.72,.4,.14,pic('code',.35,.4),C['ink'],C['ink'],code,NF,60,120)
pins=[(lathe('pin',[(0,-.5),(.05,-.5),(.05,0),(.34,.02),(.40,.12),(.30,.24),(.24,.5),(.36,.62),(.36,.74),(0,.80)],m=C['verm'],seg=64,bevel=.02),y) for y in(TY+TH/2-.46,TY-TH/2+.5)]
touch=lathe('touch',[(0,0),(.66,0),(.80,.10),(.80,.24),(.66,.36),(0,.38)],m=mat('touch',(1.,.10,.03),.15,trans=.35,ior=1.3,coat=1.),seg=72,bevel=.03)
mesh('table',[(-150,-150,TABLE),(150,-150,TABLE),(150,150,TABLE),(-150,150,TABLE)],[(0,1,2,3)],[C['table']],smooth=False)
# --- things that belong to a journey
def put(o,x,y,z=TABLE,rz=0,s=1): o.location=(x,y,z); o.rotation_euler=(0,0,rz); o.scale=(s,)*3; return o
def track(o):
    for y in(-.62,.62): r=rbox('rail',70,.2,.22,.08,C['wood'],.04,z0=.16); r.parent=o; r.location=(0,y,0)
    for i in range(-30,31): r=rbox('sleeper',.42,2.1,.16,.08,C['wood'],.04); r.parent=o; r.location=(i*1.15,0,0)
def train(o):
    def part(p,x,y,z,rot=(0,0,0)): p.parent=o; p.location=(x,y,z); p.rotation_euler=rot
    def wheels(x):
        for dx in(-1,1):
            for y in(-.86,.72): part(lathe('wheel',[(0,0),(.42,0),(.46,.05),(.46,.12),(.2,.16),(0,.16)],m=C['ink'],seg=48),x+dx*.98,y,.82,(-math.pi/2,0,0))
    part(rbox('base',3.2,1.35,.4,.2,C['ink'],.08),0,0,.75); part(lathe('boiler',[(0,0),(.58,0),(.64,.06),(.64,1.75),(.58,1.82),(0,1.82)],m=C['verm'],seg=64),-1.55,0,1.72,(0,math.pi/2,0))
    part(rbox('cab',1.15,1.35,1.75,.2,C['verm'],.1),.95,0,1.1); part(rbox('roof',1.5,1.6,.2,.25,C['ink'],.08),.95,0,2.85); part(lathe('chimney',[(0,0),(.2,0),(.2,.5),(.32,.75),(.32,.85),(0,.85)],m=C['butter'],seg=48),-1,0,2.3); wheels(0)
    for i,m in enumerate((C['butter'],C['white'],C['butter'])):
        x=3.75+i*3.6; part(rbox('floor',3.1,1.35,.35,.2,C['ink'],.08),x,0,.75); part(rbox('car',2.95,1.3,1.5,.25,m,.12),x,0,1.1); part(rbox('hook',.5,.2,.12,.05,C['ink'],.02),x-1.8,0,.9); wheels(x)
        for k in range(3): part(rbox('window',.55,.05,.6,.08,C['ink'],.02),x-.85+k*.85,-.655,1.6)
line=empty('line'); put(line,-5.5,8.6,rz=.62,s=.8); track(line); toy=empty('toy',line); train(toy)
gold=mat('coin',(.95,.62,.20),.28,1)
for x,y,z,k in((-6.3,-2.0,0,1.),(-6.2,-1.9,.2,1.),(5.6,-8.9,0,1.)): put(lathe('coin',[(0,0),(.70,0),(.76,.05),(.76,.15),(.70,.20),(.62,.20),(.60,.16),(0,.16)],m=gold,seg=72,bevel=.015),x,y,TABLE+z,0,k)
light()
cam=camera(60)
SHOT=[(-3,-2.25,-1.5,22.5,44,26,12,.85),(2.2,-2.1,-1.45,23.5,43,24,11,.8),(5.7,-.8,-1.2,28,37,17,7,.65),(9.6,-.85,-1.1,28,35,16,7,.6),(12.4,-.15,-.7,32,25,8,3,.5),(18,0,-.7,32.5,22,6,2,.45)]
GRIP=[(-1,1.5),(1.7,5.9),(B['fix']-.15,B['fix']+1.0),(B['slide']-.2,B['slide']+2.6)]      # when the finger is down
def down(t): return max(ease(t,a-.2,a)*(1-ease(t,b,b+.25)) for a,b in GRIP)
for f in range(NF):
    t=f/FPS; shot(cam,f,SHOT)
    d=down(t); touch.location=(3.3-scroll(t)*.72,TY-TH/2-.5,Z+.05+1.2*(1-d)); touch.hide_render=d<.03; touch.scale=(.72*d+.001,)*3; key(touch,f,'hide_render','scale')
    for i,(p,y) in enumerate(pins):
        a=B['pin']+.18+.16*i; q=ease(t,a,a+.24); p.scale=(.8,)*3; p.location=(-L+1.75+1.3*i,TY+TH/2-.47,Z+.26+5*(1-q)); p.hide_render=t<a; key(p,f,'location','hide_render')
    q=ease(t,B['code'],B['code']+.55); cod.location=(9*(1-q),4.62+1.2*(1-q),.30+2.4*(1-q)); cod.rotation_euler=(0,0,-.4*(1-q)); cod.hide_render=t<B['code']
    nam.hide_render=t<B['lift']; toy.location=(8.2-t*.25-3.8*ease(t,5.7,9.4),0,0)
    for o in(cod,nam): key(o,f,'hide_render')
    for o in(touch,cod,toy): key(o,f,'location')
    key(cod,f,'rotation_euler')
if __name__=='__main__': main(None,'timetable')
