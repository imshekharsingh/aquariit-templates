"""Is a mechanical keyboard worth it?  A keyboard, one rubber dome and one switch that comes apart, on the teal desk.
python keyboard.py still <t,..> <pct> <spp>   |   python keyboard.py anim <first> <end> <spp> [part parts]"""
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import powerbank as pb; from powerbank import *
pb.UI=os.path.join(HERE,'gear','kb')
SH=dict(hook=(0,3.5),dome=(3.5,7.7),apart=(8.45,13.45),worth=(19.7,24.85),send=(24.85,27.5),types=(100.,106.0)); END=27.5
T=dict(taps=[(.12,'G'),(.40,'N'),(.64,'H'),(.90,'V'),(1.16,'J'),(1.62,'space'),(3.05,'B')],capoff=3.85,squash=(6.15,7.05),part=9.3,join=12.6,feel=(101.1,102.3,103.5),
  run=[19.85,20.05,20.24,20.45,20.62,20.82,21.02,21.2,21.42,21.6,21.8],fall=22.1,quiet=[23.75,24.35],calm=22.5,knock=[24.95,25.15,25.32,25.52,25.72,25.88,26.1,26.32,26.6])
P_=2.4      # one key pitch; about 1.26 x real size
def loft(n,loops,mats,ix=None,cap0=True,cap1=True,sharp=32):
    k=len(loops[0]); v=sum(loops,[]); f=[]; mi=[]
    for q in range(len(loops)-1):
        for i in range(k): f.append((q*k+i,q*k+(i+1)%k,(q+1)*k+(i+1)%k,(q+1)*k+i)); mi.append(ix[q] if ix else 0)
    if cap0: f.append(tuple(reversed(range(k)))); mi.append(ix[0] if ix else 0)
    if cap1: f.append(tuple(range((len(loops)-1)*k,len(loops)*k))); mi.append(ix[-1] if ix else 0)
    return mesh(n,v,f,mats,mi,sharp=sharp)
def rr(w,d,r,z,seg=10,dy=0,dish=0.):
    p=[]
    for sx,sy,a0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
        for i in range(seg+1): a=math.radians(a0+90*i/seg); x=sx*(w/2-r)+r*math.cos(a); y=sy*(d/2-r)+r*math.sin(a); p.append((x,y+dy,z-dish*(1-min(1,(2*x/w)**2))))
    return p
def capmat(n,col,ink,pic=None):
    m=grain(mat('cap_'+n,col,.52,coat=.10,coat_r=.4),70,.12,.003); k=N(m)
    if pic: mx=k.n('ShaderNodeMix',data_type='RGBA'); mx.inputs[6].default_value=(*col,1); mx.inputs[7].default_value=(*ink,1); k.l(imgnode(k,pic),mx.inputs[0]); k.l(mx.outputs[2],k.b.inputs['Base Color'])
    return m
CREAM=(.80,.775,.73); SLATE=(.10,.135,.15); ORNG=(1.,.15,.01); INKC=(.025,.035,.045)
def keycap(w=1.,side=None,top=None,tall=1.):
    "hollow cap, dished top, cross socket underneath; origin at its lower rim"
    W=P_*w-.12; t=W-.66; h=1.25*tall; L=[rr(W-.24,2.04,.16,.02),rr(W,2.28,.26,0),rr(W-.02,2.26,.27,.12),rr(t+.12,1.74,.36,h-.12,dy=.05),rr(t+.03,1.65,.36,h-.025,dy=.05,dish=.03)]
    for q in(1.,.8,.6,.4,.2,.02): L.append(rr(t*q if w>1.3 else t*q,1.62*q,.35*q,h+.0-.09*(1-q*q),dy=.05,dish=.05*q))
    # inside
    IN=[rr(t-.35,1.35,.25,h-.36,dy=.05),rr(W-.24,2.04,.16,.02)]
    o=loft('cap',IN+L[1:],[side,top or side],[0]*4+[0,1,1,1,1,1,1],True,True,sharp=40)
    uv=o.data.uv_layers.new(); co=np.array([(o.data.vertices[l.vertex_index].co.x/1.62+.5,(o.data.vertices[l.vertex_index].co.y-.05)/1.62+.5) for l in o.data.loops],'f'); uv.data.foreach_set('uv',co.ravel()); return o
