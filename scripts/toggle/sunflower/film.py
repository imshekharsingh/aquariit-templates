"""A young sunflower follows the sun through one day and turns back overnight. 13 s, 390 pictures, ends where it began.
python film.py still <times> <pct> <spp>   |   anim <first> <end> <spp> [part parts]"""
import kit
from kit import *
DUR=13.; HS=1.17
sp=lambda *k: spline([a[0] for a in k],[a[1] for a in k])
# ------------------------------------------------------------ the day: (film second, value)
NI,DA,MO,NO,RA,GO,DU,EV=(.050,.085,.290),(.92,.36,.24),(.22,.62,.58),(.16,.52,.88),(.17,.35,.48),(.74,.20,.30),(.84,.21,.13),(.27,.12,.40)
GROUND=sp((0,NI),(.10,(.16,.10,.28)),(.42,DA),(1.45,DA),(1.95,MO),(3.9,MO),(4.9,NO),(5.9,NO),(6.5,RA),(7.6,RA),(8.3,GO),(9.1,DU),(9.7,DU),(10.3,EV),(10.9,NI),(13,NI))
SUND=sp((0,(1.05,.55,-.12)),(.5,(1.0,.75,-.34)),(2.6,(.75,.75,-.62)),(5.2,(.02,.68,-1.)),(7.6,(-.55,.75,-.75)),(9.3,(-1.0,.78,-.30)),(10.2,(-1.05,.5,-.08)),(13,(-1.05,.5,-.08)))
SUNE=sp((0,0.),(.08,.5),(.40,3.4),(2.6,3.6),(5.2,3.8),(6.0,3.8),(6.6,.9),(7.5,.9),(8.2,3.5),(9.4,3.4),(10.2,0.),(13,0.))
SUNC=sp((0,(1.,.62,.42)),(1.4,(1.,.70,.48)),(3,(1.,.90,.78)),(5.2,(1.,.96,.88)),(7.6,(1.,.88,.72)),(9.3,(1.,.50,.27)),(13,(1.,.5,.27)))
MOON=sp((0,3.4),(.35,0.),(9.9,0.),(10.8,3.4),(13,3.4))
SKYC=sp((0,(.50,.62,1.)),(.45,(.95,.84,.95)),(3,(.86,.92,1.)),(5.2,(.82,.90,1.)),(9.3,(1.,.84,.86)),(10.3,(.66,.62,1.)),(10.9,(.50,.62,1.)),(13,(.50,.62,1.)))
SKYE=sp((0,.30),(.45,.44),(5.2,.46),(6.6,.72),(7.5,.72),(8.3,.44),(9.4,.42),(10.8,.30),(13,.30))
YAW=sp((0,-.80),(.55,-.98),(2.2,-.86),(4.2,-.34),(5.3,-.02),(6.4,.10),(7.6,.22),(8.6,.66),(9.4,.96),(10.2,.94),(11.0,.52),(12.0,-.30),(13,-.80))
PIT=sp((0,-.42),(.62,.24),(.95,.13),(2.4,.20),(4.2,.40),(5.3,.56),(6.2,.52),(7.0,.16),(7.7,.12),(8.2,.34),(9.4,.14),(10.3,-.18),(11.1,-.44),(12.2,-.48),(13,-.42))
STR=sp((0,0.),(4.80,0.),(4.98,-.09),(5.42,.34),(5.72,.29),(6.12,-.05),(6.4,0.),(13,0.))
OPEN=sp((0,.28),(.45,.30),(1.35,.84),(1.75,.76),(2.4,.74),(4.9,.84),(5.45,1.04),(5.9,.97),(6.3,.95),(7.1,.72),(8.4,.92),(9.4,.80),(10.6,.42),(11.4,.30),(13,.30))
WET=sp((0,0.),(6.5,0.),(7.3,1.),(7.95,1.),(9.2,0.),(13,0.))
def shake(t): u=t-7.92; return .17*math.sin(u*TAU*4.2)*math.exp(-4.2*u)*min(1,u/.05) if u>0 else 0.
def nod(t): return sum(a*math.sin((t-s)*TAU*2.1)*math.exp(-3.2*(t-s)) for s,a in((3.42,-.13),(4.62,.08)) if t>s)
def pose(t):
    t=t%DUR; return float(YAW(t))+shake(t)+.018*LOOPD(3,t)+.13*math.sin((t-5.0)*TAU*1.05)*smooth(t,5.0,5.2)*(1-smooth(t,5.7,6.1)), float(PIT(t))+nod(t)+.020*LOOPD(4,t,1.)
