"""Game controller, toy car, stick modules."""
import sys; ARG_=sys.argv; sys.argv=[ARG_[0]]
from desk import *; from sdf import _smin
sm=lambda n,c,r=.42,coat=.25,**k: nbump(mat(n,c,r,coat=coat,coat_r=.25,**k),90,.06,.003)
SHELL=sm('shell',(.86,.83,.77),.40); GRIP=nbump(mat('grip',(.030,.034,.044),.62,sheen=.2),110,.35,.006); DARK=sm('dk_',(.028,.031,.040),.38,.3); OR=sm('or_',(1.,.17,.012),.38,.4); STEEL=mat('steel_',(.72,.72,.74),.24,1.); BRASS=mat('brass_',(.95,.62,.25),.24,1.); COPR=mat('copr',(.95,.45,.20),.22,1.)
PCB=nbump(mat('pcb_',(.012,.10,.12),.35,coat=.5,coat_r=.2),60,.05,.002); CHIP=mat('chip_',(.02,.021,.025),.45,coat=.2); TINM=mat('tin_',(.80,.80,.78),.32,1.)
def rr(cx,cy,hw,hh,r,k=14): return [(cx+sx*(hw-r)+r*math.cos(math.radians(a0+90*i/k)),cy+sy*(hh-r)+r*math.sin(math.radians(a0+90*i/k))) for sx,sy,a0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)) for i in range(k+1)]
def plate(name,outer,holes,z,ext,bev,m):
    q=bpy.data.curves.new(name,'CURVE'); q.dimensions='2D'; q.fill_mode='BOTH'; q.extrude=ext; q.bevel_depth=bev; q.bevel_resolution=5
    for P_ in [outer]+holes: sp=q.splines.new('POLY'); sp.points.add(len(P_)-1); sp.points.foreach_set('co',[v for x,y in P_ for v in(x,y,0,1)]); sp.use_cyclic_u=True
    q.materials.append(m); o=link(bpy.data.objects.new(name,q)); o.location.z=z; return o
SX,SY=.80,-.34; LX,LY_=-.80,-.34       # both sticks low and even, a layout of our own
body0=U(.60,rbox((0,.08,.56),(1.95,1.12,.37),.36),cap((1.72,-.05,.43),(2.10,-1.62,.30),.52,.44),cap((-1.72,-.05,.43),(-2.10,-1.62,.30),.52,.44))
cyl=lambda x,y,r:(lambda p:np.hypot(p[:,0]-x,p[:,1]-y)-r)
SPLIT=.52
def stick(par,loc):
    r=empty('stick'); r.parent=par; r.location=loc
    lathe('stp',[(0,0),(.13,0),(.13,.42),(.20,.50),(.20,.52),(0,.52)],seg=64,m=DARK).parent=r
    lathe('stc',[(0,.60),(.20,.605),(.27,.64),(.33,.655),(.375,.635),(.385,.58),(.36,.52),(.20,.48),(0,.48)],seg=96,m=GRIP,sharp=60).parent=r
    lathe('stb',[(.13,.10),(.30,.02),(.37,-.10),(.37,-.16),(.13,-.16)],seg=96,m=DARK,sharp=60).parent=r
    lathe('str_',[(.372,.60),(.392,.585),(.392,.56),(.372,.545)],seg=96,m=OR,sharp=60).parent=r
    return r
