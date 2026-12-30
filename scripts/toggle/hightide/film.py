"""High tide: pull the moon along its arc and the sea follows; a small crab keeps one rung ahead of the water. python tide.py still t1,t2 pct spp | anim a b spp [part parts]"""
import kit
from kit import *
from mathutils import Matrix
DUR=12.5; kit.DUR=DUR
# ------------------------------------------------------------ the tide: m = how far the moon has been pulled (0 left, 1 top, 2 right)
MS=spline([0,.15,1.,2.,3.,4.,5.,5.9,6.15,6.5,7.45,7.75,8.7,9.7,10.6,11.4,12.1,12.5],[(0,),(.04,),(.21,),(.39,),(.545,),(.68,),(.765,),(.785,),(.79,),(1.,),(1.,),(1.04,),(1.27,),(1.52,),(1.75,),(1.92,),(1.985,),(2.,)])
def moon(t): return float(MS(t)[0])
def pull(m): f=lambda q:1-(math.sqrt((1-q)**2+.0036)-.06); a=f(0.); return (f(m)-a)/(1-a)      # up to the top, then let go: back the way it came
def high(m): m=min(2,max(0,m)); return .5-.5*math.cos(math.pi*m)
L0,L1=-2.55,-.27
TC,TS,TW=5.15,6.15,7.15     # the crab sits down on the last rung; the moon takes one more step; the crab shoos it away
def level(t): return L0+(L1-L0)*high(moon(t-.18 if t>.2 else t))+.43*smooth(t,TS+.12,TS+.50)*(1-smooth(t,7.7,8.7))
# ------------------------------------------------------------ sand, with a channel, so the shoreline draws itself
def bed(x,y): return -2.05-.16*y*.55+.22*math.sin(.8*x+.5)*math.cos(.55*y)+.12*math.sin(1.9*x-1.1*y)+.75*math.exp(-((x+3.6)**2+(y-3.)**2)/3.)+.45*math.exp(-((x-2.4)**2+(y-1.6)**2)/2.2)-.55*math.exp(-((x-.2+.35*y)**2)/.9)-0.43*math.exp(-(((x+1.28)/1.0)**4+((y+1.55)/.75)**4))
sand=mat('sand',(.62,.52,.42),.85); n=N(sand); tc=n.n('ShaderNodeTexCoord').outputs['Object']; wv=n.n('ShaderNodeTexWave',{'Vector':tc,'Scale':1.7,'Distortion':5.,'Detail':2.}); n.bump(wv.outputs[1],.35,.05)
GX_,GY_=np.linspace(-13,13,150),np.linspace(-7,26,170); V_=[(float(x),float(y),bed(x,y)-.02*max(0,y-6)) for y in GY_ for x in GX_]; nx=len(GX_); mesh('sand',V_,[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(len(GY_)-1) for i in range(nx-1)],[sand])
wat=mat('water',(.010,.060,.085),.05,coat=.5,coat_r=.03); n=N(wat); tc=n.n('ShaderNodeTexCoord').outputs['Object']; mp=n.n('ShaderNodeMapping',{0:tc}); mp.inputs['Scale'].default_value=(1.,2.6,1.); nz=n.n('ShaderNodeTexNoise',{'Vector':mp.outputs[0],'Scale':1.6,'Detail':3.}); nz.noise_dimensions='4D'; n.bump(nz.outputs[0],.30,.10); wtr=nz
WATER=mesh('water',[(-60,-7,0),(60,-7,0),(60,140,0),(-60,140,0)],[(0,1,2,3)],[wat],smooth=False)
foam=mat('foam',(.80,.86,.86),.7)
# ------------------------------------------------------------ sky and the arc
sky=mat('sky',(0,0,0),1.); n=N(sky); gz=n.n('ShaderNodeSeparateXYZ',{0:n.n('ShaderNodeNewGeometry').outputs['Position']}).outputs[2]
n.l(n.ramp(n.n('ShaderNodeMapRange',{'Value':gz,'From Min':-4.,'From Max':70.}).outputs[0],[(0.,(.62,.42,.46)),(.10,(.40,.33,.50)),(.30,(.12,.17,.36)),(.65,(.030,.060,.17)),(1.,(.012,.028,.09))]),n.b.inputs['Emission Color']); n.b.inputs['Emission Strength'].default_value=.8
mesh('skyp',[(-150,139,-30),(150,139,-30),(150,139,130),(-150,139,130)],[(0,1,2,3)],[sky],smooth=False)
stM=mat('stM',(1,1,1),.5,emit=2.5,ecol=(1.,.95,.85)); R=random.Random(3)
for i in range(70): ball('star',R.uniform(-45,45),130,R.uniform(14,75),R.choice((.10,.14,.20)),stM,1.,8)
AY=30.; AR=7.9; AC=(-1.9,2.0)          # the arc hangs in the sky, far behind the harbour
def arc(m): a=math.radians(168-78*m); return V((AC[0]+AR*math.cos(a),AY,AC[1]+AR*1.02*math.sin(a)))
trk=mat('trk',(.75,.78,.86),.6,emit=.35,ecol=(.75,.80,.95)); trR=mat('trR',(.80,.14,.04),.5,emit=1.2,ecol=(1.,.22,.05))
tube('track',[tuple(arc(m)) for m in np.linspace(0,2,90)],.075,trk,10)
fl=bpy.data.curves.new('fill','CURVE'); fl.dimensions='3D'; fl.bevel_depth=.13; fl.bevel_resolution=4; fs=fl.splines.new('POLY'); fs.points.add(79); fl.materials.append(trR); fl.use_fill_caps=True; link(bpy.data.objects.new('fill',fl))
mm=mat('moon',(.92,.90,.84),.8,emit=1.,ecol=(1.,.95,.84)); n=N(mm); tc=n.n('ShaderNodeTexCoord').outputs['Object']; cr=n.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':1.1,'Detail':4.}).outputs[0]; n.l(n.ramp(cr,[(.36,(.60,.60,.62)),(.52,(.95,.92,.84)),(.70,(1.,.97,.90))]),n.b.inputs['Emission Color']); n.b.inputs['Emission Strength'].default_value=1.25
MO=ball('moon',0,0,0,1.55,mm,1.,48)
ML=bpy.data.lights.new('ml','SUN'); ML.energy=2.6; ML.color=(.78,.86,1.); ML.angle=math.radians(3); mlo=link(bpy.data.objects.new('ml',ML)); mlo.rotation_mode='QUATERNION'
W.inputs[0].default_value=(.20,.26,.52,1); W.inputs[1].default_value=.55; area('fill',(-6,-9,5),(0,2,-1),7,420,(1.,.76,.70))
# ------------------------------------------------------------ the jetty and its ladder
wood=mat('wood',(.42,.31,.23),.75); wet=mat('wet',(.16,.13,.11),.35)
JX=-1.75; JZ=.10
for i in range(15): box('pl',JX-1.55+.0*i,-.9+.62*i,JZ,2.9,.56,.10,wood,.02)
for y in(-.9,1.6,4.1,6.6):
    for x in(JX-2.7,JX-.18): cyl('po',x,y,-3.4,.12,3.95,wood,.03); cyl('po2',x,y,.55,.135,.05,white,.02)
