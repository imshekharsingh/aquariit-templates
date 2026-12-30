"""The long way home: a small car leaves the porch light, drives through the night and comes back to it. 14 s, 420 pictures, a closed road.
python drive.py still <times> <pct> <spp>   |   anim <first> <end> <spp> [part parts]"""
import kit
from kit import *
from scipy.interpolate import CubicSpline,make_interp_spline
DUR=14.0; sp=lambda *k: spline([a[0] for a in k],[a[1] for a in k])
# ------------------------------------------------------------ the road: a closed line
SC=.60; K=np.array([(0,0),(1.6,10),(6.5,17.5),(3.5,28),(10,36),(20,33),(25,23),(35,21),(41,10),(34,1),(26,-4),(22,-14),(11,-17),(0,-12),(0,0)],float)*SC
c_=np.r_[0,np.cumsum(np.hypot(*np.diff(K,axis=0).T))]; cs=CubicSpline(c_,K,bc_type='periodic'); q=cs(np.linspace(0,c_[-1],6001)); S_=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; L=S_[-1]
def pos(s): s=np.mod(s,L); return np.stack([np.interp(s,S_,q[:,0]),np.interp(s,S_,q[:,1])],-1)
def head(s): d=pos(s+.05)-pos(s-.05); return np.arctan2(d[...,1],d[...,0])
def nrm(s): h=head(s); return np.stack([-np.sin(h),np.cos(h)],-1)
SD=42.0; SS=sp((0,0.),(.25,.22),(1.0,3.0),(2.2,10.),(4.2,24.),(5.9,37.4),(6.75,SD),(6.9,SD),(8.15,SD),(8.3,SD+.05),(9.2,SD+5.5),(10.9,L-14.),(12.0,L-5.6),(12.75,L-1.0),(13.25,L-.04),(14.0,L))
# ------------------------------------------------------------ night, and the warm of the porch
WARMT=sp((0,1.),(.03,1.),(.30,0.),(12.80,0.),(13.12,1.),(14.0,1.)); RAIN=sp((0,0.),(8.7,0.),(9.2,1.),(10.9,1.),(11.5,0.),(14.0,0.)); TS=(22.8,33.8); BR=None
gm=mat('ground',(.05,.09,.20),.9); n=N(gm); gc=gm.node_tree.nodes['Principled BSDF'].inputs[0]
road=mat('road',(.040,.046,.066),.55); rb=road.node_tree.nodes['Principled BSDF']; treeM=[mat('t%d'%i,c,.85) for i,c in enumerate([(.030,.085,.110),(.045,.115,.135),(.065,.150,.150)])]
sl=bpy.data.lights.new('m','SUN'); so=link(bpy.data.objects.new('m',sl)); so.rotation_mode='QUATERNION'; so.rotation_quaternion=V((-.55,.45,-.75)).normalized().to_track_quat('-Z','Y'); sl.angle=math.radians(3)
g_=1200; mesh('g',[(-g_,-g_,0),(g_,-g_,0),(g_,g_,0),(-g_,g_,0)],[(0,1,2,3)],[gm],smooth=False); cam=camera(75); fl_=bpy.data.lights.new('fl','SUN'); fo=link(bpy.data.objects.new('fl',fl_)); fo.rotation_mode='QUATERNION'; fl_.angle=math.radians(8); fl_.color=(1.,.90,.82); GLO=bpy.data.collections.new('only the car'); fo.light_linking.receiver_collection=GLO
def attr(o,name,a): x=o.data.attributes.new(name,'FLOAT','POINT'); x.data.foreach_set('value',np.asarray(a,'f4').ravel())
NS=1100; s=np.linspace(0,L,NS,endpoint=False); C=pos(s); NN=nrm(s); RW=.80
def strip(name,a,b,z,m,h=0.):
    M=NS+1; C2,N2,s2=np.r_[C,C[:1]],np.r_[NN,NN[:1]],np.r_[s,L]; v=np.concatenate([np.c_[C2+N2*a,np.full(M,z)],np.c_[C2+N2*b,np.full(M,z+h)]]); o=mesh(name,v,[(i,i+1,M+i+1,M+i) for i in range(NS)],[m],smooth=False); attr(o,'s',np.r_[s2,s2]); return o