def controller():
    R=empty('pad'); T=empty('padtop'); T.parent=R; hol=[cyl(SX,SY,.44),cyl(LX,LY_,.44)]
    inner=lambda p: body0(p)+.075
    rim=lambda d,z: -_smin(-d,-z,.05)          # the seam's edge is rounded a little: a knife edge comes out of the grid as small teeth
    HZ=.935                                                       # a level round seat for each stick, so its collar never dips under the curved shell
    seat=lambda x,y:(lambda p:np.maximum(np.hypot(p[:,0]-x,p[:,1]-y)-.57,np.maximum(p[:,2]-HZ,.62-p[:,2])))
    over=lambda x,y:(lambda p:np.maximum(np.hypot(p[:,0]-x,p[:,1]-y)-.57,HZ-p[:,2]))
    skin_=sub(.07,U(.07,body0,seat(SX,SY),seat(LX,LY_)),over(SX,SY),over(LX,LY_))
    top=lambda p: np.maximum.reduce([rim(np.maximum(skin_(p),-inner(p)),SPLIT-p[:,2])]+[-h(p) for h in hol])
    bot=lambda p: rim(np.maximum(body0(p),-inner(p)),p[:,2]-SPLIT+.018)
    sculpt('ptop',top,(-2.95,-2.4,.45),(2.95,1.4,1.4),.011,SHELL,T); sculpt('pbot',bot,(-2.95,-2.4,-.3),(2.95,1.4,.56),.012,DARK,R)
    zt=lambda x,y:float(max(z for z in np.linspace(.5,1.2,141) if body0(np.array([[x,y,z]]))[0]<0))
    for x,y in((SX,SY),(LX,LY_)): o=lathe('rim',[(.42,.0),(.44,.03),(.485,.025),(.50,-.03),(.42,-.03)],seg=128,m=DARK,sharp=50); o.location=(x,y,HZ-.008); o.parent=T
    dz=zt(-1.33,.41); d=sculpt('dpad',lambda p:_o(.03,p),(-.4,-.4,-.1),(.4,.4,.2),.012,DARK,T); d.location=(-1.33,.41,dz+.02); d.scale=(.84,.84,1)
    for i,(dx,dy) in enumerate(((0,.30),(.30,0),(0,-.30),(-.30,0))):
        x,y=1.50+dx,.40+dy; o=lathe('fb',[(0,.085),(.115,.082),(.145,.06),(.150,0),(.150,-.1),(0,-.1)],seg=64,m=OR if i==1 else DARK,sharp=60); o.location=(x,y,zt(x,y)); o.parent=T
    for x in(-.34,.34): o=lib.rbox('mb',.20,.09,.05,.045,DARK,.012); o.location=(x,.52,zt(x,.52)-.015); o.parent=T
    o=lathe('led',[(0,.02),(.05,.018),(.06,0)],seg=40,m=emis('ledm',(1.,.40,.08),6.)); o.location=(0,.52,zt(0,.52)); o.parent=T
    for q in(-1,1): sculpt('sh',U(.05,rbox((q*1.42,1.12,.64),(.52,.17,.20),.14)),(q*1.42-.7,.8,.3),(q*1.42+.7,1.45,1.),.018,DARK,T)
    # inside
    I=empty('padin'); I.parent=R; pl=plate('pcbp',rr(0,.02,1.85,.92,.22),[],.42,.03,.008,PCB); pl.parent=I
    for x,y in((SX,SY),(LX,LY_)): module(I,(x,y,.46))
    for x,y,w_,h_ in((0,.28,.24,.24),(.42,.45,.12,.08),(-.45,.42,.14,.10),(-.12,-.14,.10,.16),(.22,-.18,.12,.07)): o=lib.rbox('ch',w_*2,h_*2,.09,.02,CHIP,.008); o.location=(x,y,.46); o.parent=I
    g=np.random.default_rng(4)
    for i in range(34):
        x,y=g.uniform(-1.7,1.7),g.uniform(-.75,.8)
        if min(abs(x-SX),abs(x-LX))<.46 and abs(y-SY)<.46 or abs(x)<.32: continue
        o=lib.rbox('sm',.09,.045,.04,.01,(TINM,BRASS,CHIP)[i%3],.006); o.location=(x,y,.46); o.rotation_euler=(0,0,(i%2)*math.pi/2); o.parent=I
    for i in range(4): a=i*math.pi/2; o=lathe('dm',[(0,.05),(.08,.05),(.11,0),(0,0)],seg=40,m=TINM); o.location=(1.62+.27*math.cos(a),.48+.27*math.sin(a),.46); o.parent=I
    S=[stick(R,(x,y,.62)) for x,y in((SX,SY),(LX,LY_))]
    return R,T,I,S
def _o(k,p): a=rbox((0,0,.0),(.36,.125,.10),.035)(p); b=rbox((0,0,.0),(.125,.36,.10),.035)(p); return np.minimum(a,b)
def module(par,loc):
    "a small metal box with a green side can: the part under the stick"
    r=empty('mod'); r.parent=par; r.location=loc
    o=lib.rbox('mbx',.62,.62,.26,.05,TINM,.015); o.parent=r; o=lathe('mh',[(.24,.262),(.30,.275),(.32,.262)],seg=80,m=STEEL); o.parent=r
    for a in(0,1): o=lib.rbox('mcan',.30,.16,.24,.03,sm('can%d'%a,(.02,.30,.20),.45),.012); o.parent=r; o.location=((0,-.38,.0) if a==0 else (.38,0,0)); o.rotation_euler=(0,0,a*math.pi/2)