LX=-1.28; LY=-1.17; RW=.52; NR=8; RZ=[-2.30+.335*i for i in range(NR)]      # a small landing beside the jetty; the ladder hangs on its front and faces us
for i in range(4): box('pl',-1.24,-.80+.31*i,JZ,1.22,.28,.10,wood,.02)
cyl('po',-.64,-.86,-3.4,.10,3.75,wood,.03); cyl('po2',-.64,-.86,.35,.112,.05,white,.02)
for g in(-RW,RW): tube('rail',[(LX+g,LY,-2.9),(LX+g,LY,.42),(LX+g,LY+.05,.52),(LX+g,LY+.16,.56),(LX+g,LY+.27,.52),(LX+g,LY+.32,.42),(LX+g,LY+.32,.12)],.033,white,12)
for z in RZ: tube('rung',[(LX-RW,LY,z),(LX+RW,LY,z)],.030,white,10)
LMP=[]
for i,y in enumerate((.35,2.85,5.35)):
    x=JX-.30; cyl('lpo',x,y,JZ+.1,.030,1.15,dark,.01); o=ball('lb',x,y,JZ+1.36,.14,bulbM,1.,20); LMP.append(o); a=bpy.data.lights.new('lp','POINT'); a.color=(1.,.62,.28); a.shadow_soft_size=.12; b=link(bpy.data.objects.new('lp',a)); b.location=(x+.0,y-.02,JZ+1.36); LMP[-1]=(o,a,i)