def housing(half=False,clear=False):
    "bottom and top of one switch, origin on the plate line"
    M=pb.M; lo=loft('lo',[rr(1.55,1.55,.12,-.72),rr(1.74,1.74,.10,-.70),rr(1.76,1.76,.10,0),rr(1.98,1.98,.10,0),rr(1.98,1.98,.10,.16),rr(1.66,1.66,.08,.16),rr(1.54,1.54,.08,-.56)],[M['ink']]); bev(lo,.025,3,40)
    m=pb.mat('hi',(.70,.69,.66),.36,coat=.3) if not clear else pb.mat('hi',(.70,.69,.66),.36,coat=.3)
    hi=loft('hi',[rr(1.64,1.64,.08,.16),rr(1.94,1.94,.12,.17),rr(1.94,1.94,.12,.30),rr(1.52,1.44,.14,.86),rr(.92,.72,.06,.86),rr(.92,.72,.06,.70),rr(1.26,1.22,.10,.70),rr(1.62,1.62,.08,.22)],[m],cap0=False,cap1=False); f=hi.data; bev(hi,.03,3,35)
    for sx in(-1,1): p=tube('pin',[(sx*.45,-.35,-.70),(sx*.45,-.35,-1.12)],.055,M['copper']); p.parent=lo
    q=lathe('peg',[(0,-1.05),(.20,-1.05),(.24,-.98),(.24,-.70),(0,-.70)],m=M['ink'],seg=40); q.parent=lo
    if half:
        cut=rbox('cut',4,2,6,.01,None,0,z0=-3); cut.location=(0,-1.0,0); cut.hide_render=True; hi['cut']=cut.name
        for o in(lo,hi):
            b=o.modifiers.new('c','BOOLEAN'); b.object=cut; b.operation='DIFFERENCE'; b.solver='EXACT'
            if len(o.modifiers)>1: o.modifiers.move(len(o.modifiers)-1,0)
        for c in lo.children: c.hide_render=c.name.startswith('pin')
    return lo,hi
def stem():
    "slider with its cross, origin at the shoulder underside"
    M=pb.M; R=empty('stem'); a=slab('sl',1.02,.84,.34,.08,M['orange'],None,.03); a.parent=R; b=slab('sl2',.78,.60,.16,.07,M['orange'],None,.03); b.location=(0,0,.32); b.parent=R
    for w,d in((.54,.17),(.17,.54)): c=rbox('x',w,d,.50,.03,M['orange'],.02,z0=.44); c.parent=R
    p=lathe('post',[(0,-.42),(.10,-.42),(.13,-.38),(.13,0),(0,0)],m=M['orange'],seg=32); p.parent=R
    for sx in(-1,1): q=rbox('leg',.16,.20,.42,.03,M['orange'],.02,z0=-.36); q.location=(sx*.40,-.22,0); q.parent=R
    return R
def coil(n=6.5,h=1.,r=.30): return tube('coil',[(r*math.cos(a),r*math.sin(a),h*q) for q in np.linspace(0,1,190) for a in(2*math.pi*n*q+math.pi,)],.036,pb.M['steel'],seg=12)
def leaf(x=.62):
    "gold contact"
    M=pb.M; R=empty('leaf')
    for y,w in((.24,.30),): o=mesh('lf',[(x+dx,y+dy,z) for dx,z in((.10,-.45),(.10,.02),(-.06,.18),(.06,.40)) for dy in(-w/2,w/2)],[(0,1,3,2),(2,3,5,4),(4,5,7,6)],[M['gold']],sharp=60); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.03; bev(o,.008,2,40); o.parent=R
    return R
