"""Is the air purifier big enough for the room?  python3 pur.py still <t,..> <pct> [spp] | anim <a> <b> <spp> <part> <parts>"""
import sys,os,time,shutil; ARGV=sys.argv; sys.argv=[ARGV[0]]; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'techlook'))
from pad_parts import *
from soft import woven,cushion,loop
FPS=24; DUR=29.0; N_=round(DUR*FPS); e=lambda t,a,b: float(smooth_np((t-a)/(b-a))); mix=lambda a,b,k: np.array(a,float)*(1-k)+np.array(b,float)*k
def names(): return set(s.collection.objects)
n0=names()
m_=nbump(mat('swd',TEAL,.42,coat=.25,coat_r=.3),60,.08,.005); th=np.linspace(0,math.pi/2,24); pf=[(-70.,0.)]+[(16+12*math.sin(q),12*(1-math.cos(q))) for q in th]+[(28.,80.)]; SW=mesh('sw_',[(x,y,z) for y,z in pf for x in(-90,90)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pf)-1)],[m_])
lamp((0,-3,1),k=.90); area('wallglow',(6,11,10),(3,26,9),5,420,(1,.62,.32))
def show(E,on): [setattr(o,'hide_render',not on) for o in E.children_recursive]
def group(name):
    "everything made between group(name) and .done() hangs on one empty"
    E=empty(name); q=names()
    def done(): [setattr(o,'parent',E) for o in names()-q-{E} if o.parent is None]; return E
    return done
def far(tgt,az,el,wide,foc=None,fs=.9,dist=55.):
    "a long lens from far away: near and far things keep their size; wide = how much of the desk fits across"
    a_,b_=math.radians(az),math.radians(el); T_=np.array(tgt,float); shoot(T_+dist*np.array((math.sin(a_)*math.cos(b_),-math.cos(a_)*math.cos(b_),math.sin(b_))),T_,20.25*dist/wide,foc or tuple(tgt),fs)
def hop(t,a,b,n,h=.22): u=min(max((t-a)/(b-a),0),1)*n; i=min(int(u),n-1); v=u-i; w=v*v*(3-2*v); return (i+w)/n, h*4*v*(1-v)
INK=mat('ink',(.03,.04,.05),.6); CRM=sm('crm',(.90,.84,.72),.42,.25); FT_=bpy.data.fonts.load(f'{HERE}/../../cover/InterDisplay-Bold.otf'); GAP=mat('gap',(.004,.004,.005),.9); BLK=mat('blk',(.012,.013,.016),.10,coat=1.,coat_r=.03)
def fine(m,lo,hi,sc=3.):
    "a blasted metal or moulded surface: a grain too small to count and a shine that is not the same everywhere"
    k=N(m); co=k.n('ShaderNodeTexCoord').outputs['Object']; k.l(k.ramp(k.n('ShaderNodeTexNoise',{'Vector':co,'Scale':sc,'Detail':5.}).outputs[0],[(.3,(lo,)*3),(.7,(hi,)*3)]),k.b.inputs['Roughness']); return nbump(m,260,.08,.0012)
def word(t,size,m,loc,rx=0,al='CENTER',ex=.0015):
    q=bpy.data.curves.new('wd','FONT'); q.body=t; q.font=FT_; q.size=size; q.align_x=al; q.align_y='CENTER'; q.extrude=ex; q.materials.append(m); o=link(bpy.data.objects.new('wd',q)); o.location=loc; o.rotation_euler=(rx,0,0); return o
def put(o,x,y,z,p=None):
    o.location=(x,y,z)
    if p: o.parent=p
    return o