LOOPD=lambda k,t,p=0: math.sin(TAU*k*t/DUR+p)
def dirn(y,p): return V((math.sin(y)*math.cos(p),-math.cos(y)*math.cos(p),math.sin(p)))
def headq(t): y,p=pose(t); return Quaternion((0,0,1),y)@Quaternion((1,0,0),math.pi/2-p)@Quaternion((0,0,1),.06*LOOPD(2,t))   # local z = where the face looks
def headx(t): y,p=pose(t); d=min(1,max(0,.2-p)); return V((.44*y/.95,-.10-.34*d,4.02-.42*d+.05*float(OPEN(t%DUR))+float(STR(t%DUR))))
# ------------------------------------------------------------ room
bg=mat('ground',(.5,.5,.5),.9); bgc=bg.node_tree.nodes['Principled BSDF'].inputs[0]
P=[(-40,0)]+[(3+4*math.sin(a),4-4*math.cos(a)) for a in np.linspace(0,math.pi/2,24)]+[(7,60)]
sw=mesh('sweep',[(x,y,z) for y,z in P for x in(-60,60)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(P)-1)],[bg],sharp=80); sw.visible_shadow=False
def sunl(n,ang):
    l=bpy.data.lights.new(n,'SUN'); l.angle=math.radians(ang); o=link(bpy.data.objects.new(n,l)); o.rotation_mode='QUATERNION'; return l,o
SL,SO=sunl('sun',2.6); ML,MOB=sunl('moon',2.); ML.color=(.72,.84,1.)
def point(o,d): o.rotation_quaternion=V(d).normalized().to_track_quat('-Z','Y')
point(MOB,(-.62,-.62,-.66)); M2,M2O=sunl('moon2',5.); M2.color=(.88,.92,1.); point(M2O,(-.25,.95,-.12)); GLO=bpy.data.collections.new('only the flower'); M2O.light_linking.receiver_collection=GLO; cam=camera(75)
# ------------------------------------------------------------ meshes that are worked out again for every picture
def sub(o): m=o.modifiers.new('ss','SUBSURF'); m.levels=0; m.render_levels=1; m.boundary_smooth='PRESERVE_CORNERS'
def grid(nu,nv,o=0): return [(o+i*nv+j,o+(i+1)*nv+j,o+(i+1)*nv+j+1,o+i*nv+j+1) for i in range(nu-1) for j in range(nv-1)]
def attr(o,name,a): x=o.data.attributes.new(name,'FLOAT_VECTOR','POINT'); x.data.foreach_set('vector',np.asarray(a,'f4').ravel())
def setv(o,v): o.data.vertices.foreach_set('co',np.asarray(v,'f4').ravel()); o.data.update()
def at(n,name): 
    x=n.n('ShaderNodeSeparateXYZ',{0:n.n('ShaderNodeAttribute',attribute_name=name).outputs['Vector']}).outputs; return x
def mix(n,f,a,b): x=n.n('ShaderNodeMix',data_type='RGBA'); n.l(f,x.inputs[0]) ; [n.l(c,x.inputs[i]) if isinstance(c,bpy.types.NodeSocket) else setattr(x.inputs[i],'default_value',(*c,1)) for i,c in((6,a),(7,b))]; return x.outputs[2]
# petals: x along the petal, y across, z a number of its own
pm=mat('petal',(.95,.5,.01),.48,sheen=.15); n=N(pm); x,y,z=at(n,'pq')[:3]
c1=n.ramp(x,[(0,(.80,.20,.004)),(.30,(.95,.42,.006)),(1,(1.,.60,.012))]); c2=n.ramp(x,[(0,(.86,.27,.004)),(.30,(1.,.52,.010)),(1,(1.,.70,.035))]); n.l(mix(n,z,c1,c2),n.b.inputs['Base Color'])
n.bump(n.math('SINE',n.math('MULTIPLY',y,26.)),.22,.02); n.b.inputs['Subsurface Weight'].default_value=.12; n.b.inputs['Subsurface Radius'].default_value=(.10,.05,.01)
NU,NV=16,7; PT=[]; rr=random.Random(9)
for ring,(k,L,wd,r0,z0,lean) in enumerate(((17,1.10,.225,.525,-.05,.0),(16,1.00,.215,.515,.015,.22))):
    for i in range(k): PT.append((TAU*(i+.5*ring)/k+rr.uniform(-.05,.05),L*rr.uniform(.93,1.06),wd*rr.uniform(.92,1.08),r0,z0+rr.uniform(-.01,.01),lean+rr.uniform(-.06,.06),rr.uniform(-.35,.35),rr.random(),rr.uniform(0,TAU)))
