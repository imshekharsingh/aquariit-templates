"""Why does your laptop get so loud? The same laptop twice: on a blanket, on a table.  python3 lb.py still <t,..> <pct> [spp] | anim <a> <b> <spp> <part> <parts>"""
import sys,os,time,shutil; ARGV=sys.argv; sys.argv=[ARGV[0]]; HERE_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE_,'techlook'))
_src=open(os.path.join(HERE_,'lap.py')).read().split('# ---- the lid setting')[0]                      # the laptop, inside and out, is the one from the "just close the lid" film
_src=_src.replace("[bpy.data.images.load(f'{HERE}/lap_{q}.png') for q in('desk','plain')]","[bpy.data.images.new(q,8,8) for q in('desk','plain')]"); _av=ARGV; exec(compile(_src,'lap.py','exec')); ARGV=_av
DUR=24.; N_=round(DUR*FPS); bpy.data.objects.remove(SW_ if 0 else [o for o in names() if o.name.startswith('sw_')][0])
def striped(name,a,b,w,axis=0):
    "bed linen: fine weave, broad soft stripes"
    m=woven(name,a,tuple(.72*c for c in a),34.); k=N(m); c0=k.b.inputs['Base Color'].links[0].from_socket; sp=k.n('ShaderNodeSeparateXYZ',{'Vector':k.n('ShaderNodeTexCoord').outputs['Object']}); st=k.ramp(k.math('ADD',k.math('MULTIPLY',k.math('SINE',k.math('MULTIPLY',sp.outputs[axis],2*math.pi/w)),.5),.5),[(.70,(0,0,0)),(.76,(1,1,1))]); mx=k.n('ShaderNodeMix',{'Factor':st,'A':c0,'B':(*b,1)},data_type='RGBA'); k.l(mx.outputs['Result'],k.b.inputs['Base Color']); return m
OAT=striped('oat',(.80,.76,.68),(.20,.33,.52),2.2); PLW=striped('plw',(.80,.76,.68),(.20,.33,.52),1.1); TBL=nbump(mat('tbl',(.56,.42,.36),.42,coat=.3,coat_r=.28),60,.05,.003); WAL=nbump(mat('wal',(.050,.085,.190),.8),40,.10,.006)
ORK=mat('ork',(1.,.17,.012),.36,coat=.6,emit=.15,ecol=(1.,.15,.010)); LOUD,LOE=glow('loud',(1.,.13,.006),.75); CALM,CAE=glow('calm',(.20,.62,.60),.8); SCD=mat('scd',(.006,.016,.020),.25,emit=.5,ecol=(.010,.030,.036))
for f_ in(SCI,): SC.data.materials.clear(); SC.data.materials.append(SCD)
k_=min((o for o in TOP.children if o.name.startswith('k')),key=lambda o:math.hypot(o.location.x-2.38,o.location.y-1.02)); k_.data=k_.data.copy(); k_.data.materials.clear(); k_.data.materials.append(ORK); KEY=k_.name
def twin(o,p=None):
    c=o.copy(); s.collection.objects.link(c); c.parent=p; M={o.name:c}
    for ch in o.children: M.update(twin(ch,c))
    return M
M2=twin(BASE)
class Lap:
    def __init__(k,get): k.base,k.top,k.lid,k.inn,k.fan,k.key=[get(n) for n in('base','top','lid','in','fan',KEY)]; k.keyz=k.key.location.z; k.bars=[]
A=Lap(lambda n:bpy.data.objects[n]); B=Lap(lambda n:M2[n])
NBAR=17
for L,m in((A,LOUD),(B,CALM)):
    for i in range(NBAR): o=lib.rbox('nb',.20,1.,.014,.10,m,.004); o.parent=L.lid; o.location=(-2.72+i*.34,-.27-SH/2,-.012); L.bars.append(o)
