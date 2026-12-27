"""Why water makes a pan fire explode (Turns Out). Seven shots, timed by CUTS; the voice is in snd_oil_fire.py. 1 unit = 1 cm.
The fire is moving gas (gas.py), worked out once at the start (about 4 minutes) and played slowly, so nothing flickers.
    python oil_fire.py still 0.5,9.8,17 30 8      python oil_fire.py anim 0 702 16 0 8      (BL_FAST=1: a coarse fire for looking at the timing)"""
from workbench import *
from gas import Fire, Flames
from scipy.interpolate import CubicSpline
FPS_=24; END=29.25; CUTS=[0,3.6,11.75,14.7,18.3,20.4,23.55,END]; e=lambda x,a,b: float(smooth(x,a,b)); R=15.; PZ=14.; FAST=bool(os.environ.get('BL_FAST'))
IRON=mat('iron',(.014,.015,.016),.34,.6,coat=.3); HOB=mat('hob',(.006,.007,.008),.42,coat=.35,coat_r=.30); WALL=mat('wall',(.030,.115,.078),.42,coat=.25,coat_r=.35); GROUT=mat('grout',(.006,.02,.014),.9); OILTOP=mat('oiltop',(.35,.12,.01),.05,coat=1.)
LID=mat('lid',(.62,.64,.66),.20,1.); KNOB=mat('knob',(.55,.56,.58),.26,1.); MARK=mat('mark',(1.,.30,.03),.4,emit=.6,ecol=(1.,.30,.03)); TICK=mat('tick',(.75,.78,.76),.5); bpy.data.objects['table'].data.materials[0]=HOB
PAN,TANK=[],[]
def P(o): PAN.append(o); return o
def T(o): TANK.append(o); return o
PAN.append(bpy.data.objects['table'])
# ---------- the hob, the pan and the lid ----------
P(lathe('pan',[(0,PZ-7.2),(R-3.2,PZ-7.2),(R-2.2,PZ-6.7),(R,PZ-.35),(R+.45,PZ),(R+.75,PZ-.1),(R+.55,PZ-.5),(R-1.7,PZ-7.4),(R-3,PZ-8.),(0,PZ-8.)],m=IRON,seg=160)); P(lathe('oil',[(0,PZ-4.2),(R-1.35,PZ-4.2)],m=OILTOP,seg=96))
for a in range(4):
    o=P(mesh('sup',[(x,y,z) for x in(5,17) for y in(-.6,.6) for z in(3.7,6.)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(1,5,7,3),(0,2,6,4)],[IRON],smooth=False)); o.rotation_euler.z=a*math.pi/2+math.pi/4; bev(o,.18); P(mesh('leg',[(x,y,z) for x in(15.6,17) for y in(-.6,.6) for z in(0,3.9)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(1,5,7,3),(0,2,6,4)],[IRON],smooth=False)).rotation_euler.z=a*math.pi/2+math.pi/4