strip('road',RW,-RW,.030,road)
glowm=mat('line',(.55,.30,.16),.4); n=N(glowm); sa=n.n('ShaderNodeAttribute',attribute_name='s').outputs['Fac']; CARS=n.n('ShaderNodeValue'); D_=n.math('SUBTRACT',n.math('FLOORED_MODULO',n.math('ADD',n.math('SUBTRACT',sa,CARS.outputs[0]),L*.5),L),L*.5)
ah=n.math('MULTIPLY',n.n('ShaderNodeMapRange',{'Value':D_,'From Min':-7.,'From Max':.5}).outputs[0],n.n('ShaderNodeMapRange',{'Value':D_,'From Min':12.,'From Max':6.}).outputs[0]); GS=n.n('ShaderNodeValue'); n.l(n.math('MULTIPLY',ah,GS.outputs[0]),n.b.inputs['Emission Strength']); n.b.inputs['Emission Color'].default_value=(1.,.27,.03,1)
for g in(-1,1): strip('line',g*(RW-.06)+.048,g*(RW-.06)-.048,.040,glowm)
rm=mat('rail',(.62,.64,.68),.5)
# ------------------------------------------------------------ the glass tunnel: thin bright edges that add up
arc=[]; AR=[]; an=np.linspace(0,math.pi,40)
gl=mat('glassv',(.02,.02,.03),.1); n=N(gl); 
def lineM(name,col):
    m=mat(name,(.02,.02,.02),.4); x=N(m); f=x.n('ShaderNodeSeparateColor',{0:x.n('ShaderNodeObjectInfo').outputs['Color']}).outputs; x.b.inputs['Emission Strength'].default_value=0; 
    cc=x.n('ShaderNodeObjectInfo').outputs['Color']; x.l(cc,x.b.inputs['Emission Color']); x.b.inputs['Emission Strength'].default_value=1.35; return m
lm=lineM('edge',None); TR=1.18; nA=8
def shell(name,s0,s1,m):
    ss_=np.linspace(s0,s1,8); p=pos(ss_); k=nrm(ss_); v=[]; 
    for i in range(8):
        for a in an: v.append((*(p[i]+k[i]*TR*math.cos(a)),1.50*math.sin(a)**.8))
    return mesh(name,v,[(i*40+j,(i+1)*40+j,(i+1)*40+j+1,i*40+j+1) for i in range(7) for j in range(39)],[m])
tv=mat('veil',(.3,.4,.9),.15,alpha=.05); vn=N(tv); fr=vn.n('ShaderNodeLayerWeight',{'Blend':.35}).outputs['Facing']; vn.l(vn.math('ADD',vn.math('MULTIPLY',vn.math('POWER',fr,2.),.30),.022),vn.b.inputs['Alpha']); vc=vn.n('ShaderNodeObjectInfo').outputs['Color']; vn.l(vc,vn.b.inputs['Emission Color']); vn.b.inputs['Emission Strength'].default_value=.55
for i in range(nA):
    s0=TS[0]+(TS[1]-TS[0])*i/nA; ln=1.30*(TS[1]-TS[0])/nA/1.45
    for e,ss0 in enumerate((s0,)):
        p=pos(ss0); k=nrm(ss0); o=tube('ed',[(*(p+k*TR*math.cos(a)),1.50*math.sin(a)**.8) for a in an],.020,lm,8); AR.append((o,ss0))
    o=shell('vl',s0,s0+ln,tv); o.visible_shadow=False; AR.append((o,s0+ln/2))
# ------------------------------------------------------------ trees, keep clear of road, water, house
rn=random.Random(8); DP=pos(SD+2.6); allp=pos(np.linspace(0,L,500)); HO=np.array(pos(0))+np.array([-3.12,3.75]); done=[]
def tree(x,y,h,m,rnd):
    e=empty('tr'); e.location=(x,y,0); e.rotation_euler=(0,0,rn.uniform(0,6)); cyl('tk',0,0,0,.07,.35,trunk,0,10,par=e)
    if not rnd:
        for j in range(3): r=.62*h*(1-.27*j); o=lathe('c',[(0,0),(r*.96,0),(r,.03),(r*.22,.62*h),(0,.66*h)],seg=28,m=m,sharp=60); o.location=(0,0,.24+.40*h*j); o.parent=e
    else: ball('b',0,0,.35+.62*h,.66*h,m,1.1,20,e)
