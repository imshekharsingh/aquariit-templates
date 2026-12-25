"""New router, or just a better spot?  A small open house; the Wi-Fi is light on its floor.
python wifispot.py still <t,..> <pct> <spp>   |   python wifispot.py anim <first> <end> <spp> [part parts]"""
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import refurb as rf; from refurb import *
sys.path.insert(0,os.path.join(HERE,'gear')); from rt_ui import WALLS,HW,HD,SPOT
pb=rf.pb; pb.UI=os.path.join(HERE,'gear','rt')
SH=dict(hook=(0,4.),walls=(4.,9.),move=(9.,15.),test=(15.,21.),plan=(21.,26.),send=(26.,30.)); END=30.
T=dict(up=(9.7,11.0),front=(11.5,13.2),climb=(12.9,14.2),glide=(11.7,13.3),d1=(16.6,17.6),d2=(18.2,18.6),d3=(22.0,22.6),back=(.05,1.9),peek=(27.4,28.4))
WH=3.4; FZ=.5; SHELF=2.6
def cloth(n,col,sc=9.):
    m=pb.mat(n,col,.92,sheen=.35); k=N(m); tc=k.n('ShaderNodeTexCoord').outputs['Object']; mp=[k.n('ShaderNodeTexWave',{'Vector':tc,'Scale':sc,'Distortion':.6},bands_direction=x).outputs[1] for x in('X','Y')]; k.bump(k.math('MAXIMUM',*mp),.5,.02); return m
def floor():
    "wood floor that glows where the Wi-Fi reaches; returns level (0 corner, 1 middle) and the ring clock"
    m=pb.mat('floor',(.20,.21,.20),.5,coat=.15,coat_r=.4); k=N(m); uv=k.n('ShaderNodeTexCoord').outputs['UV']; a,b=[k.n('ShaderNodeSeparateColor',{0:imgnode(k,f'w_{q}',uv)}) for q in('corner','middle')]; vals=[]
    for v in(0.,0.,1.): x=k.n('ShaderNodeValue'); x.outputs[0].default_value=v; vals.append(x.outputs[0])
    L,C,K=vals; Lm=k.n('ShaderNodeClamp',{0:k.math('DIVIDE',k.math('SUBTRACT',L,k.math('MULTIPLY',b.outputs[1],40.)),3.)}).outputs[0]
    def glow(q):
        ph=k.math('SUBTRACT',k.math('MULTIPLY',q.outputs[1],40/4.6*2*math.pi),C); w=k.math('POWER',k.math('ADD',k.math('MULTIPLY',k.math('SINE',ph),.5),.5),3.); return k.math('MULTIPLY',q.outputs[0],k.math('ADD',.50,k.math('MULTIPLY',w,.62)))
    g=k.math('ADD',k.math('MULTIPLY',glow(a),K),k.math('MULTIPLY',glow(b),Lm)); k.l(k.ramp(g,[(0.,(.02,.03,.035)),(.30,(.50,.09,.01)),(.75,(1.,.30,.05)),(1.,(1.,.56,.22))]),k.b.inputs['Emission Color']); k.l(k.math('MULTIPLY',g,3.2),k.b.inputs['Emission Strength'])
    f=slab('fl',HW,HD,.04,.05,m,m,0); f.location=(0,0,FZ); return L,C,K
def wall(a,b,h=WH,th=.45,m=None):
    a,b=np.array(a,float),np.array(b,float); d=b-a; o=rbox('wl',float(np.hypot(*d))+th,th,h,.06,m or pb.M['cream'],.05); o.location=(*(a+b)/2,FZ); o.rotation_euler=(0,0,math.atan2(d[1],d[0])); return o