P(lathe('burner',[(0,0),(6.2,0),(6.2,1.5),(5.4,2.1),(0,2.1)],m=IRON,seg=96))
c=bpy.data.curves.new('h','CURVE'); c.dimensions='3D'; c.bevel_depth=1.35; c.bevel_resolution=8; c.use_fill_caps=True; sp=c.splines.new('BEZIER'); sp.bezier_points.add(2)
for p,co,r in zip(sp.bezier_points,[(R*.70,-R*.70,PZ-1.6),(20,-19,PZ+.4),(31,-27,PZ+1.2)],[.8,1.,1.35]): p.co=co; p.radius=r; p.handle_left_type=p.handle_right_type='AUTO'
c.materials.append(IRON); P(link(bpy.data.objects.new('h',c)))
LIDO=P(empty('lido')); 
for o in(lathe('lid',[(0,3.3),(4,3.05),(9,2.1),(13,.95),(R+.2,.25),(R+1.2,.22),(R+1.3,.05),(R+1.2,-.1),(R+.1,-.05),(13,.65),(9,1.8),(4,2.75),(0,3.0)],m=LID,seg=200),lathe('lidknob',[(0,6.3),(1.5,6.25),(2.1,5.9),(2.1,5.4),(1.1,4.8),(.9,3.2),(0,3.2)],m=IRON,seg=96)): o.parent=LIDO; P(o)
KX,KY=-13.,-38.; KN=P(empty('kn')); KN.location=(KX,KY,0)
o=lathe('knob',[(0,3.2),(2.9,3.2),(3.25,2.9),(3.5,.35),(3.5,0),(0,0)],m=KNOB,seg=128); o.parent=KN; P(o); o=mesh('km',[(x,y,z) for x in(-.16,.16) for y in(.7,2.75) for z in(3.15,3.28)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(1,5,7,3),(0,2,6,4)],[MARK],smooth=False); o.parent=KN; P(o)
TK=[]
for i in range(7):      # marks round the knob: off at the top, then bigger and bigger
    a=math.radians(90+i*33); rr=.17+.045*i; o=P(lathe('t',[(0,.03),(rr,.03),(rr,0),(0,0)],m=TICK,seg=32)); o.location=(KX+4.7*math.cos(a),KY+4.7*math.sin(a),0); TK.append(o)
P(plane('w',-900,900,-900,900,0,GROUT)); w=bpy.data.objects['w']; w.rotation_euler.x=math.pi/2; w.location.y=70
v=[];f=[]; Q=11.
for i in range(-14,14):
    for j in range(0,20): x0,z0=i*Q*2+(j%2)*Q,j*Q; k=len(v); v+=[(x0+.35,69.2,z0+.35),(x0+2*Q-.35,69.2,z0+.35),(x0+2*Q-.35,69.2,z0+Q-.35),(x0+.35,69.2,z0+Q-.35)]; f.append((k,k+1,k+2,k+3))
bev(P(mesh('tiles',v,f,[WALL],smooth=False)),.3)
# the ring of small gas flames under the pan
GAS=bpy.data.materials.new('gasring'); GAS.use_nodes=True; t=GAS.node_tree; t.nodes.clear(); lw=t.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.35; em=t.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value=(.05,.22,1.,1); em.inputs[1].default_value=2.6; tr=t.nodes.new('ShaderNodeBsdfTransparent'); mx=t.nodes.new('ShaderNodeMixShader'); mm=t.nodes.new('ShaderNodeMath'); mm.operation='MULTIPLY_ADD'; mm.inputs[1].default_value=.75; mm.inputs[2].default_value=.12; t.links.new(lw.outputs[1],mm.inputs[0]); t.links.new(mm.outputs[0],mx.inputs[0]); t.links.new(tr.outputs[0],mx.inputs[1]); t.links.new(em.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],t.nodes.new('ShaderNodeOutputMaterial').inputs[0])
JET=[]
for i in range(26):
    a=2*math.pi*i/26; o=P(lathe('jet',[(0,0),(.36,.25),(.42,.7),(.28,1.5),(.10,2.3),(0,2.7)],m=GAS,seg=16)); o.location=(6.35*math.cos(a),6.35*math.sin(a),1.4); o.rotation_euler=(0,math.radians(38),a); JET.append(o); o.visible_diffuse=o.visible_glossy=False
# drops of burning oil thrown out of the pan
DROP=mat('drop',(.8,.3,.05),.4,emit=2.6,ecol=(1.,.24,.02)); rg=np.random.default_rng(5); DR=[]
for i in range(60):
    a=rg.uniform(0,2*math.pi); up=rg.uniform(.5,1.3); sp_=rg.uniform(90,260); o=P(lathe('d',[(0,1),(.5,.86),(.86,.5),(1,0),(.86,-.5),(.5,-.86),(0,-1)],m=DROP,seg=14)); o.rotation_mode='QUATERNION'; DR.append((o,np.array((math.cos(a)*8,math.sin(a)*8,PZ-2)),np.array((math.cos(a)*math.cos(up),math.sin(a)*math.cos(up),math.sin(up)))*sp_,rg.uniform(.37,.66),rg.uniform(.08,.23)))