for _ in range(9000):
    if len(done)>150: break
    x,y=rn.uniform(-9,34),rn.uniform(-18,31); dr=np.hypot(*(allp-[x,y]).T).min()
    if dr<1.55 or dr>8.5: continue
    if math.hypot(x-DP[0],y-DP[1])<2.4: continue
    if np.hypot(x-HO[0],y-HO[1])<2.9 or (abs(x-HO[0]-.4)<1.9 and -4.4<y-HO[1]<0): continue
    h=rn.uniform(.75,1.35)
    if any(math.hypot(x-a,y-b)<.62*(h+k)+.55 for a,b,k in done): continue
    done.append((x,y,h))
    _h=float(head(SD+2.6))-math.pi/2; _q=np.array([x,y])-DP; _u=_q@[math.cos(_h),math.sin(_h)]      # the deer's way stays free
    if -3<_u<4.6 and abs(_q@[-math.sin(_h),math.cos(_h)])<1.35: continue
    if abs(x-HO[0]-.6)<2.6 and -8.5<y-HO[1]<0 and dr<4: continue
    tree(x,y,h,treeM[rn.randrange(3)],rn.random()<0)
# ------------------------------------------------------------ the house
wl=mat('hw',(.86,.84,.80),.7); rf=mat('hr',(.10,.14,.24),.6); H=empty('house'); H.location=(*HO,0); H.rotation_euler=(0,0,math.radians(-74)); H.scale=(.86,)*3; box('hb',0,0,0,2.5,2.1,1.25,wl,.04,par=H); gable('hg',0,0,1.25,2.5,2.1,1.0,rf,0,.16,par=H).rotation_euler=(0,0,0)
o=gable('hw2',0,0,1.24,2.42,2.02,.94,wl,0,0,par=H); box('ch',-.65,.35,1.4,.30,.30,1.0,wl,.02,par=H)
WN=[]
for y in(-.55,.55): o=box('wn',1.255,y,.42,.03,.42,.46,winM,.01,par=H); WN.append(o)
for x in(-.6,.6): o=box('wn',x,-1.055,.42,.46,.03,.46,winM,.01,par=H); WN.append(o)
box('df',1.255,0,0,.05,.70,1.06,white,.01,par=H); box('dr',1.285,0,0,.05,.56,.98,RED,.02,par=H); ball('kn',1.33,.19,.48,.035,bulbM,1.,12,H); box('po',1.36,0,1.14,.26,.95,.06,rf,.02,par=H); box('st',1.62,0,0,.80,1.05,.09,wl,.02,par=H); box('st2',2.10,0,0,.30,.85,.05,wl,.02,par=H); PB=ball('pb',1.36,-.56,.86,.10,bulbM,1.25,18,H)
pl=bpy.data.lights.new('pl','POINT'); pl.color=(1.,.62,.30); pl.shadow_soft_size=.12; plo=link(bpy.data.objects.new('pl',pl)); plo.parent=H; plo.location=(1.80,-.50,.80)
mb=mat('post',(.6,.62,.66),.5); cyl('lp',HO[0]+1.82,HO[1]-2.9,0,.03,.55,mb,0,10); box('lbx',HO[0]+1.82,HO[1]-2.9,.55,.18,.30,.18,RED,.03)
# ------------------------------------------------------------ the car (nose to +x)
CAR=empty('car'); cr=mat('carp',(.80,.14,.035),.25,coat=.8,coat_r=.08); gls=mat('cg',(.02,.03,.045),.08,coat=.5); blk=mat('cb',(.02,.02,.024),.6)
def body(name,secs,m,bv,z0=0.):
    "a lofted box: (x, half width, z low, z high)"
    v=[];f=[]
    for x,w,a,b in secs: v+=[(x,-w,a),(x,w,a),(x,w*.93,b),(x,-w*.93,b)]
    n_=len(secs)
    for i in range(n_-1):
        for j in range(4): f.append((i*4+j,(i+1)*4+j,(i+1)*4+(j+1)%4,i*4+(j+1)%4))
    f+=[(3,2,1,0),tuple((n_-1)*4+j for j in range(4))]; o=mesh(name,v,f,[m],sharp=50); bpy.context.view_layer.objects.active=o; import bmesh; b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free(); bev(o,bv,5,25); o.parent=CAR; o.location=(0,0,z0); return o
