"""The controller that drives by itself: whole timeline.  python3 pad.py still <t,..> <pct> [spp] | anim <a> <b> <spp> <part> <parts>"""
import sys,os,time,shutil; ARGV=sys.argv; sys.argv=[ARGV[0]]; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'techlook'))
from pad_parts import *; from padplan import *
FPS=24; DUR=30.0; SH=.70; N_=round(DUR*FPS); e=lambda t,a,b: float(smooth_np((t-a)/(b-a))); mix=lambda a,b,k: np.array(a,float)*(1-k)+np.array(b,float)*k
CUT=(5.15,6.72,11.15,14.75,19.25,22.95); T_RACE=23.50
def names(): return set(s.collection.objects)
def grab_(n0): return [o for o in s.collection.objects if o not in n0]
WOOD=[nbump(mat('wd%d'%i,c,.62,coat=.1),30,.20,.008) for i,c in enumerate(((.74,.50,.28),(.80,.57,.34),(.66,.42,.22)))]; PAINT=[sm('pt%d'%i,c,.5) for i,c in enumerate(((1.,.17,.012),(.86,.83,.77),(.95,.55,.06)))]
def block(i,ltr):
    o=lib.rbox('bk',.62,.62,.62,.05,WOOD[i%3],.03,z0=-.31); o.rotation_mode='QUATERNION'
    for q in(0,1,2,3):
        a=q*math.pi/2; f=lathe('bd_',[(0,.012),(.19,.012),(.20,0)],seg=48,m=PAINT[(i+q)%3]); f.parent=o; f.rotation_euler=(math.pi/2,0,a); f.location=(.31*math.sin(a),-.31*math.cos(a),0)
    f=lathe('bd_',[(0,.012),(.19,.012),(.20,0)],seg=48,m=PAINT[(i+1)%3]); f.parent=o; f.location=(0,0,.31); return o
def sweepdesk(): 
    m=nbump(mat('swd',TEAL,.42,coat=.25,coat_r=.3),60,.08,.005); th=np.linspace(0,math.pi/2,24); pf=[(-60.,0.)]+[(16+12*math.sin(q),12*(1-math.cos(q))) for q in th]+[(28.,70.)]; mesh('sw_',[(x,y,z) for y,z in pf for x in(-80,80)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pf)-1)],[m])
# ---- desk
n0=names(); sweepdesk(); lamp((0,1,1),k=.8); area('wallglow',(5,11,9),(3,26,8),4,520,(1,.62,.32)); R,TOP,INS,STK=controller(); C1,W1=car((.012,.07,.62),'car'); C1.scale=(1.05,)*3; TB=[block(i,'') for i in range(5)]; FALL=np.load(HERE+'/pad_fall.npy'); DESK=grab_(n0)
# ---- the part under the stick
n0=names(); sweepdesk(); [setattr(o,'location',(0,0,-9.)) for o in grab_(n0) if o.name.startswith('sw_')]; housing(); lamp((0,-2,-1),(.60,.62,-.52),3.4,.55); area('front',(3.,-14,2),(0,0,-1.5),5,260,(1.,.9,.78)); BOTH=grab_(n0)
n0=names(); strip(0.); ARM=pivot('rub'); RUB=grab_(n0)+BOTH; WEAR=bpy.data.materials['carbn'].node_tree.nodes['wear'].outputs[0]
g=np.random.default_rng(8); DUST=[]; n0=names()
for i in range(46):
    r_=g.uniform(.018,.050); o=sculpt('du',ell((0,0,0),(1.,.8,.55)),(-1.2,-1,-.8),(1.2,1,.8),.25,mat('dum',(.02,.02,.024),.7)) if i==0 else link(bpy.data.objects.new('du',DUST[0].data)); o.scale=(r_,)*3; o['v']=(9.35+1.75*i/46,g.uniform(-.5,.5),g.uniform(-.5,-.1),g.uniform(-3.52,-3.50),g.uniform(-4,4)); DUST.append(o)