# ---------- under the oil: a slice of the pan, seen from the side ----------
TOP=12.5; YB=4.5; NX,NY=150,20; gx=np.linspace(-24,24,NX+1); gy=np.linspace(-YB,YB,NY+1)
OIL=mat('oilin',(1.,.80,.42),.0,trans=1.,ior=1.40); k=N(OIL); ab=k.n('ShaderNodeVolumeAbsorption',{'Color':(1.,.42,.03,1),'Density':.085}); k.l(ab.outputs[0],next(n for n in OIL.node_tree.nodes if n.type=='OUTPUT_MATERIAL').inputs['Volume']); clear(OIL)
WAT=mat('water',(.50,.80,1.),.0,trans=1.,ior=1.33,emit=.10,ecol=(.35,.75,1.)); clear(WAT); STM=mat('steam',(1,1,1),.02,trans=1.,ior=.74); clear(STM)
idx=lambda i,j: i*(NY+1)+j; NB=(NX+1)*(NY+1); F=[(idx(i,j),idx(i+1,j),idx(i+1,j+1),idx(i,j+1)) for i in range(NX) for j in range(NY)]+[(NB+idx(i,j),NB+idx(i,j+1),NB+idx(i+1,j+1),NB+idx(i+1,j)) for i in range(NX) for j in range(NY)]
for j,s in((0,1),(NY,-1)): F+=[(idx(i,j),NB+idx(i,j),NB+idx(i+1,j),idx(i+1,j))[::s] for i in range(NX)]
for i,s in((0,-1),(NX,1)): F+=[(idx(i,j),NB+idx(i,j),NB+idx(i,j+1),idx(i,j+1))[::s] for j in range(NY)]
XX,YY=np.meshgrid(gx,gy,indexing='ij'); OILM=T(mesh('oilbody',[(x,y,z) for z in(TOP,.02) for x,y in zip(XX.ravel(),YY.ravel())],F,[OIL],sharp=50))
o=T(mesh('base',[(x,y,z) for x in(-40,40) for y in(-YB-.02,YB) for z in(-2.2,0)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(1,5,7,3),(0,2,6,4)],[IRON],smooth=False)); bev(o,.12)
def ball(name,m,sub=5): bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub,radius=1); o=T(bpy.context.object); o.name=name; o.data.materials.append(m); o.data.shade_smooth(); return o,np.array([v.co for v in o.data.vertices])
WD,WV=ball('drop',WAT); SB,SV=ball('steam',STM,6); SEED=[ball('s%d'%i,STM,3)[0] for i in range(9)]
LOBE=rg.standard_normal((16,3)); LOBE[:,2]=abs(LOBE[:,2])*.9; LOBE/=np.linalg.norm(LOBE,axis=1)[:,None]; LK=rg.uniform(.10,.26,16); LP=rg.uniform(0,6.3,16); LUMP=np.maximum(0,SV@LOBE.T-.70)/.30
o=T(plane('tw',-300,300,-300,300,0,WALL)); o.rotation_euler.x=math.pi/2; o.location.y=60
def tank(t):
    "the drop falls in, sinks, lies on the hot bottom, and turns to steam that lifts the oil"
    zf=40-27.*e(t,3.6,4.9)**1.4; zs=TOP-.2-(TOP-1.6)*float(smooth(t,4.75,7.5)); inn=e(t,4.72,4.82); z=zf*(1-inn)+zs*inn if t>4.72 else zf
    if t<4.8: z=max(TOP-.3,40-(40-TOP)*(max(0,t-3.7)/1.05)**2)
    else: z=.85+(TOP-1.15)*(1-float(smooth(t,4.8,7.55)))
    x=.55*math.sin(1.9*(t-4.8))*e(t,4.8,5.6)*(1-e(t,6.9,7.5)); flat=e(t,7.35,7.9); r=1.75; gone=e(t,8.75,9.1); wob=.05*math.sin(9*t)*(1-e(t,7.5,8.))+.03*math.sin(21*t)*e(t,8.,8.6)
    tail=.30*e(t,4.9,5.5)*(1-e(t,6.8,7.5)); V=WV.copy(); V[:,2]*=1+tail*(V[:,2]>0)*abs(V[:,2]); sx=r*(1+.42*flat-wob)*(1-gone*.98); sz=r*(1-.52*flat+wob)*(1-gone*.98); V=V*(sx,sx,sz)+(x,0,max(z,sz+.06)*(1-0*gone)); WD.data.vertices.foreach_set('co',V.astype('f').ravel()); WD.data.update()
    WAT.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.33-.45*inn      # water is weaker than oil at bending light, stronger than air
    for i,s in enumerate(SEED): q=e(t,7.95+.07*i,8.8+.03*i)*(1-e(t,9.0,9.3)); a=i*2.4; s.location=(1.9*math.sqrt((i+.5)/9)*math.cos(a),1.9*math.sqrt((i+.5)/9)*math.sin(a),.12+.30*q); s.scale=[max(1e-3,.36*q)]*3
    g=e(t,8.7,9.5)*.42+.58*e(t,9.0,11.6)**1.1; rb=6.9*g**.62 if g>0 else 0; li=1+(LUMP**1.6*LK*(1+.35*np.sin(LP+t*3.2))).sum(1)*(.55+.45*g); B=SV*li[:,None]*np.array((1.0,.62 if rb>4 else 1-.38*min(1,rb/4),.92))*max(rb,1e-3); zc=max(.92*rb*.86,.01); B[:,2]=np.maximum(B[:,2]+zc,.05); B[:,1]=np.clip(B[:,1],-YB+.25,YB-.25); SB.data.vertices.foreach_set('co',B.astype('f').ravel()); SB.data.update()
    top=B[:,2].max(); d=np.hypot(XX,YY); h=TOP+.07*np.sin(XX*.5+t*2.)*np.cos(YY*.6+t*1.3)+.04*np.sin(XX*1.1-t*2.6)
    if t>4.7: u=t-4.75; h=h-1.5*np.exp(-(d/2.1)**2)*math.exp(-max(0,u)*3.)*math.cos(u*7)+.5*np.exp(-u*1.1)*np.exp(-((d-u*7)/1.8)**2)*min(1,max(0,u)*4)
    h=h+7.2*g**1.25*np.exp(-(XX/7.8)**2)*(1+.05*np.sin(XX*1.3+3*t)*g); near=np.maximum(0,1-(XX/(rb+.1))**2); h=np.maximum(h,np.where(near>0,top*near**.42+.45,0)*(top>TOP-1))
    co=np.empty((2*NB,3),'f'); co[:NB]=np.stack([XX.ravel(),YY.ravel(),h.ravel()],1); co[NB:]=np.stack([XX.ravel(),YY.ravel(),np.full(NB,.02)],1); OILM.data.vertices.foreach_set('co',co.ravel()); OILM.data.update()