body('low',[(-1.02,.44,.20,.52),(-.92,.48,.15,.60),(-.2,.50,.13,.60),(.45,.49,.13,.56),(.90,.46,.14,.48),(1.02,.40,.18,.40)],cr,.075); body('cab',[(-.78,.40,.54,.62),(-.56,.39,.54,.90),(.10,.38,.54,.92),(.50,.40,.52,.60)],gls,.055); body('roof',[(-.60,.375,.86,.925),(-.45,.375,.88,.955),(.02,.37,.88,.965),(.14,.36,.86,.925)],cr,.03)
WH=[]
for x in(-.62,.62):
    for g in(-1,1): e=empty('w',CAR); e.location=(x,g*.43,.19); o=cyl('w',0,0,-.07,.19,.14,blk,.03,40,par=e); o.rotation_euler=(math.pi/2,0,0); o.location=(0,.07,0); o2=cyl('h',0,0,0,.10,.02,rm,.01,24,par=e); o2.rotation_euler=(math.pi/2,0,0); o2.location=(0,g*.075+(.02 if g>0 else 0),0); WH.append(e)
hlm=glow('hl',(.7,.7,.7),(1.,.86,.62),.2); tlm=glow('tl',(.25,.02,.015),(1.,.04,.02),.3); HLs=[];SPT=[];TLs=[]
for g in(-1,1):
    HLs.append(box('hl',.985,g*.29,.33,.05,.17,.09,hlm,.02,par=CAR)); TLs.append(box('tl',-1.0,g*.32,.40,.05,.20,.07,tlm,.015,par=CAR))
    l=bpy.data.lights.new('sp','SPOT'); l.color=(1.,.80,.55); l.spot_size=math.radians(86); l.spot_blend=1.; l.shadow_soft_size=.12; o=link(bpy.data.objects.new('sp',l)); o.parent=CAR; o.location=(1.10,g*.29,.62); o.rotation_mode='QUATERNION'; o.rotation_quaternion=V((1,g*.03,-.115)).normalized().to_track_quat('-Z','Y'); SPT.append(l)
# ------------------------------------------------------------ the deer: walks on, looks, walks off
dm=mat('deer',(.40,.185,.085),.85); dl=mat('deerl',(.80,.72,.60),.85); dk=mat('deerd',(.055,.035,.028),.4); am=mat('ant',(.62,.50,.36),.6)
DE=empty('deer'); DE.scale=(1.2,)*3
def join(name,parts,m,par,vox=.018):
    "closed bits melted into one skin"
    vs=[];fs=[];k=0
    for o in parts:
        o.parent=None; M=o.matrix_basis.copy(); vs+=[tuple(M@v.co) for v in o.data.vertices]; fs+=[tuple(k+i for i in p.vertices) for p in o.data.polygons]; k=len(vs); bpy.data.objects.remove(o)
    o=mesh(name,vs,fs,[m]); md=o.modifiers.new('r','REMESH'); md.mode='VOXEL'; md.voxel_size=vox; md.use_smooth_shade=True; md=o.modifiers.new('s','SMOOTH'); md.factor=.5; md.iterations=6; o.parent=par; return o
def egg_(p,r,rot=(0,0,0)): o=ball('x',0,0,0,1.,dm); o.scale=r; o.location=p; o.rotation_euler=rot; return o
def limb(a,b,r1,r2):
    a,b=V(a),V(b); n_=9; o=lathe('x',[(0,0)]+[(r1+(r2-r1)*j/(n_-1),(b-a).length*j/(n_-1)) for j in range(n_)]+[(0,(b-a).length)],seg=20,m=dm); o.rotation_mode='QUATERNION'; o.rotation_quaternion=(b-a).to_track_quat('Z','Y'); o.location=a; bpy.context.view_layer.update(); return o