ROWS=(('QWERTYUIOP',0.),('ASDFGHJKL',.25),('ZXCVBNM',.75))
def keys(flat=False):
    "a compact keyboard; returns root and a dict of moving caps with their rest places. flat: the cheap one, dark, low and thin"
    M=pb.M; R=empty('kb'); K={}; CREAM,INKC,ORNG,x_=(globals()['SLATE'],globals()['CREAM'],globals()['SLATE'],'f') if flat else (globals()['CREAM'],globals()['INKC'],globals()['ORNG'],''); cs=capmat(x_+'c',CREAM,INKC); sl=capmat(x_+'s',SLATE,CREAM); en=capmat(x_+'o',ORNG,CREAM)
    def add(n,x,row,w,side,top,tall=1.): o=keycap(w,side,top,tall); y=(1.5-row)*P_; o.parent=R; K[n]=(o,(x*P_,y,1.02)); o.location=K[n][1]; o.rotation_euler=(0,0,0); return o
    for r,(txt,ox) in enumerate(ROWS):
        for i,c in enumerate(txt): add(c,-5.25+ox+i+.0,r,1.,cs,capmat(x_+'k'+c,CREAM,INKC,'k_'+c))
    add('bs',5.0,0,1.5,sl,sl); add('enter',4.62,1,2.25,en,en); add('shL',-5.62+.0,2,1.25,sl,sl) ; add('co',2.5,2,1,cs,cs); add('pt',3.5,2,1,cs,cs); add('shR',4.87,2,1.75,sl,sl)
    for n,x,w in(('ct',-5.12,1.25),('op',-3.87,1.25),('cm',-2.62,1.25)): add(n,x,3,w,sl,sl)
    add('space',1.0,3,6.0,cs,cs)
    add('fn',4.62,3,1.25,sl,sl) if 0 else add('fn',4.87,3,1.75,sl,sl)
    c=tray('case',12.05*P_,4.45*P_,1.30,.55,.40,M['ink'] if flat else M['cream'],M['inkm'],.10); c.parent=R; c.location=(-.0,0,.0); p=rbox('plate',11.7*P_,4.1*P_,.10,.3,M['alu'],.01); p.location=(0,0,.62); p.parent=R
    R.rotation_euler=(math.radians(4),0,0); R.location=(0,0,.62); f=rbox('foot',26,.8,.9,.2,M['ink'],.1); f.location=(0,4.4,-.55); f.parent=R
    if flat: R.scale=(1,1,.42); R.location=(0,0,.3)
    return R,K
def tap(t,a,d=.30,up=.16): return d*(e(t,a-.07,a)-e(t,a+.05,a+.05+up))
def press(K,taps,t,d_=.30):
    out=[]
    for n,(o,p) in K.items():
        d=sum(tap(t,a,d_) for a,k in taps if k==n)
        if any(k==n for _,k in taps): o.location=(p[0],p[1],p[2]-d); out.append(o)
    return out
def hop(t,at,h,w):
    "the board jumps with each stroke; exactly still in between (a hair's width of motion makes Cycles light a frame differently)"
    q=sum(h*math.exp(-((t-a)/w)**2) for a in at); return q if q>.002 else 0.
def scene(x=-14,y=33,spot=(1,-1)):
    "desk, lamp, and the lamp's warm pool of light falling across it"
    desk(); l=bpy.data.lights.new('pool','SPOT'); l.energy=26000; l.color=(1.,.74,.46); l.spot_size=math.radians(38); l.spot_blend=.85; l.shadow_soft_size=1.6; o=link(bpy.data.objects.new('pool',l)); o.location=(-20,20,30); o.rotation_mode='QUATERNION'; o.rotation_quaternion=(Vector((*spot,0))-o.location).to_track_quat('-Z','Y')
def s_hook():
    "the two you choose between: every stroke of the mechanical one is seen and shakes it, the cheap flat one lies still"
    scene(); light(k=1.15); a=.50; F,_=keys(True); F.location=(-5.6,10.2,.3); F.rotation_euler.z=a; R,K=keys(); R.rotation_euler.z=a; pk=spline([0,1.9,3.5],[(-5.6,-31,25),(-4.4,-33,27),(-3.4,-34,28)]); tk=spline([0,1.9,3.5],[(-.6,1.4,1),(-.5,1.9,1),(-.4,2.1,1)])
    def f(t):
        h=hop(t,[b for b,_ in T['taps']],.20,.06); R.location=(0,0,.62+h); shoot(pk(t),tk(t),50,(0,-.5,1.8),.40,-4); return [cam_(),R]+press(K,T['taps'],t,.85),[]
    return f