A_,L_,W_,R0,Z0,LE,TW,RN,PH=[np.array(c)[:,None,None] for c in zip(*PT)]
U=np.linspace(0,1,NU)[None,:,None]; Q=np.linspace(-1,1,NV)[None,None,:]
WID=W_*np.clip(np.sin(np.pi*np.clip(U*.90+.10,0,1)**.86),0,1)**.72*np.where(U>.999,.03,1.)
OPEN_=lambda t: np.array([float(OPEN((t-.40*((.25-a/TAU)%1.))%DUR)) for a in A_[:,0,0]])[:,None,None]      # opens petal by petal, round the flower
def petals(op,t):
    lean=1.28*(1-op)+.16+LE+.03*np.sin(TAU*3*t/DUR+PH); curl=.50+.75*op
    be=lean-curl*U**1.25; du=L_/(NU-1); r=R0+np.concatenate([np.zeros_like(be[:,:1]),np.cumsum(np.cos(be[:,1:])*du,1)],1); zz=Z0+np.concatenate([np.zeros_like(be[:,:1]),np.cumsum(np.sin(be[:,1:])*du,1)],1)
    cup=WID*(.42*Q**2-.10*(1-np.abs(Q)))+TW*U*Q*WID; rad=r-np.sin(be)*cup; h=zz+np.cos(be)*cup; s=WID*Q
    c,sn=np.cos(A_),np.sin(A_); return np.stack([rad*c-s*sn,rad*sn+s*c,h],-1)
F=empty('F'); F.rotation_mode='QUATERNION'; V0=petals(.9,0.); npet=len(PT)
PO=mesh('petals',V0.reshape(-1,3),[f for k in range(npet) for f in grid(NU,NV,k*NU*NV)],[pm],sharp=80); PO.parent=F; B_=np.broadcast_arrays(U,Q,RN); attr(PO,'pq',np.stack(B_,-1).reshape(-1,3)); sub(PO); md=PO.modifiers.new('s','SOLIDIFY'); md.thickness=.014; md.offset=0
# green behind the petals
gm=mat('green',(.12,.30,.06),.5,sss=.08); gm.node_tree.nodes['Principled BSDF'].inputs['Subsurface Radius'].default_value=(.05,.1,.02)
lathe('cup',[(0,.0),(.52,.0),(.645,-.03),(.54,-.18),(.26,-.32),(.11,-.42),(0,-.42)],seg=64,m=gm,sharp=80).parent=F
v=[];f=[]
for k in range(26):
    a=TAU*k/26+rr.uniform(-.05,.05); L=.44*rr.uniform(.85,1.12); o=len(v)
    for i in range(9):
        u=i/8; be=-.35+.25*u
        for j in range(5): q=j/2-1; w=.135*(1-u)**.75*(1+.5*u)*q; r=.50+L*u*math.cos(be); v.append((r*math.cos(a)-w*math.sin(a),r*math.sin(a)+w*math.cos(a),-.15-(k%2)*.05+L*u*math.sin(be)*.7+.05*q*q))
    f+=grid(9,5,o)
