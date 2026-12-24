"""Is a refurbished phone worth it?  Two identical phones, one opened up, on the teal desk.
python refurb.py still <t,..> <pct> <spp>   |   python refurb.py anim <first> <end> <spp> [part parts]"""
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import powerbank as pb; from powerbank import *
pb.UI=os.path.join(HERE,'gear','rf')
SH=dict(hook=(0,3.5),open=(3.5,6.85),batt=(6.85,12.95),parts=(12.95,15.05),list=(15.05,17.45),worth=(17.45,20.1),skip=(20.1,21.6),send=(21.6,24.6),health=(100.,104.6)); END=24.6
T=dict(swaps=[.42,1.0,1.58],len=.5,lift=3.72,pull=5.45,b1=7.12,fill=(8.95,9.75),b2=10.3,drain=(11.3,12.1),camout=13.1,camin=14.35,row=16.3,drop=17.68,close=18.5,tag=18.92,go=20.85,tags=(22.2,22.55),turn=(100.,100.9),bar=(101.3,102.5))
W_,L_,H_=7.2,15.0,.74
def sm(): return pb.M
def tray2(*a,**k): return tray(*a,**k)
def shell(open_=True):
    "metal frame of a phone lying on its back; returns root"
    M=pb.M; R=empty('ph'); f=tray('frame',W_,L_,H_,1.15,.17,M['alu'],M['inkm'],.15,20); f.parent=R
    for y,l,sx in((3.6,.9,-1),(2.1,1.5,-1),(.3,1.5,-1),(2.4,2.0,1)): b=rbox('btn',.10,l,.24,.05,M['alu'],.03); b.location=(sx*(W_/2+.02),y,.24); b.parent=R
    q=slab('usb',.95,.30,.02,.149,M['ink'],None,0); q.rotation_euler=(math.pi/2,0,0); q.location=(0,-L_/2-.002,.37); q.parent=R
    for i in range(5):
        for sx in(-1,1): h=lathe('h',[(0,0),(.085,0),(.085,.01),(0,.01)],m=M['ink'],seg=20); h.rotation_euler=(math.pi/2,0,0); h.location=(sx*(1.0+i*.32),-L_/2-.001,.37); h.parent=R
    return R
