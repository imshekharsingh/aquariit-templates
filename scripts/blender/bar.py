"""Can one soundbar sound like speakers behind you? One bar, one armchair, sound as little balls.  python3 bar.py still <t,..> <pct> [spp] | anim <a> <b> <spp> <part> <parts>"""
import sys,os,time,shutil; ARGV=sys.argv; sys.argv=[ARGV[0]]; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'techlook'))
from pad_parts import *
from soft import woven,cushion,loop
FPS=24; DUR=28.7; N_=round(DUR*FPS); e=lambda t,a,b: float(smooth_np((t-a)/(b-a))); mix=lambda a,b,k: np.array(a,float)*(1-k)+np.array(b,float)*k
def names(): return set(s.collection.objects)
def picture(W=640,H=360):
    "a dim rainy night: it belongs to the line about rain and never competes with the ball"
    from PIL import Image,ImageDraw
    y=np.linspace(0,1,H)[:,None,None]; a=np.array([10,22,40])*(1-y)+np.array([26,52,74])*y; im=Image.fromarray(np.broadcast_to(a,(H,W,3)).astype('uint8').copy()); d=ImageDraw.Draw(im); R=np.random.default_rng(4)
    for i in range(70): x,y_,l=R.uniform(0,W),R.uniform(-20,H),R.uniform(14,34); d.line([(x,y_),(x-l*.18,y_+l)],fill=(58,92,116),width=2)
    return im