# ---------- the two fires ----------
NA=(64,64,100) if FAST else (112,112,174); ND=(64,64,56) if FAST else (96,96,84); W=7.2; DT=1/60
def pan_fire(s,dt,k=1.,cover=None):
    m=np.clip((1.15-s.r)/.12,0,1)*np.clip((.34-s.z)/.12,0,1)*(.62+.38*np.sin(3*s.a+5*s.t)*np.cos(2*s.a-7*s.t+3*s.r))*k
    if cover is not None: m=m*(np.hypot(s.x-cover,s.y)>1.62)
    s.heat=np.maximum(s.heat,m); s.u[2]+=m*dt*6
TNG=[(q*2*np.pi/9+.3*np.sin(q*5),.8+.35*np.sin(q*3.1)) for q in range(9)]
def erupt(s,dt,t0=.35,t1=.75,push=24.):
    pan_fire(s,dt)
    if t0<s.t<t1:      # the steam shoves the oil up and out, in uneven fingers
        q=np.sin(np.pi*min(1,(s.t-t0)/(t1-t0)))**.5; k=np.clip((1.-s.r)/.2,0,1)*np.clip((.7-s.z)/.2,0,1); g=sum(b*np.exp(-((np.angle(np.exp(1j*(s.a-a))))/.28)**2) for a,b in TNG)*np.clip(s.r/.5,0,1)+.5; s.heat=np.maximum(s.heat,k*np.clip(.6+.5*g,0,1.2)); s.u[2]=np.maximum(s.u[2],push*q*k*(.55+.6*g)); s.u[0]+=k*q*dt*34*np.cos(s.a)*s.r*g; s.u[1]+=k*q*dt*34*np.sin(s.a)*s.r*g