# ------------------------------------------------------------ boats: they lie on the sand until the water lifts them
def hull(name,L,B,H,m,inn):
    v=[];f=[]; ns,nr=26,10
    for i in range(ns+1):
        u=i/ns*2-1; w=B*.5*(1-abs(u)**2.6*(1. if u>0 else .55)); k=H*(.12*u*u+.10*max(0,u)**3)
        for j in range(nr+1): a=math.pi*j/nr; v.append((w*math.cos(a),L*.5*u,k+H-(H)*math.sin(a)**.8*(1-.35*abs(u)**3)))
    w_=nr+1; f=[(i*w_+j,(i+1)*w_+j,(i+1)*w_+j+1,i*w_+j+1) for i in range(ns) for j in range(nr)]
    e=empty(name); o=mesh('hull',v,f,[m,inn],sharp=60); md=o.modifiers.new('s','SOLIDIFY'); md.thickness=.05; md.offset=0; o.parent=e; e['H']=H; return e
def seat(e,y,w): box('se',0,y,.0,w,.16,.03,wood,.01,par=e).location=(0,y,e['H']*.66)
blue=mat('bl',(.10,.24,.33),.45,coat=.3); cream=mat('cr',(.82,.78,.68),.5,coat=.2)
BT=[]
def boat(x,y,yaw,L,m,mast=0,roll=.30):
    e=hull('b',L,L*.42,L*.20,m,cream); seat(e,-.1*L,L*.36); seat(e,.18*L,L*.33); w=tube('gun',[(L*.21*(1-abs(u)**2.6*(1. if u>0 else .55)),L*.5*u,L*.20*(1.12*1+.12*u*u-.12+.10*max(0,u)**3)) for u in np.linspace(-1,1,24)],.028,cream,8); w.parent=e
    w=tube('gun',[(-L*.21*(1-abs(u)**2.6*(1. if u>0 else .55)),L*.5*u,L*.20*(1.12*1+.12*u*u-.12+.10*max(0,u)**3)) for u in np.linspace(-1,1,24)],.028,cream,8); w.parent=e
    if mast:
        tube('ma',[(0,.12*L,.1),(0,.12*L,mast)],.03,wood,8).parent=e; P=[(0,.10*L,.45),(0,-.42*L,.50),(0,.10*L,mast-.08)]; o=mesh('sail',[(.0,y_,z_) for _,y_,z_ in P],[(0,1,2)],[white],smooth=False); md=o.modifiers.new('s','SOLIDIFY'); md.thickness=.02; o.parent=e; P=[(0,.15*L,.40),(0,.48*L,.36),(0,.15*L,mast-.35)]; o=mesh('jib',P,[(0,1,2)],[RED],smooth=False); md=o.modifiers.new('s','SOLIDIFY'); md.thickness=.02; o.parent=e
    BT.append((e,x,y,yaw,L,roll,len(BT)))