RUB+=DUST; n0=names(); sensorchip(); AMG=pivot('mag'); MAG=grab_(n0)+BOTH
# ---- the box
n0=names(); sweepdesk(); FB=bpy.data.fonts.load(f'{HERE}/../../cover/InterDisplay-Bold.otf')
rb('box',(0,0,2.5),(2.55,.80,2.5),nbump(mat('bxm',(.86,.82,.74),.6,coat=.1),50,.10,.006),.12); rb('lidl',(0,0,4.45),(2.565,.815,.012),mat('gap',(.25,.22,.18),.8),.01)
def txt(b,x,z,sz,m): q=bpy.data.curves.new('tx','FONT'); q.body=b; q.font=FB; q.size=sz; q.align_y='CENTER'; q.extrude=.010; q.bevel_depth=.004; q.materials.append(m); o=link(bpy.data.objects.new('tx',q)); o.location=(x,-.808,z); o.rotation_euler=(math.pi/2,0,0); return o
txt('Game controller',-2.18,4.02,.46,KM); H1=txt('Hall effect',-2.18,1.02,.86,KM); H2_=txt('Hall effect',-2.18,1.02,.86,RM); H2_.location.y=-.812; txt('sticks',-2.16,.30,.42,KM); UL=lib.rbox('ul',1,.10,.05,.045,RM,.012,4); UL.rotation_euler=(math.pi/2,0,0)
# the controller printed on the box: a real small one set into its front
q0=names(); r2,t2,i2,s2=controller(); PR=[o for o in grab_(q0)]; r2.scale=(.66,.66,.42); r2.rotation_euler=(math.radians(90),0,0); r2.location=(0,-.72,2.86)
SIDE=set(names()); rb('bx2',(-5.0,3.2,1.6),(1.7,.8,1.6),mat('b2',TAN,.55,coat=.15),.14); rb('bx3',(5.2,3.6,2.4),(1.9,.8,2.4),mat('b3',(.02,.035,.10),.5,coat=.2),.14); [bpy.data.objects.remove(o) for o in names()-SIDE]; lamp((0,0,2),(.62,.66,-.62),3.2,1.); area('wg2',(3,10,10),(2,24,5),4,500,(1,.62,.32)); SHOP=grab_(n0)
# ---- the race
n0=names(); sweepdesk(); lamp((0,1,1),k=.9); area('wg3',(5,11,9),(3,26,8),4,520,(1,.62,.32)); C2,W2=car((.012,.07,.62),'cab'); C3,W3=car((1.,.17,.012),'cac'); TR=[block(i,'') for i in range(6)]; CRASH=np.load(HERE+'/pad_race.npy'); FY=5.2
for x in np.arange(-3.0,3.01,.375):
    for j in(0,1): o=lib.rbox('ck',.37,.37,.012,.01,(KM,WM)[(int(round((x+3)/.375))+j)%2],.002); o.location=(x,FY+.375*j,.0)
for x in(-3.45,3.45): lathe('po',[(0,3.3),(.10,3.28),(.12,3.2),(.09,3.1),(.09,.12),(.40,.10),(.44,0),(0,0)],seg=48,m=OR,sharp=50).location=(x,FY+.2,0)
for i in range(18):
    for j in(0,1): rb('bn',(-3.23+.38*i,FY+.2,2.55+.38*j),(.189,.03,.189),(KM,WM)[(i+j)%2],.01)
for y in(): 
    o=lib.rbox('sl_',6.4,.10,.012,.01,WM,.002); o.location=(0,y+2.55,0)