def router():
    M=pb.M; H=empty('ro'); b=slab('rb',4.4,2.7,.75,.5,M['cream'],None,.16); b.parent=H; g=slab('rv',3.2,1.3,.012,.2,M['off'],None,0); g.location=(0,.1,.75); g.parent=H
    for x in(-1.7,0,1.7): a=lathe('an',[(0,0),(.17,0),(.17,.5),(.13,.7),(.13,3.1),(.08,3.2),(0,3.2)],m=M['ink'],seg=40); a.location=(x,1.2,.55); a.rotation_euler=(-.08,.13*x,0); a.parent=H
    for i in range(4): l=lathe('led',[(0,0),(.075,0),(.075,.02),(0,.02)],m=pb.mat('led',(1,.3,.03),.4,ecol=(1.,.3,.04),emit=4.),seg=20); l.rotation_euler=(math.pi/2,0,0); l.location=(-.9+i*.38,-1.355,.40); l.parent=H
    return H
def bed(x,y,rz=0,z=None):
    H=empty('bed'); M=pb.M
    for o,p in((slab('bf',6.4,8.6,.8,.3,M['wood'],None,.08),(0,0,0)),(slab('mt',6.,8.2,1.0,.6,cloth('sheet',(.80,.77,.71)),None,.35),(0,0,.7)),(slab('dv',6.25,5.6,.5,.6,cloth('duvet',(.10,.36,.38)),None,.24),(0,-1.4,1.42)),(slab('pw',2.5,1.6,.6,.5,cloth('pw',(.84,.81,.75)),None,.28),(-1.45,3.0,1.6)),(slab('pw2',2.5,1.6,.6,.5,cloth('pw2',(.84,.81,.75)),None,.28),(1.45,3.0,1.6)),(slab('hd',6.6,.5,3.2,.2,M['wood'],None,.1),(0,4.4,0))): o.location=p; o.parent=H
    H.location=(x,y,FZ+.04 if z is None else z); H.rotation_euler=(0,0,rz); return H
def tv(x,y,rz=0):
    H=empty('tv'); M=pb.M
    for o,p,r_ in((slab('ts',7.6,1.9,1.1,.2,M['wood'],None,.08),(0,0,0),0),(slab('tf',1.6,.9,.5,.2,M['ink'],None,.05),(0,0,1.1),0),(slab('tp',7.4,4.2,.25,.15,M['ink'],M['glass'],.05),(0,.0,3.6),1)): o.location=p; o.parent=H; o.rotation_euler=(math.pi/2*r_,0,0)
    H.location=(x,y,FZ+.04); H.rotation_euler=(0,0,rz); return H
def tvpic(V):
    m,L=pb.wipe('tvp','tv_w','tv_p',emit=.6); p=slab('tvq',7.1,3.9,.004,.1,m,m,0); p.parent=V; p.rotation_euler=(math.pi/2,0,0); p.location=(0,-.26,3.6)
    R=tube('ring',[(.75*math.cos(q),.75*math.sin(q),0) for q in np.radians(np.linspace(0,285,90))],.06,pb.mat('ringm',(1,.2,.02),.5,ecol=(1.,.22,.02),emit=1.5)); R.parent=V; R.location=(0,-.30,3.6); return L,R
def house():
    M=pb.M; b=slab('bs',HW+1.3,HD+1.3,FZ,.5,M['wood'],None,.1); L,C,K=floor(); a,c=HW/2+.2,HD/2+.2
    wall((-a,c),(a,c)); wall((-a,-c),(-a,c)); wall((a,-c),(a,c)); wall((-a,-c),(a,-c),.9)
    W=[wall(p,q) for p,q in WALLS]; bed(7.4,10.6); TV=tv(-8.6,-10.4,math.pi); return L,C,W,TV,K