o=mesh('sepals',v,f,[gm],sharp=80); sub(o); o.parent=F; md=o.modifiers.new('s','SOLIDIFY'); md.thickness=.016
# the middle: small buds in a spiral, green in the centre because it is young
fm=mat('floret',(.3,.2,.03),.6); n=N(fm); x=at(n,'fr')[0]; n.l(n.ramp(x,[(0,(.26,.36,.05)),(.34,(.30,.33,.035)),(.55,(.30,.14,.015)),(.78,(.17,.062,.012)),(1,(.62,.26,.015))]),n.b.inputs['Base Color'])
dome=lambda r: .17-.15*(r/.56)**2.6
lathe('disc',[(0,.10),(.30,.095),(.47,.04),(.535,-.03),(0,-.05)],seg=64,m=mat('dk',(.10,.075,.018),.7),sharp=80).parent=F
import bmesh; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1.); bm.verts.ensure_lookup_table(); sv=np.array([q.co[:] for q in bm.verts]); sf=[tuple(q.index for q in g.verts) for g in bm.faces]; bm.free()
v=[];f=[];a_=[]
for i in range(430):
    r=.525*math.sqrt((i+.5)/430); a=i*2.399963; rf=r/.525; s=.0172+.0105*rf; h=1.5+(1.1 if rf>.86 else 0); o=len(v); d=V((math.cos(a)*.55*rf,math.sin(a)*.55*rf,1)).normalized(); q=d.to_track_quat('Z','Y').to_matrix()
    pts=(sv*[s,s,s*h])@np.array(q).T+[r*math.cos(a),r*math.sin(a),dome(r)-.02]; v+=pts.tolist(); f+=[tuple(o+k for k in g) for g in sf]; a_+=[(rf,0,0)]*len(sv)
o=mesh('florets',v,f,[fm],sharp=80); o.parent=F; attr(o,'fr',a_)
# stem and leaves
NS,NR=48,40; ca=np.linspace(0,TAU,NR,endpoint=False); 
def bez(t):
    q=headq(t); d=q@V((0,0,1)); n_=headx(t)-d*.36*HS; y,p=pose(t); p0,p1,p3=V((0,0,1.0)),V((-.20*y+.05*LOOPD(2,t),0,2.5)),n_; p2=n_-d*.62-V((0,0,.30)); uu=np.linspace(0,1,NS)[:,None]; g=lambda a: np.array(a)[None]
    return g(p0)*(1-uu)**3+g(p1)*3*uu*(1-uu)**2+g(p2)*3*uu**2*(1-uu)+g(p3)*uu**3
def stemv(C):
    T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; X=np.cross(T,[0,1,0]); X/=np.linalg.norm(X,axis=1)[:,None]; Y=np.cross(X,T); r=np.interp(np.linspace(0,1,NS),[0,.1,.9,1],[.125,.098,.088,.115])[:,None,None]
    return (C[:,None]+r*(np.cos(ca)[None,:,None]*X[:,None]+np.sin(ca)[None,:,None]*Y[:,None])).reshape(-1,3)