def glow(n,c,st): m=emis(n,c,st); return m,m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
SHOTS=(0,5.3,9.5,15.7,21.1,25.4,29.0)
SLT=mat('slt',(.035,.05,.06),.42,coat=.3); ORG=mat('org',(1.,.17,.012),.42,coat=.3,emit=.12,ecol=(1.,.17,.012)); GLD=mat('gld',(.95,.62,.22),.25,1.); SK=mat('sk',(.88,.84,.76),.6); WL=nbump(mat('wl',(.74,.66,.53),.85),40,.10,.006)
def grain(name,a,b,sc=(1.2,9.,9.)):
    "wood: long soft streaks, two close tones"
    m=mat(name,a,.45,coat=.22,coat_r=.3); k=N(m); co=k.n('ShaderNodeTexCoord').outputs['Object']; mp=k.n('ShaderNodeMapping',{'Vector':co}); mp.inputs['Scale'].default_value=sc; t=k.n('ShaderNodeTexNoise',{'Vector':mp.outputs[0],'Scale':1.6,'Detail':6.}).outputs[0]
    k.l(k.ramp(t,[(.30,a),(.72,b)]),k.b.inputs['Base Color']); return m
FLR=[grain(f'flr{i}',tuple(c*q for c in (.36,.20,.10)),tuple(c*q for c in (.52,.32,.17)),(9.,.9,9.)) for i,q in enumerate((.88,1.,1.12))]
def bx(w_,d,h,r,m,loc,b=.02): o=lib.rbox('b',w_,d,h,r,m,b); o.location=loc; return o
def soft_(c,h,r,p,m,res=.045): c=np.array(c,float); q=np.array(h,float)+.2; return sculpt('so',cushion(c,h,r,p),tuple(c-q),tuple(c+q),res,m,None)
FB=woven('cl',(.10,.32,.34),(.04,.15,.17)); PL=woven('pl',(.95,.24,.05),(.55,.10,.02)); RG=woven('rgm',(.80,.72,.58),(.56,.47,.35),7.); LIN=woven('lin',(.86,.80,.70),(.66,.58,.47),10.)
# ---- the purifier (invented): a round body, slots all round, a ring of light on top
RINGS=[]
def purifier(sc):
    d=group('pu'); lathe('pb',[(0,0),(.62,0),(.70,.1),(.70,1.75),(.60,1.9),(.44,1.9),(.40,1.80),(0,1.80)],m=CRM,seg=128)
    for i in range(40): a=i/40*2*math.pi; o=bx(.035,.05,.85,.01,SLT,(.70*math.cos(a),.70*math.sin(a),.25),0); o.rotation_euler=(0,0,a+math.pi/2)
    lathe('ri',[(0,1.81),(.40,1.81),(.40,1.83),(0,1.83)],m=GAP,seg=64); m,st=glow('rg%d'%len(RINGS),(1,.17,.012),2.); RINGS.append(st); lathe('rg',[(.45,1.9),(.55,1.9),(.55,1.93),(.45,1.93)],m=m,seg=96)
    for i in range(9): bx(.022,.74,.03,.005,SLT,(-.32+i*.08,0,1.82),0)
    E=d(); E.scale=(sc,)*3; return E