def front(pic,emit=.45):
    "glass front with its screen, origin at its underside"
    M=pb.M; G=empty('front'); a=slab('gl',W_-.06,L_-.06,.10,1.12,M['glass'],None,.035); a.parent=G
    m=pb.mat('sc_'+pic,(0,0,0),.10,coat=1.,coat_r=.02); k=N(m); q=imgnode(k,pic); k.l(q,k.b.inputs['Base Color']); k.l(q,k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value=emit
    s_=slab('pic',W_-.42,L_-.42,.004,.96,m,m,0); s_.location=(0,0,.10); s_.parent=G; i=slab('isl',1.7,.46,.004,.229,M['ink'],None,0); i.location=(0,L_/2-.78,.105); i.parent=G; b=slab('under',W_-.5,L_-.5,.03,.9,M['inkm'],None,0); b.location=(0,0,-.03); b.parent=G; return G
def battery(kind='in',th=.46):
    "pouch cell 3.6 x 8.6 with a label, folded edge and pull tabs; kind in/new/old"
    M=pb.M; R=empty('bat'); L=None
    if kind=='in': top=tmat('bi','b_in',.42,.2)
    else: top,L=wipe('b'+kind,f'b_{kind}_e',f'b_{kind}',emit=.10)
    b=slab('pouch',3.6,8.6,th,.16,M['ink'] if kind!='old' else M['steel'],top,.09); b.parent=R; f=rbox('fold',3.3,.34,.14,.05,M['ink'],.03); f.location=(0,4.45,th*.35); f.parent=R
    c=rbox('con',.9,.55,.10,.08,pb.mat('flex',(.30,.14,.03),.4,coat=.4),.02); c.location=(-.9,4.85,th*.4); c.parent=R; p=rbox('plug',.7,.28,.14,.05,M['ink'],.02); p.location=(-.9,5.2,th*.4); p.parent=R; return R,L
def camera_mod(tone='steel'):
    M=pb.M; R=empty('cam3'); a=slab('cb',3.0,2.9,.20,.5,M[tone],None,.05); a.parent=R
    for x,y in((-.68,.66),(-.68,-.66),(.72,0)):
        o=lathe('ring',[(.0,.2),(.62,.2),(.62,.40),(.58,.44),(.46,.44),(.44,.36),(.0,.36)],m=M['ink'],seg=72); o.location=(x,y,0); o.parent=R; g=lathe('len',[(0,.44)]+[(.40*math.sin(u),.36+.075*math.cos(u)) for u in np.linspace(.05,math.pi/2,16)]+[(0,.36)],m=pb.mat('lens',(.01,.015,.05),.04,coat=1.,film=420.,film_ior=1.6),seg=64,sharp=60); g.location=(x,y,0); g.parent=R; r=lathe('ir',[(.17,.437),(.20,.445),(.20,.43)],m=M['steel'],seg=48); r.location=(x,y,0); r.parent=R
    f=rbox('fx',.5,.9,.05,.1,pb.mat('flex2',(.42,.20,.04),.4,coat=.4),.02); f.location=(-.3,-1.8,.06); f.parent=R; return R
BAT=(1.42,-1.35,.20); CAM=(1.55,5.25,.16)
def guts(R,bat=True,cam_=True):
    M=pb.M; C={}
    q=slab('mb',2.55,8.6,.10,.2,M['pcb'],tmat('mbt','board',.35,.5),.02); q.location=(-1.98,-1.2,.20); q.parent=R; q=slab('mb2',2.9,3.3,.10,.2,M['pcb'],tmat('mbt2','board',.35,.5),.02); q.location=(-1.8,5.2,.20); q.parent=R
    def lid(x,y,w,d,pic=None): o=slab('sh',w,d,.20,.10,M['steel'],None,.03); o.location=(x,y,.28); o.parent=R; return o
    lid(-2.0,1.7,2.1,2.0); lid(-2.0,-.7,2.1,2.2); lid(-2.35,-3.1,1.4,1.9); lid(-1.9,5.4,2.2,1.6)
    for x,y,w,t_ in((-1.25,-3.1,.5,0),(-2.4,-4.75,.9,0),(-1.35,-4.75,.7,0),(-1.2,3.85,1.0,0)): o=slab('ic',w,w,.12,.04,M['ink'],None,.02); o.location=(x,y,.30); o.parent=R
    g=np.random.default_rng(8); tan=pb.mat('tan2',(.62,.40,.20),.45,coat=.2)
    for i in range(26): x=g.uniform(-3.1,-.85); y=g.choice([-5.35,-2.0,.55,3.0,3.6,6.65])+g.uniform(-.12,.12); o=rbox('smd',.17,.10,.09,.015,tan if i%3 else M['ink'],.008); o.location=(x,y,.29); o.parent=R
    t_=slab('taptic',3.0,1.05,.36,.12,M['steel'],None,.05); t_.location=(-1.6,-6.45,.19); t_.parent=R; sp=slab('spk',2.9,1.05,.34,.2,M['ink'],None,.05); sp.location=(1.6,-6.45,.19); sp.parent=R; m_=slab('mesh',1.6,.45,.02,.15,M['steel'],None,.005); m_.location=(1.7,-6.45,.53); m_.parent=R
    for x,y in((-3.1,6.75),(3.05,3.2),(-.45,-6.45),(-3.12,-5.7),(-.35,3.2),(3.15,-6.95),(-3.05,.45)): o=lathe('sc',[(0,0),(.12,0),(.13,.03),(.12,.07),(0,.07)],m=M['alu'],seg=24); o.location=(x,y,.42); o.parent=R; k=rbox('sl',.13,.025,.004,.005,M['ink'],0); k.location=(x,y,.491); k.parent=R
    c=cable([(-.55,-5.7,.42),(-.52,-3,.44),(-.55,0,.42),(-.5,2.6,.44),(-.6,3.4,.42)],.045,M['ink']); c.parent=R; b=rbox('brk',2.4,.5,.05,.08,M['steel'],.02); b.location=(1.6,3.35,.44); b.parent=R
    w=slab('well',3.75,8.8,.02,.18,M['inkm'],None,0); w.location=(BAT[0],BAT[1],.175); w.parent=R
    for sx in(-1,1): a=rbox('adh',.55,7.6,.012,.1,pb.mat('adh',(.75,.76,.76),.5),0); a.location=(BAT[0]+sx*1.05,BAT[1],.197); a.parent=R
    if bat: B,_=battery('in'); B.location=BAT; B.parent=R; C['bat']=B
    if cam_: K=camera_mod(); K.location=CAM; K.parent=R; C['cam']=K
    return C
def place(o,*loc): o.location=loc
def card(pic,w=5.2,d=2.6):
    o=slab('card',w,d,.10,.28,pb.M['cream'],tmat('tg'+pic,pic,.55,.05),.03); return o
def scene(x=-13,y=36,spot=(1,-1)):
    "desk and the lamp's warm pool of light falling across it"
    desk(); l=bpy.data.lights.new('pool','SPOT'); l.energy=26000; l.color=(1.,.74,.46); l.spot_size=math.radians(38); l.spot_blend=.85; l.shadow_soft_size=1.6; o=link(bpy.data.objects.new('pool',l)); o.location=(-20,20,30); o.rotation_mode='QUATERNION'; o.rotation_quaternion=(Vector((*spot,0))-o.location).to_track_quat('-Z','Y')
def tools(x,y,rz=.5,k=.95): driver((x,y,.62*k),rz,k); screw(x+1.9,y-1.2,.8); screw(x+2.9,y-.1,.8,(math.pi/2,0,2.),.32)
def giftbox(x,y,rz=0,w=9.,d=17.):
    "the phone's own box, lid leaning against it"
    m=pb.mat('card',(.83,.80,.74),.78,sheen=.25); k=N(m); tc=k.n('ShaderNodeTexCoord').outputs['Object']; f1=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':9.,'Detail':6.}).outputs[0]; f2=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':1.1,'Detail':3.}).outputs[0]; k.bump(f1,.55,.02); k.l(k.ramp(k.math('ADD',k.math('MULTIPLY',f1,.4),k.math('MULTIPLY',f2,.6)),[(.35,(.74,.70,.63)),(.65,(.86,.83,.77))]),k.b.inputs['Base Color']); b=slab('box',w,d,1.7,.5,m,None,.16); b.location=(x,y,1.0); b.rotation_euler=(0,0,rz); a=slab('boxb',w-.22,d-.22,1.,.45,pb.M['inkm'],None,.04); a.location=(x,y,0); a.rotation_euler=(0,0,rz); return b