# ---- the bed: one cloth from the back, over the front edge and down in folds
BZ,BY=5.6,4.0; AX,AY=-.35,7.0
def puff(x,y,w=2.2,h=.30): g=lambda v: np.sqrt(np.sin(math.pi*v/w)**2+.035)-.17; return h*np.clip(g(x)*g(y)/.70,0,None)**.55
def cloth():
    nx,ns=720,760; X=np.linspace(-11,11,nx); S=np.linspace(0,22,ns); r=.9; V=[]; x,s_=np.meshgrid(X,S)
    L0=12.; arc=r*math.pi/2; y=np.where(s_<L0,BY+r+L0-s_,np.where(s_<L0+arc,BY+r-r*np.sin((s_-L0)/r),BY)); z=np.where(s_<L0,BZ,np.where(s_<L0+arc,BZ-r+r*np.cos((s_-L0)/r),BZ-r-(s_-L0-arc)))
    a=np.clip((s_-L0)/arc,0,1)*math.pi/2; ny_,nz=-np.sin(a),np.cos(a); w=x+.35*np.sin(.7*s_)+.2*np.sin(1.9*s_+1)
    top=puff(w,s_)+.13*np.sin(.7*w+.5*s_)+.03*np.sin(3.1*w+1.7*s_+.4); fall=puff(w,s_,2.2,.24)+(.26*np.sin(.9*w+.4))*np.clip((s_-L0)/5,.15,1)
    k=np.clip((s_-L0+1)/2.5,0,1); k=k*k*(3-2*k); h=top*(1-k)+fall*k
    ca,sa=math.cos(math.radians(9)),math.sin(math.radians(9)); xr,yr=(x-AX)*ca+(y-AY)*sa,-(x-AX)*sa+(y-AY)*ca; qx,qy=np.abs(xr)-W_/2+.15,np.abs(yr)-D_/2+.15; d=np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-.15; d=np.where(s_>L0,9,d)
    g=1/(1+np.exp(-(d-.10)/.07)); h0=h.copy(); h=(-.34)*(1-g)+g*(np.minimum(h,.16+.5*np.clip(d-.3,0,9))+.30*np.exp(-((d-.42)/.42)**2)*(1+.35*np.sin(2.3*x+1.7*y)))
    P=np.stack([x,y+ny_*h,z+nz*h],-1).reshape(-1,3); F=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i)[::-1] for j in range(ns-1) for i in range(nx-1)]
    o=mesh('cloth',P.tolist(),F,[OAT]); o.shape_key_add(name='b'); k2=o.shape_key_add(name='up'); P2=np.stack([x,y+ny_*h0,z+nz*h0],-1).reshape(-1,3); k2.data.foreach_set('co',P2.astype(np.float32).ravel()); return o,k2
CL,CLK=cloth(); PIL_=sculpt('pillow',cushion((0,0,0),(3.3,2.0,.55),.45,(0,0,.62)),(-3.8,-2.5,-1.5),(3.8,2.5,1.5),.07,PLW); PIL_.location=(4.3,12.6,BZ+1.35); PIL_.rotation_euler=(math.radians(38),math.radians(-5),math.radians(-8)); mesh('tbt',[(-40,-40,0),(40,-40,0),(40,6,0),(-40,6,0)],[(0,1,2,3)],[TBL]); mesh('wall',[(-60,19,-20),(60,19,-20),(60,19,60),(-60,19,60)],[(0,1,2,3)],[WAL])
LOC=LOUD.node_tree.nodes['Principled BSDF'].inputs['Base Color']; LOK=LOUD.node_tree.nodes['Principled BSDF'].inputs['Emission Color']
def pl(n,loc,c,e_,r=.4): l=bpy.data.lights.new(n,'POINT'); l.color=c; l.energy=e_; l.shadow_soft_size=r; o=link(bpy.data.objects.new(n,l)); o.location=loc; return o
HEAT=[pl('heat',(AX+sx*3.75,AY+.6,BZ+.25),(1.,.16,.02),0,.25) for sx in(-1,1)]
SLOTS=[]
for L in(A,B):
    for gx in(-2.2,0,2.2):
        for j in range(7): o=lib.rbox('sl',.11,1.7,.012,.054,GAP,.002); o.parent=L.base; o.location=(gx-.75+j*.25,.95,.040); SLOTS.append(o)