PIC=picture()
n0=names()
m_=nbump(mat('swd',TEAL,.42,coat=.25,coat_r=.3),60,.08,.005); th=np.linspace(0,math.pi/2,24); pf=[(-70.,0.)]+[(16+12*math.sin(q),12*(1-math.cos(q))) for q in th]+[(28.,80.)]; SW=mesh('sw_',[(x,y,z) for y,z in pf for x in(-90,90)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pf)-1)],[m_])
lamp((0,-4,1),k=.95); area('wallglow',(6,11,10),(3,26,9),5,520,(1,.62,.32))
CRM=nbump(mat('crm',(.90,.84,.70),.6,coat=.1),40,.05,.002); WAL=nbump(mat('wal',(.80,.55,.33),.8),14,.45,.016,5.); SKB=mat('skb',(.97,.94,.86),.35,coat=.4); WOODM=mat('stw',(.70,.40,.18),.5,coat=.2)
# ---- the bar: a long dark cloth body with a rounded skin and two little eyes at its ends
BAR=empty('bar'); q0=names(); o=sculpt('brb',rbox((0,0,.95),(2.25,.40,.36),.34),(-2.5,-.6,.4),(2.5,.6,1.5),.03,nbump(mat('brm',(.035,.045,.060),.75,sheen=.5),70,.35,.006))
lib.rbox('brs',4.9,1.25,.50,.18,CRM,.05).location=(0,.05,.04)
for x in(-1.55,1.55): lathe('bre',[(0,.030),(.20,.026),(.235,.0),(.0,0)],seg=64,m=OR).location=(x,0,1.305)
led=lib.rbox('brl',.30,.02,.05,.02,emis('brlm',(1.,.86,.62),5.),.004); led.location=(0,-.405,.93)
for o in names()-q0-{BAR}: o.parent=BAR
# ---- the TV above it, only there to say what the bar belongs to
TV=empty('tv'); q0=names(); TW,TH_=4.7,4.7*9/16; TZ=3.35; o=lib.rbox('tvb',TW+.2,TH_+.2,.20,.12,mat('tvf',(.018,.020,.024),.30,coat=.4),.05); o.rotation_euler=(math.pi/2,0,0); o.location=(0,.95,TZ)
SM=mat('smooth',(0,0,0),.8,emit=.6); k_=N(SM); PIC.save(f'/tmp/tvpic_{os.getpid()}.png'); IM_=bpy.data.images.load(f'/tmp/tvpic_{os.getpid()}.png'); IM_.pack(); k_.l(k_.n('ShaderNodeTexImage',image=IM_).outputs[0],SM.node_tree.nodes['Principled BSDF'].inputs['Emission Color'])
o=mesh('smp',[(-TW/2,.735,TZ-TH_/2),(TW/2,.735,TZ-TH_/2),(TW/2,.735,TZ+TH_/2),(-TW/2,.735,TZ+TH_/2)],[(0,1,2,3)],[SM]); uv=o.data.uv_layers.new(); [setattr(uv.data[i],'uv',v) for i,v in enumerate(((0,0),(1,0),(1,1),(0,1)))]
o=lib.rbox('tvs',1.1,.14,2.2,.04,STEEL,.02); o.location=(0,1.05,.0); o=lib.rbox('tvq',2.4,.9,.08,.10,STEEL,.03); o.location=(0,1.15,0)
for o in names()-q0-{TV}: o.parent=TV
# ---- the armchair
CO=empty('chair'); q0=names(); FB_=woven('cloth',(.95,.175,.028),(.55,.070,.012)); PP_=mat('pipe',(.62,.075,.012),.8,sheen=.3)
sculpt('cba',U(.07,cushion((0,.25,.80),(1.42,1.12,.38),.14),cushion((-1.44,.15,1.05),(.34,1.25,.74),.24,(.05,0,.04)),cushion((1.44,.15,1.05),(.34,1.25,.74),.24,(.05,0,.04))),(-2,-1.5,.2),(2,1.7,2.4),.04,FB_)
sculpt('cbk',cushion((0,-.93,1.60),(1.10,.31,1.12),.22,(0,.13,.08)),(-1.4,-1.6,.3),(1.4,-.3,3.0),.04,FB_); sculpt('ccu',cushion((0,.42,1.38),(1.05,.94,.22),.15,(0,0,.10)),(-1.3,-.7,1.0),(1.3,1.6,1.9),.04,FB_)
for y in(-1.195,-.665): tube('pip',loop((0,y,1.60),(1.06,1.08),.19,(0,2)),.034,PP_,seg=10)
tube('pip',loop((0,.42,1.545),(1.01,.90),.13,(0,1)),.024,PP_,seg=10)
for x in(-1.44,1.44): tube('pip',loop((x,-1.045,1.05),(.285,.685),.19,(0,2)),.026,PP_,seg=10)
for x in(-1.25,1.25):
    for y in(-.9,1.1): lathe('cft',[(0,0),(.09,0),(.15,.46),(0,.46)],seg=48,m=CARD).location=(x,y,0)
for o in names()-q0-{CO}: o.parent=CO
CO.location=(0,-6.6,0)
# ---- walls and ceiling: plain cream boards
WL,WR,CE=empty('wl'),empty('wr'),empty('ce'); WX=3.85
for E in(WL,WR): o=lib.rbox('wall',.36,9.4,4.3,.05,WAL,.05); o.parent=E; o.location=(0,-4.2,0); o=lib.rbox('skb',.54,9.5,.62,.04,SKB,.035); o.parent=E; o.location=(0,-4.2,0); sd=1 if E is WL else -1; o=lib.rbox('sok',.05,.62,.44,.02,SKB,.02); o.parent=E; o.location=(sd*.195,-6.6,.95); [setattr(h_,'parent',E) or setattr(h_,'location',(sd*.222,-6.6+dy,1.17)) or setattr(h_,'rotation_euler',(0,math.pi/2,0)) for dy in(-.12,.12) for h_ in[lathe('soh',[(0,.012),(.045,.012),(.045,0),(0,0)],seg=24,m=DARK)]]
o=lib.rbox('ceil',4.2,6.6,.22,.08,CRM,.05); o.parent=CE; o.location=(0,0,0)
# ---- the kitchen next door: a fridge and a stove with a pot
KI=empty('kit'); q0=names(); FRG=sm('frg',(.012,.07,.62),.35,.5)
o=lib.rbox('frb',1.9,1.6,3.5,.22,FRG,.10); o.location=(0,0,.12); o=lib.rbox('frl',1.92,.02,.04,.01,DARK,.0); o.location=(0,-.80,2.45); [setattr(lib.rbox('frh',.09,.12,h_,.04,STEEL,.02),'location',(.66,-.88,z)) for h_,z in((.7,2.62),(1.1,1.15))]
for o in names()-q0-{KI}: o.parent=KI
# ---- sound: a small bright ball that leaves a dotted path
BM=emis('blm',(1.,.80,.42),2.2); BALL=[]; DOTS=[]
for j in range(2):
    B=lathe('ball',[(.21*math.sin(q),.21*math.cos(q)) for q in np.linspace(0,math.pi,40)],seg=64,m=BM); BALL.append(B); D=[]
    for i in range(34): o=lathe('dot',[(.06*math.sin(q),.06*math.cos(q)) for q in np.linspace(0,math.pi,14)],seg=20,m=BM); D.append(o)
    DOTS.append(D); [setattr(o,'visible_shadow',False) for o in[B]+D]