def basis(o): bpy.context.view_layer.update(); return o
join('body',[egg_((0,0,.66),(.36,.155,.175)),egg_((.20,0,.68),(.19,.15,.18)),egg_((-.22,0,.68),(.19,.155,.18)),limb((.26,0,.70),(.44,0,1.00),.115,.070)],dm,DE)
o=ball('tail',-.41,0,.74,.075,dl,1.25,16,DE); TAIL=o
HD=empty('head',DE); HD.location=(.45,0,1.02)
join('hd',[egg_((.02,0,.03),(.105,.085,.09)),egg_((.13,0,-.005),(.10,.052,.05))],dm,HD,.012); ball('ns',.225,0,.0,.026,dk,1.,12,HD); [ball('ey',.075,g*.075,.055,.017,dk,1.,12,HD) for g in(-1,1)]
EA=[]
for g in(-1,1):
    o=ball('er',0,0,0,1.,dm,1.,14,HD); o.scale=(.022,.042,.085); o.location=(-.03,g*.115,.105); o.rotation_euler=(-g*.95,0,0); EA.append((o,g))
    A=[(-.01,g*.035,.09),(-.05,g*.09,.20),(-.03,g*.135,.31),(.02,g*.13,.40)]; tube('an',np.array(make_interp_spline([0,1,2,3],np.array(A),k=2)(np.linspace(0,3,14))),.013,am,8).parent=HD; tube('an',np.array([(-.04,g*.12,.27),(.04,g*.155,.33)]),.011,am,8).parent=HD
LG=[]
for x,g,ph in((.22,-1,0.),(.22,1,.5),(-.25,-1,.75),(-.25,1,.25)):
    e=empty('hip',DE); e.location=(x,g*.085,.62); k=empty('knee',e); k.location=(0,0,-.30)
    join('th',[limb((0,0,.05),(0,0,-.31),.062,.036)],dm,e,.012); join('sh',[limb((0,0,.02),(0,0,-.27),.035,.022)],dm,k,.010); o=cyl('hf',0,0,-.32,.030,.06,dk,.006,14,par=k); LG.append((e,k,ph))
def walk(t):
    "how far it has walked, head turn, leg swing"
    d=float(DW(t)); v=min(1,abs(float(DW(t+.03)-DW(t-.03)))/.06/.55); return d,v
DW=sp((0,-1.9),(5.3,-1.9),(6.5,-.12),(6.75,0.),(7.35,0.),(7.6,.10),(8.6,1.75),(9.4,2.9),(14.,2.9))
LOOK=sp((0,0.),(6.3,0.),(6.6,1.),(7.45,1.),(7.75,0.),(14.,0.)); dh=float(head(SD+2.6)); DN=np.array([math.cos(dh-math.pi/2),math.sin(dh-math.pi/2)])
def deer(t):
    d,v=walk(t); on=5.0<t<9.6; p=DP+DN*d; DE.location=(*p,.03); DE.rotation_euler=(0,0,dh-math.pi/2); lk_=float(LOOK(t))
    HD.rotation_euler=(0,.10-.16*lk_,-math.radians(82)*lk_)
    for o,g in EA: fl=max(0,math.sin((t-6.95)*22))*(6.95<t<7.09)*(g>0); o.rotation_euler=(-g*(.95-.55*fl),0,0)
    TAIL.rotation_euler=(0,.5*max(0,math.sin((t-7.1)*20))*(7.1<t<7.42),0)
    for e,k,ph in LG: a=TAU*(d/.62+ph); e.rotation_euler=(0,-.42*math.sin(a)*v,0); k.rotation_euler=(0,.75*max(0,math.cos(a))*v,0)
    for o in DE.children_recursive: o.hide_render=not on
# rain
rainm=mat('rn',(.62,.75,1.),.1,alpha=.55,emit=.25,ecol=(.55,.70,1.)); RN=[]; rr=random.Random(2)
for i in range(130): o=lathe('r',[(0,0),(.010,.03),(.010,.42),(0,.48)],seg=6,m=rainm); RN.append((o,rr.uniform(-4.2,4.2),rr.uniform(-5.5,8.),rr.uniform(0,1),rr.uniform(9,11)))
def hue(s_,t):
    k=(s_-TS[0])/(TS[1]-TS[0]); a=np.array([(1.,.16,.30),(.62,.16,1.),(.10,.38,1.),(.05,.75,1.)]); x=np.clip(k,0,1)*3; i=min(2,int(x)); return a[i]+(a[i+1]-a[i])*(x-i)