def closed(pic='home',em=.45): R=shell(); G=front(pic,em); G.parent=R; G.location=(0,0,H_-.02); return R
def s_hook():
    scene(); light(k=1.15); A,B=closed(),closed();
    def f(t):
        sl=T['swaps']; n=sum(t>=a for a in sl); u=e(t,sl[n-1],sl[n-1]+T['len']) if n else 0.; m=max(0,n-1); flip=-1 if m%2 else 1; x=3.85*math.cos(math.pi*u); hi=math.sin(math.pi*u); g=1-min(1,max(0,t+.04)/.34); g=g*g
        for O,sg in((A,1),(B,-1)): up=sg*flip>0; O.location=(sg*flip*x+sg*20*g,(1.6 if up else -1.6)*hi,(2.4 if up else 0)*hi); O.rotation_euler=(0,(-.14 if up else 0)*hi*flip*sg,(-.16 if up else .16)*hi+.5*sg*g)
        shoot((-3.0+1.8*e(t,*SH['hook']),-42.5,38.5),(.45,.4,.4),66,(0,-1,1),.5,-4); return [cam_(),A,B],[]
    return f
def cam_(): return pb.cam
def s_open():
    scene(); light(k=1.); R=shell(); C=guts(R); G=front('home'); G.parent=R; pk=spline([3.5,4.9,6.85],[(-3.8,-28,27),(-3.,-24,26.5),(-2.3,-23,25.5)]); tk=spline([3.5,4.9,6.85],[(0,.3,.5),(.2,-.1,.9),(.35,.0,1.5)])
    def f(t):
        q=e(t,T['lift'],T['lift']+1.0); p=e(t,T['lift'],T['lift']+.42); q=e(t,T['lift']+.2,T['lift']+1.05); G.location=(-1.*q*q,7*q**3,H_-.02+2.6*p+16*q*q+L_/2*math.sin(.75*q)); G.rotation_euler=(.75*q,0,0); u=spring(t,T['pull'],7,4.2); B=C['bat']; B.location=(BAT[0]-.6*u,BAT[1],BAT[2]+3.6*u+.08*math.sin(t*3)*min(1,u)); B.rotation_euler=(.20*u,-.10*u,-.05*u)
        shoot(pk(t),tk(t),60,(.8,-1.5,1+2*min(1,u)),.5,-6); return [cam_(),G,B],[]
    return f