def laps(t,loud=1.,open_=105):
    "loud: 1 = racing, 0 = quiet"
    sh=lambda f,p: math.sin(2*math.pi*f*t+p); A.base.location=(AX+.050*loud*sh(5.3,0),AY+.035*loud*sh(6.1,1),BZ-.02+.085*loud*abs(sh(3.7,.4))); A.base.rotation_euler=(.012*loud*sh(4.7,2),.020*loud*sh(4.3,0),math.radians(9)+.014*loud*sh(5.7,.7))
    B.base.location=(.55,-.6,0); B.base.rotation_euler=(0,0,math.radians(9)); A.key.location.z=A.keyz+.05*loud*abs(sh(9.7,.2))
    for L in(A,B): L.lid.rotation_euler=(-math.radians(open_),0,0)
    for i in range(NBAR):
        c=1-abs(i-8)/11; A.bars[i].scale.y=.12+loud*3.1*c*(.45+.55*abs(math.sin(5.3*t+i*1.9)*math.sin(3.1*t+i*.83+1))); B.bars[i].scale.y=.12+.05*c*abs(math.sin(2*t+i))
    for h in HEAT: h.data.energy=95*loud*(.85+.15*sh(3.3,0))
O1=[o for o in names() if o.parent is None and o.name.split('.')[0] in('cloth','base','pillow')]+HEAT
# ---- a fan that grows out of one key: four quarters go to the corners, bars and the round wall grow between them, blades open one after another. Key = 2 wide, fan = 4.9 wide
SLT=mat('slt',(.05,.065,.085),.34,.6); STL=mat('stl',(.62,.64,.68),.26,1.); BLD=mat('bld',(.88,.80,.68),.34,coat=.4,coat_r=.15); GLO,GLE=glow('glo',(1.,.55,.22),5.)
NB=17; STEP=2*math.pi/NB; KH=.34
def bx(w,d,h,r,m,loc=(0,0,0),b=.02,p=None): o=lib.rbox('bx',w,d,h,r,m,b); o.location=loc; o.parent=p; return o
def back(t,a,b,o=1.15): x=min(1,max(0,(t-a)/(b-a))); return 1+(o+1)*(x-1)**3+o*(x-1)**2
def quarter(sx,sy):
    p=[]
    for cx,cy,r_,a0 in((.74,.74,.26,0),(.012,.988,.012,90),(.012,.012,.012,180),(.988,.012,.012,270)): p+=[(cx+r_*math.cos(math.radians(a0+q)),cy+r_*math.sin(math.radians(a0+q))) for q in np.linspace(0,90,11 if r_>.1 else 3)]
    p=[(sx*(x-.5),sy*(y-.5)) for x,y in p]; p=p if sx*sy>0 else p[::-1]; n=len(p); o=mesh('q',[(x,y,0) for x,y in p]+[(x,y,KH) for x,y in p],[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],[ORK],sharp=30); bev(o,.022,4,40); return o
def blade():
    r=np.linspace(.50,1.87,12); th=-.62*((r-.5)/1.37)**1.3; v=[];f=[]
    for ri,a in zip(r,th):
        n_=np.array((-math.sin(a+.35),math.cos(a+.35)))*.024; c=np.array((ri*math.cos(a),ri*math.sin(a)))
        for s_,z in((1,-.10),(-1,-.10),(-1,.34),(1,.34)): v.append((*(c+s_*n_),z))
    for i in range(11): f+=[(i*4+q,i*4+(q+1)%4,i*4+4+(q+1)%4,i*4+4+q) for q in range(4)]
    return mesh('bl',v,f+[(3,2,1,0),(44,45,46,47)],[BLD],sharp=40)