def car(col,name='car'):
    R=empty(name); m=sm(name+'b',col,.30,.7); gl=mat(name+'g',(.02,.03,.05),.05,coat=1.)
    f=U(.16,rbox((0,0,.40),(1.02,.48,.20),.17),rbox((-.10,0,.70),(.50,.38,.24),.20)); wh=[(x,q*.50,.26) for x in(-.60,.62) for q in(-1,1)]
    g=lambda p: np.maximum.reduce([f(p)]+[-(np.maximum(np.hypot(p[:,0]-x,p[:,2]-.26)-.315,np.abs(p[:,1]-y)-.20)) for x,y,z in wh])
    sculpt(name+'s',g,(-1.2,-.62,.1),(1.2,.62,1.1),.016,m,R)
    sculpt(name+'w',lambda p:np.maximum.reduce([f(p)-.007,.665-p[:,2],p[:,2]-.84,-np.maximum(np.abs(np.abs(p[:,0]+.10)-.12)-.035,.2-np.abs(p[:,1]))]),(-.8,-.6,.6),(.7,.6,1.),.012,gl,R)
    W_=[]
    for x,y,z in wh:
        w_=empty('wh'); w_.parent=R; w_.location=(x,y,z); W_.append(w_); sg=np.sign(y)
        o=lathe('ty',[(.13,-.10),(.235,-.10),(.262,-.07),(.262,.07),(.235,.10),(.13,.10)],seg=80,m=GRIP,sharp=60); o.parent=w_; o.rotation_euler=(math.pi/2,0,0); o=lathe('hb',[(0,.09),(.05,.10),(.12,.075),(.14,.085),(.15,.06),(.15,-.09),(0,-.09)],seg=60,m=WM,sharp=50); o.parent=w_; o.rotation_euler=(-sg*math.pi/2,0,0)
        for a in range(5): b=lathe('hd',[(0,.02),(.018,.018),(.02,0)],seg=16,m=KM); b.parent=w_; b.location=(.085*math.cos(a*1.2566),sg*.088,.085*math.sin(a*1.2566)); b.rotation_euler=(-sg*math.pi/2,0,0)
    for q in(-1,1): o=sculpt('hl',ell((1.01,q*.30,.44),(.05,.10,.075)),(.9,q*.30-.15,.3),(1.1,q*.30+.15,.55),.010,mat('hlm',(1,.95,.85),.2,coat=1.,emit=.6,ecol=(1.,.85,.6)),R)
    for y in(-.12,.12): o=lib.rbox('stp_',.42,.09,.012,.01,WM,.003); o.parent=R; o.location=(.72,y,.592); o.rotation_euler=(0,math.radians(5),0)
    return R,W_
# ---- the part under the stick, seen from the side with its cover off. the axle points at us (along y)
def pivot(kind):
    "stick, axle and either a rubbing arm (rub) or a magnet (mag)"
    A=empty('arm'); lathe('post',[(0,.0),(.30,0),(.30,3.3),(.55,3.7),(0,3.7)],seg=96,m=DARK).parent=A
    lathe('cap_',[(0,4.35),(1.0,4.38),(1.45,4.58),(1.75,4.66),(1.98,4.54),(2.02,4.25),(1.90,3.95),(1.1,3.7),(0,3.7)],seg=160,m=GRIP,sharp=60).parent=A; lathe('capr',[(1.96,4.40),(2.06,4.32),(2.06,4.18),(1.96,4.08)],seg=160,m=OR,sharp=60).parent=A
    o=lathe('hub',[(0,.62),(.55,.62),(.70,.50),(.70,-.5),(0,-.5)],seg=128,m=WM if 0 else sm('hub_',(.86,.83,.77),.4),sharp=50); o.rotation_euler=(math.pi/2,0,0); o.location=(0,-.62,0); o.parent=A
    o=lathe('axs',[(0,.70),(.18,.70),(.24,.62),(.24,.4),(0,.4)],seg=64,m=STEEL); o.rotation_euler=(math.pi/2,0,0); o.location=(0,-.62,0); o.parent=A
    if kind=='rub':
        for q in(-1,1):
            P_=[(q*.16*(1-.25*u),-1.02+.38*math.sin(u*2.2)*u**1.0,-.55-1.95*u) for u in np.linspace(0,1,30)]; P_[-1]=(q*.12,-.66,-2.50); t=tube('fin',P_,.075,COPR,seg=12); t.parent=A
        o=lib.rbox('clip',.62,.30,.34,.06,COPR,.03); o.parent=A; o.location=(0,-.98,-.86)
        o=sculpt('tip',U(.05,ell((0,-.60,-2.50),(.26,.13,.13))),(-.35,-.8,-2.7),(.35,-.4,-2.3),.018,COPR,A)
    else:
        # a white holder that ends in a cup, gripping one nickel-plated disc magnet
        o=lib.rbox('hold',.54,.56,1.20,.14,bpy.data.materials['hub_'],.06); o.parent=A; o.location=(0,-.62,-1.62)
        o=lathe('cup',[(0,.34),(.44,.34),(.66,.20),(.70,.10),(.70,-.12),(.655,-.15),(.655,.0),(0,.0)],seg=160,m=bpy.data.materials['hub_'],sharp=40); o.parent=A; o.location=(0,-.62,-1.86)
        o=lathe('cupr',[(.704,.06),(.722,.04),(.722,-.03),(.704,-.05)],seg=160,m=OR,sharp=60); o.parent=A; o.location=(0,-.62,-1.86)
        NI=nbump(mat('nickel',(.80,.79,.77),.13,1.),90,.03,.002); o=lathe('mg',[(0,.0),(.645,.0),(.645,-.49),(.625,-.535),(.58,-.555),(0,-.555)],seg=200,m=NI,sharp=30); o.parent=A; o.location=(0,-.62,-1.88)
    return A