stem=mesh('stem',stemv(bez(0.)),[(i*NR+j,i*NR+(j+1)%NR,(i+1)*NR+(j+1)%NR,(i+1)*NR+j) for i in range(NS-1) for j in range(NR)],[gm],sharp=80)
lm=mat('leaf',(.1,.3,.05),.42,sss=.06); n=N(lm); x,y,z=at(n,'lq')[:3]
ay=n.math('ABSOLUTE',y); vein=n.math('PINGPONG',n.math('SUBTRACT',n.math('MULTIPLY',x,6.),n.math('MULTIPLY',ay,1.9)),.5); s1=n.math('SMOOTH_MIN',vein,n.math('MULTIPLY',ay,3.)); s1=n.math('MULTIPLY',s1,1.)
n.l(n.ramp(s1,[(0,(.30,.50,.13)),(.055,(.20,.41,.085)),(.13,(.085,.235,.042)),(1,(.070,.205,.036))]),n.b.inputs['Base Color']); n.bump(n.math('MINIMUM',s1,.16),.5,.10)
LU,LV=26,11; LEAF=[(.30,.10,1.22,.40,.0,.10),(.42,math.pi-.42,1.34,.45,.0,1.3),(.53,.50,1.08,.37,-.04,2.4)]   # place on the stem, way it points, length, width, lift
u=np.linspace(0,1,LU)[:,None]; q=np.linspace(-1,1,LV)[None,:]; lw=np.interp(u,[0,.06,.12,.24,.38,.55,.75,.92,1],[.10,.10,.42,.95,1.,.86,.52,.16,.0])*(1+.045*np.sin(u*62)*(np.abs(q)>.9))
def leafv(C,k,t):
    at_,yaw,L,wd,lift,ph=LEAF[k]; w=float(WET(t%DUR)); sl=float(1-OPEN(t%DUR)); hit=sum(.16*math.sin((t-s)*TAU*3)*math.exp(-5*(t-s)) for s in (6.75+.21*k,7.15+.13*k,7.5+.09*k) if t>s)
    be=(.78+lift+1.1*float(STR(t%DUR))-.42*sl-.10*w+.05*LOOPD(3,t,ph)+hit*.6)-(1.45-.10*w+.25*sl)*u**1.1+hit*u*.6; du=L/(LU-1); r=np.concatenate([[[0.]],np.cumsum(np.cos(be[1:])*du,0)]); h=np.concatenate([[[0.]],np.cumsum(np.sin(be[1:])*du,0)])
    cup=wd*lw*(.30*q**2+.16*np.abs(q))+.03*np.sin(u*9+q*2)*np.abs(q); s=wd*lw*q; rad=r-np.sin(be)*cup+.07; z=h+np.cos(be)*cup; tw=.55*u; y=yaw+.05*LOOPD(2,t,ph)+.10*float(YAW(t%DUR)); c0=C[int(at_*(NS-1))]
    s2=s*np.cos(tw); z=z-s*np.sin(tw)*(1 if math.cos(yaw)>0 else -1); c,sn=math.cos(y),math.sin(y); return np.stack([c0[0]+rad*c-s2*sn,c0[1]+rad*sn+s2*c,c0[2]+z],-1).reshape(-1,3)
LO=[]
for k in range(3):
    o=mesh('leaf',leafv(bez(0.),k,0.),grid(LU,LV),[lm],sharp=80); sub(o); uu,qq=np.broadcast_arrays(u,q); attr(o,'lq',np.stack([uu,qq,uu*0],-1).reshape(-1,3)); md=o.modifiers.new('s','SOLIDIFY'); md.thickness=.016; LO.append(o)