class Fan:
    def __init__(k):
        k.G=empty('fg'); k.H=empty('fh_'); k.H.parent=k.G; k.Q=[(quarter(sx,sy),sx,sy) for sx in(-1,1) for sy in(-1,1)]; [setattr(q[0],'parent',k.G) for q in k.Q]
        k.B=[(bx(1.,.42,.30,.05,SLT,p=k.G),ax,sg) for ax in(0,1) for sg in(-1,1)]; k.S=[(bx(1.,.16,.07,.03,SLT,p=k.G),math.radians(45+90*i)) for i in range(4)]
        k.R=ringz('wl',1.90,2.02,lambda a:-.14,lambda a:.38,seg=160,a0=0,a1=360,m=SLT); k.R.parent=k.G; h=lathe('hub',[(0,.38),(.40,.38),(.50,.33),(.52,.2),(.52,-.10),(0,-.10)],m=SLT,seg=96,sharp=50); h.parent=k.H; d=lathe('dot',[(0,.405),(.17,.40),(.20,.37),(0,.36)],m=ORK,seg=64,sharp=60); d.parent=k.H; k.hub=(h,d)
        b=blade(); k.L=[b]+[link(bpy.data.objects.new('bl',b.data)) for _ in range(NB-1)]; [setattr(b,'parent',k.H) for b in k.L]
    def set(k,o_,sw,sp=0.):
        "o_ = how far the key is open, sw = how much of the circle has blades (0..1), sp = turn"
        d=.5+1.62*o_; on=o_>.02; l_=max(1.4,2*d-.70); r=max(.02,o_)
        for o,sx,sy in k.Q: o.location=(sx*d,sy*d,0)
        for o,ax,sg in k.B: o.rotation_euler=(0,0,ax*math.pi/2); o.location=((0,sg*(d+.02),.04) if ax==0 else (sg*(d+.02),0,.04)); o.scale=(l_ if on else .9,1,1); o.hide_render=not on
        for o,a in k.S: l=max(.2,d*1.414-.45); o.scale=(l,1,1); o.location=(l/2*math.cos(a),l/2*math.sin(a),-.12); o.rotation_euler=(0,0,a); o.hide_render=not on
        k.R.scale=(r,r,1); k.R.hide_render=not on; [setattr(o,'hide_render',not on) for o in k.hub]; k.H.rotation_euler=(0,0,-sp)
        for o in k.hub: o.scale=(min(1,.3+o_),)*2+(1,)
        for i,b in enumerate(k.L): b.hide_render=o_<.6 or sw<=0 or(i>0 and sw*2*math.pi<(i-1)*STEP+.001); b.rotation_euler=(0,0,-min(i*STEP,sw*2*math.pi)); b.scale=(r,r,1)
    def show(k,on): [setattr(o,'hide_render',not on) for o in k.G.children_recursive]