def shot_path(j,P,t,t0,T,gap=.42):
    "ball j runs along the corner points P from t0, taking T seconds at one even speed, and leaves a dotted line"
    P=[np.array(p,float) for p in P]; L=[np.linalg.norm(b-a) for a,b in zip(P,P[1:])]; S_l=sum(L); u=(t-t0)/T; d=min(max(u,0),1)*S_l
    def at(d):
        for a,b,l in zip(P,P[1:],L):
            if d<=l+1e-9: return a+(b-a)*d/l
            d-=l
        return P[-1]
    BALL[j].location=at(d); g_=1-e(t,t0+T+.45,t0+T+.8); BALL[j].scale=(max(g_,.001),)*3; BALL[j].hide_render=bool(u<0 or g_<.01)
    for i,o in enumerate(DOTS[j]): x=(i+1)*.40; o.location=at(min(x,S_l)); f_=1-e(t,t0+T+.15+.35*x/S_l,t0+T+.45+.35*x/S_l); o.scale=(max(f_,.001),)*3; o.hide_render=bool(x>d-.25 or u<0 or x>S_l or f_<.01)
def quiet(j): BALL[j].hide_render=True; [setattr(o,'hide_render',True) for o in DOTS[j]]
def show(E,on): [setattr(o,'hide_render',not on) for o in E.children]
side=lambda s_: [(s_*1.9,-.1,1.05),(s_*(WX-.32),-3.35,1.75),(s_*.55,-9.1,2.45)]
UPZ=5.7
SHOTS=(0,3.7,8.0,11.6,17.6,23.9,28.7)
def far(tgt,az,el,wide,foc=None,fs=.9,dist=55.):
    "a long lens from far away: near and far things keep their size; wide = how much of the desk fits across"
    a_,b_=math.radians(az),math.radians(el); T_=np.array(tgt,float); shoot(T_+dist*np.array((math.sin(a_)*math.cos(b_),-math.cos(a_)*math.cos(b_),math.sin(b_))),T_,20.25*dist/wide,foc or tuple(tgt),fs)