boat(1.05,.75,.55,2.0,RED,0,.34); boat(2.25,4.6,-.5,2.6,blue,3.0,-.30); boat(.2,8.6,.9,2.2,cream,2.5,.26)
BU=empty('buoy'); lathe('bu',[(0,-.30),(.20,-.26),(.30,-.05),(.30,.05),(.10,.42),(.08,.60),(0,.62)],seg=40,m=RED).parent=BU; lathe('bw',[(.305,-.045),(.312,0),(.305,.045)],seg=40,m=white).parent=BU; ball('bt',0,0,.68,.085,redM,1.,16,BU); BB=BU.children[-1]
# ------------------------------------------------------------ the crab
crm=mat('crab',(.86,.20,.05),.38,coat=.4); CB=empty('crab'); o=ball('cb',0,0,.16,.23,crm,.62,28,CB); o.scale=(1.25,.95,1)
shl=mat('shell',(.86,.20,.05),.38,coat=.4); n=N(shl); ox=n.n('ShaderNodeSeparateXYZ',{0:n.n('ShaderNodeTexCoord').outputs['Generated']}).outputs[2]; vo=n.n('ShaderNodeTexVoronoi',{'Vector':n.n('ShaderNodeTexCoord').outputs['Generated'],'Scale':6.5}).outputs[0]
hi_=n.ramp(ox,[(.62,(0,0,0)),(.74,(1,1,1))]); sp=n.ramp(vo,[(.16,(1,1,1)),(.20,(0,0,0))]); mu=n.n('ShaderNodeMath',{0:hi_,1:sp}); mu.operation='MULTIPLY'
b1=n.ramp(ox,[(.18,(.90,.66,.46)),(.42,(.86,.20,.05))]); mx=n.n('ShaderNodeMix'); mx.data_type='RGBA'; n.l(mu.outputs[0],mx.inputs[0]); n.l(b1,mx.inputs[6]); mx.inputs[7].default_value=(.95,.50,.26,1); n.l(mx.outputs[2],n.b.inputs['Base Color']); o.data.materials.clear(); o.data.materials.append(shl)
MOU=empty('mouth',CB); MOU.location=(0,0,.118); q_=[math.radians(200+14*i) for i in range(11)]; tube('mo',[(.062*math.cos(a),-.2185*math.sqrt(max(0,1-(.062*math.cos(a)/.2875)**2-(.03/.143)**2))-.002,.030*(math.sin(a)+.65)) for a in q_],.0075,dark,8).parent=MOU
OH=ball('oh',0,-.207,.118,.030,dark,1.25,16,CB)
def bm_cut(o):      # keep the upper half of a ball: an eyelid
    import bmesh; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,0),plane_no=(0,0,1),clear_inner=True); bm.to_mesh(o.data); bm.free()
CE=[]; LI=[]
for g in(-1,1): tube('st',[(g*.09,-.10,.24),(g*.10,-.14,.38)],.018,crm,8).parent=CB; e=empty('ey',CB); e.location=(g*.10,-.15,.42); ball('w',0,0,0,.062,white,1.,16,e); ball('p',0,-.040,.005,.034,mat('pu',(.01,.01,.015),.1),1.,12,e); l=empty('lid',e); bm_cut(ball('lid',0,0,0,.068,crm,1.,24,l)); LI.append(l); CE.append(e)
CC=[]; CL_=[]
def bar(m,rad): o=cyl('bar',0,0,0,rad,1.,m,.0); o.parent=CB; o.rotation_mode='QUATERNION'; o.location=(0,0,0); return o
def put(o,p,q): d=V(q)-V(p); o.location=p; o.rotation_quaternion=d.to_track_quat('Z','Y'); o.scale=(1,1,d.length)
for g in(-1,1):
    h=empty('ha',CB); ball('c1',0,0,.04,.085,crm,1.12,16,h); o=slab('c2',[(-.05,0),(.05,0),(.102,.08),(.095,.15),(.05,.20),(.052,.12),(.0,.06),(-.052,.12),(-.045,.18),(-.092,.14),(-.10,.08)],-.03,.06,crm,.015); o.rotation_euler[0]=math.pi/2; o.location=(0,0,.07); o.parent=h; CC.append((h,bar(crm,.032),ball('sh',0,0,0,.036,crm,1.,12,CB),g))
    for k in range(3): CL_.append((bar(crm,.018),bar(crm,.018),ball('kn',0,0,0,.0185,crm,1.,10,CB),ball('ft',0,0,0,.020,crm,1.,10,CB),g,k))
def grip(z,ph):      # which rung a limb is on: it lets go, swings and holds the next one, each limb a little after the other
    r=(z-RZ[0])/.335+ph; k=math.floor(r+1e-6); f=smooth(r-k,.45,.98); return k+f,math.sin(math.pi*f)