RACE=grab_(n0); 
# ---- the test at home: the controller lies untouched, a tablet shows where its stick thinks it is
n0=names(); sweepdesk(); lamp((0,1,1),k=.9); area('wg4',(5,11,9),(3,26,8),4,520,(1,.62,.32)); R4,T4,I4,S4=controller(); R4.scale=(.92,)*3; R4.location=(0,-2.6,0)
TAB=empty('tab'); TAB.location=(0,1.7,.16); TAB.rotation_euler=(math.radians(74),0,0); SCR=mat('tscr',(.012,.022,.034),.16,emit=.6,ecol=(.012,.030,.045)); LN_=emis('tln',(.30,.42,.46),1.); DOTM=emis('tdot',(1.,.20,.012),2.6); WH_=emis('twh',(.95,.97,1.),1.5)
def on_(o,x=0,y=0,z=0): o.parent=TAB; o.location=(x,y,z); return o
on_(lib.rbox('tabf',4.9,4.5,.24,.34,mat('tabm',(.60,.58,.55),.25,1.),.05,z0=-.24),0,2.25); on_(lib.rbox('tabg',4.66,4.26,.02,.26,SCR,.004),0,2.25,0)
def ring_(r,w_,m): return on_(lathe('tr',[(r-w_,.030),(r+w_,.030),(r+w_,.022),(r-w_,.022),(r-w_,.030)],seg=160,m=m),0,2.05,0)
ring_(1.55,.030,LN_); ring_(.26,.022,WH_); [on_(lib.rbox('tl',*q,.008,.003,LN_,.001),0,2.05,.022) for q in((3.0,.026),(.026,3.0))]
q=bpy.data.curves.new('tx','FONT'); q.body='Stick test'; q.font=FB; q.size=.42; q.align_x='CENTER'; q.align_y='CENTER'; q.materials.append(WH_); on_(link(bpy.data.objects.new('tx',q)),0,4.02,.03)
DOT=on_(lathe('tdo',[(0,.075),(.13,.07),(.17,.045),(.17,.034),(0,.034)],seg=64,m=DOTM),0,2.05,0); TRAIL=[on_(lathe('tt',[(0,.032),(.055,.032),(.055,.028),(0,.028)],seg=32,m=mat('ttm',(1.,.17,.012),.5,emit=.9,ecol=(1.,.20,.012))),0,2.05,0) for i in range(14)]
rb('tst',(0,2.9,.10),(.9,.55,.10),mat('tstm',(.92,.62,.24),.28,1.),.08); HOME=grab_(n0)
def drift(u): return np.array((.98*u,.42*u+.10*math.sin(3*u)))
def home(tl,L):
    use(HOME); u=S_(tl,DR0,DR1)*(1-S_(tl,DR2,DR2+.45)); x,y=drift(u); w_=.012*math.sin(tl*7)*u; DOT.location=(x+w_,2.05+y,0)
    for i,o in enumerate(TRAIL): v=(i+.6)/14; a,b=drift(v); o.location=(a,2.05+b,0); o.hide_render=v>u-.10
    for o in S4: o.rotation_euler=(0,0,0)
    k=e(tl,0,L); shoot(mix((-.7,-13.8,6.6),(.5,-12.9,5.9),k),mix((.12,-.15,1.55),(.12,-.05,1.65),k),45,(0,.2,1.9),.14)
DR0,DR1,DR2=2.75,5.65,99.
ALL=set(DESK)|set(RUB)|set(MAG)|set(SHOP)|set(RACE)|set(HOME)
def use(L):
    k=set(L)
    for o in ALL: o.hide_render=o not in k
# the opening, in the reel's own seconds: the car is already nudging the tower, then the lid comes off
LID=3.38; BUMP=(2.72,); LEAN=(.8,2.2,3.6,5.0,6.4)
OPEN=[(0,LID,[(0,(.6,-13.0,8.4),(.10,.70,1.05),45,(.2,.8,.9),.22),(LID,(.4,-12.1,7.8),(.12,.80,1.05),45,(.4,1.2,.9),.22)]),(LID,99,[(LID,(.6,-11.8,8.4),(.10,.35,1.15),46,(0,.2,.9),.20),(5.6,(1.5,-7.6,5.8),(.62,-.10,.62),50,(SX,SY-.2,.8),.14)])]
def roll(t):
    "nobody steers: the car rolls across on its own and comes to rest against the tower"
    a=2.62*1.0; q=min(t/BUMP[0],1.); d=-1.75+(a+1.75)*(q+.10*math.sin(math.pi*q)*(1-q)); u=t-BUMP[0]
    return d-(.10*math.exp(-3.*u)*abs(math.sin(5.*u)) if u>0 else 0)
def wobble(o,t):
    c,s_=math.cos(A1),math.sin(A1); X=Z=0.
    for i,(b,(x,y,z,rz)) in enumerate(zip(o,TOWER)):
        th=math.radians(LEAN[i])*sum(math.exp(-1.9*(t-q-.03*i))*math.sin(12.5*(t-q-.03*i)) for k,q in enumerate(BUMP) if t>q+.03*i); 
        b.location=(x+(X+.31*math.sin(th))*c,y+(X+.31*math.sin(th))*s_,.31+z*.622+Z+.31*abs(math.sin(th))); X+=.62*math.sin(th); Z+=.62*abs(math.sin(th))*.5
        from mathutils import Quaternion as Q; b.rotation_quaternion=Q((-s_,c,0),th)@Q((0,0,1),rz)