D0,DR8=100,.9      # the quiet fire: its first 100 steps burn over the oil in shot 2, then the lid comes
lidx=lambda t: -46.*(1-e(t,16.15,17.95)); dt_of=lambda i: 14.7+(i-D0)/DR8/FPS_
def fires():
    a=Fire(NA,W,burn=1.45); A=[a.step(DT,erupt) for _ in range(70)]; d=Fire(ND,W,burn=2.3,buoy=26.); D=[]
    for i in range(250):
        c=lidx(dt_of(i))/10; on=(np.hypot(d.x-c,d.y)<1.66)&(abs(d.z-.40)<.07)
        def lid(s):
            for u in s.u: u[on]=0
            s.heat[on]=0; s.soot[on]=0; s.heat[(s.r>1.32)&(s.z<.55)]=0
        D.append(d.step(DT,lambda s,dt: pan_fire(s,dt,.8,c) if i<230 else None,lid))
        if dt_of(i)>18.05 and dt_of(i)<18.8: th=(abs(d.r-1.66)<.12)&(abs(d.z-.5)<.1)&(d.a>-2.4)&(d.a<-1.2); d.soot[th]=np.maximum(d.soot[th],.55)      # a last wisp from the edge of the lid
    return A,D
def fires_kept():
    "BL_KEEP=file: keeps the fire between looks"
    import pickle; p=os.environ.get('BL_KEEP')
    if p and os.path.exists(p): return pickle.load(open(p,'rb'))
    r=fires()
    if p: pickle.dump(r,open(p,'wb'))
    return r