FK=Fan(); KS=k_.dimensions.x/2.; HOLE=bx(.30,.24,.01,.03,GLO,(0,0,0),.002); HL=pl('hl',(0,0,0),(1,.55,.25),0,.08); KEYL=pl('keyl',(0,0,0),(1.,.86,.68),0,.7); LEGS=[bx(1.,.02,.035,.008,STL) for _ in range(4)]
# ---- the same laptop cut open at the front, taller than in life so the way of the air can be seen
def cutmodel(red):
    "the laptop with its front right corner sawn open: thin floor with slots, the fan lying flat, chip and heat pipe, keys on what is left of the top"
    E=empty('cut'); q0_=names(); W=9.6; D0,D1=-2.7,3.0; zf=.10; zt=.98
    bx(3.5,D1-D0,.10,.05,ALU,(-W/2+1.75,(D0+D1)/2,zf),.02); bx(.42,D1-D0,.10,.05,ALU,(W/2-.21,(D0+D1)/2,zf),.02)
    for i in range(10): bx(.26,D1-D0-.1,.10,.05,ALU,(-1.12+i*.60,(D0+D1)/2,zf),.02)
    bx(6.0,.45,.10,.05,ALU,(1.6,D1-.22,zf),.02); bx(6.0,.30,.10,.05,ALU,(1.6,D0+.15,zf),.02)
    bx(W,.10,.90,.04,ALU,(0,D1-.05,zf),.02); bx(.10,D1-D0,.90,.04,ALU,(-W/2+.05,(D0+D1)/2,zf),.02)
    deck=[(-W/2,D0),(-1.75,D0),(-1.45,1.05),(W/2,1.05),(W/2,D1),(-W/2,D1)]; plate('dk',deck,[],zt+.09,.09,.02,ALU)
    for c in range(12):
        for r_ in range(3):
            if r_==0 and c>3: continue
            bx(.62,.50,.07,.07,KEYM,(-4.05+c*.70,1.40+r_*.56-(.0),zt+.17),.02) if r_ else bx(.62,.50,.07,.07,KEYM,(-4.05+c*.70,.84,zt+.17),.02)
    bx(2.0,1.5,.025,.10,PAD_,(-3.35,-1.65,zt+.17),.008)
    for sx in(-1,1):
        for y in(D0+.5,D1-.5): bx(.9,.28,.12 if red else .55,.06,GAP,(sx*4.1,y,-.02 if red else -.45),.03)
    bx(1.3,1.3,.12,.05,CHIP,(-1.0,-.2,.20),.02) if 0 else None
    for i in range(18): bx(.5,.045,.72,.01,STL,(W/2-.35,-1.9+i*.17,.22),0.)
    [setattr(o,'parent',E) for o in names()-q0_ if o.parent is None]
    HL_=3.1; o=bx(W,HL_,.12,.40,ALU,(0,0,0),.04); o1=bx(W-.10,HL_-.10,.02,.36,BLK,(0,0,.115),.006); o2=bx(W-.6,HL_-.55,.02,.10,SCD,(0,0,.13),.004); D=empty('cl'); D.parent=E; bars=[bx(.27,1.,.03,.135,LOUD if red else CALM,(-3.52+i*.44,0,.15),.008) for i in range(NBAR)]
    for x in[o,o1,o2]+bars: x.parent=D
    D.location=(0,D1+.62,zt+.15+HL_/2*math.sin(math.radians(74))); D.rotation_euler=(math.radians(74),0,0)
    if red: g_=pl('ig',(1.5,-.4,1.9),(1.,.13,.01),150,.4); g_.parent=E
    F_=Fan(); F_.G.parent=E; F_.G.location=(1.75,-.75,.27); F_.G.scale=(.83,.83,.95); return E,F_,bars
CA,FA,NA_=cutmodel(1); CB,FB,NB_=cutmodel(0); AIR=[]; COLD=mat('cold',(.10,.55,.60),.4,emit=.5,ecol=(.10,.60,.65)); WARM=mat('warm',(1.,.22,.02),.4,emit=.6,ecol=(1.,.2,.015))
def drop(m): return lathe('dr',[(.115*math.cos(q),.17*math.sin(q)) for q in np.linspace(-math.pi/2,math.pi/2,16)],m=m,seg=20)
NA=150; AIR=[(drop(COLD),drop(WARM)) for _ in range(NA)]
def quilt():
    "the duvet under the cut one: it swells up into the slots and round the sides"
    nx,ny=640,400; x,y=np.meshgrid(np.linspace(-13,13,nx),np.linspace(-9,9,ny)); d=np.hypot(np.maximum(np.abs(x)-4.7,0),np.maximum(np.abs(y-.15)-2.75,0)); k=np.clip(d/1.0,0,1); k=k*k*(3-2*k)
    und=.02+.15*np.cos((x+1.42)/.60*2*math.pi)*((x>-1.3)&(x<4.4)); out=-.05+puff(x,y,2.4,.5)+.14*np.sin(.7*x+.5*y); z=und*(1-k)+out*k+.55*np.exp(-((d-.55)/.42)**2)*np.where(y<-2.4,.55,1)
    r=np.clip((-4.4-y)/.9,0,1)*math.pi/2; Y=np.where(y<-4.4,-4.4-.9*np.sin(r),y); Z=np.where(y<-4.4,z-.9*(1-np.cos(r))-3*np.maximum(-5.3-y,0),z)
    return mesh('quilt',np.stack([x,Y,Z],-1).reshape(-1,3).tolist(),[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)],[OAT])