SEG=[(0,CUT[0],[(0,(.9,-12.2,8.6),(.05,1.75,.55),44,(0,-.2,.9),.14),(5.15,(.5,-11.4,8.2),(.05,1.70,.60),44,(0,-.2,.9),.14)]),
 (CUT[0],CUT[1],[(CUT[0],(.5,-11.4,8.2),(.05,1.40,.60),44,(SX,SY,.9),.14),(6.8,(1.9,-6.6,5.0),(.80,-.22,.70),52,(SX,SY-.2,.8),.12)]),
 (CUT[1],CUT[2],[(CUT[1],(3.9,-18.6,2.6),(.0,0,-.55),50,(0,-.6,-2.4),.12),(9.1,(2.6,-16.4,1.2),(.0,0,-1.0),53,(0,-.6,-2.4),.12),(11.2,(1.7,-14.2,.2),(.0,0,-1.55),55,(0,-.6,-2.4),.12)]),
 (CUT[2],CUT[3],[(CUT[2],(-2.5,-8.2,6.4),(.55,1.55,.55),42,(SX,SY,1.0),.20),(12.9,(-2.4,-8.0,6.3),(.58,1.6,.55),42,(SX,SY,1.0),.20),(13.5,(-2.35,-7.9,6.2),(.70,1.7,.60),42,(1.2,3.0,.6),.20),(14.75,(-2.3,-7.8,6.2),(.80,1.7,.60),42,(1.2,3.0,.6),.20)]),
 (CUT[3],CUT[4],[(CUT[3],(-3.9,-18.6,2.6),(.0,0,-.55),50,(0,-.6,-2.4),.12),(16.6,(-2.8,-17.,1.2),(.0,0,-.8),52,(0,-.6,-2.6),.12),(18.2,(-1.6,-13.6,-1.5),(.0,0,-2.0),56,(0,-.8,-2.8),.12),(19.25,(-1.3,-13.2,-1.5),(.0,0,-2.0),56,(0,-.8,-2.8),.12)]),
 (CUT[4],CUT[5],[(CUT[4],(-3.0,-19.5,4.6),(0,0,1.75),44,(0,-.8,2.5),.12),(21.6,(-1.9,-15.8,3.0),(-.05,0,1.45),50,(0,-.8,1.2),.12),(22.95,(-1.7,-15.0,2.8),(-.05,0,1.40),50,(0,-.8,1.2),.12)]),
 (CUT[5],99,[(CUT[5],(-.4,-13.0,6.3),(-.05,.55,.30),47,(-.6,-2.5,.5),.18),(24.6,(-.7,-11.6,5.6),(-.1,1.0,.35),46,(-.6,1.0,.5),.18),(27.2,(-1.0,-9.4,4.6),(-.05,2.4,.45),46,(-.6,2.6,.5),.18)])]
def camera_(t,SEG=SEG):
    for a,b,K in SEG:
        if a<=t<b:
            for p,q in zip(K,K[1:]):
                if t<=q[0] or q is K[-1]: k=e(t,p[0],q[0]); return shoot(mix(p[1],q[1],k),mix(p[2],q[2],k),p[3]*(1-k)+q[3]*k,mix(p[4],q[4],k),p[5]*(1-k)+q[5]*k)
def put(o,A,t):
    f=min(max(t*FPS,0),len(A)-1.001); i=int(f); u=f-i
    for b,p,q in zip(o,A[i],A[i+1]): 
        q3=q[3:] if (p[3:]@q[3:])>0 else -q[3:]; b.location=p[:3]*(1-u)+q[:3]*u; b.rotation_quaternion=p[3:]*(1-u)+q3*u
def drive(C,W,x,y,a,dist,k=1.,bob=0.):
    C.location=(x,y,bob); C.rotation_euler=(0,0,a)
    for w_ in W: w_.rotation_euler=(0,dist/(.262*k),0)
def opening(t):
    use(DESK); d=roll(t); drive(C1,W1,X0+d*math.cos(A1),Y0+d*math.sin(A1),A1,d,1.05,.006*abs(math.sin(d*23))); wobble(TB,t)
    if t>=LID: [setattr(o,'hide_render',True) for o in [C1]+list(C1.children_recursive)+[q for b in TB for q in [b]+list(b.children_recursive)]]      # inside the controller: nothing else in the picture
    u=e(t,3.5,4.9); TOP.location=(0,1.6*u,6.6*u*u+1.2*u); TOP.rotation_euler=(math.radians(-24*u),0,math.radians(5*u))
    for o in STK: o.rotation_euler=(0,0,0)
    camera_(t,OPEN)