def hop(t,a,b,n,h=.22): u=min(max((t-a)/(b-a),0),1)*n; i=min(int(u),n-1); v=u-i; w=v*v*(3-2*v); return (i+w)/n, h*4*v*(1-v)
def frame(t):
    i=min(sum(t>=x-1e-6 for x in SHOTS)-1,len(SHOTS)-2); tl=t-SHOTS[i]; L=SHOTS[i+1]-SHOTS[i]; up=i in(2,3); q=e(tl,-.3,L)
    show(WL,not up and i<5); show(WR,not up and i<5); show(CE,up); show(KI,i==5); show(TV,not up); KI.rotation_euler=(0,0,0); WL.location=(-WX,0,0); WR.location=(WX,0,0); CE.rotation_euler=(0,0,0); CO.location=(0,-6.6,0); quiet(0); quiet(1); SW.rotation_euler=(0,0,math.radians(66) if up else 0)
    if i==0:   # close on the bar as the ball leaves it, then one pull back that shows the bounce and rests
        k=e(tl,.30,1.95); shot_path(0,side(1),tl,.35,2.2); far(mix((1.0,-.1,1.25),(0,-4.2,2.4),k),mix(-14,-5,k),mix(36,39,k),mix(3.5,9.4,k),fs=1.3)
    elif i==1: shot_path(0,side(-1),tl,.35,1.35); shot_path(1,side(1),tl,2.3,1.35); far(mix((0,-4.0,2.4),(0,-4.4,2.4),q),mix(4,7,q),40,mix(9.3,8.9,q),fs=1.3)
    elif up:
        CO.location.y=-5.4; CE.location=(0,-2.75,UPZ); a=[(0,-.1,1.35),(0,-2.95,UPZ-.22),(0,-4.85,3.1)]
        if i==2: shot_path(0,a,tl,.6,1.7)
        else:
            k=e(tl,3.2,4.0); CE.rotation_euler=(math.radians(-34*k),0,0); CE.location.z=UPZ+.7*k; shot_path(0,a,tl,1.0,1.3); shot_path(1,[(0,-.1,1.35),(0,-2.85,UPZ+.25),(0,-11.5,6.9)],tl,4.1,1.6)
        far(mix((0,-2.75,3.1),(0,-2.85,3.1),q),mix(70,66,q),7,mix(9.3,9.0,q),fs=1.5)
    elif i==4:
        k=e(tl,1.2,2.0)-e(tl,3.45,4.15); WR.location=(WX+9*k,0,0); shot_path(0,[(1.9,-.1,1.05),(WX-.32,-3.35,1.75),(8.5,-14.,3.2)],tl,2.1,1.2); shot_path(1,side(1),tl,4.25,1.2); far(mix((.2,-4.0,2.4),(0,-4.3,2.4),q),mix(-7,-2,q),mix(38,42,q),mix(9.5,9.1,q),fs=1.3)
    else: KI.location=(4.35,-6.3,0); w_=max(0,tl-1.5); KI.rotation_euler=(0,math.radians(5*math.exp(-1.1*w_)*math.sin(11*w_)),math.radians(-14)); KI.location.z=.18*abs(math.sin(5.5*w_))*math.exp(-1.1*w_); shot_path(0,[(1.9,-.1,1.05),(3.55,-5.6,2.2)],tl,.3,1.2); far(mix((1.2,-4.0,1.6),(1.6,-4.4,1.6),q),mix(-9,-6,q),30,mix(9.8,9.2,q),fs=1.3)
if __name__=='__main__':
    a=ARGV; pct=int(os.environ.get('BL_PCT','100')); out=os.environ.get('BL_OUT','/tmp/bl')
    if a[1]=='still': D=out+'/zstill'; shutil.rmtree(D,ignore_errors=True); F=[float(x) for x in a[2].split(',')]; pct=int(a[3]); spp=int(a[4]) if len(a)>4 else 8; jobs=[(x,f'{D}/t{x:06.2f}.png') for x in F]
    else: D=out+'/fr_bar'; spp=int(a[4]); jobs=[(f/FPS,f'{D}/f{f:04d}.png') for f in range(int(a[2])+int(a[5]),min(int(a[3]),N_),int(a[6]))]
    os.makedirs(D,exist_ok=True); s.render.resolution_x,s.render.resolution_y=1080,1920; s.render.resolution_percentage=pct; s.cycles.samples=spp
    for t,p in jobs:
        if os.path.exists(p): continue
        t0=time.time(); s.frame_set(round(t*FPS)); frame(t); s.render.filepath=p; bpy.ops.render.render(write_still=True); print('FR',p[-9:-4],round(time.time()-t0,2),flush=True)