def strip(wear=1.):
    "the dark strip the arm rubs on, on its own tan board; the middle is rubbed bare"
    B=empty('strip'); m=nbump(mat('brd',(.62,.36,.16),.55,coat=.2),40,.10,.006); p=plate('bd',rr(0,-1.2,2.9,2.15,.35),[],0,.10,.03,m); p.rotation_euler=(math.pi/2,0,0); p.location=(0,.0,0); p.parent=B
    def arc(r0,r1,a0,a1,n=90): A_=[math.radians(a0+(a1-a0)*i/n) for i in range(n+1)]; return [(r0*math.sin(a),-r0*math.cos(a)) for a in A_]+[(r1*math.sin(a),-r1*math.cos(a)) for a in A_[::-1]]
    c=mat('carbn',(.018,.018,.022),.50,coat=.25,coat_r=.3); k=N(c); P=k.n('ShaderNodeSeparateXYZ',{0:k.n('ShaderNodeTexCoord').outputs['Object']}); wv=k.n('ShaderNodeValue'); wv.name='wear'; wv.outputs[0].default_value=wear
    x=P.outputs[0]; y=k.math('ADD',P.outputs[1],2.50); ns=k.n('ShaderNodeTexNoise',{'Vector':k.n('ShaderNodeMapping',{'Vector':k.n('ShaderNodeTexCoord').outputs['Object'],'Scale':(2.,26.,1.)}).outputs[0],'Scale':2.2,'Detail':4.}).outputs[0]
    d=k.math('ADD',k.math('POWER',k.math('ABSOLUTE',k.math('DIVIDE',x,.80)),2.),k.math('POWER',k.math('ABSOLUTE',k.math('DIVIDE',y,.20)),2.)); f=k.math('MULTIPLY',k.n('ShaderNodeMapRange',{0:k.math('ADD',d,k.math('MULTIPLY',k.math('SUBTRACT',ns,.5),1.5)),1:.35,2:1.05,3:1.,4:0.},interpolation_type='SMOOTHSTEP').outputs[0],wv.outputs[0])
    k.l(k.n('ShaderNodeMix',{0:f,6:(.018,.018,.022,1),7:(.80,.50,.24,1)},data_type='RGBA').outputs[2],k.b.inputs['Base Color'])
    q=plate('cb',arc(2.12,2.88,-52,52),[],0,.035,.012,c); q.rotation_euler=(math.pi/2,0,0); q.location=(0,-.16,0); q.parent=B
    for a in(-58,58): r_=2.5; o=lathe('pad_',[(0,.05),(.24,.05),(.29,.02),(.29,0)],seg=64,m=BRASS); o.rotation_euler=(math.pi/2,0,0); o.location=(r_*math.sin(math.radians(a)),-.13,-r_*math.cos(math.radians(a))); o.parent=B
    return B