QU=quilt(); QU.location=(0,9.6,5.1); O2=[CA,CB,QU]+[o for p in AIR for o in p]; SHOTS=(0,3.9,5.7,13.2,18.2,24.)
from mathutils import Vector
def flow(o,P_,u,s_=1.):
    "one bead on a path"
    P_=np.array(P_,float); v=min(max(u,0),.9999)*(len(P_)-1); j=int(v); f=v-j; g=lambda n: P_[min(max(n,0),len(P_)-1)]; a,b,c,d=g(j-1),g(j),g(j+1),g(j+2)
    m=.5*((2*b)+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3); q=.5*((c-a)+2*(2*a-5*b+4*c-d)*f+3*(3*b-a-3*c+d)*f*f); o.location=m; o.rotation_mode='QUATERNION'; o.rotation_quaternion=Vector(q).to_track_quat('Z','Y'); o.scale=(s_*max(.01,min(1,9*u,9*(1-u))),)*3; o.hide_render=False
def airs(t):
    for c,w in AIR: c.hide_render=w.hide_render=True
    n=0; b0=np.array(CB.location); a0=np.array(CA.location)
    for l in range(8):                                             # below: in from the front, under the floor, up through a slot, through the fan, out at the side
        x=-.55+l*.60; y=-1.9+.45*(l%3)
        for i in range(9): u=((i+.37*l)/9+t*.30)%1; flow(AIR[n][0],b0+np.array([(x*1.25-.3,-6.2,-.15),(x*1.1,-4.2,-.28),(x+.1,-2.7,-.25),(x+.13,y,-.12),(x+.13,y+.15,.35),(1.75+(x-1.75)*.45,-.75,1.0)]),u); n+=1
    for l in range(6):
        for i in range(6): u=((i+.41*l)/6+t*.42)%1; a=-1.9+l*.52; flow(AIR[n][1],b0+np.array([(2.2,-.75,.75),(3.4,a*.7,.72),(4.6,a,.55),(6.2,a-.4,.6),(8.2,a-1.3,.95)]),u); n+=1
    for j in range(14): th=2*math.pi*j/14+2.9*t; w=AIR[n][1]; n+=1; w.hide_render=False; w.rotation_mode='XYZ'; w.rotation_euler=(math.pi/2,0,th); w.scale=(1.2,)*3; w.location=a0+np.array((1.75+2.15*math.cos(th),-.75+1.75*math.sin(th),.95+.10*math.sin(3*th+j)))
    for l in range(7):                                             # above: it comes as far as the duvet and stops there
        x=-3.6+l*1.25
        for i in range(4): u=((i+.37*l)/4+t*.22)%1; k=min(1,u/.62); y=-5.6+2.35*(1-(1-k)**2); c=AIR[n][0]; n+=1; c.hide_render=False; c.rotation_mode='XYZ'; c.rotation_euler=(math.pi/2,0,0); c.location=a0+np.array((x+.10*math.sin(9*t+i+l)*(k>=1),y,1.0-.10*k)); c.scale=(max(.01,min(1,9*u,5*(1-u))),)*3
