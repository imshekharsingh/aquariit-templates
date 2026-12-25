"""Air fryer, or the oven you already have?  python3 af.py still <t,..> <pct> [spp] | anim <a> <b> <spp> <part> <parts>"""
import sys,os,time,shutil; ARGV=sys.argv; sys.argv=[ARGV[0]]; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'techlook'))
from pad_parts import *
from soft import woven,cushion,loop
from soft import woven,cushion,loop
FPS=24; DUR=28.6; N_=round(DUR*FPS); e=lambda t,a,b: float(smooth_np((t-a)/(b-a))); mix=lambda a,b,k: np.array(a,float)*(1-k)+np.array(b,float)*k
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
CRM=sm('crm',(.90,.84,.72),.45,.2); 
def fine(m,lo,hi,sc=3.):
    "a moulded product surface: a grain too small to count and a shine that is not the same everywhere"
    k=N(m); co=k.n('ShaderNodeTexCoord').outputs['Object']; k.l(k.ramp(k.n('ShaderNodeTexNoise',{'Vector':co,'Scale':sc,'Detail':5.}).outputs[0],[(.3,(lo,)*3),(.7,(hi,)*3)]),k.b.inputs['Roughness']); return nbump(m,260,.08,.0012)
BODY=fine(mat('afb',(.022,.025,.031),.4,coat=.25,coat_r=.18),.38,.44); GAP=mat('gap',(.004,.004,.005),.9); ALU=mat('alu',(.62,.63,.65),.28,1.,aniso=.6); GLO=mat('glo',(.006,.007,.009),.06,coat=1.,coat_r=.03); area('soft',(-5,-9,9),(0,0,3),7,150,(1,.93,.84),sy=1.5)
INS=mat('ins',(.16,.17,.18),.42,.6); LIN=mat('lin',(.62,.60,.56),.42,.35); GLOW=emis('coil',(1.,.10,.008),1.5); PAL=emis('air',(.80,.95,1.),.95); REDH=OR
FRY=mat('fry',(.95,.55,.13),.48,sss=.12,coat=.15); k_=N(FRY); k_.l(k_.ramp(k_.n('ShaderNodeTexNoise',{'Vector':k_.n('ShaderNodeTexCoord').outputs['Object'],'Scale':2.2,'Detail':4.}).outputs[0],[(.30,(.62,.22,.03)),(.62,(1.,.62,.16))]),k_.b.inputs['Base Color']); nbump(FRY,30,.18,.01)
R_=np.random.default_rng(5)
def fries(n,cx,cy,z,hw,hd,lift=.0,flat=False,yaw=None):
    for i in range(n):
        l=R_.uniform(.95,1.35); o=lib.rbox('fr',l,.17,.17,.03,FRY,.03); o.rotation_mode='XYZ'
        if flat: o.location=(cx+(i%2-.5)*hw,cy-hd+2*hd*(i//2+.5)/(n/2)+R_.uniform(-.03,.03),z); o.rotation_euler=(R_.uniform(-.1,.1),0,R_.uniform(-.13,.13))
        else: o.location=(cx+R_.uniform(-hw,hw),cy+R_.uniform(-hd,hd),z+R_.uniform(0,1)**1.3*lift); o.rotation_euler=(R_.uniform(-.5,.5),R_.uniform(-.55,.55),R_.uniform(0,3.14))
# ---- the air fryer, with a drawer that slides out
d_=group('af'); sculpt('afs',U(.05,cushion((0,0,2.05),(1.62,1.70,1.90),.62,(.03,.02,.05))),(-2,-2.1,-.1),(2,2.1,4.3),.05,BODY); lathe('aft',[(0,4.06),(.95,4.04),(1.02,3.99),(1.02,3.9),(0,3.9)],m=INS); [lathe('afv',[(.18+.17*i,4.05),(.24+.17*i,4.05),(.24+.17*i,4.078),(.18+.17*i,4.078)],m=DARK) for i in range(4)]
q=bpy.data.curves.new('dsp','FONT'); q.body='180\u00b0'; q.font=bpy.data.fonts.load(f'{HERE}/../../cover/InterDisplay-Bold.otf'); q.size=.34; q.align_x='CENTER'; q.align_y='CENTER'; q.materials.append(emis('dspm',(1.,.62,.30),3.)); w_=link(bpy.data.objects.new('dsp',q)); w_.location=(0,-1.835,3.25); sculpt('tp',cushion((0,-1.66,3.22),(1.12,.13,.40),.12,(0,.02,0)),(-1.3,-1.9,2.7),(1.3,-1.4,3.8),.03,GLO); w_.rotation_euler=(math.pi/2,0,0)
for x in(-1.1,1.1): lathe('aff',[(0,0),(.22,0),(.22,.17),(0,.17)],seg=40,m=DARK).location=(x,-.9,0)
o=lib.rbox('dgp',2.72,.12,2.15,.17,GAP,.01); o.location=(0,-1.62,.50); AF=d_(); d_=group('drawer'); o=lib.rbox('drf',2.62,.30,2.05,.14,BODY,.035); o.location=(0,-1.80,.55); o=lib.rbox('dal',1.30,.05,.055,.02,ALU,.01); o.location=(0,-2.535,1.70); sculpt('drh',rbox((0,-2.22,1.72),(.62,.30,.13),.11),(-.9,-2.7,1.4),(.9,-1.7,2.0),.03,OR)
for a,b,l,w2 in((-1.12,-.45,.08,2.4),(1.12,-.45,.08,2.4)): o=lib.rbox('drs',l,w2,1.15,.03,INS,.01); o.location=(a,b,.62)
o=lib.rbox('drb',2.3,.08,1.15,.03,INS,.01); o.location=(0,.72,.62); o=lib.rbox('drg',2.3,2.4,.08,.03,INS,.01); o.location=(0,-.45,.60); fries(95,0,-.45,.80,.62,.75,.95); DR=d_(); DR.parent=AF
# ---- the same air fryer cut open: a coil, a fan, a basket
d_=group('cut'); CW=2.05
for a in(((-CW,.2,2.5),(.13,1.6,2.45)),((CW,.2,2.5),(.13,1.6,2.45)),((0,1.75,2.5),(2.18,.13,2.45)),((0,.2,.12),(2.18,1.6,.13)),((0,.2,4.9),(2.18,1.6,.13))): sculpt('cs',rbox(a[0],a[1],.12),tuple(np.array(a[0])-a[1]-.1),tuple(np.array(a[0])+a[1]+.1),.05,BODY)
th=np.linspace(0,2*math.pi*3.5,260); r_=np.linspace(.35,1.35,260); EDG=[(-CW,-1.41,.12),(-CW,-1.41,4.9),(CW,-1.41,4.9),(CW,-1.41,.12)]; tube('edg',loop((0,-1.41,2.51),(2.05,2.39),.12,(0,2)),.10,OR,seg=12); o=lib.rbox('bkp',3.9,.06,4.6,.05,LIN,.01); o.location=(0,1.60,.2); [setattr(lib.rbox('bks',.05,2.9,4.6,.02,LIN,.01),'location',(x,.15,.2)) for x in(-1.90,1.90)]; area('inl',(0,-1.0,4.6),(0,.6,1.0),1.6,90,(1,.80,.60)); tube('coi',[(a*math.cos(b),.35+.72*a*math.sin(b),3.72) for a,b in zip(r_,th)],.055,GLOW,seg=12)
for x in(-1.55,1.55): o=lib.rbox('bw',.05,2.0,1.25,.02,STEEL,.01); o.location=(x*.86,.35,.95)
for y in np.linspace(-.6,1.3,9): tube('bg',[(-1.33,y,.95),(1.33,y,.95)],.035,STEEL,seg=8)
fries(60,0,.30,1.14,.72,.68,.75); CUT=d_(); d_=group('fan'); q=names()
for i in range(5): o=sculpt('bl',rbox((.52,0,0),(.42,.21,.05),.05),(0,-.4,-.2),(1.1,.4,.2),.03,STEEL); o.rotation_euler=(.42,0,2*math.pi*i/5); o.rotation_mode='XYZ'
lathe('hub',[(0,-.12),(.17,-.12),(.17,.16),(0,.16)],seg=48,m=OR); FAN=d_(); FAN.parent=CUT; FAN.location=(0,.0,4.28); FAN.scale=(1.25,)*3; FAN.rotation_mode='XYZ'
def closed(P,n=400):
    P=np.array(P+[P[0]],float); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; u=np.linspace(0,L[-1],n); Q=np.stack([np.interp(u,L,P[:,i]) for i in range(3)],1); k=25; W=np.stack([np.convolve(np.r_[Q[-k:,i],Q[:,i],Q[:k,i]],np.ones(k)/k,'same')[k:-k] for i in range(3)],1); return W
q=closed([(1.62,-.35,4.12),(1.66,-.35,.50),(-1.66,-.35,.50),(-1.62,-.35,4.12)],240); LAP=np.vstack([q,q[1:]])
AIRM=bpy.data.materials.new('airs'); AIRM.use_nodes=True; nt=AIRM.node_tree; nt.nodes.clear(); a_,b_,c_,d_o=[nt.nodes.new(x) for x in('ShaderNodeEmission','ShaderNodeBsdfTransparent','ShaderNodeMixShader','ShaderNodeOutputMaterial')]; a_.inputs[0].default_value=(1.,.72,.45,1); a_.inputs[1].default_value=1.1; c_.inputs[0].default_value=.62; nt.links.new(b_.outputs[0],c_.inputs[1]); nt.links.new(a_.outputs[0],c_.inputs[2]); nt.links.new(c_.outputs[0],d_o.inputs[0])
tc=bpy.data.curves.new('tap','CURVE'); sp=tc.splines.new('POLY'); sp.points.add(20); [setattr(p,'co',(u,.02+.98*math.sin(math.pi*u**.7)**1.2,0,1)) for p,u in zip(sp.points,np.linspace(0,1,21))]; TAP=link(bpy.data.objects.new('tap',tc)); AIR=[]
for i in range(4):
    c=bpy.data.curves.new('air','CURVE'); c.dimensions='3D'; c.bevel_depth=.085; c.bevel_resolution=6; c.use_fill_caps=True; c.taper_object=TAP; c.use_map_taper=True; sp=c.splines.new('POLY'); sp.points.add(len(LAP)-1); sp.points.foreach_set('co',np.c_[LAP+np.array([0,.25*(i%2),0]),np.ones(len(LAP))].ravel()); c.materials.append(AIRM); o=link(bpy.data.objects.new('air',c)); o.visible_shadow=False; AIR.append(o)
def air(t,on=True,k=1.):
    for i,o in enumerate(AIR): o.hide_render=not on; o.data.bevel_depth=.085*max(k,.01); u=(i/4+t*.30)%1; o.data.bevel_factor_start=u/2; o.data.bevel_factor_end=u/2+.075
# ---- the oven: a dark glass door, a strip of controls
d_=group('oven'); CVO=mat('cvo',(.070,.072,.080),.40,.3,coat=.2); WX,W0,W1=2.30,.80,3.20
for x,w in((-2.9,.40),(2.9,.40)): o=lib.rbox('ovb',w,3.0,5.6,.03,CRM,.03); o.location=(x,1.5,0)
o=lib.rbox('ovt',5.38,3.0,1.42,.03,CRM,.03); o.location=(0,1.5,4.18); o=lib.rbox('ovu',5.38,3.0,.30,.03,CRM,.03); o.location=(0,1.5,0)
for x in(-2.78,2.78): o=lib.rbox('ovl',.10,2.9,3.9,.02,CVO,.01); o.location=(x,1.5,.28)
o=lib.rbox('ovk_',5.6,.10,3.9,.02,CVO,.01); o.location=(0,2.9,.28); [setattr(lib.rbox('ovf',5.6,2.9,.10,.02,CVO,.01),'location',(0,1.5,z)) for z in(.28,4.08)]
[setattr(lib.rbox('ods',.54,.20,W1-W0-.004,.04,BODY,.012),'location',(x,-.08,W0+.002)) for x in(-WX-.27,WX+.27)]; o=lib.rbox('odt',5.68,.20,.92,.04,BODY,.03); o.location=(0,-.08,W1); o=lib.rbox('odb',5.68,.20,.46,.04,BODY,.03); o.location=(0,-.08,.34)
OGL=bpy.data.materials.new('ogl'); OGL.use_nodes=True; nt=OGL.node_tree; nt.nodes.clear(); a_,b_,c_,f_,o_=[nt.nodes.new(x) for x in('ShaderNodeBsdfTransparent','ShaderNodeBsdfGlossy','ShaderNodeMixShader','ShaderNodeFresnel','ShaderNodeOutputMaterial')]; a_.inputs[0].default_value=(.62,.50,.42,1); b_.inputs[1].default_value=.04; f_.inputs[0].default_value=1.45; nt.links.new(f_.outputs[0],c_.inputs[0]); nt.links.new(a_.outputs[0],c_.inputs[1]); nt.links.new(b_.outputs[0],c_.inputs[2]); nt.links.new(c_.outputs[0],o_.inputs[0])
o=lib.rbox('ogw',2*WX+.06,.03,W1-W0+.06,.05,OGL,.005); o.location=(0,-.10,W0-.03); area('ovlamp',(0,1.5,3.95),(0,1.6,.4),3.6,120,(1,.50,.20),sy=1.6)
for z in(1.42,2.38):
    for y in np.linspace(.35,2.6,8): tube('owr',[(-2.7,y,z),(2.7,y,z)],.028,STEEL,seg=8)
    [tube('owr',[(-2.7,y,z),(2.7,y,z)],.045,STEEL,seg=8) for y in(.28,2.7)]
fries(20,-1.05,1.35,1.54,1.15,.95,0,True); fries(20,1.25,1.35,1.54,1.15,.95,0,True)
tube('ovh',[(-2.2,-.56,3.74),(2.2,-.56,3.74)],.085,ALU); [tube('ovk',[(x,-.56,3.74),(x,-.15,3.74)],.06,ALU) for x in(-2.,2.)]

for x in(-1.5,0,1.5): o=lathe('okr',[(.29,0),(.33,0),(.33,.03),(.29,.03)],seg=64,m=ALU); o.rotation_euler=(math.pi/2,0,0); o.location=(x,0,4.80); o=lathe('ok',[(0,.24),(.235,.24),(.25,.225),(.27,.0),(0,0)],seg=64,m=BODY); o.rotation_euler=(math.pi/2,0,0); o.location=(x,0,4.80)
OV=d_()
d_=group('kit'); CAB=sm('cab',(.055,.20,.19),.42,.2); TOP=mat('top',(.62,.34,.15),.4,coat=.3); nbump(TOP,9,.15,.008)
for x in(-6.3,6.3): o=lib.rbox('cab',6.1,3.0,5.6,.08,CAB,.04); o.location=(x,1.5,0); o=lib.rbox('cad',5.7,.14,5.2,.08,CAB,.05); o.location=(x,-.06,.2)
[tube('cah',[(x,-.42,4.2),(x,-.42,2.6)],.09,STEEL) for x in(-4.0,4.0)]; o=lib.rbox('wt',19,3.7,.42,.06,TOP,.04); o.location=(0,1.3,5.62); KIT=d_()
KX,KZ=0.,4.86
def sym(kind,c,s_,m):
    X,Z=c; T=lambda P: [(X+s_*a,-.045,Z+s_*b) for a,b in P]
    if kind=='line': tube('sy',T([(-.5,.45),(.5,.45)]),.05*s_,m); tube('sy',T([(-.5,-.45),(.5,-.45)]),.05*s_,m)
    if kind=='grill': tube('sy',T([(-.55,.30),(-.35,.0),(-.15,.30),(.05,.0),(.25,.30),(.45,.0)]),.05*s_,m)
    if kind=='fan':
        tube('sy',T([(.62*math.cos(a),.62*math.sin(a)) for a in np.linspace(0,2*math.pi,60)]),.05*s_,m)
        for a in np.arange(3)*2*math.pi/3+math.pi/2: tube('sy',T([(x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a)) for x,y in((0,0),(.18,.13),(.38,.14),(.46,.02),(.34,-.07),(.16,-.05),(0,0))]),.062*s_,m)
FANM=mat('fanm',(.05,.06,.07),.4,emit=0.,ecol=(1.,.10,.008)); FE=FANM.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; FC=FANM.node_tree.nodes['Principled BSDF'].inputs['Base Color']
d_=group('panel'); o=lib.rbox('pan',6.4,.5,6.2,.1,CRM,.05); o.location=(0,.25,-3.1); lathe('rg',[(1.02,0),(1.10,0),(1.10,.05),(1.02,.05)],m=STEEL).rotation_euler=(math.pi/2,0,0)
for kd,a,m in(('line',150,DARK),('grill',90,DARK),('fan',30,FANM)): sym(kd,(1.75*math.cos(math.radians(a)),1.75*math.sin(math.radians(a))),.80,m)
PN=d_(); d_=group('knob'); lathe('kb',[(0,.62),(.80,.62),(.88,.54),(.92,.0),(0,0)],m=BODY).rotation_euler=(math.pi/2,0,0); o=lib.rbox('km',.10,.05,.55,.03,OR,.01); o.location=(0,-.63,.22); KN=d_(); KN.parent=PN; PN.location=(0,0,4.)
# ---- a wire rack over a tray
d_=group('rack'); o=lib.rbox('try',5.2,3.7,.10,.25,INS,.03); o.location=(0,0,.05)
for a,b,c,d in((0,1.85,5.2,.10),(0,-1.85,5.2,.10),(2.6,0,.10,3.7),(-2.6,0,.10,3.7)): o=lib.rbox('trs',c,d,.42,.04,INS,.03); o.location=(a,b,.05)
for x in np.linspace(-2.35,2.35,20): tube('rw',[(x,-1.65,.95),(x,1.65,.95)],.028,STEEL,seg=8)
for y in(-1.65,0,1.65): tube('rw',[(-2.45,y,.93),(2.45,y,.93)],.045,STEEL,seg=8)
for x in(-2.3,2.3):
    for y in(-1.6,1.6): tube('rl',[(x,y,.93),(x,y,.12)],.045,STEEL,seg=8)
fries(18,-1.25,0,1.0,1.15,1.45,0,True); fries(18,1.25,0,1.0,1.15,1.45,0,True); RK=d_()
d_=group('cav'); CV=mat('cv',(.10,.105,.12),.38,.3,coat=.2)
for c,h in(((-3.05,1.9,1.9),(.16,2.6,2.1)),((3.05,1.9,1.9),(.16,2.6,2.1)),((0,4.3,1.9),(3.2,.16,2.1)),((0,1.9,-.04),(3.2,2.6,.16)),((0,1.9,3.95),(3.2,2.6,.16))): sculpt('cw',rbox(c,h,.10),tuple(np.array(c)-h-.1),tuple(np.array(c)+h+.1),.06,CV)
tube('cf',loop((0,-.72,1.88),(3.06,2.07),.16,(0,2)),.17,CRM,seg=16); [tube('cr',[(x,-.5,z),(x,4.0,z)],.05,STEEL) for x in(-2.85,2.85) for z in(1.75,2.7)]; o=lathe('fg',[(1.02,0),(1.12,0),(1.12,.08),(1.02,.08)],m=GLOW,seg=100); o.rotation_euler=(math.pi/2,0,0); o.location=(0,4.08,2.45)
area('cvl',(0,1.0,3.6),(0,1.6,.5),2.6,150,(1,.62,.30)); o=lib.rbox('cp',6.45,2.6,1.5,.10,CRM,.05); o.location=(0,.62,4.10); [setattr(o,'location',(x,-.70,4.86)) or setattr(o,'rotation_euler',(math.pi/2,0,0)) for x,o in((x,lathe('ck',[(0,.2),(.26,.2),(.30,.0),(0,0)],seg=48,m=BODY)) for x in(-1.6,0,1.6))]; o=lib.rbox('cd',6.0,3.5,.20,.10,BODY,.05); o.location=(0,-2.65,0); CAV=d_()
d_=group('fan2')
for i in range(5): o=sculpt('b2',rbox((.48,0,0),(.38,.20,.05),.05),(0,-.4,-.2),(1.,.4,.2),.03,STEEL); o.rotation_mode='XYZ'; o.rotation_euler=(.42,0,2*math.pi*i/5)
FN2=d_(); FN2.parent=CAV; FN2.location=(0,3.9,2.45)
# ---- what each one uses: one block against three
d_=group('blocks'); BLK=[]
for i in range(4): o=lib.rbox('bk',.90,.90,.90,.10,OR if i==0 else CRM,.05); BLK.append((o,1.22 if i==0 else 3.03,6.04+.91*max(0,i-1)))
WF=bpy.data.fonts.load(f'{HERE}/../../cover/InterDisplay-Bold.otf'); WI=mat('wink',(.02,.035,.04),.5)
for w,x in(('Air fryer',1.22),('Oven',3.03)): o=lib.rbox('lc',1.66,.07,.66,.05,CRM,.03); o.location=(x,-.60,5.40); c=bpy.data.curves.new('lb','FONT'); c.body=w; c.font=WF; c.size=.41; c.align_x='CENTER'; c.align_y='CENTER'; c.materials.append(WI); o=link(bpy.data.objects.new('lb',c)); o.rotation_euler=(math.pi/2,0,0); o.location=(x,-.642,5.745)
BK=d_()
PT=group('plant'); lathe('pot',[(0,0),(.62,0),(.80,1.15),(.86,1.15),(.86,1.32),(.74,1.32),(.70,1.05),(0,1.05)],m=OR); LEAF=sm('leaf',(.03,.30,.10),.45,.3)
for i in range(9): a=2*math.pi*i/9+.3; h=1.5+.5*(i%3); o=sculpt('lf',cushion((0,0,.62),(.24,.05,.62),.045),(-.4,-.2,-.2),(.4,.2,1.5),.03,LEAF); o.rotation_mode='XYZ'; o.rotation_euler=(.35+.28*(i%3),0,a); o.location=(0,0,1.0)
OVL=bpy.data.objects['ovlamp']; OVE=OVL.data.energy; PT=PT(); ALL=(AF,CUT,OV,PN,RK,BK,PT,KIT,CAV)
SHOTS=(0,3.3,9.4,13.2,18.4,24.2,28.6)
def frame(t):
    i=min(sum(t>=x-1e-6 for x in SHOTS)-1,len(SHOTS)-2); tl=t-SHOTS[i]; L=SHOTS[i+1]-SHOTS[i]; q=e(tl,-.3,L); [show(o,False) for o in ALL]; air(t,False); AF.location=(0,0,0); AF.scale=OV.scale=(1,1,1); OV.location=(0,0,0); RK.scale=(1,1,1); RK.location=(0,0,0); DR.location=(0,0,0)
    OVL.data.energy=OVE
    if i==0:                                             # the choice itself: the air fryer opens on the counter, then the oven under it lights up
        show(AF,True); show(OV,True); show(KIT,True); on=e(tl,1.75,2.45); OVL.data.energy=OVE*(.02+.98*on); AF.scale=(.98,)*3; AF.location=(-.15,1.35,6.04); DR.location=(0,-2.1*e(tl,.35,1.35),0); far(mix((0,-.2,6.95),(0,-.2,5.80),e(tl,1.3,2.9)),mix(-17,-12,q),mix(25,22,e(tl,1.3,2.9)),mix(7.4,8.0,e(tl,1.3,2.9)),fs=1.5)
    elif i==1: show(CUT,True); air(tl,tl>2.8,e(tl,2.8,3.6)); FAN.rotation_euler=(.42,0,-14*max(tl-.9,0)); far((0,0,3.05),mix(-9,-4,q),mix(13,10,q),mix(5.7,5.3,q),fs=1.2)
    elif i==2: show(PN,True); k=e(tl,1.3,2.2); KN.rotation_euler=(0,math.radians(60*k),0); g=e(tl,2.1,2.5); FE.default_value=1.4*g; FC.default_value=(.05+.9*g,.06+.05*g,.07-.06*g,1); far((0,0,4.65),mix(-10,-5,q),mix(9,7,q),mix(5.4,4.9,q),fs=1.0)
    elif i==3: show(RK,True); show(CAV,True); k=e(tl,.9,2.3); RK.location=(0,-2.4+4.0*k,.22); FN2.rotation_euler=(math.pi/2,-13*tl,0); far(mix((0,-.8,3.0),(0,-.6,3.0),q),mix(-9,-4,q),mix(19,16,q),mix(7.6,7.2,q),fs=1.2)
    elif i==4:
        show(AF,True); show(OV,True); show(KIT,True); show(BK,True); AF.scale=(.86,)*3; AF.location=(-1.35,1.1,6.04)
        for j,(o,x,z) in enumerate(BLK): b=3.3 if j==0 else 3.75+.35*j; u=e(tl,b,b+.3); o.location=(x,.35,z+1.3*(1-u)); o.hide_render=bool(u<=0)
        far((0,0,5.40),mix(-6,-2,q),mix(10,8,q),mix(8.2,7.9,q),fs=1.5)
    else:
        show(OV,True); show(KIT,True); AF.scale=(.86,)*3; k=e(tl,1.2,2.2); show(AF,k<1); show(PT,tl>2.3); AF.location=(-1.35-7*k,1.1,6.04); u=e(tl,2.3,3.3); PT.location=(-.7+6.5*(1-u),1.0,6.04); PT.scale=(1.15,)*3; far((0,0,5.40),mix(4,1,q),mix(10,8,q),mix(8.1,7.8,q),fs=1.5)
if __name__=='__main__':
    a=ARGV; pct=int(os.environ.get('BL_PCT','100')); out=os.environ.get('BL_OUT','/tmp/bl')
    if a[1]=='still': D=out+'/zstill'; shutil.rmtree(D,ignore_errors=True); F=[float(x) for x in a[2].split(',')]; pct=int(a[3]); spp=int(a[4]) if len(a)>4 else 8; jobs=[(x,f'{D}/t{x:06.2f}.png') for x in F]
    else: D=out+'/fr_af'; spp=int(a[4]); jobs=[(f/FPS,f'{D}/f{f:04d}.png') for f in range(int(a[2])+int(a[5]),min(int(a[3]),N_),int(a[6]))]
    os.makedirs(D,exist_ok=True); s.render.resolution_x,s.render.resolution_y=1080,1920; s.render.resolution_percentage=pct; s.cycles.samples=spp
    for t,p in jobs:
        if os.path.exists(p): continue
        t0=time.time(); s.frame_set(round(t*FPS)); frame(t); s.render.filepath=p; bpy.ops.render.render(write_still=True); print('FR',p[-9:-4],round(time.time()-t0,2),flush=True)