# ---- the air of a room: haze that sunlight shows, thinner where the purifier has been
def haze(W,D,H):
    vm=bpy.data.materials.new('haze'); vm.use_nodes=True; nt=vm.node_tree; [nt.nodes.remove(q) for q in list(nt.nodes)]; new,L=nt.nodes.new,nt.links.new
    ou=new('ShaderNodeOutputMaterial'); vs=new('ShaderNodeVolumeScatter'); vs.inputs['Color'].default_value=(.93,.80,.62,1); vs.inputs['Anisotropy'].default_value=.35; L(vs.outputs[0],ou.inputs['Volume'])
    ge=new('ShaderNodeNewGeometry'); mv=new('ShaderNodeVectorMath'); L(ge.outputs['Position'],mv.inputs[0]); no=new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.8; no.inputs['Detail'].default_value=4.; L(mv.outputs[0],no.inputs['Vector'])
    ds=new('ShaderNodeVectorMath'); ds.operation='DISTANCE'; L(ge.outputs['Position'],ds.inputs[0])
    def M(op,a,b):
        q=new('ShaderNodeMath'); q.operation=op
        for i,v in enumerate((a,b)):
            if isinstance(v,(int,float)): q.inputs[i].default_value=v
            else: L(v,q.inputs[i])
        return q
    ed=M('ADD',ds.outputs['Value'],M('MULTIPLY',M('SUBTRACT',no.outputs[0],.5).outputs[0],1.6).outputs[0]); mr=new('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; L(ed.outputs[0],mr.inputs['Value'])
    g=M('MULTIPLY',mr.outputs[0],.2); L(M('MULTIPLY',g.outputs[0],M('ADD',.35,M('MULTIPLY',no.outputs[0],1.3).outputs[0]).outputs[0]).outputs[0],vs.inputs['Density'])
    o=bx(W,D,H,.01,vm,(0,0,.36),.0)
    def set_(den,pc,r,t):
        g.inputs[1].default_value=den; ds.inputs[1].default_value=pc; mr.inputs['From Min'].default_value=r-.45; mr.inputs['From Max'].default_value=r+.75; mv.inputs[1].default_value=(.10*t,.05*t,-.06*t); o.hide_render=den<.002
    return set_
class Motes:
    "specks that drift in the sun and are drawn into the purifier one by one, nearest first"
    ico=np.array([(0,0,1),(1,0,0),(0,1,0),(-1,0,0),(0,-1,0),(0,0,-1)],float); fi=[(0,1,2),(0,2,3),(0,3,4),(0,4,1),(5,2,1),(5,3,2),(5,4,3),(5,1,4)]
    def __init__(k,n,W,D,H,seed=4):
        g=np.random.default_rng(seed); k.n=n; k.B=np.array((W/2-.15,D/2-.15,H/2-.2)); k.p=g.uniform(-1,1,(n,3))*k.B; k.r=g.uniform(.011,.030,n); k.ph=g.uniform(0,6.3,(n,3)); k.v=g.normal(0,.07,(n,3))+np.array((.05,0,-.03)); k.w=g.uniform(0,1,n); k.H=H
        k.o=mesh('dust',np.zeros((n*6,3)).tolist(),[tuple(6*i+c for c in f) for i in range(n) for f in k.fi],[mat('du',(.62,.46,.30),.9)],smooth=False)
    def at(k,t,pc,gone):
        "gone 0..1: how much of the dust is out of the air"
        p=k.p+k.v*t+.10*np.sin(k.ph+t*np.array((.7,.5,.6))); p=(p+k.B)%(2*k.B)-k.B; p[:,2]+=.36+k.H/2; pc=np.array(pc); d=np.linalg.norm(p-pc,axis=1); rk=np.clip(.6*d/9+.4*k.w,0,1)*.80
        u=np.clip((gone*1.02-rk)/.2,0,1) if gone>0 else np.zeros(k.n); u=u*u*(3-2*u); a=2.4*u; q=p-pc; q=np.stack((q[:,0]*np.cos(a)-q[:,1]*np.sin(a),q[:,0]*np.sin(a)+q[:,1]*np.cos(a),q[:,2]),1); p=pc+q*(1-u)[:,None]; r=k.r*np.clip((1-u)*2.5,0,1); r[np.linalg.norm(p-pc,axis=1)<.35]=0
        k.o.data.vertices.foreach_set('co',(p[:,None,:]+r[:,None,None]*k.ico[None]).astype(np.float32).ravel()); k.o.data.update(); k.o.hide_render=gone>=1
# ---- the living room: window, clock, sofa, rug
def clock(x,y,z,r):
    d=group('ck'); a=lathe('cf',[(0,0),(r,0),(r,.10),(r*.93,.12),(r*.90,.06),(0,.06)],m=SK,seg=96); lathe('cr',[(r*.93,.121),(r*1.03,.10),(r*1.03,0),(r*.99,0)],m=SLT,seg=96)
    for i in range(12): q=i*math.pi/6; o=bx(.035 if i%3 else .06,.14 if i%3 else .20,.012,.004,INK,(r*.76*math.sin(q),r*.76*math.cos(q),.06),0); o.rotation_euler=(0,0,-q)
    h=[]
    for w_,l,zz,m in((.085,.50,.085,INK),(.055,.74,.105,ORG)): b=group('hd'); bx(w_,l*r,.016,.01,m,(0,l*r/2-.05,0),0); p=b(); p.location=(0,0,zz); h.append(p)
    put(lathe('cp',[(0,.13),(.05,.13),(.06,.08),(0,.08)],m=ORG,seg=32),0,0,0); E=d(); E.location=(x,y,z); E.rotation_euler=(math.pi/2,0,0)
    def set_(hours): h[0].rotation_euler=(0,0,-hours*math.pi/6); h[1].rotation_euler=(0,0,-hours*2*math.pi)
    return set_
def shell(W,D,H,win):
    "floor, back wall, right wall, left wall with a window, and a ceiling only the sun can see"
    y0,y1,z0,z1=win; bx(W+.3,D+.3,.3,.1,SK,(0,0,-.02),.05); n=round(W/1.03)
    for i in range(n):
        for j,(a,b) in enumerate(((-D/2+.06,(-.8,.9,.1)[i%3]),((-.8,.9,.1)[i%3],D/2-.05))): bx(W/n-.022,b-a-.02,.06,.012,FLR[(i*2+j)%3],(-W/2+W/n*(i+.5),(a+b)/2,.27),.006)
    bx(W+.3,.3,H,.05,WL,(0,D/2,.28),.03); bx(.3,D+.1,H,.05,WL,(W/2,0,.28),.03).visible_shadow=False; bx(W-.3,.10,.42,.03,SK,(0,D/2-.18,.33),.02)
    a,b=-D/2-.05,D/2+.05
    for ya,yb,za,zb in((a,y0,.28,H+.28),(y1,b,.28,H+.28),(y0,y1,.28,z0),(y0,y1,z1,H+.28)): bx(.3,yb-ya,zb-za,.01,WL,(-W/2,(ya+yb)/2,za),.0)
    for y in(y0,(y0+y1)/2,y1): bx(.34,.12,z1-z0,.02,SK,(-W/2+.03,y,z0),.01)
    for z in(z0-.06,(z0+z1)/2,z1-.06): bx(.36,y1-y0+.12,.12,.02,SK,(-W/2+.03,(y0+y1)/2,z),.01)
    bx(.7,y1-y0+.5,.12,.04,SK,(-W/2+.20,(y0+y1)/2,z0-.16),.02); c=bx(W+.4,D+.4,.2,.02,WL,(0,0,H+.32),.0); c.visible_camera=c.visible_diffuse=c.visible_glossy=False
d=group('living'); shell(9.3,5.2,8.4,(-1.35,1.25,4.1,7.3))
for c,h,r,p in(((2.0,1.05,.95),(1.85,.95,.38),.16,(0,0,0)),((1.15,.85,1.45),(.84,.85,.24),.16,(0,0,.10)),((2.85,.85,1.45),(.84,.85,.24),.16,(0,0,.10)),((2.0,1.85,1.75),(1.85,.34,1.05),.24,(0,.08,0)),((.02,1.05,1.15),(.30,1.0,.78),.24,(0,0,.04)),((3.98,1.05,1.15),(.30,1.0,.78),.24,(0,0,.04))): soft_(c,h,r,p,FB)
o=sculpt('pi',cushion((0,0,0),(.50,.17,.46),.15,(0,.12,0)),(-.75,-.45,-.7),(.75,.45,.7),.025,PL,None); PIW=o
for y in(.35,1.7):
    for x in(.3,3.7): put(lathe('lg',[(0,0),(.07,0),(.10,.34),(0,.34)],m=GLD,seg=32),x,y,.33)
bx(5.2,2.3,.07,.2,RG,(1.6,-.95,.33),.02); CK=clock(2.0,2.42,5.7,.95); LIV=d()
class Puff:
    "the dust that jumps out of a cushion when something lands on it: out fast, then it hangs in the sun"
    def __init__(k,n,c):
        g=np.random.default_rng(8); k.n=n; k.c=np.array(c); a=g.uniform(0,6.283,n); h=g.uniform(.05,1.,n); k.d=np.stack((np.cos(a)*(1.1-.5*h),np.sin(a)*.55*(1.1-.5*h)-.25,h*1.15),1)*g.uniform(.4,1.25,n)[:,None]**.7; k.r=g.uniform(.012,.040,n); k.ph=g.uniform(0,6.3,(n,3)); k.w=g.uniform(0,1,n)
        k.o=mesh('puff',np.zeros((n*6,3)).tolist(),[tuple(6*i+c_ for c_ in f) for i in range(n) for f in Motes.fi],[mat('pf',(.86,.70,.48),.9,emit=.10,ecol=(1.,.74,.42))],smooth=False)
    def at(k,t,pc,gone):
        u=max(0,t); p=k.c+k.d*2.5*(1-math.exp(-1.9*u))+np.array((-.10,-.03,.05))*u+.09*np.sin(k.ph+u*np.array((.9,.7,.8)))*min(1,u); p[:,1]=np.minimum(p[:,1],2.2); r=k.r*min(1,u*8)*(.62+.38*math.exp(-.5*u))
        v=np.clip((gone*1.02-k.w*.8)/.2,0,1); v=v*v*(3-2*v); pc=np.array(pc); p=p+(pc-p)*v[:,None]; r=r*np.clip((1-v)*2.5,0,1); k.o.data.vertices.foreach_set('co',(p[:,None,:]+r[:,None,None]*Motes.ico[None]).astype(np.float32).ravel()); k.o.data.update(); k.o.hide_render=t<=0 or gone>=1
d=group('livair'); PF=Puff(900,(1.1,.55,1.75)); HZ=haze(8.98,4.88,8.2); MO=Motes(900,8.98,4.88,8.2); LAIR=d()
# ---- a small bedroom with a door that shuts
d=group('bed'); shell(5.6,4.4,7.0,(-1.2,1.0,3.5,6.0))
bx(3.0,2.9,.40,.10,grain('hb',(.30,.16,.08),(.46,.27,.14)),(1.05,.55,.42),.04); bx(3.1,.22,2.2,.10,bpy.data.materials['hb'],(1.05,1.92,.33),.05); soft_((1.05,.5,1.10),(1.45,1.38,.34),.20,(0,0,.06),LIN); soft_((1.05,-.05,1.36),(1.52,.95,.20),.16,(0,0,.10),FB); soft_((1.05,1.25,1.62),(.85,.40,.22),.18,(0,0,.14),LIN)
BED=d(); d=group('bedair'); HZ2=haze(5.28,4.08,6.8); MO2=Motes(420,5.28,4.08,6.8,9); BAIR=d()
PS=purifier(.92); PB_=purifier(1.42)
# ---- the box in the shop
d=group('box'); CTN=nbump(mat('ctn',(.80,.72,.60),.7),70,.06,.004); bx(4.3,2.4,5.6,.10,CTN,(0,0,0),.05); bx(4.32,2.42,.95,.10,mat('band',(.02,.16,.17),.55),(0,0,0),.05)
word('Clean air rate',.36,INK,(0,-1.215,4.72),math.pi/2); word('CADR',.86,INK,(0,-1.215,3.86),math.pi/2); word('130',1.75,INK,(0,-1.215,2.35),math.pi/2); word('cubic feet a minute',.30,SK,(0,-1.225,.50),math.pi/2); BOX=d()
UL=bx(3.0,.04,.13,.05,ORG,(0,0,0),.02); 
for v in UL.data.vertices: v.co.x+=1.5
UL.location=(-1.5,-1.235,3.28)
# ---- a floor of 200 squares, one square foot each: 13 of the 20 rows are 130
d=group('tiles'); TW=.46; TO=mat('to',(1.,.20,.02),.45,coat=.25,emit=.10,ecol=(1.,.17,.012)); TILE=[]; bx(20*TW+.30,10*TW+.30,.16,.08,SK,(0,0,-.02),.04)
for i in range(20):
    for j in range(10): o=bx(TW-.035,TW-.035,.10,.03,FLR[(i*7+j*3)%3],((i-9.5)*TW,(j-4.5)*TW,.13),.012); TILE.append((o,i,j,o.active_material))
def sign(txt,sub,m,x,y,w_=3.1):
    b=group('sg'); bx(w_,.12,1.55,.10,CRM,(0,0,0),.03); word(txt,.86,m,(0,-.066,.98),math.pi/2); word(sub,.36,INK,(0,-.066,.34),math.pi/2); E=b(); E.location=(x,y,0); E.rotation_euler=(math.radians(-10),0,0); return E
SG1=sign('200','square feet',INK,0,0,3.7); SG2=sign('130','CADR to look for',ORG,0,0,3.7); TIL=d()
# ---- a dusty shelf, and a feather duster that somebody still has to use
d=group('shelf'); SHW=grain('shw',(.34,.19,.10),(.50,.30,.16),(.7,8.,8.)); bx(11,2.6,.34,.06,SHW,(0,0,2.2),.03); bx(60,.3,40,.02,nbump(mat('wl2',(.012,.15,.155),.8),40,.08,.006),(0,1.5,-4),.0)
for x,w_,h,m in((2.55,.42,2.5,FB),(3.02,.50,2.9,SK),(3.55,.44,2.3,ORG),(4.02,.48,2.7,SLT)): bx(w_-.03,1.7,h,.05,m if m is not FB else bpy.data.materials['band'],(x,.35,2.54),.03)
gR=np.random.default_rng(11); nf=22000; FX=np.stack((gR.uniform(-6.,2.4,nf),gR.uniform(-1.29,1.29,nf),np.full(nf,2.545)),1); FR_=gR.uniform(.006,.019,nf); FR_=FR_*(gR.uniform(0,1,nf)<np.clip((2.4-FX[:,0])/1.1,.12,1)*np.clip((FX[:,1]+1.29)/.75,.10,1))      # thinner towards the edges, where hands and sleeves pass
FO=mesh('fl',np.zeros((nf*6,3)).tolist(),[tuple(6*i+c for c in f) for i in range(nf) for f in Motes.fi],[mat('fluff',(.44,.40,.35),.95,sheen=.4)],smooth=False)
DST=group('duster'); 
tube('hn',[(0,0,1.1),(0,0,3.4)],.085,ORG,seg=20); lathe('hc',[(0,.95),(.13,.95),(.15,1.25),(.10,1.35),(0,1.35)],m=GLD,seg=48)
V=[];F=[]                                                                  # feathers: thin curved strips in a soft ball
for i in range(1500):
    a,z=gR.uniform(0,6.283),gR.uniform(-1,1); L=gR.uniform(.72,1.02); q=np.array((math.cos(a)*math.sqrt(1-z*z)*.78,math.sin(a)*math.sqrt(1-z*z)*.78,z*.98)); c0=np.array((0,0,.62+.40*z)); sd=np.cross(q,(0,0,1)); sd=sd/(np.linalg.norm(sd)+1e-6); k=len(V)
    for j in range(6): u=j/5; c=c0+q*L*u*np.array((1,1,.72))+np.array((0,0,-.22*u*u)); w_=.040*(1-u)**.6+.004; V+=[tuple(c-sd*w_),tuple(c+sd*w_)]
    F+=[(k+2*j,k+2*j+1,k+2*j+3,k+2*j+2) for j in range(5)]
mesh('fth',V,F,[mat('fea',(.10,.34,.36),.8,sheen=.6)]); DU_=DST(); MO3=Motes(260,6.,2.4,4.,21); SHF=d()
# ---- light: one sun for the desk, one that comes in through the window
SUN=bpy.data.objects['sun']; SD=SUN.data.copy(); SUN2=link(bpy.data.objects.new('sundesk',SD)); SUN2.rotation_mode='QUATERNION'; SUN2.rotation_quaternion=SUN.rotation_quaternion.copy(); SUNW=link(bpy.data.objects.new('sunwin',SUN.data.copy())); SUNW.rotation_mode='QUATERNION'; SUNW.data.color=(1.,.72,.42); SUNW.data.angle=.012; SUNW.data.energy=34
cd=bpy.data.collections.new('desk_only'); cd.objects.link(SW); SUN2.light_linking.receiver_collection=cd
cr=bpy.data.collections.new('not_desk'); [cr.objects.link(o) for o in s.collection.objects if o.type in('MESH','CURVE','FONT') and o is not SW]; SUNW.light_linking.receiver_collection=cr
FILL=area('fill',(3,-13,7),(0,0,3),7,900,(1,.88,.74)); FILL.light_linking.receiver_collection=cr
def sunwin(k): "k = hours since the start: the patch of sun creeps over the floor"; SUNW.data.energy=34+22*k; SUNW.rotation_quaternion=Vector((.74-.05*k,-.05+.10*k,-.66-.03*k)).to_track_quat('-Z','Y')
ALL=(LIV,LAIR,BED,BAIR,PS,PB_,BOX,TIL,SHF)
def frame(t):
    i=min(sum(t>=x-1e-6 for x in SHOTS)-1,len(SHOTS)-2); tl=t-SHOTS[i]; L=SHOTS[i+1]-SHOTS[i]; q=e(tl,-.3,L); on={0:(LIV,LAIR,PS),1:(LIV,LAIR,PS,PB_),2:(BOX,PB_),3:(TIL,),4:(BED,BAIR,PS),5:(SHF,PS)}[i]
    for E in ALL: show(E,E in on)
    UL.hide_render=i!=2 or tl<3.12; win=i in(0,1,4); SUN.hide_render=win; SUN2.hide_render=SUNW.hide_render=FILL.hide_render=not win;
    PS.rotation_euler=(0,0,0)
    if i in(0,1):
        T0=.62; u=min(t/T0,1); w=max(0,t-T0); sq=.22*math.exp(-6*w)*math.cos(15*w) if t>=T0 else 0; PIW.location=(1.10,.62+.10*e(t,T0,T0+.4),1.92+.18+3.6*(1-u*u)-.10*(sq>0)*sq); PIW.rotation_euler=(-.55*(1-u)-.32,.9*(1-u)+.10*math.exp(-5*w)*math.sin(12*w)+.06,-.5*(1-u)+.10); PIW.scale=(1+.35*sq,1+.35*sq,1-.8*sq)
        P0=np.array((-2.7,-1.15,.33)); far(mix((.15,0,4.25),(0,0,4.2),e(t,-.5,4.5)),mix(15,10,e(t,-1,SHOTS[2]+1)),14,mix(10.4,11.1,e(t,-.5,5.)),fs=5)
        if i==0:
            PS.location=tuple(P0); RINGS[0].default_value=2.; r=.2+1.75*e(t,-.9,1.7); HZ(.27,tuple(P0+(0,0,1.7)),r,t); MO.at(t,tuple(P0+(0,0,1.7)),0.); PF.at(t-T0,tuple(P0),0.); h=4.02; sunwin(0)
        else:
            a,b=e(tl,-.05,.60),float(np.clip((tl-.30)/.50,0,1)); PS.location=(P0[0],P0[1],P0[2]+5*a*a); show(PS,a<.99)
            z=6*(1-b)**2; sq=.07*math.exp(-9*max(0,tl-.80))*math.sin(26*max(0,tl-.80)); PB_.location=(P0[0]+.15,P0[1]+.1,P0[2]+z); g=1.42*min(1,.3+2*b); PB_.scale=(g*(1+sq*.6),g*(1+sq*.6),g*(1-sq)); show(PB_,tl>.29); k=e(tl,.95,3.75); h=4.02+1.0*k; sunwin(k); RINGS[1].default_value=2.*e(tl,.82,1.05)
            HZ(.27*(1-.97*e(tl,1.0,3.5)),tuple(P0+(.15,.1,2.6)),mix(1.95*(1-e(tl,0,.7)),7.5,e(tl,.85,3.6)),t); g=float(np.clip((tl-.85)/2.7,0,1)); MO.at(t,tuple(P0+(.15,.1,2.85)),g); PF.at(t-T0,tuple(P0+(.15,.1,2.85)),g)
        CK(h)
    elif i==2:
        UL.scale.x=max(.01,e(tl,3.1,3.75)); PB_.location=(3.55,1.3,0); bz=5.5*(1-float(np.clip((tl+.12)/.42,0,1)))**2+.10*abs(math.sin(9*max(0,tl-.30)))*math.exp(-7*max(0,tl-.30)); BOX.location=(0,0,bz); UL.location.z=3.28+bz; PB_.scale=(1.9,)*3; RINGS[1].default_value=2.; far(mix((.95,0,2.9),(.75,0,3.0),q),mix(-27,-9,q),mix(15,10,q),mix(9.8,8.6,q),(0,-1.2,3),2.5)
    elif i==3:
        for o,x,y,m in TILE:
            u=float(np.clip((tl-.75-.105*x-.012*y)/.30,0,1)) if x<13 else 0; o.location.z=.13+.30*math.sin(math.pi*u); o.active_material=TO if u>.5 else m
        for g_,x_,t_ in((SG1,-1.98,2.75),(SG2,1.98,3.72)): b=e(tl,t_,t_+.36); g_.location=(x_,-3.75,0); g_.scale=(max(b*(1+.12*math.sin(math.pi*b)),.01),)*3
        far((0,-.95,.2),mix(-9,-3,q),mix(46,50,q),mix(10.4,10.0,q),fs=4)
    elif i==4:
        P=np.array((-1.75,-1.05,.33)); b=float(np.clip((tl-.25)/.5,0,1)); PS.location=(P[0],P[1],P[2]+5.4*(1-b)**2); show(PS,tl>.24); k=float(np.clip((tl-2.0)/2.0,0,1)); HZ2(.30*(1-.97*e(tl,2.05,4.0)),tuple(P+(0,0,1.8)),mix(.0,6.5,e(tl,1.95,4.05)),t); MO2.at(t,tuple(P+(0,0,1.85)),k); sunwin(.3+.8*e(tl,2.,4.2)); RINGS[0].default_value=2.*e(tl,1.75,2.0)
        far((0,0,3.6),mix(15,11,q),14,mix(9.2,8.8,q),fs=5)
    else:
        PS.location=(-3.2,.62,2.54); PS.scale=(1.0,)*3; x=mix(-6.6,1.2,e(tl,.75,2.75)) if 0 else -6.0+7.1*e(tl,.15,2.75); DU_.location=(x,-.62,2.80+.10*abs(math.sin(5*tl))); DU_.rotation_euler=(.18,-.42+.16*math.sin(6.5*tl),0)
        g_=FX[:,0]<x+.25; d2=np.where(np.abs(FX[:,1]+.62)<.95,g_,False); r=np.where(d2|(np.hypot(FX[:,0]+3.2,FX[:,1]-.62)<.74),0,FR_); p=FX; FO.data.vertices.foreach_set('co',(p[:,None,:]+r[:,None,None]*Motes.ico[None]*np.array((1.5,1.3,.45))).astype(np.float32).ravel()); FO.data.update()
        MO3.at(t,(0,0,4),0.); MO3.o.location=(x-.6,-.3,2.1); MO3.o.scale=(mix(.25,.75,e(tl,.8,2.9)),.8,.75*e(tl,.8,1.8)+.01)
        far(mix((-1.0,0,3.75),(-.7,0,3.8),q),mix(-16,-9,q),mix(17,14,q),mix(8.4,8.0,q),(-1,-.2,3),3.)
    if i!=5: PS.scale=(.92*(1-.98*a*a if i==1 else 1),)*3 if i<2 else (1.05,)*3
if __name__=='__main__':
    a=ARGV; pct=int(os.environ.get('BL_PCT','100')); out=os.environ.get('BL_OUT','/tmp/bl')
    if a[1]=='still': D=out+'/zstill'; shutil.rmtree(D,ignore_errors=True); F=[float(x) for x in a[2].split(',')]; pct=int(a[3]); spp=int(a[4]) if len(a)>4 else 8; jobs=[(x,f'{D}/t{x:06.2f}.png') for x in F]
    else: D=out+'/fr_pur'; spp=int(a[4]); jobs=[(f/FPS,f'{D}/f{f:04d}.png') for f in range(int(a[2])+int(a[5]),min(int(a[3]),N_),int(a[6]))]
    os.makedirs(D,exist_ok=True); s.render.resolution_x,s.render.resolution_y=1080,1920; s.render.resolution_percentage=pct; s.cycles.samples=spp
    for t,p in jobs:
        if os.path.exists(p): continue
        t0=time.time(); s.frame_set(round(t*FPS)); frame(t); s.render.filepath=p; bpy.ops.render.render(write_still=True); print('FR',p[-9:-4],round(time.time()-t0,2),flush=True)