def housing():
    n0=set(s.collection.objects); 
    p=plate('hs',rr(0,-.8,3.5,3.0,.5),[],0,.5,.05,DARK); p.rotation_euler=(math.pi/2,0,0); p.location=(0,1.0,0)
    for q in(-1,1): rb('hw',(q*3.25,-.2,-1.35),(.22,1.1,2.35),TINM,.06)
    rb('hb_',(0,-.2,-3.72),(3.5,1.15,.12),TINM,.05)
def sensorchip():
    "a small real-looking sensor chip soldered to its board, gold pads and all"
    GOLD=mat('goldp',(.95,.66,.26),.24,1.); SOLD=mat('sold',(.78,.79,.81),.22,1.); EPX=nbump(mat('epoxy',(.030,.030,.034),.34,coat=.2),60,.22,.004); ETCH=mat('etch',(.30,.30,.31),.7)
    rb('sp',(0,-.62,-3.46),(2.1,.92,.10),PCB,.03)
    o=sculpt('sc_',lambda p:np.maximum(rbox((0,-.62,-3.03),(.62,.44,.20),.03)(p),np.maximum(np.abs(p[:,0])+.10*np.abs(p[:,2]+3.03)-.60,-(np.hypot(p[:,0]+.44,p[:,1]+.90)-.07)*(p[:,2]>-2.87)-(p[:,2]<=-2.87)*9)),(-.75,-1.2,-3.3),(.75,0,-2.75),.012,EPX)
    for i in range(5):
        x=-.44+.22*i
        for q in(-1,1):
            P_=[(x,-.62+q*(.40+u),z) for u,z in((0,-3.03),(.10,-3.03),(.16,-3.06),(.19,-3.14),(.21,-3.26),(.25,-3.325),(.36,-3.335))]; tube('sl',[tuple(v) for v in P_],.038,SOLD,seg=12)
            o=lib.rbox('pdg',.15,.26,.014,.01,GOLD,.004); o.location=(x,-.62+q*.72,-3.36); o=sculpt('sj',ell((0,0,0),(.085,.13,.05)),(-.12,-.16,-.07),(.12,.16,.07),.014,SOLD); o.location=(x,-.62+q*.75,-3.345)
    for x,w_ in((-1.25,.34),(-1.72,.26),(1.22,.34),(1.70,.26)):
        o=lib.rbox('cc',w_*.6,.22,.17,.03,mat('cer',(.42,.27,.15),.5) if abs(x)<1.5 else CHIP,.02); o.location=(x,-.82,-3.36)
        for q in(-1,1): o=lib.rbox('cc2',w_*.22,.225,.175,.03,SOLD,.02); o.location=(x+q*w_*.38,-.82,-3.36)
    # the field in the gap: a soft light that never touches either part
    m=bpy.data.materials.new('field'); m.use_nodes=True; k=N(m); T=k.t; o_=T.nodes['Material Output']; T.nodes.remove(T.nodes['Principled BSDF']); P=k.n('ShaderNodeSeparateXYZ',{0:k.n('ShaderNodeTexCoord').outputs['Object']}); x=P.outputs[0]; y=P.outputs[1]
    v=k.math('SUBTRACT',k.math('POWER',2.718,k.math('MULTIPLY',-4.2,k.math('ADD',k.math('POWER',k.math('ABSOLUTE',k.math('DIVIDE',x,1.0)),2.),k.math('POWER',k.math('ABSOLUTE',k.math('DIVIDE',y,.42)),2.)))),.015); w=k.n('ShaderNodeValue'); w.name='amt'; w.outputs[0].default_value=1.
    k.l(k.n('ShaderNodeAddShader',{0:k.n('ShaderNodeBsdfTransparent').outputs[0],1:k.n('ShaderNodeEmission',{'Color':(1.,.50,.16,1),'Strength':k.math('MULTIPLY',k.math('MAXIMUM',v,0.),k.math('MULTIPLY',w.outputs[0],.85))}).outputs[0]}).outputs[0],o_.inputs[0])
    f=mesh('field',[(-1.,-.42,0),(1.,-.42,0),(1.,.42,0),(-1.,.42,0)],[(0,1,2,3)],[m]); f.rotation_euler=(math.pi/2,0,0); f.location=(0,-.62,-2.63)
    l=bpy.data.lights.new('fieldl','POINT'); l.energy=0; l.color=(1.,.55,.22); l.shadow_soft_size=.12; L=link(bpy.data.objects.new('fieldl',l)); L.location=(0,-.75,-2.63)