def cam_(): return pb.cam
def domeobj():
    "one rubber dome in its sheet with a slice of the board; returns fn(q) squash"
    M=pb.M; rub=grain(pb.mat('rub',(.10,.20,.215),.50,sss=.1,coat=.15,coat_r=.35),40,.08,.004); D=[]
    base=slab('film',15,8.4,.10,.8,pb.mat('film',(.02,.10,.11),.3,coat=.6),None,.02); g=pb.M['steel']
    sh=slab('sheet',14.4,7.8,.16,.8,rub,None,.05); sh.location=(0,1.1,.10); base.location=(0,1.1,0); prof=[(1.02,0),(1.0,.10),(.92,.22),(.66,1.00),(.60,1.10),(.52,1.16),(0,1.16)]
    for i in range(-2,3):
        for j in range(0,2): o=lathe('dm',prof,m=rub,seg=72,sharp=60); o.location=(i*2.75,j*2.9,.25); D.append(((i,j),o))
    return dict(D)
def s_dome():
    scene(); light(k=.8); D=domeobj(); cs=capmat('c',CREAM,INKC); C=keycap(1.,cs,capmat('kS',CREAM,INKC,'k_S')); cap=empty('ch'); C.parent=cap; others=[]
    for i,j,c in((-1,0,'A'),(1,0,'D'),(2,0,'F'),(-1,1,'W'),(0,1,'E'),(1,1,'R'),(-2,1,'Q'),(2,1,'T')): o=keycap(1.,cs,capmat('kk'+c,CREAM,INKC,'k_'+c)); o.scale=(1.08,)*3; o.location=(i*2.75,j*2.9,1.22); others.append(o)
    pk=spline([3.5,5.0,7.7],[(-5.5,-19,11.),(-4,-17.5,6.6),(-2.6,-17,5.6)])
    def f(t):
        u=e(t,T['capoff'],T['capoff']+.75); q=e(t,*T['squash'])-.0*t; q=q*(1-e(t,7.38,7.62)); down=e(t,5.05,5.75); z=1.22+3.6*u*(1-down)-.86*q; cap.location=(0,0,z); cap.rotation_euler=(.42*u*(1-down),0,.10*u*(1-down)); C.scale=(1.08,)*3
        o=D[(0,0)]; o.scale=(1+.20*q,1+.20*q,1-.74*q); shoot(pk(t),(.1,.0,1.6),58,(0,-.6,1.5),.34,-4); return [cam_(),cap,o],[]
    return f
def switch(half=False): lo,hi=housing(half); S=stem(); c=coil(); return dict(lo=lo,hi=hi,st=S,co=c)
SC=3.1
def s_apart():
    scene(); light(k=.95); R=empty('sw'); X=switch(); [setattr(o,'parent',R) for o in X.values()]; R.scale=(SC,)*3; cs=capmat('c',CREAM,INKC); C=keycap(1.,cs,capmat('kS',CREAM,INKC,'k_S')); C.parent=R; l1=leaf(); l1.parent=X['lo']
    def f(t):
        u=e(t,T['part'],T['part']+1.0)*(1-e(t,T['join'],T['join']+.6)); br=.03*math.sin(t*2.2)*u; R.location=(0,0,1.12*SC); R.rotation_euler=(0,0,.42+.22*(t-8.45)/5.)
        for n,z,k in(('hi',0,1.75),('st',.36,.95),('co',-.50,.55)): X[n].location=(0,0,z+k*u+br*k)
        C.location=(0,0,.95+2.05*u+br*2); X['co'].scale=(1,1,.86+.24*u); shoot((-3.0+1.5*e(t,*SH['apart']),-32-8*u,9+3.*u),(0,0,3.9+4.3*u),58,(0,-2,5),.42,-3); return [cam_(),R,C,X['hi'],X['st'],X['co']],[]
    return f