CX,CY=LX,LY-.36     # in front of the ladder, holding on to its near side
STEP=[]          # when the crab goes up to each rung: just before the water gets there
for z in RZ[1:-1]:
    STEP.append(next(k/60 for k in range(0,480) if level(k/60)>=z-.36)-.10)
STEP.append(TC)
DR=[(ball('dr',0,0,-9,R.uniform(.012,.024),mat('drm',(.55,.70,.80),.08,coat=.5),1.,10),R.choice((-1,1))*R.uniform(.35,1.7),R.uniform(1.5,3.1),R.uniform(-.9,-.1),R.uniform(0,.08)) for _ in range(26)]
def crab(t):
    i=sum(t>=q for q in STEP); u=min(1,(t-STEP[i-1])/.26) if i else 1.; e=1-(1-u)**3; z=RZ[max(0,i-1)]+(RZ[i]-RZ[max(0,i-1)])*e if i else RZ[0]; hop=.10*math.sin(math.pi*u) if i else 0
    dn=smooth(t,8.6,12.1); z=z+(RZ[0]-z)*dn if t>8.6 else z; step=math.sin(TAU*2.6*t)*(1 if (u<1 or 8.6<t<12.0) else 0)
    ah=smooth(t,TC+.30,TC+.55)*(1-smooth(t,TS+.28,TS+.36))                        # phew: sinks down, eyes nearly shut
    w=t-(TS+.33); jp=.34*math.sin(math.pi*min(1,w/.34)) if 0<w<.34 else 0.; sh=smooth(t,TS+.30,TS+.40)*(1-smooth(t,TW-.15,TW))   # wet feet
    an=smooth(t,TW-.10,TW+.05)*(1-smooth(t,8.15,8.5)); shoo=math.sin(TAU*4.5*(t-TW))*an*(t<8.0)                          # shoo!
    ok=smooth(t,8.15,8.45)*(1-smooth(t,8.7,9.0))
    CB.scale=(1.32*(1+.06*ah),1.32*(1+.06*ah),1.32*(1-.16*ah+.10*sh)); CB.location=(CX,CY-hop-.05*an,z+.03+jp); CB.rotation_euler=(-.14*an-.05*ah,.10*step+.07*shoo,.10)
    look=-.5*(1-smooth(t,TC,TC+.2)) if t<TC+.2 else .75*smooth(t,TS+.22,TS+.32)*(1-smooth(t,TW-.25,TW-.10))-.75*smooth(t,TW-.25,TW-.10)*(1-smooth(t,8.6,9.0))
    ey=1-.72*ah+.32*sh-.30*an-.45*ok
    for e in CE: e.rotation_euler=(look+.10*math.sin(TAU*2*t/DUR)*(1-an),0,.25*math.sin(TAU*3*t/DUR)*(1-an)+.12*an); e.scale=(1+.18*sh,1+.18*sh,max(1.,ey))
    lc=min(.95,.95*ah+.42*an+.55*ok)
    for l in LI: l.rotation_euler=(-1.75+1.75*lc,0,0)
    mo=smooth(t,TC+.25,TC+.5)*(1-smooth(t,TS+.28,TS+.36))+ok; MOU.scale=(1,1,max(-1.,min(1.,.35+.9*mo-1.5*max(an,0)))); MOU.hide_render=False; OH.scale=(max(.001,sh*(1-an)),)*3
    for m_ in MOU.children: m_.hide_render=sh*(1-an)>.5
    up=max(.42*sh*(1-an),.34*an); lo=ah
    M=Matrix.LocRotScale(CB.location,CB.rotation_euler,CB.scale).inverted(); zr=max(RZ[0],z); fly=sh*(1-an)
    for h,arm,sho,g in CC:
        n_,b_=grip(zr,.0 if g<0 else .34); G=M@V((LX+g*RW,LY,RZ[0]+.335*n_+.30-.06*ah)); tl=-1.0; hold=G-Matrix.Rotation(tl,3,'X')@V((0,0,.185)); hold.y-=.10*b_
        a=(.25+.55*fly+(.45*shoo+.35*an if g>0 else 0)); free=V((g*(.27+.24*math.cos(a)),-.16,.20+.24*math.sin(a)+.05*fly)); k=max(fly,an if g>0 else 0.)
        k=min(1.,k); h.location=hold.lerp(free,k); h.rotation_euler=(tl*(1-k),-g*.35*k+(.55*shoo if g>0 else 0),0); p=V((g*.255,-.05,.17)); sho.location=p; put(arm,p,h.location+h.rotation_euler.to_matrix()@V((0,0,.0)))
    for a1,a2,kn,ft,g,j in CL_:
        n_,b_=grip(zr,.06+.11*j+(.17 if g>0 else 0)); F=M@V((LX+g*(.20+.085*j),LY-.02,RZ[0]+.335*n_+.045)); F.y-=.12*b_
        P0=V((g*.23,.04+.04*j,.11)); fr=V((g*(.40+.03*j),-.02+.07*j,-.02+.05*math.sin(TAU*5*t+2*j+g))); F=F.lerp(fr,fly); K=(P0+F)/2; K.x=g*(.37+.035*j); K.z=max(P0.z,F.z)+.055; kn.location=K; ft.location=F; put(a1,P0,K); put(a2,K,F)
    q=t-(TS+.33)
    for o,vx,vz,vy,d in DR: k=q-d; o.location=(CX+.20*vx/abs(vx)+vx*k,CY+vy*k,.10+vz*k-4.9*k*k) if 0<k<.7 else (0,0,-9); o.scale=(.8,.8,1.5)