# pot, soil, a ladybird on the rim
pw=mat('pot',(.84,.83,.81),.5); soil=mat('soil',(.085,.042,.022),.95); n=N(soil); n.bump(n.n('ShaderNodeTexNoise',{'Scale':9.,'Detail':5.}).outputs[0],1.,.12)
lathe('pot',[(0,0),(.56,0),(.60,.04),(.755,.86),(.86,.86),(.89,.90),(.89,1.10),(.86,1.14),(.79,1.14),(.765,1.10),(.74,.92),(0,.92)],seg=128,m=pw,bevel=.018,sharp=40); lathe('soil',[(0,1.075),(.45,1.06),(.75,1.03),(.75,.90),(0,.90)],seg=96,m=soil,sharp=80)
LB=empty('lb'); lbm=mat('lbm',(.78,.07,.02),.22,coat=.6,coat_r=.1); bfd=mat('bfd',(.018,.018,.022),.35)
ball('ls',0,0,.028,.075,lbm,.72,24,LB); ball('lh',0,.070,.022,.036,bfd,.8,16,LB)
for x,y in((.034,.030),(-.034,.030),(.040,-.022),(-.040,-.022),(0,-.052)): ball('lp',x,y,.028+.72*math.sqrt(max(0,.075**2-x*x-y*y)),.013,bfd,.45,10,LB)
o=tube('ln',[(0,.075,.030+.0),(0,.02,.0835),(0,-.03,.0800),(0,-.072,.04)],.0035,bfd,6); o.parent=LB
LL=[]
for i in range(6): sg=1 if i%2 else -1; e=empty('ll',LB); e.location=(sg*.05,(.035,0,-.035)[i//2],.018); box('l',sg*.024,0,-.012,.05,.009,.009,bfd,0,par=e); LL.append((e,sg,i))
LB.scale=(1.35,)*3
# the bee
BE=empty('bee'); BE.rotation_mode='QUATERNION'; fur=mat('fur',(.90,.45,.03),.9,sheen=1.); blk=mat('blk',(.025,.020,.020),.8,sheen=.4); wh=mat('beew',(.80,.74,.62),.9,sheen=.6)
prof=[(.185*math.sin(a)**.8,-.225*math.cos(a)) for a in np.linspace(0,math.pi,40)]; cuts=(0,9,15,21,27,40); 
for i,(a,b) in enumerate(zip(cuts,cuts[1:])):
    pr=[(0,prof[a][1])]+prof[a:min(b+1,40)]+[(0,prof[min(b,39)][1])]; o=lathe('ab',pr,seg=36,m=(wh,blk,fur,blk,fur)[i],sharp=60); o.parent=BE; o.rotation_euler=(-math.pi/2,0,0); o.location=(0,-.10,.165)
ball('th',0,.13,.17,.155,fur,.95,20,BE); ball('hd',0,.275,.14,.10,blk,.95,18,BE)
for g in(-1,1):
    ball('ey',g*.052,.330,.150,.032,bfd,1.3,14,BE); o=tube('an',[(g*.03,.35,.19),(g*.07,.42,.25),(g*.10,.48,.24)],.008,blk,6); o.parent=BE
    for k in range(3): o=tube('lg',[(g*.07,.18-.10*k,.08),(g*.17,.20-.13*k,.07),(g*.20,.21-.15*k,-.0)],.012,blk,6); o.parent=BE
wm=mat('wing',(.95,.97,1.),.2,alpha=.66,emit=.15,ecol=(1.,1.,1.)); WG=[]
for g in(-1,1):
    e=empty('w',BE); e.location=(g*.05,.12,.31); pts=[(g*(.02+.36*math.sin(math.pi*s/2)**1. if s<1 else 0),0,0) for s in(0,)]; b=[(g*(.19+.19*math.cos(a)),-.07+.095*math.sin(a)*(1+.3*math.cos(a))) for a in np.linspace(0,TAU,28,endpoint=False)]; b=b if g>0 else b[::-1]; o=mesh('wg',[(x,y,0) for x,y in b],[tuple(range(28))],[wm],sharp=80); o.parent=e; WG.append((e,g))
BP=sp((1.45,(3.6,-1.6,3.0)),(2.05,(2.05,-2.2,3.3)),(2.50,(1.55,-2.5,2.9)),(2.95,(.8,-2.6,2.9)),(3.22,(-.35,-1.7,3.9)),(3.42,(-.6,-1.1,4.0)),(4.55,(-.4,-1.2,4.1)),(4.82,(-.55,-2.5,5.0)),(5.18,(-1.35,-2.6,5.75)),(5.65,(-3.9,-1.8,6.1)))
def bee(t):
    on=1.45<t<5.65; hide(BE,not on)
    if not on: return
    a=smooth(t,3.14,3.42)-smooth(t,4.52,4.74); q=headq(t); H=headx(t); w=ramp(t,3.42,4.55); an=2.4+2.6*w; rr_=.30; lp=V((rr_*math.cos(an),rr_*math.sin(an),dome(rr_)+.018)); land=H+q@lp*HS
    p=V(BP(t))+V((0,0,.05*math.sin(t*TAU*3.1)))*(1-a); dv=V(BP(min(5.65,t+.05)))-V(BP(max(1.45,t-.05))); dv.z*=.5; dv=dv.normalized() if dv.length>1e-4 else V((-1,0,0)); fly=dv.to_track_quat('Y','Z'); sit=q@Quaternion((0,0,1),an)       # walks round the middle
    BE.location=p.lerp(land,a); BE.rotation_quaternion=fly.slerp(sit,a); BE.scale=(1.12,)*3
    fl=1-smooth(t,3.42,3.6)+smooth(t,4.45,4.55)
    for e,g in WG: k=.55*math.sin(t*TAU*13.3+.4)*fl; e.rotation_euler=(.80*fl,-g*(.25+.55*fl+k*.7),g*(-1.05*(1-fl)))
def hide(o,h):
    for c in [o]+list(o.children_recursive): c.hide_render=h
# rain, beads, what the flower shakes off
wat=mat('water',(.86,.94,1.),.05,alpha=.55,coat=1.); rn=random.Random(5); DR=[]
for i in range(64): o=lathe('rd',[(0,-.05),(.020,-.02),(.022,.04),(.010,.20),(0,.30)],seg=10,m=wat,sharp=80); DR.append((o,rn.uniform(-2.7,2.7),rn.uniform(-1.9,1.6),6.28+1.42*i/64+rn.uniform(-.02,.02),rn.uniform(11,13)))
BD=[]
for i in range(46):
    w=rn.random()<.45; k=rn.randrange(3) if w else -1; idx=(rn.randrange(6,LU-5)*LV+rn.randrange(2,LV-2)) if w else (rn.randrange(npet)*NU*NV+rn.randrange(5,NU-3)*NV+rn.randrange(2,NV-2)); BD.append((ball('bd',0,0,0,rn.uniform(.018,.036),wat,.8,12),k,idx,rn.uniform(6.6,7.5),rn.uniform(8.1,9.2) if w else rn.uniform(7.95,8.12)))
FL=[(ball('fg',0,0,0,rn.uniform(.018,.034),wat,1.,12),TAU*i/34+rn.uniform(-.1,.1),rn.uniform(2.2,4.4),rn.uniform(-.6,1.6),7.96+rn.uniform(0,.20)) for i in range(34)]
def update(t):
    t=t%DUR; bgc.default_value=(*GROUND(t),1); point(SO,SUND(t)); SL.energy=.84*float(SUNE(t)); SL.color=tuple(SUNC(t)); m=float(MOON(t)); ML.energy=m*1.25; M2.energy=m*.95; W.inputs[0].default_value=(*SKYC(t),1); W.inputs[1].default_value=float(SKYE(t))
    q=headq(t); H=headx(t); F.location=H; F.scale=(HS,)*3; F.rotation_quaternion=q; op=OPEN_(t); pv=petals(op,t); rel=(q.inverted()@headq(t-.10)); M=np.array(rel.to_matrix()); u2=(np.broadcast_to(U,(npet,NU,NV))[...,None])**1.6; pv=pv+u2*(pv@M.T-pv)*1.0; setv(PO,pv.reshape(-1,3))
    C=bez(t); setv(stem,stemv(C)); lv=[leafv(C,k,t) for k in range(3)]
    for o,v_ in zip(LO,lv): setv(o,v_)
    a=-math.pi/2-1.25+TAU*t/DUR; LB.location=(.825*math.cos(a),.825*math.sin(a),1.142); LB.rotation_euler=(0,0,a+.10*math.sin(TAU*13*t/DUR))
    for e,sg,i in LL: e.rotation_euler[2]=.45*math.sin(TAU*39*t/DUR+(0 if i in(0,3,4) else math.pi))
    bee(t); mw=np.array(q.to_matrix()); pw_=pv.reshape(-1,3)@mw.T*HS+np.array(H)
    for o,x,y,s,v in DR: z=8.6-v*(t-s); o.hide_render=not(t>s and z>.02); o.location=(x,y,z)
    for o,k,i,a,b in BD:
        s=smooth(t,a,a+.10)*(1-smooth(t,b,b+(.5 if k>=0 else .08))); o.hide_render=s<.02; p=(lv[k][i]+[0,-.008,.018]) if k>=0 else pw_[i]+np.array(q@V((0,0,1)))*.016; o.location=p; o.scale=(s,)*3
    for o,a,v,vz,s in FL:
        u_=t-s; o.hide_render=not 0<u_<.75
        if 0<u_<.75: d=q@V((math.cos(a),math.sin(a),.25)); p=H+d*(1.25+v*u_)+V((0,0,vz*u_-4.9*u_*u_*1.6)); o.location=p; o.scale=(max(.05,1-u_/.75),)*3; o.hide_render=p.z<.03
    k=1-.030*(1-math.cos(TAU*t/DUR))*.5; aim(cam,V((.22*LOOPD(1,t),0,0))+V((0,-20.2,4.3))*k,(0,0,1.78))
for o in list(S.collection.objects):
    if o.type in('MESH','CURVE') and o.name.split('.')[0] not in('sweep','rd'): GLO.objects.link(o)
if __name__=='__main__': run(update,'/tmp/toy/sf')