def shake(L,l): pass
def frame(t):
    i=min(sum(t>=x-1e-6 for x in SHOTS)-1,len(SHOTS)-2); tl=t-SHOTS[i]; q=e(tl,-.5,SHOTS[i+1]-SHOTS[i])
    for o in O1: o.hide_render=i==2; show(o,i!=2)
    for o in O2: o.hide_render=i!=2; show(o,i==2)
    FK.show(i==1); HOLE.hide_render=i!=1; [setattr(l,'hide_render',True) for l in LEGS]; HL.data.energy=KEYL.data.energy=0; CLK.value=0; LOC.default_value=(1.,.13,.006,1); LOK.default_value=(1.,.13,.006,1)
    for c,w in AIR: c.hide_render=w.hide_render=True
    if i!=2: laps(t); show(A.inn,False); show(B.inn,False)
    if i==0: Q=min(1,max(0,tl/3.9)); Q=Q*(1.25-.25*Q); far(mix((-.35,3.,6.0),(.1,4.3,6.75),Q),mix(-21,3,Q),mix(25,16,Q),mix(12.2,10.2,Q),(0,3.,4.),1.8)
    elif i==1:                                                    # the orange key lifts off the loud laptop and opens up into the fan, lying flat; the picture falls into it
        A.base.location=(AX,AY,BZ-.02); A.base.rotation_euler=(0,0,0); A.key.hide_render=True; show(A.key,False); K=np.array((AX+k_.location.x,AY+k_.location.y,BZ-.02+k_.location.z)); lift=back(tl,.05,.40,.8); h=.62*lift; o_=e(tl,.40,.85); sw=e(tl,.80,1.25)
        FK.G.location=K+np.array((-.25*o_,-.35*o_,h+.012*(1-lift))); FK.G.scale=(KS,KS,KS); FK.G.rotation_euler=(math.radians(16*o_),0,0); FK.set(o_,sw,14*max(0,tl-1.15)**2)
        HOLE.location=K+np.array((0,0,.004)); HL.location=K+np.array((0,0,.12)); HL.data.energy=5*e(tl,.05,.3); KEYL.data.energy=26; KEYL.location=K+np.array((-1.2,-1.6,2.2))
        z_=e(tl,1.1,1.85); far(K+np.array(mix((-.25,.1,.15),(-.25,-.30,.62),e(tl,.1,.8))),mix(-16,-9,q),mix(36,42,q),mix(mix(1.75,2.0,e(tl,.2,.9)),1.15,z_),tuple(K+np.array((-.1,-.1,h))),2.2)
    elif i==2:                                                    # inside the loud one first, then both, one above the other
        CA.location=(0,9.6,5.1+.03*abs(math.sin(31*t))); CB.location=(0,0,.47); CA.rotation_euler=(0,.005*math.sin(43*t),0); FA.set(1.,1.,14*t); FB.set(1.,1.,4*t); airs(t)
        [setattr(NA_[j],'scale',(1,.2+1.9*(1-abs(j-8)/11)*(.45+.55*abs(math.sin(5.3*t+j*1.9)*math.sin(3.1*t+j*.83+1))),1)) for j in range(NBAR)]; [setattr(o,'scale',(1,.2,1)) for o in NB_]; k=e(tl,1.5,2.9)
        far(mix((1.5,8.8,8.15),(.55,3.,6.1),k),mix(-13,-7,q),mix(30,25,k),mix(6.2,12.6,k),tuple(mix((1.5,8.8,5.8),(0,2.,4.),k)),2.8)
    else:                                                         # up off the duvet: the wave falls flat; then its underside
        T=t-SHOTS[3]; l_=back(T,.7,1.6,.7); ld=1-e(T,1.0,2.1); laps(t,ld); show(A.inn,False); show(B.inn,False); c_=np.array((1.,.13,.006))*ld+np.array((.20,.62,.60))*(1-ld); LOC.default_value=LOK.default_value=(*c_,1); CLK.value=.92*e(T,1.0,2.6)
        tu=e(T,3.9,5.1); dn=e(T,8.15,9.45); hopz=2.6*math.sin(math.pi*dn); A.base.location=np.array(A.base.location)+np.array((.35*tu,-1.2*tu,2.3*l_+.05*math.sin(2.2*T)*l_+.7*tu)); r_=np.array(A.base.rotation_euler); A.base.rotation_euler=(r_[0]-math.radians(5*l_+73*tu),r_[1],r_[2]*(1-.35*tu)); op=max(1-e(T,3.6,4.6),e(T,8.7,9.7)); A.lid.rotation_euler=(-math.radians(105*op),0,0); [setattr(o,'hide_render',op<.1) for o in A.bars]
        if dn>0:                                                  # and down onto the table, in front of the quiet one; the duvet stays behind
            bz=.10*abs(math.sin(9*max(0,T-9.45)))*math.exp(-6*max(0,T-9.45)); p1,r1=np.array(A.base.location),np.array(A.base.rotation_euler); A.base.location=p1*(1-dn)+np.array((-1.5,-8.6,0))*dn+np.array((0,0,hopz*(1-.35*dn)+bz)); A.base.rotation_euler=tuple(r1*(1-dn)+np.array((0,0,math.radians(9)))*dn); CLK.value=.92+.08*dn
        B.base.hide_render=False
        far(mix((-.2,5.5,7.0),mix((-.1,5.8,8.2),(.1,5.3,9.35),tu),e(T,.4,1.9)),mix(-10,-4,e(T,0,10.8)),mix(17,13,e(T,.2,5.)),mix(mix(10.0,9.6,e(T,0,3.5)),7.7-1.0*e(T,5.6,10.8),tu),(0,6.,8.),2.2); A.base.rotation_euler[2]+=.05*math.sin(1.3*(T-5))*tu*(1-dn)
        if T>8.15: w_=e(T,8.15,9.7); az0=mix(-10,-4,e(T,0,10.8)); wd0=7.7-1.0*e(T,5.6,10.8); far(mix((.1,5.3,9.35),(.2,-2.,6.0),w_),mix(az0,-10,w_),mix(13,24,w_),mix(wd0,13.6,w_),tuple(mix((0,6.,8.),(0,-3.,2.),w_)),2.2)
        if 4.9<T<8.7:
            k=0
            for gx in(-2.2,0,2.2):
                for m in range(4):
                    for n in range(4):
                        x=gx-.75+(2*m)*.25; v=(n+.41*m+.2*gx)/4+(T-4.9)*.36; u=v%1
                        if v<0 or (T-4.9)*.36<u-.75: continue
                        M_=A.base.matrix_basis; p0=[M_@Vector(w) for w in((x*1.5,4.6,-1.7),(x*1.25,3.2,-1.0),(x*1.05,2.2,-.42),(x,1.45,-.12),(x,.75,.04))]; flow(AIR[k][0],p0,u,.62*min(1,(T-4.9)*2,max(.001,(8.7-T)*2))); k+=1