def shelf(): o=slab('sh',5.2,3.2,SHELF,.4,pb.M['wood'],None,.1); o.location=(0,1.,FZ+.04); return o
def dim(): scene(); l=light(k=2.,p=2.1,fill=.42); [setattr(o.data,'energy',o.data.energy*.55) for o in bpy.data.objects if o.name.startswith(('key','rim'))]; return l
CORNER=np.array((-10.2,-13.9,FZ+.05)); MID=np.array((0.,1.,FZ+SHELF+.05))
def bulb(loc,p=700): o=area('bulb',tuple(np.array(loc)+(0,0,3.2)),tuple(loc),2.,p,(1.,.42,.12)); return o
def dialphone(k_='d'):
    "phone running a speed test; the socket is the number it shows, 0 to 95"
    M=pb.M; R=rf.shell(); m=pb.mat('dl'+k_,(0,0,0),.10,coat=1.,coat_r=.02); k=N(m); uv=k.n('ShaderNodeSeparateXYZ',{0:k.n('ShaderNodeTexCoord').outputs['UV']}); v=k.n('ShaderNodeValue'); v.outputs[0].default_value=8.; V=v.outputs[0]
    n=k.math('FLOOR',k.math('ADD',V,.01)); x=k.math('DIVIDE',k.math('ADD',uv.outputs[0],k.math('MODULO',n,12.)),12.); y=k.math('DIVIDE',k.math('ADD',uv.outputs[1],k.math('SUBTRACT',7.,k.math('FLOOR',k.math('DIVIDE',n,12.)))),8.); q=imgnode(k,'dials',k.n('ShaderNodeCombineXYZ',{0:x,1:y}).outputs[0]); k.l(q,k.b.inputs['Base Color']); k.l(q,k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value=.6
    G=empty('front'); G.parent=R; G.location=(0,0,rf.H_-.02); a=slab('gl',rf.W_-.06,rf.L_-.06,.10,1.12,M['glass'],None,.035); a.parent=G; s_=slab('pic',rf.W_-.42,rf.L_-.42,.004,.96,m,m,0); s_.location=(0,0,.10); s_.parent=G; i=slab('isl',1.7,.46,.004,.229,M['ink'],None,0); i.location=(0,rf.L_/2-.78,.105); i.parent=G; return R,V
def small(x,y,z,rz,k=.42,lean_=.35):
    H=empty('sm'); R,V=dialphone('s'); R.parent=H; R.rotation_euler=(math.radians(90)-lean_,0,0); R.location=(0,0,rf.L_/2*math.cos(lean_)); H.scale=(k,)*3; H.location=(x,y,z); H.rotation_euler=(0,0,rz); return H,V
def s_hook():
    dim(); L,C,W,TV,K=house(); R=router(); R.location=CORNER; P=small(7.4,7.4,FZ+2.,-.1)
    def f(t):
        C.default_value=4.2*t; g=1-e(t,*T['back']); x=2*e(t,*SH['hook']); p=np.array((-7+x,-59,67))*(1-g)+np.array((1.+x,-24,29))*g; q=np.array((.6,-.6,1.))*(1-g)+np.array((7.7,5.2,2.2))*g; shoot(tuple(p),tuple(q),60,tuple(np.array((0,0,2))*(1-g)+np.array((7.4,7.4,4))*g),.6,-3); return [cam_()],[C]
    return f
def s_walls():
    "right up to one wall: bright on the router's side, dim behind it"
    dim(); L,C,W,TV,K=house(); R=router(); R.location=CORNER; TV.location.z=-60
    def f(t):
        u=e(t,*SH['walls']); C.default_value=4.2*t; shoot((-6.5+2.*u,-17.5+1.5*u,20.5),(-6.4+1.*u,3.,.8),60,(-7,0,1.),.40,-4); return [cam_()],[C]
    return f
def s_move():
    "the router moves, a rest, the light runs out to the bed, then the number on the bed climbs"
    dim(); L,C,W,TV,K=house(); shelf(); R=router(); P,V=small(7.4,7.4,FZ+2.,-.1); A=area('warm',(9.5,14.,6.5),(6.6,8.6,1.5),4.,0.,(1.,.50,.20)); A.visible_glossy=False; A=A.data
    def f(t):
        u=e(t,*T['up']); C.default_value=4.2*t; R.location=CORNER+(MID-CORNER)*u+np.array((0,0,9.*math.sin(math.pi*u))); R.rotation_euler=(0,0,-.25*math.sin(math.pi*u)); K.default_value=1-e(t,T['up'][0],T['up'][0]+.5)
        a,b=T['front']; L.default_value=max(0,min(1,(t-a)/(b-a)))*32.; A.energy=1100*e(t,b-.75,b); c,d=T['climb']; V.default_value=round(8+53*e(t,c,d)); g=e(t,*T['glide']); x=e(t,*SH['move'])
        p=np.array((-5+2*x,-59,67))*(1-g)+np.array((3.+2*x,-36,42))*g; q=np.array((.6,-.6,1.))*(1-g)+np.array((4.4,5.8,1.6))*g; shoot(tuple(p),tuple(q),60,tuple(np.array((0,0,2))*(1-g)+np.array((7,7,4))*g),.6,-3); return [cam_(),R],[C,L,K,V,A]
    return f
def s_test():
    "one phone beside the router, the other on the bed people know from the first shot"
    scene(); light(k=1.3); Vs=[]
    R1,V1=dialphone('t0'); H=empty('t'); R1.parent=H; R1.location=(0,0,rf.L_/2); R1.rotation_euler=(math.radians(90),0,0); H.scale=(.92,)*3; H.location=(-4.4,0,0); H.rotation_euler=(math.radians(-14),0,math.radians(-3)); st=rbox('st',3.4,2.2,3.2,.3,pb.M['wood'],.12); st.location=(-4.4,2.6,0)
    b=bed(4.7,2.2,math.radians(-4),0.); b.scale=(1.22,1.,1.); P,V2=small(4.6,.2,1.92,math.radians(3),.70,.24)
    r=router(); r.location=(-4.4,-6.6,0); r.scale=(1.05,)*3; r.rotation_euler=(0,0,.12); Vs=[V1,V2]
    def f(t):
        Vs[0].default_value=round(94*e(t,*T['d1'])); Vs[1].default_value=round(8*e(t,*T['d2'])); shoot((-3+2.6*e(t,*SH['test']),-54,25),(0,-.6,6.),60,(0,-1,7),.42,-2); return [cam_()],Vs
    return f
def s_plan():
    scene(); light(k=1.2); r=router(); r.location=(-3.6,1.5,0); r.scale=(1.9,)*3; r.rotation_euler=(0,0,.25); H=empty('t'); P,V=dialphone('p'); P.parent=H; P.location=(0,0,rf.L_/2); P.rotation_euler=(math.radians(90),0,0); H.location=(4.6,-1.6,0); H.rotation_euler=(math.radians(-14),0,.1); st=rbox('st',3.6,2.2,3.2,.3,pb.M['wood'],.12); st.location=(4.6,1.1,0)
    def f(t): V.default_value=round(11*e(t,*T['d3'])); shoot((-3+2.6*e(t,*SH['plan']),-54,23),(.2,-.6,6.),60,(0,-1,6),.42,-2); return [cam_()],[V]
    return f
def s_send():
    scene(); light(k=1.2); V=tv(0,0); V.scale=(1.55,)*3; L,Q=tvpic(V); V.location=(0,0,0); r=router(); r.scale=(1.35,)*3
    def f(t):
        u=e(t,*T['peek']); d=e(t,T['peek'][1]+.1,T['peek'][1]+.4); L.default_value=d; Q.rotation_euler=(math.pi/2,-5.2*t*-1,0); Q.scale=(max(.001,1-d),)*3; r.location=(8.2*u-1.5*(1-u),4.4-6.4*e(t,T['peek'][0]+.4,T['peek'][1]),3.6*abs(math.sin(math.pi*u*2))*(1-.4*u)); r.rotation_euler=(0,0,-.3*u); shoot((2-3*e(t,*SH['send']),-60,24),(1.6,0,4.6),60,(0,0,6),.5,3); return [cam_(),r,Q],[L]
    return f
pb.UP.update({k:.08 for k in SH}); pb.SH=SH; pb.T=T; rf.SH=SH; rf.T=T
for n_ in SH: setattr(pb,'s_'+n_,globals()['s_'+n_])
if __name__=='__main__':
    pb.clock_from(os.path.splitext(os.path.abspath(__file__))[0]+'.clock.json'); a=sys.argv[1:]; base=os.environ.get('BL_OUT','/tmp/w8')
    if a[0]=='still': shutil.rmtree(f'{base}/still',ignore_errors=True); run([round(float(x)*FPS) for x in a[1].split(',')],f'{base}/still',int(a[2]),int(a[3]))
    else: p,n=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); run(range(int(a[1])+p,int(a[2]),n),f'{base}/fr_wifispot',int(os.environ.get('BL_PCT','100')),int(a[3]))