def s_batt():
    scene(); light(k=1.); N_,ln=battery('new',.55); O_,lo=battery('old',.55); s1=[];
    for x in(-2.75,2.75): b=rbox('foot',4.2,1.5,.45,.18,pb.M['wood'],.08); b.location=(x,0,0); s1.append(b)
    H1,H2=empty('h1'),empty('h2'); N_.parent=H1; O_.parent=H2
    for B in(N_,O_): B.rotation_euler=(math.radians(82),0,0); B.location=(0,.3,4.6)
    def f(t):
        H1.location=(-2.75,0,drop(t,T['b1'],22,.35,.40)); H2.location=(2.75,0,drop(t,T['b2'],22,.35,.40)); H1.rotation_euler=(0,0,.10); H2.rotation_euler=(0,0,-.02); ln.default_value=e(t,*T['fill']); lo.default_value=1.-.2*e(t,*T['drain'])
        shoot((-5+2.4*e(t,*SH['batt']),-33,13.2),(-.35,0,4.7),62,(0,-1,5),.42,-3); return [cam_(),H1,H2],[ln,lo]
    return f
def s_parts():
    scene(); light(k=.8); R=shell(); C=guts(R); K=C['cam']; K2=camera_mod('alu'); K2.parent=R; R.rotation_euler=(0,0,math.pi)
    def f(t):
        u=e(t,T['camout'],T['camout']+.6); K.location=(CAM[0]-7*u*u,CAM[1]+3*u*u,CAM[2]+7*u); K.rotation_euler=(.3*u,-.9*u,0); K2.location=(CAM[0],CAM[1],CAM[2]+drop(t,T['camin'],14,.15,.42)); 
        shoot((-4.6+1.2*e(t,*SH['parts']),-19.5,15.),(-.6,-3.2,.8),52,(-1.5,-5.2,.7),.40,-5); return [cam_(),K,K2],[]
    return f
def s_list():
    scene(); light(k=1.); R=closed('settings',.35); H=empty('t'); R.parent=H; R.location=(0,0,L_/2); R.rotation_euler=(math.radians(90),0,0); H.rotation_euler=(math.radians(-12),0,math.radians(-12)); st=rbox('st',3.6,2.2,3.2,.3,pb.M['wood'],.12); st.location=(-.5,2.4,0)
    def f(t):
        q=e(t,SH['list'][0],T['row']+.3); shoot((-6+1.5*q,-39.5+3.5*q,14.5+.5*q),(.0,0,7.3+.3*q),62,(0,-1.2,10),.42,-3); return [cam_()],[]
    return f
def s_health():
    "the phone turns to us with its Battery Health screen, the bar runs up past the 80 % mark"
    scene(13,36,(-1,-1)); light(k=1.); R=closed('health',.35); H=empty('t'); R.parent=H; R.location=(0,0,L_/2); R.rotation_euler=(math.radians(90),0,0); st=rbox('st',3.6,2.2,3.2,.3,pb.M['wood'],.12); st.location=(.5,2.4,0)
    m=pb.mat('bar',(1.,.18,.02),.3,emit=.55,ecol=(1.,.20,.02)); u=6.78/1290; b=slab('br',1010*.87*u,80*u,.012,.2,m,None,0); B=empty('B'); B.parent=R; b.parent=B; b.location=(1010*.87*u/2,0,0); B.location=((140-645)*u,(1398-1410)*u,H_-.02+.104)
    def f(t):
        q=1-(1-min(1,max(0,(t-T['turn'][0])/(T['turn'][1]-T['turn'][0]))))**3; H.rotation_euler=(math.radians(-12),0,math.radians(12+75*(1-q))); a=math.radians(75*(1-q)); st.location=(.5*math.cos(a)-2.4*math.sin(a),.5*math.sin(a)+2.4*math.cos(a),0); st.rotation_euler=(0,0,a); B.scale=(max(.05,e(t,*T['bar'])),1,1); v=e(t,SH['health'][0],SH['health'][1]-.4); shoot((5.5-1.6*v,-39.5+5*v,14.5+.5*v),(0,0,7.3+.5*v),62,(0,-1.2,10),.42,3); return [cam_(),H,B,st],[]
    return f