def curves(o):
    ac=o.animation_data.action; return ac.fcurves if hasattr(ac,'fcurves') else [c for l in ac.layers for st in l.strips for b in st.channelbags for c in b.fcurves]
def shot(t,p):
    "one picture; in the cut-open scene the two fans are blurred by their own turning, so a racing fan never seems to stand still or turn backwards"
    f=round(t*FPS); s.frame_set(f); [H.animation_data_clear() for H in(FA.H,FB.H)]; frame(t); on=SHOTS[2]<=t<SHOTS[3]; s.render.use_motion_blur=on; s.render.motion_blur_shutter=.63
    if on:
        for H,v in((FA.H,14.),(FB.H,4.)):
            for q in(-1,1): H.rotation_euler=(0,0,-v*(t+q/FPS)); H.keyframe_insert('rotation_euler',frame=f+q)
            for c in curves(H): [setattr(k,'interpolation','LINEAR') for k in c.keyframe_points]
        s.frame_set(f)
    s.render.filepath=p; bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    a=ARGV; pct=int(os.environ.get('BL_PCT','100')); out=os.environ.get('BL_OUT','/tmp/bl')
    if a[1]=='still': D=out+'/zstill'; shutil.rmtree(D,ignore_errors=True); F=[float(x) for x in a[2].split(',')]; pct=int(a[3]); spp=int(a[4]) if len(a)>4 else 8; jobs=[(x,f'{D}/t{x:06.2f}.png') for x in F]
    else: D=out+'/fr_lb'; spp=int(a[4]); jobs=[(f/FPS,f'{D}/f{f:04d}.png') for f in range(int(a[2])+int(a[5]),min(int(a[3]),N_),int(a[6]))]
    os.makedirs(D,exist_ok=True); s.render.resolution_x,s.render.resolution_y=1080,1920; s.render.resolution_percentage=pct; s.cycles.samples=spp
    for t,p in jobs:
        if os.path.exists(p): continue
        t0=time.time(); shot(t,p); print('FR',p[-9:-4],round(time.time()-t0,2),flush=True)