from scipy.ndimage import gaussian_filter1d
TT=np.arange(0,DUR,1/60); HH=np.unwrap(head(np.array([float(SS(x)) for x in TT])+1.3)); HH=gaussian_filter1d(HH,17,mode='nearest'); TURN=HH[-1]-HH[0]
def update(t):
    t=t%DUR; deer(t); dsl.energy=5.2*smooth(t,5.95,6.7)*(1-.85*smooth(t,8.0,8.9)); s_=float(SS(t)); p=pos(s_); h=float(head(s_)); w=float(WARMT(t)); r=float(RAIN(t)); mx=lambda a,b: tuple(x+(y-x)*w for x,y in zip(a,b))
    gc.default_value=(*mx((.040,.085,.215),(.66,.31,.13)),1); W.inputs[0].default_value=(*mx((.30,.45,1.),(1.,.70,.48)),1); W.inputs[1].default_value=.24+.22*w; sl.energy=1.15+1.3*w-.5*r; sl.color=mx((.55,.70,1.),(1.,.62,.34)); rb.inputs['Roughness'].default_value=.55-.38*r
    CAR.location=(*p,.030); CAR.rotation_euler=(.03*math.sin(t*9)*0,0,h); 
    for e in WH: e.rotation_euler=(0,s_/.19,0)
    on=smooth(t,.03,.12)*(1-smooth(t,13.36,13.48)); [setc(o,9*on) for o in HLs]; br=max(smooth(t,11.8,12.0)*(1-smooth(t,13.4,13.5)),smooth(t,6.15,6.25)*(1-smooth(t,8.1,8.2))); [setc(o,(1.6+5*br)*on) for o in TLs]
    for l in SPT: l.energy=1500*on
    CARS.outputs[0].default_value=s_; GS.outputs[0].default_value=(1.3*(1-w)+.12*w)
    fl_.energy=2.6*(1-w); fo.rotation_quaternion=(Quaternion((0,0,1),h)@V((.55,.50,-.70))).to_track_quat('-Z','Y'); po=max(w,0); setc(PB,14*po); pl.energy=150*po; [setc(o,2.6*po+.02) for o in WN]
    for o,ss0 in AR: 
        d=ss0-s_; k=(math.exp(-(d/3.4)**2)*1.35+.25)*(1-.72*math.exp(-((d+.15)/1.25)**2)); c=hue(ss0,t); f=k*(1-w); o.color=(*(float(x)*f for x in c),1); o.hide_render=False
    i=min(len(TT)-1,t*60); H_=float(np.interp(i,np.arange(len(TT)),HH)); f=V((math.cos(H_),math.sin(H_),0)); 
    for o,x,y,ph,v in RN:
        z=6.5-((t*v+ph*6.5)%6.5); o.hide_render=r<.03 or ph>r; b=V((*p,0))+f*y+V((f.y,-f.x,0))*x; o.location=(b.x,b.y,z)
    near=smooth(t,12.0,13.2)+1-smooth(t,0.,1.3); el=math.radians(50); dist=21.+2.6*near; tg=V((*p,.2))+f*(1.15+.75*near)+V((-f.y,f.x,0))*(1.55*near); aim(cam,tg-f*math.cos(el)*dist+V((0,0,math.sin(el)*dist)),tg)
for o in CAR.children_recursive:
    if o.type=='MESH': GLO.objects.link(o)
DC=bpy.data.collections.new('only the deer'); XC=bpy.data.collections.new('not the deer')
for o in DE.children_recursive:
    if o.type=='MESH': DC.objects.link(o); XC.objects.link(o)
for c in XC.collection_objects: c.light_linking.link_state='EXCLUDE'
for o in CAR.children_recursive:
    if o.type=='LIGHT': o.light_linking.receiver_collection=XC
dsl=bpy.data.lights.new('ds','SUN'); dsl.angle=math.radians(12); dsl.color=(1.,.84,.62); dso=link(bpy.data.objects.new('ds',dsl)); dso.rotation_mode='QUATERNION'; dso.light_linking.receiver_collection=DC
hc=float(head(SD)); dso.rotation_quaternion=V((math.cos(hc),math.sin(hc),-.30)).to_track_quat('-Z','Y')
if __name__=='__main__': run(update,'/tmp/toy/dr')