FILM=(0,5.55,8.75,12.0,16.55,19.75,25.5,30.0)
SHOT=('open',((5.55,8.75),(6.721,11.149)),((8.75,12.0),(11.151,14.749)),((12.0,16.55),(14.751,19.249)),((16.55,17.95,19.75),(19.251,21.75,22.949)),'home',((25.5,30.0),(22.951,27.451)))
def frame(t):
    "t = film seconds; the shots keep the clock they were first drawn with"
    i=sum(t>=x-1e-6 for x in FILM)-1; q=SHOT[min(i,len(SHOT)-1)]
    if q=='open': return opening(t)
    if q=='home': return home(t-FILM[i],FILM[i+1]-FILM[i])
    t=float(np.interp(t,*q))
    if t<CUT[1] or CUT[2]<=t<CUT[3]:
        use(DESK); x,y,a=car1(t if t<CUT[2] else max(t,T_BACK)); d=math.hypot(x-X0,y-Y0); drive(C1,W1,x,y,a,d,1.05,.006*abs(math.sin(d*23))); put(TB,FALL,t-T_BACK if t>=CUT[2] else 0.)
        u=e(t,5.25,6.5) if t<CUT[1] else 0; TOP.location=(0,1.6*u,3.6*u); TOP.rotation_euler=(math.radians(-24*u),0,math.radians(5*u)); INS.hide_render=False
        for o in STK: o.rotation_euler=(0,0,0)
    elif t<CUT[2]:
        use(RUB); a=14*math.sin((t-6.72)*2.6+.4)*(1-e(t,9.0,9.3))*1.5+e(t,9.0,9.3)*(1-e(t,10.75,11.05))*17*math.sin((t-9.1)*8.2); ARM.rotation_euler=(0,math.radians(a),0); WEAR.default_value=e(t,9.3,11.0)
        for o in DUST: t0,vx,vy,fl,w_=o['v']; q=t-t0; o.hide_render=q<0; aa=math.radians(17*math.sin((t0-9.1)*8.2)); z=-2.62*math.cos(aa)-5.*q*q*.9; o.location=(-2.5*math.sin(aa)+vx*q*.8,-.55+vy*min(q,.5),max(z,-3.56)); o.rotation_euler=(w_*min(q,.45),w_*min(q,.45),0)
    elif t<CUT[4]:
        use(MAG); a=22*math.sin((t-14.75)*2.5+.5); AMG.rotation_euler=(0,math.radians(a),0); near=math.exp(-(a/11)**2); bpy.data.materials['field'].node_tree.nodes['amt'].outputs[0].default_value=.25+.75*near; bpy.data.lights['fieldl'].energy=4+14*near; bpy.data.objects['fieldl'].location.x=bpy.data.objects['field'].location.x=.9*math.sin(math.radians(-a))
    elif t<CUT[5]:
        use(SHOP); k=e(t,21.75,22.2); H1.hide_render=k>.5; H2_.hide_render=k<=.5; UL.hide_render=k<.02; L_=3.98*k; UL.scale=(max(L_,.01),1,1); UL.location=(-2.16+L_/2,-.80,.60)
        for o in s2: o.rotation_euler=(0,0,0)
    else:
        use(RACE); q=t-T_RACE; x,y,a=car2(q); d=max(0,(q-.15)); dd=1.65*min(d,1.72)**2; rev=.018*math.sin(t*46)*(1-e(t,T_RACE,T_RACE+.25)); drive(C2,W2,x,y,a,dd,1.,abs(rev)); put(TR,CRASH,q)
        u=max(0,q-.10); d3=1.95*u*u if u<1.9 else 1.95*1.9**2+3.2*(1-math.exp(-(u-1.9)*1.95*3.8/3.2)); drive(C3,W3,1.35,-3.4+d3,math.pi/2,d3,1.,abs(.018*math.sin(t*41+1))*(1-e(t,T_RACE,T_RACE+.25)))
    camera_(t)
if __name__=='__main__':
    a=ARGV; pct=int(os.environ.get('BL_PCT','100')); out=os.environ.get('BL_OUT','/tmp/bl')
    if a[1]=='still': D=out+'/zstill'; shutil.rmtree(D,ignore_errors=True); F=[float(x) for x in a[2].split(',')]; pct=int(a[3]); spp=int(a[4]) if len(a)>4 else 8; jobs=[(x,f'{D}/t{x:06.2f}.png') for x in F]
    else: D=out+'/fr_pad'; spp=int(a[4]); jobs=[(f/FPS,f'{D}/f{f:04d}.png') for f in range(int(a[2])+int(a[5]),min(int(a[3]),N_),int(a[6]))]
    os.makedirs(D,exist_ok=True); s.render.resolution_x,s.render.resolution_y=1080,1920; s.render.resolution_percentage=pct; s.cycles.samples=spp
    for t,p in jobs:
        if os.path.exists(p): continue
        t0=time.time(); s.frame_set(round(t*FPS)); frame(t); s.render.filepath=p; bpy.ops.render.render(write_still=True); print('FR',p[-9:-4],round(time.time()-t0,2),flush=True)