def slide(t,a,x,y,side,d=.42):
    "a card comes in low from the side and touches down at time a, never over the phone"
    u=min(1,max(0,1-(a-t)/d)); k=(1-u)**1.6; return (x+side*17*k,y,1.7*(1-u)+(drop(t,a,0,.12) if t>=a else 0))
def s_worth():
    scene(); light(k=1.); R=shell(); C=guts(R,bat=False); B,L=battery('new',.46); B.parent=R; L.default_value=1.; G=front('home'); G.parent=R; c=card('t_year',5.6,2.8)
    def f(t):
        B.location=(BAT[0],BAT[1],BAT[2]+drop(t,T['drop'],20,.2,.42)); q=1-e(t,T['close']-.55,T['close']); G.location=(-1.*q*q,6*q**2,H_-.02+16*q); G.rotation_euler=(.7*q,0,0); c.location=slide(t,T['tag'],0,-9.9,1); c.rotation_euler=(0,0,.03+.05*(c.location.x/17))
        shoot((-3.4+1.6*e(t,*SH['worth']),-33,31),(.25,-1.6,.4),66,(0,-3,.8),.5,-5); return [cam_(),B,G,c],[]
    return f
def s_skip():
    scene(); light(k=1.); R=closed(); c=card('t_q',2.8,1.4) if 0 else card('t_q',5.6,2.8)
    def f(t):
        q=max(0,(t-T['go'])/.95); x=min(1.6,q*q); R.location=(0-24*x,0,0); R.rotation_euler=(0,0,-.12*min(1,x)); c.location=(-24*x,-9.9,0); c.rotation_euler=(0,0,.10)
        shoot((2.4-1.2*e(t,*SH['skip']),-33,31),(.0,-1.6,.4),66,(0,-3,.8),.5,4); return [cam_(),R,c],[]
    return f
def s_send():
    scene(); light(k=1.15); A,B=closed(),closed(); A.location=(-4.1,1.8,0); B.location=(4.1,1.8,0); c1,c2=card('t_new',6.4,3.2),card('t_ref',6.4,3.2)
    def f(t):
        for c,x,a in((c1,-4.1,T['tags'][0]),(c2,4.1,T['tags'][1])): c.location=slide(t,a,x,-8.1,-1 if x<0 else 1); c.rotation_euler=(0,0,-.04 if x<0 else .03)
        shoot((-2.4+1.6*e(t,*SH['send']),-41.5,37),(.55,-1.3,.4),62,(0,-2,1),.5,-3); return [cam_(),c1,c2],[]
    return f
pb.UP.update(hook=.05,open=.11,batt=.09,parts=.13,list=.13,worth=.105,skip=.105,send=.06,health=.13)
pb.SH=SH; pb.T=T
for n_ in SH: setattr(pb,'s_'+n_,globals()['s_'+n_])
pb.LIVE=('batt',)
if __name__=='__main__':
    pb.clock_from(os.path.splitext(os.path.abspath(__file__))[0]+'.clock.json'); a=sys.argv[1:]; base=os.environ.get('BL_OUT','/tmp/w2')
    if a[0]=='still': shutil.rmtree(f'{base}/still',ignore_errors=True); run([round(float(x)*FPS) for x in a[1].split(',')],f'{base}/still',int(a[2]),int(a[3]))
    else: p,n=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); run(range(int(a[1])+p,int(a[2]),n),f'{base}/fr_refurb',int(os.environ.get('BL_PCT','100')),int(a[3]))
