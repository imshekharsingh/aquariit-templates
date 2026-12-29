"""Toy town: one switch, one train, the whole town wakes up; noon to night and back. python toy.py still t1,t2 pct spp | anim a b spp [part parts]"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
import random
R=random.Random(4); V=Vector; DUR=16.; TAU=2*math.pi; LOOP=lambda k,t,p=0: math.sin(TAU*k*t/DUR+p)
S=reset(1080,1920,24); S.cycles.use_light_tree=True; S.cycles.max_bounces=5; S.view_settings.look='AgX - Medium High Contrast'
W=S.world.node_tree.nodes['Background']
# ------------------------------------------------------------ quiet matte palette, one accent
wall =[mat('w%d'%i,c,.75) for i,c in enumerate([(.80,.77,.71),(.70,.69,.66),(.60,.63,.64),(.74,.68,.60)])]
roofs=[mat('r%d'%i,c,.7) for i,c in enumerate([(.085,.145,.205),(.15,.215,.27),(.26,.30,.32)])]
RED=mat('accent',(.78,.115,.030),.42,coat=.2,coat_r=.25)
land=[mat('l%d'%i,c,.85) for i,c in enumerate([(.22,.33,.23),(.27,.38,.26),(.31,.42,.29),(.36,.46,.32),(.42,.50,.36),(.49,.55,.41),(.57,.60,.48),(.66,.67,.57)])]
plinth=mat('plinth',(.70,.69,.66),.6); white=mat('white',(.84,.83,.80),.55); dark=mat('dark',(.035,.045,.055),.5); road=mat('road',(.46,.47,.46),.8); rail=mat('rail',(.30,.31,.32),.35,.6); sleeper=mat('sleeper',(.50,.48,.44),.8)
leaf=[mat('t%d'%i,c,.85) for i,c in enumerate([(.060,.135,.090),(.090,.180,.110),(.140,.230,.130)])]; trunk=mat('trunk',(.28,.22,.17),.8)
glass=mat('glass',(.10,.14,.17),.18); wool=mat('wool',(.86,.84,.79),.95); cloudm=mat('cloud',(.90,.90,.89),.9)
def glow(name,off,on,rough=.4):
    "object colour's red channel is how much the lamp is on"
    m=mat(name,off,rough); n=N(m); f=n.n('ShaderNodeSeparateColor',{0:n.n('ShaderNodeObjectInfo').outputs['Color']}).outputs[0]
    n.b.inputs['Emission Color'].default_value=(*on,1); n.l(f,n.b.inputs['Emission Strength']); return m
winM=glow('win',(.10,.14,.17),(1.,.56,.22),.18); lampM=glow('lamp',(.80,.78,.74),(1.,.62,.28)); bulbM=glow('bulb',(.82,.80,.76),(1.,.70,.38)); redM=glow('redl',(.45,.08,.03),(1.,.16,.04))
wat=mat('water',(.035,.130,.185),.12); q=N(wat); wv=q.t.nodes.new('ShaderNodeValue'); tc=q.n('ShaderNodeNewGeometry').outputs['Position']
cmb=q.n('ShaderNodeTexNoise',{'Vector':tc,'W':wv.outputs[0],'Scale':3.2,'Detail':2.},noise_dimensions='4D'); q.bump(cmb.outputs[0],.22,.05)
# ------------------------------------------------------------ helpers
def box(n,x,y,z,w,d,h,m,b=.03,rot=0,par=None):
    o=mesh(n,[(sx*w/2,sy*d/2,sz*h) for sz in(0,1) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],[m],sharp=30)
    if b: bev(o,b,3,40)
    o.location=(x,y,z); o.rotation_euler[2]=rot; o.parent=par; return o
def gable(n,x,y,z,w,d,h,m,rot=0,over=.07,par=None):
    w+=2*over; d+=2*over
    o=mesh(n,[(-w/2,-d/2,0),(w/2,-d/2,0),(w/2,d/2,0),(-w/2,d/2,0),(-w/2,0,h),(w/2,0,h)],[(3,2,1,0),(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],[m],sharp=20); bev(o,.025,2,20); o.location=(x,y,z); o.rotation_euler[2]=rot; o.parent=par; return o
def cyl(n,x,y,z,r,h,m,b=.02,seg=48,par=None,r2=None):
    r2=r if r2 is None else r2; o=lathe(n,[(0,0),(r,0),(r2,h),(0,h)],seg=seg,m=m,bevel=b); o.location=(x,y,z); o.parent=par; return o
def ball(n,x,y,z,r,m,sz=1.,seg=20,par=None):
    o=lathe(n,[(r*math.sin(a),-r*math.cos(a)*sz) for a in np.linspace(0,math.pi,seg)],seg=32,m=m,sharp=80); o.location=(x,y,z); o.parent=par; return o
def blob(rx,ry,p=2.6,n=160,wob=0.,ph=0.):
    o=[]
    for a in np.linspace(0,TAU,n,endpoint=False):
        c,s=math.cos(a),math.sin(a); k=(abs(c)**p+abs(s)**p)**(-1/p)*(1+wob*math.sin(3*a+ph)+wob*.6*math.sin(5*a+2*ph)); o.append((rx*k*c,ry*k*s))
    return o
def slab(n,pts,z,h,m,b=.05):
    k=len(pts); o=mesh(n,[(x,y,z) for x,y in pts]+[(x,y,z+h) for x,y in pts],[tuple(reversed(range(k))),tuple(range(k,2*k))]+[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)],[m],sharp=40); bev(o,b,3,40); return o
# ------------------------------------------------------------ table, plinth, water, hill (an architect's contour model)
table=mat('table',(.20,.385,.455),.75); mesh('table',[(-60,-40,-.9),(60,-40,-.9),(60,90,-.9),(-60,90,-.9)],[(0,1,2,3)],[table],smooth=False)
def hole(o,pts,z0,z1):
    c=slab('cut',pts,z0,z1-z0,plinth,0); c.hide_render=True; c.display_type='WIRE'; m=o.modifiers.new('h','BOOLEAN'); m.object=c; m.operation='DIFFERENCE'; m.solver='EXACT'; o.modifiers.move(len(o.modifiers)-1,0)
XY=lambda P,cx,cy:[(x+cx,y+cy) for x,y in P]
BASE=slab('plinth',XY(blob(5.35,8.15,5.),0,8.0),-.9,.72,plinth,.10); LAND=slab('land',XY(blob(5.35,8.15,5.),0,8.0),-.17,.17,land[1],.05)
HARB=[(6.5,5.35),(3.2,5.45),(1.4,5.55),(.2,5.75),(-.55,6.2),(-.75,6.85),(-.45,7.5),(.3,7.95),(1.6,8.15),(3.2,8.2),(6.5,8.25)]
from scipy.interpolate import splprep,splev
hp=np.array(HARB); t_,_=splprep(hp.T,s=0.02); HB=list(zip(*splev(np.linspace(0,1,120),t_))); HB=HB[::-1]
hole(LAND,HB,-.4,.4); hole(BASE,HB,-.55,.4)
WAT=mesh('sea',[(-1,5.2,-.24),(5.33,5.2,-.24),(5.33,8.4,-.24),(-1,8.4,-.24)],[(0,1,2,3)],[wat],smooth=False)
HC=(.35,13.0)
for i in range(8): slab('hill%d'%i,XY(blob(3.95-.46*i,2.95-.33*i,2.5,wob=.035,ph=i*.35+1),HC[0]+.05*i,HC[1]+.07*i),.40*i-.02,.42,land[min(7,i)],.05)
hz=lambda x,y: max([0]+[.40*(i+1) for i in range(8) if ((abs(x-HC[0]-.05*i)/(3.95-.46*i))**2.5+(abs(y-HC[1]-.07*i)/(2.95-.33*i))**2.5)<.90])
# ------------------------------------------------------------ the track
TP=[(-2.2,3.25,.10),(0,3.2,.10),(2.0,3.25,.10),(3.55,3.75,.12),(4.3,5.0,.20),(4.35,6.8,.32),(4.3,8.6,.62),(4.0,10.2,.95),(3.0,11.7,1.2),(1.6,12.6,1.3),(0,12.9,1.3),(-1.6,12.6,1.3),(-3.2,11.4,1.3),(-4.15,9.7,1.22),(-4.35,7.8,.95),(-4.3,5.9,.55),(-4.15,4.5,.22),(-3.5,3.5,.12)]
tk,_=splprep(np.array(TP+TP[:1]).T,s=0,per=1); P0=np.array(splev(np.linspace(0,1,4001),tk)).T; AR=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P0,axis=0),axis=1))]; LEN=AR[-1]
def at(s): s=s%LEN; return np.array([np.interp(s,AR,P0[:,k]) for k in range(3)])
def tan(s): d=at(s+.03)-at(s-.03); return d/np.linalg.norm(d)
def ribbon(n,offs,m,a=0,b=None,step=.08,b_=0,lip=0.):
    "sweeps the (sideways,up) outline along the track"
    b=LEN if b is None else b; full=b-a>=LEN-1e-6; ss=np.linspace(a,b,int((b-a)/step),endpoint=not full); v=[]; k=len(offs)
    for s in ss:
        p=at(s); d=tan(s); r=np.array([d[1],-d[0],0]); r/=np.linalg.norm(r)
        v+=[tuple(p+r*o+np.array([0,0,u])) for o,u in offs]
    f=[]; L=len(ss)
    for i in range(L if full else L-1):
        j=(i+1)%L; f+=[(i*k+q,j*k+q,j*k+(q+1)%k,i*k+(q+1)%k) for q in range(k)]
    if not full: f+=[tuple(range(k)),tuple(reversed(range((L-1)*k,L*k)))]
    o=mesh(n,v,f,[m],sharp=40); return o
def s_near(x,y): return AR[np.argmin((P0[:,0]-x)**2+(P0[:,1]-y)**2)]
BR0,BR1=s_near(4.33,5.45),s_near(4.33,8.12)                       # the lifting bridge
sq=lambda w,a,b:[(-w,a),(w,a),(w,b),(-w,b)]
for a,b in((0,BR0),(BR1,LEN)): ribbon('deck',sq(.33,-.13,0.),white,a,b); [ribbon('rail',[(q+x,y) for x,y in((-.018,0.),(.018,0.),(.018,.05),(-.018,.05))],rail,a,b) for q in(-.16,.16)]
def ties(a,b,par=None,org=None):
    for s in np.arange(a+.1,b-.05,.24):
        p=at(s); d=tan(s); o=box('tie',*(p-(org if org is not None else 0)),.46,.085,.02,sleeper,0,math.atan2(d[1],d[0])+math.pi/2,par)
ties(0,BR0); ties(BR1,LEN)
for s in np.arange(BR1+.35,LEN,1.05):                               # viaduct legs
    p=at(s)
    if p[2]>.28 and hz(p[0],p[1])<.4: cyl('leg',p[0],p[1],0,.14,p[2]-.1,white,.02,r2=.10)
BRM=empty('BR'); pA=at(BR0); BRM.location=pA; dB=at(BR1)-pA; BL=float(np.linalg.norm(dB)); BA=math.atan2(dB[1],dB[0]); BRE=math.asin(dB[2]/BL); BRM.rotation_mode='XYZ'
for h_,sg,x0 in(('L',1,0),('R',-1,BL)):
    e=empty('leaf'+h_,BRM); e.location=(x0,0,0)
    o=box('bd',sg*BL/4,0,-.10,BL/2-.02,.66,.10,white,.02,par=e)
    for q in(-.16,.16): box('br',sg*BL/4,q,0,BL/2-.02,.036,.05,rail,0,par=e)
    for x in np.arange(.15,BL/2,.24): box('bt',sg*x,0,0,.085,.46,.02,sleeper,0,par=e)
    for q in(-.34,.34): tube('truss',[(sg*.05,q,.0),(sg*.45,q,.34),(sg*(BL/2-.25),q,.34),(sg*(BL/2-.05),q,.0)],.028,RED,10).parent=e
BRM.rotation_euler=(0,-BRE,BA); LEAF=[bpy.data.objects['leafL'],bpy.data.objects['leafR']]
for y in(5.28,8.36):
    p=at(s_near(4.33,y))
    for q in(-.52,.52): cyl('pier',p[0]+q,p[1],-.3,.13,p[2]+.95,white,.03)
    for q in(-.52,.52): o=ball('pl',p[0]+q,p[1],p[2]+.72,.085,redM); o['tag']='bridge'
def portal(x,y):
    s=s_near(x,y); p=at(s); d=tan(s); e=empty('portal'); e.location=p; e.rotation_euler=(0,0,math.atan2(d[1],d[0])); A=np.linspace(0,math.pi,24)
    out=[(-.56,-.5)]+[(-.56*math.cos(a),.30+.56*math.sin(a)) for a in A]+[(.56,-.5)]; inn=[(-.42,-.5)]+[(-.40*math.cos(a),.30+.40*math.sin(a)) for a in A]+[(.42,-.5)]; n=len(out); v=[(x_,a,b) for x_ in(-.10,.10) for q in(out,inn) for a,b in q]; f=[]
    for i in range(n-1): f+=[(i,i+1,n+i+1,n+i),(2*n+i,3*n+i,3*n+i+1,2*n+i+1),(i,2*n+i,2*n+i+1,i+1),(n+i,n+i+1,3*n+i+1,3*n+i)]
    o=mesh('arch',v,f,[white],sharp=40); o.parent=e; return s
PIN,POUT=None,None
for s in np.arange(BR1,LEN,.02):
    p=at(s); ins=hz(p[0],p[1])>p[2]+.55
    if ins and PIN is None: PIN=s
    if PIN and not ins and POUT is None and s>PIN+1: POUT=s
portal(*at(PIN)[:2]); portal(*at(POUT)[:2])
for s0,sg in((PIN,1),(POUT,-1)):                                    # a dark mouth
    p=at(s0+sg*.32); d=tan(s0); A=np.linspace(0,math.pi,20); o=mesh('mouth',[(0,-.41*math.cos(a),.30+.41*math.sin(a)) for a in A]+[(0,.42,-.1),(0,-.42,-.1)],[tuple(range(22))],[dark],smooth=False); o.location=p; o.rotation_euler=(0,0,math.atan2(d[1],d[0]))
# ------------------------------------------------------------ the train
def car(kind,L=.98,w=.42,h=.44):
    e=empty('car'); m=RED if kind=='loco' else white; n=22; pr=[]                     # rounded body = superellipse sections along x
    xs=np.linspace(-L/2,L/2,26); v=[];f=[]
    for x in xs:
        u=abs(x)/(L/2); fr=(x>0 and kind=='loco'); pw=2.6 if fr else 9; k=max(.02,(1-u**pw))**(1/pw)
        for a in np.linspace(0,TAU,n*2,endpoint=False):
            c,s=math.cos(a),math.sin(a); r=(abs(c)**4+abs(s)**4)**-.25; v.append((x,w/2*k*r*c,.10+h/2+h/2*(k if fr else min(1,k+.0))*r*s*(1 if s>0 else 1)))
    K=n*2
    for i in range(len(xs)-1): f+=[(i*K+q,(i+1)*K+q,(i+1)*K+(q+1)%K,i*K+(q+1)%K) for q in range(K)]
    f+=[tuple(range(K)),tuple(reversed(range((len(xs)-1)*K,len(xs)*K)))]
    mesh('body',v,f,[m],sharp=50).parent=e
    box('band',0,0,.115,L*.86 if kind!='loco' else L*.74,w+.012,.05,dark if kind=='loco' else RED,.01,par=e).location.x=0 if kind!='loco' else -.07
    for sg in(-1,1):
        for x in np.linspace(-L*.32,L*.32 if kind!='loco' else L*.12,4 if kind!='loco' else 3): o=box('tw',x,sg*(w/2-.004),.33,.13,.02,.12,winM,.008,par=e); o['tag']='train'
    if kind=='loco':
        o=ball('hl',L/2-.045,0,.26,.05,bulbM,par=e); o['tag']='train'
        o=box('ws',L*.33,0,.40,.17,w*.80,.10,glass,.03,par=e); o.rotation_euler[1]=.42
    for x in(-.28,.28): box('bogie',x,0,.03,.26,.30,.09,dark,.02,par=e)
    return e
CARS=[car('loco'),car('c'),car('c'),car('c')]; GAP=1.05
HL=bpy.data.lights.new('head','SPOT'); HL.color=(1,.80,.55); HL.spot_size=math.radians(55); HL.spot_blend=.8; HL.shadow_soft_size=.05; hl=link(bpy.data.objects.new('head',HL)); hl.parent=CARS[0]; hl.location=(.56,0,.28); hl.rotation_euler=(0,math.radians(-80),0)
# ------------------------------------------------------------ buildings; a window is an object, lit by its own time
WIN=[]
def win(x,y,z,w,h,rot=0,par=None,t=None):
    o=box('window',x,y,z,w,.03,h,winM,.008,rot,par); o['on']=t if t is not None else R.random(); WIN.append(o); return o
def house(x,y,w,d,h,rot=0,wi=0,ri=0,rh=.45,cols=2,rows=1,z=0,chim=True):
    e=empty('house'); e.location=(x,y,z); e.rotation_euler[2]=rot; box('hb',0,0,0,w,d,h,wall[wi],.03,par=e); gable('roof',0,0,h,w,d,rh,roofs[ri],par=e)
    for r in range(rows):
        for c in range(cols): win((c-(cols-1)/2)*w/cols*.95,-d/2,.22+r*(h-.12)/rows,.17,.24,par=e)
    for r in range(rows): 
        for sg in(-1,1): win(sg*w/2,0,.22+r*(h-.12)/rows,.17,.24,math.pi/2,e)
    if chim: box('chim',w*.24,.10,h+.08,.12,.12,rh+.08,wall[wi],.015,par=e)
    return e
def tower(x,y,w,d,h,wi=2,cols=3,rows=5,z=0,rot=0):
    e=empty('tower'); e.location=(x,y,z); e.rotation_euler[2]=rot; box('tb',0,0,0,w,d,h,wall[wi],.04,par=e); box('tt',0,0,h,w*.55,d*.55,.14,wall[1],.02,par=e)
    for r in range(rows):
        for c in range(cols): win((c-(cols-1)/2)*w/cols*.92,-d/2,.22+r*(h-.25)/rows,w/cols*.55,(h-.25)/rows*.58,par=e)
        for c in range(2):
            for sg in(-1,1): win(sg*w/2,(c-.5)*d*.45,.22+r*(h-.25)/rows,d*.26,(h-.25)/rows*.58,math.pi/2,e)
    return e
# front street of shops, awnings roll out as the train goes by
AWN=[]
def shop(x,y,w,h,wi,d=.85,red=False):
    e=empty('shop'); e.location=(x,y,0); box('sb',0,0,0,w,d,h,wall[wi],.03,par=e); box('para',0,0,h,w+.05,d+.05,.07,roofs[wi%3],.02,par=e)
    win(0,-d/2,.12,w*.74,.36,par=e,t=.05)
    for c in(-1,0,1): win(c*w*.29,-d/2,.80,.17,.24,par=e)
    a=empty('awn',e); a.location=(0,-d/2-.01,.66); n=8; sw=w*.86/n
    for i in range(n): m=(RED if red else roofs[0]) if i%2==0 else white; mesh('aw',[((i-n/2)*sw,0,0),((i+1-n/2)*sw,0,0),((i+1-n/2)*sw,-.34,-.13),((i-n/2)*sw,-.34,-.13),((i+1-n/2)*sw,-.34,-.20),((i-n/2)*sw,-.34,-.20)],[(0,3,2,1),(3,5,4,2)],[m],smooth=False).parent=a
    AWN.append((a,x)); return e
shop(-2.55,4.72,1.05,1.32,0); shop(-1.45,4.72,1.0,1.55,2,red=True); shop(-.40,4.72,.98,1.25,3); shop(.68,4.70,1.05,1.48,1)
house(-3.0,6.05,.80,.72,.80,.10,0,0); house(-1.95,6.05,.78,.72,.95,-.06,3,1); house(-3.05,7.30,.78,.72,.95,-.08,1,2); house(-1.9,7.35,.82,.74,.85,.12,0,0)
tower(-2.95,8.75,.95,.85,2.15,2); tower(-1.75,8.75,.85,.8,1.55,0,rows=4); house(-.65,9.0,.8,.72,.9,-.1,3,1)
house(-3.2,10.15,.7,.65,.75,.3,1,0)
house(2.9,4.72,.80,.72,.80,.0,0,0)
CT=empty('clock'); CT.location=(-.95,7.25,0); box('ctb',0,0,0,.52,.52,2.05,wall[0],.03,par=CT)          # the clock tower keeps the film's own time
box('cth',0,0,2.05,.62,.62,.62,white,.04,par=CT); o=mesh('ctr',[(-.36,-.36,2.67),(.36,-.36,2.67),(.36,.36,2.67),(-.36,.36,2.67),(0,0,3.2)],[(3,2,1,0),(0,1,4),(1,2,4),(2,3,4),(3,0,4)],[roofs[0]],smooth=False); o.parent=CT
fc=cyl('face',0,-.315,2.36,.235,.03,lampM,.005,par=CT); fc.rotation_euler[0]=math.radians(90); fc['tag']='clock'
HAND=[]
for L_,w_ in((.12,.034),(.19,.022)): e=empty('hand',CT); e.location=(0,-.352,2.36); box('hh',0,0,-.02,w_,.012,L_+.02,dark,0,par=e); HAND.append(e)
# ------------------------------------------------------------ big wheel on the quay
FW=empty('FW'); FW.location=(1.55,9.35,2.12); WR=empty('WR',FW); RR=1.72; GON=[]
for y in(-.20,.20):
    for r in(RR,RR-.17): o=tube('rim',[(r*math.cos(a),y,r*math.sin(a)) for a in np.linspace(0,TAU,120,endpoint=False)],.028,white,10,cyc=True); o.parent=WR
    for k in range(12): a=TAU*k/12; tube('sp',[(0,y,0),(RR*math.cos(a),y,RR*math.sin(a))],.014,white,8).parent=WR
    for sx in(-1,1): tube('leg',[(0,y*1.5,0),(sx*.95,y*2.6,-2.12)],.055,white,12).parent=FW
o=cyl('axle',0,.35,0,.13,.70,RED,.02,par=FW); o.rotation_euler[0]=math.radians(90)
for k in range(12):
    a=TAU*(k+.5)/12; o=ball('fb',RR*math.cos(a),-.23,RR*math.sin(a),.05,bulbM,par=WR); o['tag']='wheel'; o['k']=k
    g=empty('gon'); g.parent=FW; ball('gb',0,-.02,-.19,.185,RED if k%4==0 else (roofs[1] if k%2 else white),.85,par=g); GON.append(g)
    for a2 in(TAU*k/12+TAU/36,TAU*k/12-TAU/36): o=ball('fb',RR*math.cos(a2),-.23,RR*math.sin(a2),.032,bulbM,par=WR); o['tag']='wheel'; o['k']=k
box('quay',1.55,9.35,0,2.5,1.0,.08,road,.03)
# ------------------------------------------------------------ wind turbines and the light on the hill
TURB=[]
def turbine(x,y,z,h,sc=1.):
    cyl('mast',x,y,z,.075*sc,h,white,.01,r2=.045*sc); e=empty('rot'); e.location=(x,y-.14*sc,z+h); nb=box('nac',x,y,z+h-.06*sc,.13*sc,.34*sc,.12*sc,white,.03)
    ball('nose',0,-.05*sc,0,.075*sc,RED,par=e)
    for k in range(3):
        q=empty('bl',e); q.rotation_euler[1]=TAU*k/3; L=.98*sc; mesh('blade',[(-.02*sc,-.03,0),(.075*sc,-.03,.12*L),(.055*sc,-.03,.5*L),(.012*sc,-.03,L),(-.012*sc,-.03,L),(-.03*sc,-.03,.2*L)],[(0,1,2,3,4,5)],[white],smooth=False).parent=q
    TURB.append(e)
turbine(-1.7,12.9,1.95,1.75); turbine(2.35,13.9,1.55,1.95,1.05); turbine(-2.6,14.2,.75,1.6,.9)
LH=empty('LH'); hzx=3.22; LH.location=(.72,13.45,hzx-.02); lathe('lh',[(0,0),(.36,0),(.24,1.25),(0,1.25)],seg=64,m=white,bevel=.02).parent=LH; lathe('lhb',[(0,.45),(.335,.45),(.300,.78),(0,.78)],seg=64,m=RED).parent=LH
cyl('gal',0,0,1.25,.33,.06,dark,.01,par=LH); LL=cyl('lens',0,0,1.31,.17,.27,bulbM,.01,par=LH); LL['tag']='light'; lathe('cap',[(0,1.58),(.26,1.58),(.0,1.82)],seg=48,m=dark).parent=LH
BEAM=empty('beam',LH); BEAM.location=(0,0,1.45)
bm=bpy.data.materials.new('beam'); bm.use_nodes=True; nt=bm.node_tree; nt.nodes.clear(); ou=nt.nodes.new('ShaderNodeOutputMaterial'); em=nt.nodes.new('ShaderNodeEmission'); tr=nt.nodes.new('ShaderNodeBsdfTransparent'); ad=nt.nodes.new('ShaderNodeAddShader'); em.inputs[0].default_value=(1,.78,.48,1)
oc=nt.nodes.new('ShaderNodeTexCoord'); se=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(oc.outputs['UV'],se.inputs[0]); oi=nt.nodes.new('ShaderNodeObjectInfo'); sc_=nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(oi.outputs['Color'],sc_.inputs[0])
def M_(op,a,b): x=nt.nodes.new('ShaderNodeMath'); x.operation=op; [nt.links.new(q,x.inputs[i]) if isinstance(q,bpy.types.NodeSocket) else setattr(x.inputs[i],'default_value',q) for i,q in enumerate((a,b))]; return x.outputs[0]
fade=M_('POWER',M_('SUBTRACT',1.,se.outputs[0]),1.8); ed=M_('SUBTRACT',1.,M_('POWER',M_('ABSOLUTE',M_('SUBTRACT',M_('MULTIPLY',se.outputs[1],2.),1.),0),1.6)); nt.links.new(M_('MULTIPLY',M_('MULTIPLY',fade,ed),M_('MULTIPLY',sc_.outputs[0],.42)),em.inputs[1]); nt.links.new(em.outputs[0],ad.inputs[0]); nt.links.new(tr.outputs[0],ad.inputs[1]); nt.links.new(ad.outputs[0],ou.inputs[0])
for sg in(1,-1):
    o=mesh('beamq',[(sg*.12,0,-.07),(sg*4.6,0,-.62),(sg*4.6,0,.62),(sg*.12,0,.07)],[(0,1,2,3)],[bm],smooth=False); uv=o.data.uv_layers.new(); [setattr(uv.data[i],'uv',c) for i,c in enumerate(((0,0),(1,0),(1,1),(0,1)))]; o.parent=BEAM; o.visible_shadow=o.visible_diffuse=o.visible_glossy=False; o['tag']='light'
# ------------------------------------------------------------ boats, whale, sheep, trees, lamps, clouds, balloon
def boat(L=.62,red=False):
    e=empty('boat'); v=[];f=[]; xs=np.linspace(-1,1,14)
    for x in xs:
        w=.30*(1-max(0,x)**2.2)*(.86 if x<-.9 else 1)+.004; v+=[(x*L/2*1.0,-w/2*L*1.25,.13+.05*max(0,x)**2),(x*L/2*.86,-w*.30*L*1.25,-.04),(x*L/2*.86,w*.30*L*1.25,-.04),(x*L/2,w/2*L*1.25,.13+.05*max(0,x)**2)]
    for i in range(13): f+=[(i*4+q,i*4+4+q,i*4+5+q,i*4+1+q) for q in range(3)]+[(i*4+3,i*4+7,i*4+4,i*4)]
    f+=[(0,1,2,3),(55,54,53,52)]; mesh('hull',v,f,[RED if red else white],sharp=40).parent=e; return e
B1=boat(.80,True); box('cab',-.08,0,.13,.26,.19,.17,white,.03,par=B1); o=box('cw',-.08,-.095,.19,.17,.012,.065,winM,0,par=B1); o['tag']='boat'
def sail(e): tube('mst',[(0,0,.1),(0,0,.95)],.013,dark,8).parent=e; mesh('sl',[(-.03,0,.20),(-.34,0,.22),(-.03,0,.92)],[(0,1,2)],[white],smooth=False).parent=e; mesh('sl',[(.03,0,.20),(.25,0,.22),(.03,0,.78)],[(0,1,2)],[wool],smooth=False).parent=e
B2=boat(.60); sail(B2); B3=boat(.52); sail(B3); B3.scale=(.85,)*3
WH=empty('whale'); whm=mat('whale',(.62,.73,.77),.28)
tube('tail',[(0,0,-.5),(.0,0,-.1),(.02,0,.20),(.05,0,.36)],.12,whm,20,rad=[1.3,1.,.55,.35]).parent=WH
_o=[(0,.40),(.10,.50),(.26,.60),(.44,.66),(.42,.56),(.30,.42),(.14,.31),(.05,.26)]
pts=_o+[(-x,z) for x,z in _o[::-1][:-1]]; n_=len(pts)
o=mesh('fluke',[(x,-.03,z) for x,z in pts]+[(x,.03,z) for x,z in pts],[tuple(range(n_)),tuple(reversed(range(n_,2*n_)))]+[(i,n_+i,n_+(i+1)%n_,(i+1)%n_) for i in range(n_)],[whm],sharp=60); bev(o,.02,3,50); o.parent=WH
DRP=[]; dropm=mat('drop',(.75,.88,.93),.08)
for i in range(26): DRP.append((ball('dp',0,0,0,R.uniform(.022,.045),dropm,1.2,8),R.uniform(-1,1),R.uniform(.15,.95),R.uniform(-.25,.25)))
RG=[lathe('ring',[(.96,0),(1.,.018),(1.04,0)],seg=90,m=dropm) for _ in range(2)]
SHEEP=[]
def sheep():
    e=empty('sheep'); ball('sb',0,0,.19,.135,wool,.82,par=e); ball('sb',-.09,0,.20,.115,wool,.85,par=e); ball('sb',.08,.0,.22,.10,wool,.9,par=e); ball('sh',.20,0,.27,.062,dark,1.1,par=e); [cyl('sl',x,y,0,.018,.12,dark,0,12,e) for x in(-.09,.08) for y in(-.055,.055)]; SHEEP.append(e); return e
for _ in range(4): sheep()
def tree(x,y,s=1.,k=0,z=None):
    z=hz(x,y) if z is None else z; cyl('tr',x,y,z,.03*s,.24*s,trunk,0,12)
    if k: lathe('cone',[(0,0),(.20*s,0),(.17*s,.10*s),(.0,.72*s)],seg=32,m=leaf[R.randrange(3)],bevel=.02).location=(x,y,z+.14*s)
    else: ball('cr',x,y,z+.42*s,.23*s,leaf[R.randrange(3)],1.12)
PM=[at(PIN)-np.array([0,.4,0]),at(POUT)-np.array([0,.4,0])]
def ontrack(x,y,d=.62): return np.min((P0[:,0]-x)**2+(P0[:,1]-y)**2)<d*d
OCC=[(-1.0,4.7,2.6,.95),(-2.4,7.6,1.5,2.7),(-.6,8.9,.75,.7),(1.55,9.35,1.45,.75),(2.9,4.72,.6,.6),(-.95,7.2,.5,.5),(0,1.2,1.9,1.25),(.72,13.45,.55,.55),(-1.7,12.9,.2,.2),(2.35,13.9,.2,.2),(-2.6,14.2,.2,.2),(-2,2.35,2.2,.5)]
n=0; pl=[]
for _ in range(6000):
    x,y=R.uniform(-4.95,4.95),R.uniform(-.4,15.7)
    if (abs(x)/5.35)**5+(abs(y-8.0)/8.15)**5>.72 or ontrack(x,y) or any(abs(x-a)<c and abs(y-b)<d for a,b,c,d in OCC) or (x>-1.1 and 5.0<y<8.55) or any((x-a)**2+(y-b)**2<.26 for a,b in pl): continue
    dens=.95 if y>10 else (.5 if y>9 or abs(x)>4.6 else .16)
    if y<3 and abs(x)<3.7: continue
    if R.random()>dens or (R.random()<.35 and y>10): continue
    if any((x-q[0])**2+(y-q[1])**2<1.1 for q in PM): continue
    if abs(hz(x-.15,y-.15)-hz(x+.15,y+.15))>.01: continue
    pl.append((x,y)); tree(x,y,R.uniform(.75,1.15),1 if (y>10.5 and R.random()<.7) else 0)
    if len(pl)>95: break
LAMPS=[]
def lamp(x,y,z=0.,h=.72):
    cyl('lp',x,y,z,.022,h,dark,0,12); o=ball('lb',x,y,z+h+.05,.072,lampM); l=bpy.data.lights.new('L','POINT'); l.color=(1,.60,.27); l.shadow_soft_size=.08; p=link(bpy.data.objects.new('L',l)); p.location=(x,y-.02,z+h-.08); LAMPS.append((o,l,x,y))
for x in(-3.05,-2.0,-.92,.15,1.3): lamp(x,3.92)
for x,y in((2.25,4.05),(3.55,4.55),(-.2,8.35),(.55,8.5),(2.6,8.5),(3.35,8.6),(-3.65,5.2),(-3.7,6.7),(-3.7,8.2),(-2.45,6.75),(-2.4,8.0),(-1.3,5.6),(-1.25,8.0),(3.2,10.0),(-3.3,2.5),(-.9,2.45)): lamp(x,y)
CL=[]
def cloud(s):
    e=empty('cloud'); [ball('cl',x*s,y*s,z*s,r*s,cloudm,.8,par=e) for x,y,z,r in((0,0,0,.52),(.55,.05,-.06,.38),(-.55,0,-.08,.40),(.98,0,-.14,.24),(-.98,.04,-.15,.25),(.22,-.1,.18,.36))]; CL.append(e); return e
cloud(.95); cloud(.72); cloud(.6)
BLN=empty('balloon'); lathe('env',[(.0,.0),(.10,.0),(.17,.12),(.40,.48),(.50,.82),(.46,1.10),(.28,1.33),(0,1.42)],seg=64,m=white,sharp=80).parent=BLN
for k in range(6): lathe('strip',[(.10,.0),(.175,.12),(.406,.48),(.506,.82),(.466,1.10),(.284,1.33),(.03,1.42),(.02,1.40),(.27,1.30),(.44,1.10),(.49,.82),(.38,.48),(.15,.12),(.09,0)],60*k,60*k+30,96,m=RED,sharp=80).parent=BLN
box('bask',0,0,-.36,.17,.17,.15,trunk,.02,par=BLN); [tube('rp',[(sx*.08,sy*.08,-.21),(sx*.09,sy*.09,.02)],.007,dark,6).__setattr__('parent',BLN) for sx in(-1,1) for sy in(-1,1)]
o=ball('burn',0,0,-.08,.05,bulbM,par=BLN); o['tag']='burn'
# station: a low platform and a thin roof behind the track; the signal arm
box('plat',-2.0,2.62,0,3.0,.42,.16,road,.03); box('sroof',-2.35,2.52,.98,1.7,.5,.05,roofs[0],.02); [cyl('sp',x,2.45,.16,.03,.83,white,0,12) for x in(-3.0,-1.7)]
[box('bench',x,2.48,.16,.36,.10,.10,trunk,.02) for x in(-2.5,-1.5)]
SIG=empty('sig'); cyl('sgp',1.75,2.72,0,.03,1.05,white,0,12); SIG.location=(1.75,2.68,.98); box('arm',.19,0,-.035,.42,.03,.075,RED,.012,par=SIG)
# little peg people, gulls
PEG=[]
for i,(x,y,z) in enumerate([(-3.1,2.62,.16),(-2.75,2.70,.16),(-1.75,2.64,.16),(-1.45,2.72,.16),(-.85,2.62,.16),(.75,8.75,.08),(1.1,8.78,.08),(2.3,8.75,.08),(1.0,3.95,0),(-1.55,4.02,0),(-2.3,4.0,0)]):
    e=empty('peg'); lathe('pb',[(0,0),(.055,0),(.062,.04),(.045,.19),(0,.20)],seg=24,m=[roofs[0],RED,white,leaf[1]][(i*3)%4]).parent=e; ball('ph',0,0,.245,.047,wall[3],1,12,e); e.location=(x,y,z); PEG.append((e,x,y,z))
GUL=[]
for i in range(5):
    e=empty('gull'); W_=[]
    for sg in(-1,1): w_=empty('gw',e); mesh('g',[(0,-.05,0),(sg*.16,-.055,.035),(sg*.33,.02,0),(sg*.16,.05,.03),(0,.06,0)],[(0,1,2,3,4)],[white],smooth=False).parent=w_; W_.append(w_)
    ball('gbd',0,0,-.005,.034,white,1,10,e).scale=(1,2.4,1); GUL.append((e,W_))
# ------------------------------------------------------------ the switch, set in the front of the board
SY=.95; seat=rbox('seat',3.0,1.36,.10,.68,white,.045,32,z0=-.02); seat.location=(0,SY,0)
trM=mat('track',(.30,.32,.33),.5); q=N(trM); g=q.n('ShaderNodeSeparateColor',{0:q.n('ShaderNodeObjectInfo').outputs['Color']}).outputs[0]; q.l(q.n('ShaderNodeMix',{0:g,6:(.30,.33,.345,1),7:(.78,.115,.030,1)},data_type='RGBA').outputs[2],q.b.inputs['Base Color'])
TR=rbox('tray',2.66,1.02,.03,.51,trM,0,32,z0=.075); TR.location=(0,SY,0); KN=lathe('knob',[(0,0),(.40,0),(.43,.03),(.43,.20),(.40,.25),(.34,.265),(0,.25)],seg=120,m=white,bevel=.01,sharp=50)
# ------------------------------------------------------------ light
SUN=bpy.data.lights.new('sun','SUN'); SUN.angle=math.radians(2.2); sun=link(bpy.data.objects.new('sun',SUN)); sun.rotation_mode='QUATERNION'
MOON=bpy.data.lights.new('moon','SUN'); MOON.angle=math.radians(5); MOON.color=(.42,.60,1.); moon=link(bpy.data.objects.new('moon',MOON)); moon.rotation_mode='QUATERNION'; moon.rotation_quaternion=V((.45,.5,-.74)).to_track_quat('-Z','Y')
cam=camera(85)
# ============================================================ time
T0=.45; GO_=.75; ARR=12.7; SW2=14.35
S0=s_near(1.45,3.2)                                                # where the engine waits
def ramp(t,a,b): return min(1,max(0,(t-a)/(b-a)))
_v=lambda t: smooth(t,GO_,GO_+1.7)*(1-smooth(t,ARR-1.9,ARR)); _ts=np.linspace(0,DUR,1601); _d=np.r_[0,np.cumsum([_v(x) for x in _ts[1:]])]; _d*=LEN/_d[-1]
def trav(t): return float(np.interp(t,_ts,_d))
def when(s): return float(np.interp((s-S0)%LEN,_d,_ts))              # when the engine passes a place
def tpass(x,y): return when(s_near(x,y))
TB=when(BR0-.9); TPIN,TPO=when(PIN),when(POUT); TW=TPIN-.45; print('S',tpass(2.75,3.4),'IN',TPIN,'OUT',TPO)
K=[(0.,(.58,.52,-.63),5.2,(1.,.92,.79),(.46,.66,.88),.42,0.),(3.2,(.66,.54,-.52),5.2,(1.,.90,.74),(.46,.65,.87),.40,0.),(6.3,(.76,.58,-.33),5.6,(1.,.70,.38),(.44,.58,.88),.40,0.),(8.3,(.80,.60,-.19),5.4,(1.,.42,.14),(.30,.40,.80),.42,.04),(9.8,(.82,.58,-.08),.7,(1.,.30,.14),(.13,.18,.40),.30,.12),(11.2,(.82,.58,-.04),0.,(1.,.3,.15),(.045,.095,.24),.30,.40),(14.55,(-.95,.14,-.04),0.,(1.,.5,.3),(.045,.095,.24),.30,.40),(15.2,(-.55,.30,-.35),3.,(1.,.76,.56),(.40,.52,.74),.42,.05),(16.,(.58,.52,-.63),5.2,(1.,.92,.79),(.46,.66,.88),.42,0.)]
LT=spline([k[0] for k in K],[(*k[1],k[2],*k[3],*k[4],k[5],k[6]) for k in K])
def lt(x,y): return 7.3+(max(0,8.6-y)*.34 if x<-1 and y>4.5 else (2.0+(x+3.3)*.42 if y<4.7 else 10.6+.1*(x+1)))
def night(t): return smooth(t,8.2,10.6)*(1-smooth(t,14.45,15.3))
def lampon(t,ta): return smooth(t,ta,ta+.22)*(1-smooth(t,14.4,14.75))*(1+.0*t)
CK=[(0.,(.15,6.7,.6),17.0,37.,-7.),(1.2,(.25,6.7,.6),16.8,37.,-6.),(3.0,(.65,6.8,.6),15.9,37.,0.),(4.6,(.65,7.1,.6),15.8,37.,4.),(7.2,(-.1,7.9,.8),16.4,37.,8.),(9.6,(-.15,8.1,.8),17.2,37.,2.),(12.2,(0.,7.75,.8),18.2,37.,-4.),(14.4,(0.,7.7,.8),18.3,37.,-6.),(16.,(.15,6.7,.6),17.0,37.,-7.)]
if os.environ.get('NEAR','1')=='1': CK=[(0.,(.75,4.6,.6),10.6,35.,-9.),(1.2,(.95,4.8,.6),10.3,35.,-7.),(2.0,(1.10,4.85,.6),10.4,35.,-5.),(3.1,(2.15,5.9,.6),10.2,35.,-1.),(4.5,(2.2,7.3,.7),10.2,36.,4.),(6.1,(.7,8.8,1.1),11.2,36.,7.),(7.6,(-1.3,9.2,1.),11.0,36.,8.),(9.6,(-1.95,7.7,.8),11.4,36.,5.),(11.1,(-.7,7.0,.8),13.2,37.,0.),(12.55,(0.,7.75,.8),18.1,37.,-4.),(13.4,(0.05,7.5,.8),17.7,37.,-5.),(14.7,(.42,6.0,.7),14.0,36.,-7.),(15.5,(.68,4.9,.6),11.3,35.2,-8.6),(16.,(.75,4.6,.6),10.6,35.,-9.),(17.5,(.75,4.6,.6),10.6,35.,-9.)]
CS=spline([k[0] for k in CK],[(*k[1],k[2],k[3],k[4]) for k in CK])
TAG={}
for o in bpy.data.objects:
    if 'tag' in o: TAG.setdefault(o['tag'],[]).append(o)
bpy.context.view_layer.update()
WT=[(o,lt(*o.matrix_world.translation[:2])+.9*o['on'] if o['on']>.06 else lt(*o.matrix_world.translation[:2])) for o in WIN]; SLEEPY=[o for o in WIN if o.parent and o.parent.name.startswith('tower') and o.matrix_world.translation.y<8.4][7]
def setc(o,v): o.color=(max(0,v),0,0,1)
def film(x): return x if x<12.8 else (12.8+(x-12.8)*.75 if x<14.8 else x-.5)      # half a second longer with the lit town; the film is 16.5 s = 495 frames
def update(t):
    t=t%DUR; L=LT(t); d=V(L[:3]).normalized(); sun.rotation_quaternion=d.to_track_quat('-Z','Y'); SUN.energy=max(0,L[3]); SUN.color=tuple(L[4:7]); W.inputs[0].default_value=(*L[7:10],1); W.inputs[1].default_value=L[10]; MOON.energy=L[11]; ni=night(t)
    wv.outputs[0].default_value=2.+1.3*math.sin(TAU*t/DUR)+.0; 
    k=smooth(t,T0,T0+.30)*(1-smooth(t,SW2,SW2+.30)); KN.location=(-.82+1.64*k,SY,.10); TR.color=(k,0,0,1)
    s=S0+trav(t); fr=0
    for i,c in enumerate(CARS):
        q=s-.5-i*GAP; p=at(q); dd=at(q+.30)-at(q-.30); c.location=p+np.array([0,0,.03]); c.rotation_euler=(0,-math.atan2(dd[2],math.hypot(dd[0],dd[1])),math.atan2(dd[1],dd[0]))
    HL.energy=26*max(ni,.0); 
    SIG.rotation_euler[1]=-.75*(smooth(t,T0+.15,T0+.45)-smooth(t,ARR,ARR+.4))
    # the bridge is open for the boat and shuts just in time
    op=1-smooth(t,TB-1.25,TB-.1)+smooth(t,14.6,15.9); LEAF[0].rotation_euler[1]=-1.05*op; LEAF[1].rotation_euler[1]=1.05*op
    for o in TAG['bridge']: setc(o,6*(1. if (t*2.5)%1<.5 and op>.02 else .0))
    for a,x in AWN: u=smooth(t,tpass(x,3.2)-.1 if tpass(x,3.2)<3 and x>-1. else GO_+.25+.22*(-x),0)if 0 else smooth(t,1.0+.28*(x+2.6),1.0+.28*(x+2.6)+.5)*(1-smooth(t,14.4,14.9)); a.scale=(1,max(.03,u),max(.03,u)); a.hide_render=u<.02
    b=(1-smooth(t,14.4,15.6)); spin=lambda ta,r: r*max(0,(min(t,14.6)-ta))*smooth(t,ta,ta+1.2)
    A=TAU*round(spin(TW,.075)*0+1)/1*smooth(t,TW,15.4)*.5; WR.rotation_euler[1]=A
    for i,g in enumerate(GON): a=TAU*i/12-A; g.location=(RR*math.cos(a),0,RR*math.sin(a)); g.rotation_euler[1]=.10*math.sin(t*2.2+i)*smooth(t,TW,TW+1)*b
    for o in TAG['wheel']: setc(o,7*lampon(t,11.0+.07*o['k'])*(.65+.35*math.sin(TAU*(t*.9-o['k']/12))))
    for i,e in enumerate(TURB): ta=(TPO-.3,TPIN-.1,TPO+.1)[i]; e.rotation_euler[1]=TAU*2*(1 if i!=1 else 1)*(smooth(t,ta-1.,15.6)*.5+.5*ramp(t,ta,15.0))*.5+.4*i if 0 else TAU/3*round(3*1.9)*smooth((t-ta)/(15.7-ta) if t>ta else 0)+.45*i
    for o in TAG['light']: setc(o,(5 if o.name.startswith('lens') else 1.)*lampon(t,TPIN+.55)*(ni if not o.name.startswith('lens') else 1))
    BEAM.rotation_euler[2]=TAU*.5*(t-9)/3.2+.5
    for o in TAG['clock']: setc(o,1.6*lampon(t,8.2))
    h=12+10*ramp(t,.6,13.)+2*0; h=h if t<14.4 else 22+14*smooth(t,14.4,15.9); HAND[0].rotation_euler[1]=TAU*h/12; HAND[1].rotation_euler[1]=TAU*h
    for o,ta in WT: setc(o,2.6*lampon(t,ta))
    setc(SLEEPY,2.6*lampon(t,9.4)*(1-smooth(t,12.9,12.95)))
    for o in TAG['train']: setc(o,(9 if o.name.startswith('hl') else 2.6)*smooth(t,T0+.2,T0+.3)*(.25+.75*ni)*(1-smooth(t,14.4,14.7)))
    for o,l,x,y in LAMPS: v=lampon(t,lt(x,y)); setc(o,7*v); l.energy=9*v
    for o in TAG['boat']: setc(o,2.4*lampon(t,9.))
    # red boat slips out under the open bridge, and comes home at dusk
    u=smooth(t,-.8,TB-.7); 
    bx=1.7+4.6*u if t<8 else 8.; B1.location=(min(bx,8),6.95-.15*u,-.21+.012*LOOP(8,t)); B1.rotation_euler=(.03*LOOP(6,t),.02*LOOP(5,t,1),-.05); B1.hide_render=B1.location.x>5.6
    if t>15.: u2=smooth(t,15.,16.); B1.location.x=1.7+4.6*smooth(0,-.8,TB-.7); B1.hide_render=False; B1.scale=(max(.01,u2),)*3
    else: B1.scale=(1,1,1)
    for c in B1.children: c.hide_render=B1.hide_render
    B2.location=(.35+.25*LOOP(1,t),7.05+.1*LOOP(1,t,1.6),-.21+.012*LOOP(7,t,2)); B2.rotation_euler=(.06*LOOP(5,t),.03*LOOP(4,t),.5+.25*LOOP(1,t,.6)); B3.location=(2.6+.2*LOOP(1,t,2.),7.65,-.21+.012*LOOP(6,t,1)); B3.rotation_euler=(.07*LOOP(6,t,2),0,2.8+.2*LOOP(1,t))
    # joke 1: something much too big lives in the harbour
    w0=3.75; w=smooth(t,w0,w0+.55)*(1-smooth(t,w0+1.0,w0+1.75)); WH.scale=(2.6,)*3; WH.location=(2.0+.2*ramp(t,w0,w0+1.7),6.95,-2.0+1.85*w); WH.rotation_euler=(-.35+.5*ramp(t,w0,w0+1.75),.16*math.sin(4*(t-w0)),.25); 
    for c in WH.children: c.hide_render=w<=.01
    for o,a,dl,vy in DRP:                                          # water runs off the tail
        q=t-w0-.35-dl; o.hide_render=not 0<q<.75; o.location=(WH.location.x+a*1.05+a*.3*q,6.85+vy*q*1.5-.1,.95+.45*(1-abs(a))*0+.35*abs(a)+.5*q-3.2*q*q)
        if o.location.z<-.24: o.hide_render=True
    for i,o in enumerate(RG): q=(t-w0-.15-.55*i)/1.5; o.hide_render=not 0<q<1; o.location=(WH.location.x,6.9,-.235); o.scale=(.3+.85*max(q,0),.25+.6*max(q,0),max(.01,1-q))
    # joke 2: the last sheep only just makes it
    tx=tpass(2.75,3.4)
    for i,e in enumerate(SHEEP):
        go=(.25+.20*i) if i<3 else tx-.70; du=.95 if i<3 else .42; u=smooth(t,go,go+du)*(1-smooth(t,14.6,15.9)); x=2.55+.30*i-(.0); y0,y1=2.35+.12*(i%2),4.15+.16*(i%2); hop=abs(math.sin(math.pi*(4 if i<3 else 2)*u))*(.07 if i<3 else .20); e.location=(x+.10*u,y0+(y1-y0)*u,hop); e.rotation_euler=(0,-.12*math.sin(TAU*3*u),math.radians(20+70*math.sin(math.pi*min(1,u*1.0))) if 0<u<1 else math.radians((20 if u==0 else 150)+18*math.sin(t*1.3+i)))
    BLN.location=(-3.1+.8*ramp(t,TPO-.6,14.4)+.0,9.9,1.0+6.0*smooth(t,TPO-.8,14.2)-6.0*0); up=smooth(t,TPO-.9,TPO-.2)*(1-smooth(t,14.5,15.1)); BLN.scale=(max(up,.01),)*3
    for c in BLN.children: c.hide_render=up<.02
    for o in TAG['burn']: setc(o,14*lampon(t,TPO)*(1. if (t*.8)%1<.45 else .1))
    for i,(e,x,y,z) in enumerate(PEG): ta=(1.0 if i<5 else TW if i<8 else 1.4); e.location=(x,y,z+.09*abs(math.sin(5.2*t+i*1.7))*smooth(t,ta,ta+.3)*(1-smooth(t,(3.2 if i<5 else 14.) ,(3.8 if i<5 else 14.6))))
    for i,(e,W_) in enumerate(GUL):
        a=TAU*(t/DUR*2+i*.075+(.45 if i>2 else 0)); rx,ry=(2.6,1.5) if i<3 else (3.4,2.2); e.location=(1.2+rx*math.cos(a),7.2+ry*math.sin(a),3.9+.3*(i%3)+.2*math.sin(a*2+i)); e.rotation_euler=(0,.35,a); fl_=.45*math.sin(TAU*(28+4*i)*t/DUR+i)+.12; W_[0].rotation_euler[1]=fl_; W_[1].rotation_euler[1]=-fl_
    CL[0].location=(-3.4+1.1*math.sin(TAU*t/DUR-1.57)+1.1,11.2,6.1); CL[1].location=(3.7+.8*math.sin(TAU*t/DUR),14.6,5.7); CL[2].location=(3.9-.9*math.sin(TAU*t/DUR+1),8.2,5.0)
    c=CS(t); tg=V(c[:3]); pit,yaw=math.radians(c[4]),math.radians(c[5]); D=c[3]*85/36*1.02; aim(cam,tg+V((math.sin(yaw)*math.cos(pit),-math.cos(yaw)*math.cos(pit),math.sin(pit)))*D,tg)
if __name__=='__main__':
    def render_(frames,out,pct,spp):
        S.render.resolution_percentage=pct; S.cycles.samples=spp; os.makedirs(out,exist_ok=True)
        for f in frames:
            p=f'{out}/f{f:04d}.png'
            if os.path.exists(p): continue
            q=time.time(); g=(f+246)%495; S.frame_set(g); update(film(g/30)); bpy.context.view_layer.update(); S.render.filepath=p; bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-q,1),flush=True)
    a=sys.argv[1:]; out=os.environ.get('BL_OUT','/tmp/toy/o')
    print('LEN',LEN,'bridge',TB,'wheel',TW,'tunnel',TPIN,TPO)
    if a[0]=='still': shutil.rmtree(out+'/still',ignore_errors=True); render_([round(float(x)*30) for x in a[1].split(',')],out+'/still',int(a[2]),int(a[3]))
    else: p,n=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); render_(range(int(a[1])+p,int(a[2]),n),out+'/fr',int(os.environ.get('PCT',100)),int(a[3]))