cam=camera(40)
def update(t):
    t=t%DUR; m=moon(t); lv=level(t); WATER.location.z=lv; wtr.inputs['W'].default_value=2.2*math.sin(TAU*t/DUR); mp.inputs['Location'].default_value=(.4*math.cos(TAU*t/DUR),.6*math.sin(TAU*t/DUR),0)
    m=pull(m); p=arc(m); MO.location=p; MO.rotation_euler=(0,.5*(m-1),0); d=(V((0,2,-1))-p).normalized(); d.y=min(-.12,d.y)*.55; mlo.rotation_quaternion=d.normalized().to_track_quat('-Z','Y')
    for i,q in enumerate(fs.points): q.co=(*(arc(m*i/79)-V((0,.12,0))),1)
    for o,a,i in LMP: v=smooth(t,3.6+.55*i,3.75+.55*i)*(1-smooth(t,11.5-.3*i,11.8-.3*i)); setc(o,5*v); a.energy=55*v
    for e,x,y,yaw,L,roll,i in BT:
        b=bed(x,y)-.02*max(0,y-6)-.05; f=lv-.085*L; k=smooth(f-b,-.10,.30); z=max(b,f); s=math.sin
        e.location=(x+.05*k*s(TAU*2*t/DUR+i),y,z+k*.025*s(TAU*7*t/DUR+i*2)); e.rotation_euler=(.03*k*s(TAU*6*t/DUR+i),roll*(1-k)+k*.05*s(TAU*8*t/DUR+i*1.7)+.12*math.sin(9*max(0,0))*0,yaw+.10*k*s(TAU*2*t/DUR+i))
    b=bed(-.35,3.1)+.22; f=lv+.02; k=smooth(f-b,-.12,.28); BU.location=(-.35,3.1,max(b,f)); BU.rotation_euler=(1.35*(1-k)+.09*k*math.sin(TAU*9*t/DUR),.10*k*math.sin(TAU*7*t/DUR+1),.5); setc(BB,4*k*(1 if (t*1.1)%1<.5 else .1))
    crab(t)
    z=smooth(t,1.2,5.9)*(1-smooth(t,8.3,12.3)); cam.data.lens=40+LENS*z; aim(cam,V((.14,-8.5,1.25)).lerp(V(CP),z),V((-.48,3.,-.02)).lerp(V(CT),z))
LENS=21; CP=(-.62,-7.4,.95); CT=(-1.60,3.,1.12)
if __name__=='__main__': run(update,'/tmp/toy/h')