def box(n): return (W*10,W*10,W*10*n[2]/n[0])
FA=Flames('gasA',NA,box(NA)); FD=Flames('gasD',ND,box(ND)); FA.o.location=(0,0,PZ-3.2+FA.o.scale.z/2); FD.o.location=(0,0,PZ-3.2+FD.o.scale.z/2); FB=1.0
def haze(): pass
sun.energy=0.; bg.inputs[0].default_value=(.10,.22,.20,1); bg.inputs[1].default_value=.13
S.view_settings.view_transform='Khronos PBR Neutral'; S.view_settings.look='None'; S.cycles.volume_max_steps=400; S.cycles.volume_step_rate=float(os.environ.get('BL_STEP','1.4')); S.cycles.volume_bounces=0; S.cycles.volume_biased=os.environ.get('BL_VOL','0')=='1'      # BL_VOL=1: three times faster small, softer flames
COOL=[area('cool',(-60,-60,90),(0,0,20),60,30000,(.45,.75,.72)),area('front',(-40,-90,40),(0,-10,8),26,30000,(.7,.9,.88)),area('rim',(70,40,70),(0,0,15),30,50000,(.6,.85,.8))]
SOFT=area('soft',(0,10,120),(0,0,10),80,0,(1.,.90,.76),sy=46)
# at the end the sun comes in through a window (a frame of bars out of sight, only its light is seen)
BARS=[]
for x0,x1,z0,z1 in((-60,60,-60,-27),(-60,60,27,60),(-60,-21,-60,60),(21,60,-60,60),(-1.6,1.6,-60,60),(-60,60,-1.6,1.6)): BARS.append(plane('bar',x0,x1,z0,z1,0,IRON))
SD=Vector((.62,.70,-.36)).normalized(); QD=SD.to_track_quat('-Z','Y')
for o in BARS: o.rotation_mode='QUATERNION'; o.rotation_quaternion=QD; o.location=Vector((6,69,58))-SD*230; o.visible_camera=o.visible_glossy=o.visible_diffuse=False
so.rotation_quaternion=QD; sun.color=(1.,.80,.52); sun.angle=.012
def glowl(name,loc,size=9): l=bpy.data.lights.new(name,'POINT'); l.color=(1,.42,.12); l.shadow_soft_size=size; o=link(bpy.data.objects.new(name,l)); o.location=loc; o.visible_camera=False; return l
L1,L2=glowl('fireback',(0,26,44),17),glowl('firefront',(-6,-44,38)); LB=plane('oilback',-60,60,-40,60,0,mat('oilback',(0,0,0),1.)); LB.rotation_euler.x=math.pi/2; LB.location=(0,26,0)      # seen only through the oil: bright in the middle, deep amber at the sides and the bottom
k=N(LB.data.materials[0]); xyz=k.n('ShaderNodeSeparateXYZ',{0:k.n('ShaderNodeTexCoord').outputs['Object']}).outputs; rr=k.math('SQRT',k.math('ADD',k.math('POWER',k.math('MULTIPLY',xyz[0],1/21.),2.),k.math('POWER',k.math('MULTIPLY',k.math('SUBTRACT',xyz[1],12.),1/15.),2.))); k.l(k.ramp(rr,[(0.,(1.,.70,.24)),(.45,(1.,.50,.10)),(1.,(.42,.12,.01))]),k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value=1.45
LB.visible_camera=LB.visible_diffuse=LB.visible_glossy=LB.visible_shadow=False; LT=area('oiltop',(0,-3,42),(0,0,10),30,5200,(1.,.50,.16),sy=14); LT.visible_camera=False; LF=area('oilfront',(-22,-46,34),(0,0,8),16,5000,(.75,.92,.90)); LF.visible_transmission=False
CK={0:[(0,(14,-140,46),(0,0,47.5),46,(0,-12,20),1.),(3.6,(12,-134,45),(0,0,48.5),46,(0,-12,20),1.)],
 1:[(3.6,(3,-74,17),(0,0,15.5),49,(0,-4,8),.9),(8.4,(1,-70,14),(0,0,14.8),49,(0,-3,6),.9),(11.75,(-1,-71,15.5),(0,0,16),49,(0,-4,9),.9)],
 2:[(11.75,(-20,-96,22),(0,0,41),40,(0,-10,22),1.),(14.7,(-22,-104,21),(0,0,46),40,(0,-10,22),1.)],
 3:[(14.7,(14,-122,54),(0,0,27.5),58,(0,-10,14),1.),(18.3,(10,-116,56),(0,0,27.),58,(0,-10,14),1.)],
 4:[(18.3,(-16,-92,44),(-7.5,-26,10.5),50,(KX,KY,3),.8),(20.4,(-14.5,-91,43),(-7.5,-26,10.5),50,(KX,KY,3),.8)],
 5:[(20.4,(58,-74,33),(3,-3,21.),58,(12,-12,14),1.),(23.55,(46,-84,36),(2,-3,21.),58,(12,-12,14),1.)],
 6:[(23.55,(-12,-116,44),(0,0,27.5),52,(0,-10,14),1.),(END,(0,-104,50),(0,0,27.5),52,(0,-10,14),1.)]}
def shot(t): return max(i for i in range(7) if t>=CUTS[i]-1e-6)
SIM=None
def pose(t):
    global SIM
    if SIM is None: q=time.time(); SIM=fires_kept(); print('fire worked out in',round(time.time()-q),'s',flush=True)
    A,D=SIM; n=shot(t); u=t-CUTS[n]
    for o in PAN: o.hide_render=n==1
    for o in TANK: o.hide_render=n!=1
    FA.o.hide_render=n not in(0,2); FD.o.hide_render=n in(0,2); heat=0
    if n in(0,2): at=(36+u*24*.27) if n==0 else (23+u*24*.37); heat=FA.set(A,at,at/60*.9,.34)/(NA[0]*NA[1]*NA[2])*FA.o.scale.z
    else:
        at={1:14+u*24*.45,3:D0+u*24*DR8,4:D0+(18.3-14.7+u)*24*DR8,5:D0+(t-14.7-2.1)*24*DR8,6:D0+(t-14.7-2.1)*24*DR8}[n]; heat=FD.set(D,at,at/60*.9,.60 if n==1 else .40,1-e(t,22.2,24.4) if n>4 else 1.,.25 if n==1 else 1.,.27 if n==1 else 9.)/(ND[0]*ND[1]*ND[2])*FD.o.scale.z
        if at>len(D)-2 or n==4 or t>24.4: FD.o.hide_render=True
    fire=min(1.,heat/1.4)
    if n==1: FD.o.scale=(58,58,box(ND)[2]*.85); FD.o.location=(0,3,TOP-.6+FD.o.scale.z/2); tank(t)
    else: FD.o.scale=box(ND); FD.o.location=(0,0,PZ-3.2+FD.o.scale.z/2)
    L1.energy=190000*fire if n!=1 else 0; L2.energy=150000*fire if n!=1 else 0
    for l in(LB,LT,LF): l.hide_render=n!=1
    up=0 if n<3 else 1+.9*e(t,17.6,21.5); COOL[0].data.energy=30000+45000*up; COOL[1].data.energy=30000+75000*up; COOL[2].data.energy=50000+30000*up; SOFT.data.energy=48000*up; bg.inputs[1].default_value=.13+.16*up      # the room comes back once the fire is covered
    sun.energy=11.*e(t,23.7,25.8) if n==6 else 0
    for o in BARS: o.hide_render=n!=6; o.location=Vector((6+3.*(t-25),69,58+1.5*(t-25)))-SD*230
    LIDO.location=(lidx(t),0,PZ+.12); LIDO.hide_render=False
    for o in LIDO.children: o.hide_render=n<3
    on=1-e(t,18.95,19.75); KN.rotation_euler.z=math.radians(-0+on*150)
    for o in [*KN.children,*TK]: o.hide_render=n!=4
    for i,o in enumerate(JET): s=on*(1+.10*math.sin(t*7+i*2.1)); o.scale=(max(1e-3,on**.5),max(1e-3,on**.5),max(1e-3,s)); o.hide_render=n==1 or on<.02
    tau=at/60 if n in(0,2) else -1
    for o,p0,v0,t0,r in DR:
        q=tau-t0; p=p0+v0*q; p[2]-=490*q*q; o.hide_render=not(n in(0,2) and q>.01 and p[2]>.2); vv=v0-np.array((0,0,980*q)); o.location=p; o.scale=(r,r,r*(1+np.linalg.norm(vv)/75)); o.rotation_quaternion=Vector(vv).to_track_quat('Z','Y')
    K=[CubicSpline([k[0] for k in CK[n]],np.array([[*k[1],*k[2],k[3],*k[4],k[5]] for k in CK[n]],float),bc_type='natural')(t)][0]; view(K[:3],K[3:6],float(K[6]),K[7:10],float(K[10]))
if __name__=='__main__':
    a=sys.argv[1:]; base=os.environ.get('BL_OUT','/tmp/w'); S.render.use_motion_blur=False
    if a[0]=='still': fr=[round(float(x)*FPS_) for x in a[1].split(',')]; pct,spp,o=int(a[2]),int(a[3]),f'{base}/still'
    else: p,m=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); fr=range(int(a[1])+p,int(a[2]),m); pct,spp,o=int(os.environ.get('BL_PCT','100')),int(a[3]),f'{base}/fr_oil_fire'
    os.makedirs(o,exist_ok=True)
    for f in fr:
        path_=f'{o}/f{f:04d}.png'
        if os.path.exists(path_): continue
        q=time.time(); S.frame_set(f); pose(f/FPS_); S.render.resolution_percentage=pct; S.cycles.samples=spp if a[0]=='still' else min(spp,{0:7,1:9,2:7,3:9}.get(shot(f/FPS_),spp));      # fire needs fewer samples to look the same, and is slow
        S.render.filepath=path_; bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-q,1),flush=True)