def s_types():
    "three switches side by side, pressed in turn: red runs smooth, brown has a bump half way, blue snaps"
    scene(); light(k=.95); S=[]; k_=1.95
    for i,(n,c) in enumerate((('red',(.80,.02,.015)),('brown',(.20,.065,.02)),('blue',(.01,.10,.62)))):
        x=(i-1)*4.25; g=empty('sw'); g.location=(x,0,1.12*k_); g.scale=(k_,)*3; g.rotation_euler=(0,0,.16); X=switch(); m=pb.mat('st'+n,c,.36,coat=.4)
        for o in X.values(): o.parent=g
        for o in X['st'].children: o.data.materials.clear(); o.data.materials.append(m)
        X['co'].location=(0,0,-.54); X['co'].scale=(1,1,.88); q=slab('tag',3.9,2.27,.12,.22,pb.M['cream'],tmat('tg'+n,'sw_'+n,.5,.1),.03); q.location=(x-.15,-4.3,0); q.rotation_euler=(0,0,.03*(i-1)); S.append((g,X))
    go=spline([100.,100.3,101.05,101.75,102.4,102.95,103.6,106.],[(0,1.),(0,1.),(-3.75,.0),(-3.7,.0),(-.05,.0),(.05,.0),(3.7,.0),(3.8,.0)])      # all three first, then close on the one that is pressed
    def f(t):
        for i,(g,X) in enumerate(S):
            a=T['feel'][i]; u=(t-a)/.95; hop=0
            if u<=0 or u>=1.35: d=0
            elif i==0: d=.5-.5*math.cos(math.pi*min(1,u/.5)) if u<.55 else 1-smooth(u,.7,1.25)
            elif i==1: d=.42*smooth(u,0,.2)+.06*smooth(u,.2,.42)+.52*smooth(u,.42,.55) if u<.62 else 1-smooth(u,.75,1.3)
            else: d=.38*smooth(u,0,.30)+.62*smooth(u,.34,.39) if u<.55 else 1-smooth(u,.7,1.0); hop=.10*math.exp(-9*max(0,u-.37))*math.sin(38*max(0,u-.37))
            X['st'].location=(0,0,.36-.34*d); g.location.z=1.12*k_+abs(hop)
        x,w=go(t); shoot((x-2.2,-24.5-12.5*w,13.2+7*w),(x,-1.35+.35*w,1.75+.35*w),58,(x,-1,2.6),.42,-1.5); return [cam_()]+[g for g,_ in S]+[X['st'] for _,X in S],[]
    return f
def s_worth():
    "close on fast typing, then back to a calm desk where one key is pressed now and then"
    scene(); light(k=1.15); R,K=keys(); R.rotation_euler.z=-.62; tp=list(zip(T['run']+T['quiet'],'TYPINGFASTHUSHNOWOK'))
    def f(t): c=1-e(t,T['calm'],T['calm']+1.1); u=e(t,*SH['worth']); shoot((3.5-2*u-1.0*c,-41+13*c,38-13.5*c),(-1.2*c,.2-2.7*c,1),52,(1-1.5*c,0,1.8),.42,4); return [cam_()]+press(K,tp,t),[]
    return f
def s_send():
    "low along the keys: every stroke is seen going down, the board hops"
    scene(); light(k=1.); R,K=keys(); R.rotation_euler.z=.40; tp=list(zip(T['knock'],('H','G','J','B','N','F','space','M','V')))
    def f(t):
        h=hop(t,T['knock'],.12,.05); R.location=(0,0,.62+h); u=e(t,*SH['send']); shoot((-4.6+1.6*u,-23.5,14.5),(.3,-.6,1.6),52,(0,-1,1.8),.36,-4); return [cam_(),R]+press(K,tp,t,.46),[]
    return f
pb.UP.update(hook=.10,dome=.09,apart=.10,worth=.12,send=.14,types=.10)
pb.SH=SH; pb.T=T
for n_ in SH: setattr(pb,'s_'+n_,globals()['s_'+n_])
if __name__=='__main__':
    pb.clock_from(os.path.splitext(os.path.abspath(__file__))[0]+'.clock.json'); a=sys.argv[1:]; base=os.environ.get('BL_OUT','/tmp/w3')
    if a[0]=='still': shutil.rmtree(f'{base}/still',ignore_errors=True); run([round(float(x)*FPS) for x in a[1].split(',')],f'{base}/still',int(a[2]),int(a[3]))
    else: p,n=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); run(range(int(a[1])+p,int(a[2]),n),f'{base}/fr_keyboard',int(os.environ.get('BL_PCT','100')),int(a[3]))
