"""A raincoat, not a submarine: whole timeline.  python3 wet.py still <t,..> <pct> [spp] | anim <a> <b> <spp> <part> <parts>"""
import sys,os,time,shutil; ARGV=sys.argv; sys.argv=[ARGV[0]]; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'techlook'))
from wet_parts import *; from mathutils import Matrix
FPS=24; DUR=29.5; N_=round(DUR*FPS); e=lambda t,a,b: float(smooth_np((t-a)/(b-a))); mix=lambda a,b,k: np.array(a,float)*(1-k)+np.array(b,float)*k
CUT=(5.25,12.95,15.86,16.90,17.85)
def names(): return set(s.collection.objects)
def grab_(n0): return [o for o in s.collection.objects if o not in n0]
def sweepdesk(z=0.): 
    m=bpy.data.materials.get('swd') or nbump(mat('swd',TEAL,.42,coat=.25,coat_r=.3),60,.08,.005); th=np.linspace(0,math.pi/2,24); pf=[(-60.,0.)]+[(16+12*math.sin(q),12*(1-math.cos(q))) for q in th]+[(28.,70.)]; mesh('sw_',[(x,y,z+v) for y,v in pf for x in(-80,80)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pf)-1)],[m])
def lights(): lamp((0,0,3),k=.8); area('wallglow',(3.5,12,11),(1.5,24,8),5,1500,(.72,1.,.93)); pass
rg_=np.random.default_rng(11)
# ---- the tank
n0=names(); sweepdesk(); lights(); P=wphone(.56); W=aquarium(5.4); CO=np.array([v.co for v in W.data.vertices],np.float32); NX,NY=200,90; XG=CO[:NX*NY,0].copy(); YG=CO[:NX*NY,1].copy(); ZW=5.4
CARD_=card((0,0,0),0,1.05); TANK=grab_(n0)
n0=names(); DR=[]; bs=sculpt('dr0',ell((0,0,0),(1,1,1.15)),(-1.2,)*3,(1.2,)*3,.12,WRIM); bs.location=(0,0,-50)
for i in range(64):
    o=link(bpy.data.objects.new('dr',bs.data)); r_=float(rg_.uniform(.05,.15)); o.scale=(r_,)*3; a=rg_.uniform(0,2*math.pi); sp=rg_.uniform(.5,1.9); o['v']=[float(sp*math.cos(a)*1.2),float(sp*math.sin(a)*.6),float(rg_.uniform(3.5,8.5)),float(rg_.uniform(0,.10))]; DR.append(o)
BUBM=mat('bubm',(.90,.98,1.),.05,coat=1.,trans=.6,ior=1.05); BU=[]
for i in range(60):
    o=link(bpy.data.objects.new('bub',bs.data)); o.material_slots[0].link='OBJECT'; o.material_slots[0].material=BUBM; r_=float(rg_.uniform(.02,.07)); o.scale=(r_,)*3; q=1 if i%2 else -1; o['v']=[float(q*rg_.uniform(.2,1.35)),float(rg_.uniform(-.5,.2)),float(rg_.uniform(.35,2.2)),float(rg_.uniform(.45,1.9)),float(rg_.uniform(1.4,2.8))]; BU.append(o)
SPL=grab_(n0)
n0=names(); starfish((-1.62,-1.05,.95),.55); SEA=grab_(n0)
n0=names(); showerhead((0,.1,9.0)); FO=foam(0,0,5.35,2.15,1.1,80); JET=[]
for i in range(90):
    o=link(bpy.data.objects.new('jet',bs.data)); r_=.034; o.scale=(r_,r_,r_*3.2); a=rg_.uniform(0,2*math.pi); q=math.sqrt(rg_.uniform(0,1)); o['v']=[float(q*math.cos(a)),float(q*math.sin(a)),float(rg_.uniform(0,1))]; JET.append(o)
SHOW=grab_(n0)
# ---- the seal
n0=names(); sweepdesk(-9.); lamp((0,-2,0),(.60,.62,-.52),3.4,.55); area('front',(3.,-14,3),(0,0,0),5,260,(1.,.9,.78)); area('wback',(-5,9,4),(-4,0,0),5,230,(.70,1.,.97)); O=edgecut(); OW=outside_water(); LF=leakfilm(); LF.data.transform(Matrix.Translation((1.6,0,0))); LF.location.x=-1.6; BD=[bead(.22),bead(.18)]; SEAL=grab_(n0); Image.open(f'{HERE}/ui_lock.png').convert('RGB').crop((0,250,1000,921)).save(f'{HERE}/edge_lock.png'); LK=bpy.data.images.load(f'{HERE}/edge_lock.png'); q=mat('elk',(0,0,0),.12,coat=1.,emit=1.0); k_=N(q); k_.l(k_.n('ShaderNodeTexImage',image=LK,extension='EXTEND').outputs[0],q.node_tree.nodes['Principled BSDF'].inputs['Emission Color']); o=mesh('elkp',[(-1.30,-2.58,1.732),(6.3,-2.58,1.732),(6.3,2.52,1.732),(-1.30,2.52,1.732)],[(0,1,2,3)],[q]); uv=o.data.uv_layers.new(); [setattr(uv.data[i],'uv',v) for i,v in enumerate(((0,0),(1,0),(1,1),(0,1)))]; SEAL.append(o); G=empty('edge'); [setattr(o,'parent',G) for o in SEAL if o.type!='LIGHT' and o.parent is None and not o.name.startswith('sw_')]
# ---- the raincoat and the toy submarine
n0=names(); sweepdesk(); lights(); P2=phone2(0,'lock'); P2.scale=(.62,)*3; raincoat(P2,1.); q0=names(); aquarium(4.7); SUB,PROP=submarine((0,0,2.5),.62,180); GT=empty('tk2'); [setattr(o,'parent',GT) for o in grab_(q0) if o.parent is None and o is not GT]; GT.location=(3.1,6.8,0); GT.scale=(1.25,1.,1.); COAT_=grab_(n0)

# ---- the check at home: a small torch runs along the edge of the screen, and one end stands open
n0=names(); sweepdesk(); lamp((0,0,1),(.55,.62,-.56),1.5,.35); PHX=3.6; FRM=mat('efm2',(.60,.59,.57),.26,1.); GL2=mat('gl2',(.010,.014,.020),.05,coat=1.)
o=lib.rbox('gph',2*PHX,3.6,.46,.42,FRM,.09); o.location=(0,1.8,.06); o=lib.rbox('gin',2*PHX-.24,3.36,.05,.36,mat('ginm',(1.,.42,.10),.6,emit=2.2,ecol=(1.,.34,.05)),.004); o.location=(0,1.8,.515)
def lifted(p):
    x,y,z=p[:,0],p[:,1],p[:,2]; u=np.clip((x-.2)/2.9,0,1); w_=np.clip(1-(y+1.8)/1.7,0,1); z=z-.20*u*u*(3-2*u)*w_*w_*(3-2*w_); return rbox((0,0,0),(PHX-.05,1.75,.075),.07)(np.stack([x,y,z],1))
o=sculpt('glid',lifted,(-3.7,-1.9,-.15),(3.7,1.9,.42),.035,GL2); o.location=(0,1.8,.615)
for x in(-1.2,-.2): o=lib.rbox('gbt',.62,.10,.13,.05,FRM,.02); o.location=(x-.9,-.03,.22)
TO=empty('torch'); q0=names(); lathe('tob',[(0,-1.9),(.20,-1.9),(.25,-1.8),(.25,-.55),(.36,-.20),(.36,.0),(.30,.02),(.30,-.06),(0,-.06)],seg=96,m=DARK,sharp=50); lathe('tor',[(.37,-.16),(.385,-.12),(.385,-.06),(.37,-.02)],seg=96,m=OR,sharp=50); lathe('tol',[(0,-.03),(.29,-.03),(.29,-.05)],seg=64,m=emis('tolm',(1.,.90,.72),14.))
for o in names()-q0: o.parent=TO
l_=bpy.data.lights.new('tosp','SPOT'); l_.energy=420; l_.color=(1.,.90,.74); l_.spot_size=math.radians(58); l_.spot_blend=.8; l_.shadow_soft_size=.18; SPT=link(bpy.data.objects.new('tosp',l_)); SPT.parent=TO; SPT.location=(0,0,.05); SPT.rotation_euler=(math.pi,0,0)
def glow(n,st,kind):
    m=mat(n,(0,0,0),1.); k=N(m); c=k.n('ShaderNodeTexCoord').outputs['Object']; q=k.n('ShaderNodeSeparateXYZ',{0:c}); X_,Y_,Z_=q.outputs
    if kind=='patch': a=k.math('EXPONENT',k.math('MULTIPLY',k.math('ADD',k.math('POWER',k.math('DIVIDE',X_,.62),2.),k.math('POWER',k.math('DIVIDE',Y_,.34),2.)),-1.))
    else: f=k.n('ShaderNodeLayerWeight',{'Blend':.5}).outputs['Facing']; a=k.math('MULTIPLY',k.math('POWER',k.math('SUBTRACT',1.,f),1.6),k.math('MAXIMUM',k.math('SUBTRACT',1.,k.math('DIVIDE',Z_,1.95)),0.))
    em=k.n('ShaderNodeEmission',{'Color':(1.,.92,.76,1),'Strength':st}).outputs[0]; tr=k.n('ShaderNodeBsdfTransparent').outputs[0]; k.l(k.n('ShaderNodeMixShader',{0:k.math('MINIMUM',a,1.) if kind=='patch' else k.math('MULTIPLY',a,.30),1:tr,2:em}).outputs[0],m.node_tree.nodes['Material Output'].inputs[0]); return m
# the pool of light on the side of the phone, and the soft beam that makes it
PATCH_=mesh('ptch',[(-2.2,-.9,0),(2.2,-.9,0),(2.2,.9,0),(-2.2,.9,0)],[(0,1,2,3)],[glow('gpt',3.2,'patch')]); PATCH_.rotation_euler=(math.pi/2,0,0); PATCH_.visible_shadow=False
BEAM=lathe('bem',[(.27,.03),(.62,1.95)],seg=96,m=glow('gbm',1.0,'beam')); BEAM.parent=TO; BEAM.visible_shadow=False; l_.energy=900; EDGE=grab_(n0)
# ---- buying used: nobody knows what the seals have been through, so the water goes away
n0=names(); sweepdesk(); lights(); P3=phone2(0,'lock'); P3.scale=(.50,)*3; st=lib.rbox('pst',1.7,1.1,.30,.14,mat('tstm',(.92,.62,.24),.28,1.),.08); st.location=(-.75,.15,0)
TG=empty('utag'); q0=names(); FB3=bpy.data.fonts.load(f'{HERE}/../../cover/InterDisplay-Bold.otf'); lib.rbox('ut',2.3,.06,1.45,.05,nbump(mat('wcm',(.86,.82,.74),.65),60,.10,.004),.015)
for b,z,sz,m in(('Used',.98,.56,KM),('like new',.42,.34,RM)): q=bpy.data.curves.new('tx','FONT'); q.body=b; q.font=FB3; q.size=sz; q.align_x='CENTER'; q.align_y='CENTER'; q.extrude=.004; q.materials.append(m); o=link(bpy.data.objects.new('tx',q)); o.location=(0,-.036,z); o.rotation_euler=(math.pi/2,0,0)
for o in names()-q0-{TG}: o.parent=TG
TG.location=(-.75,-1.35,.02); TG.rotation_euler=(math.radians(-9),0,0)
GLS=empty('glass'); q0=names(); lathe('gls',[(0,.05),(.74,.05),(.80,.12),(.90,2.55),(.95,2.58),(.98,2.54),(.88,.08),(.80,0),(0,0)],seg=128,m=TNK,sharp=50); lathe('glw',[(0,.08),(.72,.08),(.78,.16),(.86,1.95),(.80,1.98),(0,1.96)],seg=128,m=WAT,sharp=50); tube('glr',[(.945*math.cos(a),.945*math.sin(a),2.57) for a in np.linspace(0,2*math.pi,97)[:-1]],.022,RIMG,seg=12,cyc=True); tube('glb',[(.82*math.cos(a),.82*math.sin(a),.03) for a in np.linspace(0,2*math.pi,97)[:-1]],.020,RIMG,seg=12,cyc=True)
for o in names()-q0-{GLS}: o.parent=GLS
USED=grab_(n0)
def edgecheck(tl,L):
    use(EDGE); k=e(tl,.2,L-1.9); x=-3.0+5.2*k; A=np.array((x-.10,-.95,2.05)); T_=np.array((x+.10,.02,.60)); TO.location=A; TO.rotation_mode='QUATERNION'; TO.rotation_quaternion=Vector(T_-A).to_track_quat('Z','Y'); PATCH_.location=(x+.10,-.055,.30-.16*e(tl,1.6,3.6)); q_=1-.35*e(tl,1.6,3.6); PATCH_.scale=(q_,q_,1)
    q=e(tl,0,L); shoot(mix((2.6,-8.8,5.0),(6.6,-6.8,3.6),q),mix((-2.5,.9,.85),(1.75,.75,.85),e(tl,0,L-1.7)),mix(50,55,q),mix((-1.5,0,.6),(2.6,0,.7),e(tl,.6,L-1.9)),.14)
def used_(tl,L):
    use(USED); P3.location=(-.75,.35,2.78); P3.rotation_euler=(math.radians(83),0,math.radians(7)); k=e(tl,1.15,2.5); GLS.location=(1.45+3.4*k,-.75+.5*k,0)
    q=e(tl,0,L); shoot(mix((.9,-19.5,5.6),(.3,-18.4,5.2),q),mix((.25,0,2.05),(-.62,0,2.05),e(tl,1.0,3.0)),mix(62,72,q),(-.6,-1.2,2.),.16)
ALL=set(TANK)|set(SPL)|set(SEA)|set(SHOW)|set(SEAL)|set(COAT_)|set(EDGE)|set(USED)
def use(*Ls):
    k=set().union(*map(set,Ls))
    for o in ALL: o.hide_render=o not in k
SEG=[(0,CUT[0],[(0,(1.3,-22.,8.6),(.0,-.6,4.5),50,(0,-.6,3.),.16),(1.6,(1.1,-21.2,8.2),(.05,-.6,3.7),53,(0,-.6,3.),.16),(1.9,(1.05,-21.1,8.1),(.05,-.6,3.6),53,(0,-.6,3.),.16),(3.1,(.8,-20.8,8.2),(.10,-1.8,2.05),46,(.2,-7.,1.),.16),(5.3,(.6,-20.5,8.0),(.10,-1.8,2.00),46,(.2,-7.,1.),.16)]),
 (CUT[0],CUT[1],[(CUT[0],(1.9,-12.5,15.5),(1.55,.2,1.4),50,(1.2,-1.,1.7),.16),(5.9,(2.0,-13.2,14.6),(1.5,.1,1.3),50,(1.,-1.4,1.6),.16),(7.9,(2.3,-16.4,5.6),(-.15,0,-.20),58,(-.9,-2.6,.8),.12),(9.3,(1.5,-14.8,4.6),(-.55,0,.15),66,(-.9,-2.6,.8),.10),(11.6,(1.4,-14.6,4.4),(-.35,0,-.05),66,(-.7,-2.6,.7),.10),(12.95,(1.4,-14.4,4.2),(.05,0,-.35),64,(-.3,-2.5,.3),.10)]),
 (CUT[1],CUT[2],[(CUT[1],(-1.2,-19.5,6.0),(0,0,3.35),50,(0,-.6,3.),.16),(CUT[2],(-.9,-18.6,5.7),(0,0,3.35),50,(0,-.6,3.),.16)]),
 (CUT[2],CUT[3],[(CUT[2],(1.0,-18.4,5.6),(0,0,3.4),50,(0,-.6,3.),.16),(CUT[3],(.8,-17.8,5.4),(0,0,3.4),50,(0,-.6,3.),.16)]),
 (CUT[3],CUT[4],[(CUT[3],(-1.0,-20.5,8.0),(0,0,5.1),50,(0,-.6,5.),.16),(CUT[4],(-.8,-19.9,7.8),(0,0,5.1),50,(0,-.6,5.),.16)]),
 (CUT[4],99,[(CUT[4],(1.2,-20.5,6.2),(.45,0,2.75),46,(-1.3,-1.4,3.),.14),(22.4,(.7,-18.4,5.4),(.45,0,2.85),46,(-1.3,-1.4,3.),.14)])]
def camera_(t):
    for a,b,K in SEG:
        if a<=t<b:
            for p,q in zip(K,K[1:]):
                if t<=q[0] or q is K[-1]: k=e(t,p[0],q[0]); return shoot(mix(p[1],q[1],k),mix(p[2],q[2],k),p[3]*(1-k)+q[3]*k,mix(p[4],q[4],k),p[5]*(1-k)+q[5]*k)
def surf(fn): co=CO.copy(); co[:NX*NY,2]=ZW+fn(XG,YG); W.data.vertices.foreach_set('co',co.ravel()); W.data.update()
def setp(P_,loc,tilt=0,yaw=8,roll=0): P_.location=loc; P_.rotation_euler=(math.radians(82+tilt),math.radians(roll),math.radians(yaw))
TH0=.52   # the moment the phone meets the water
FILM=(0,3.80,10.5,13.20,14.05,15.20,21.45,25.75,29.5)
SHOT=(((0,3.8),(0,3.8)),((3.8,7.5,8.3,10.5),(5.251,10.55,11.25,12.949)),((10.5,13.2),(12.951,15.859)),((13.2,14.05),(15.861,16.899)),((14.05,15.2),(16.901,17.849)),'edge','used',((25.75,29.5),(17.851,21.65)))
def frame(t):
    "t = film seconds; the shots keep the clock they were first drawn with"
    i=min(sum(t>=x-1e-6 for x in FILM)-1,len(SHOT)-1); q=SHOT[i]
    if q=='edge': return edgecheck(t-FILM[i],FILM[i+1]-FILM[i])
    if q=='used': return used_(t-FILM[i],FILM[i+1]-FILM[i])
    t=float(np.interp(t,*q))
    if t<CUT[0]:
        use(TANK,SPL); z=(5.4+2.6+ (12*(TH0-t)+0)) if t<TH0 else 2.85+5.15*math.exp(-(t-TH0)*3.1)*max(0,math.cos((t-TH0)*1.35) if t-TH0<1.1 else 0.09*math.exp(-(t-TH0-1.1)*3)); r_=2.5*math.sin(t*2.3)*math.exp(-t*.7); setp(P,(0,.1,max(z,2.85)),0,8,r_)
        q=t-TH0; h=np.hypot(XG/1.25,YG); surf(lambda X,Y: 0*X+.004*np.sin(2*X+1.4*t) if q<0 else (.26*np.exp(-q*1.5)*np.sin(5.2*h-q*13)*np.exp(-h*.25)*min(1,q*6)+.05*np.exp(-q*.6)*np.sin(2.4*X-5*q+Y)))
        for o in DR: vx,vy,vz,d=o['v']; u=q-d; o.location=(vx*max(u,0)*.8,vy*max(u,0)*.8,5.4+vz*u-9*u*u); o.hide_render=u<0 or (o.location.z<5.35)
        for o in BU: x,y,z1,d,v=o['v']; u=q-d*.6+.1; zz=z1+v*u*.9; o.location=(x+.05*math.sin(u*9+x*7),y,zz); o.hide_render=u<0 or zz>5.25 or q<.25
        k=e(t,2.05,2.75); CARD_.location=(7.*(1-k)+.15,-7.4,.02); CARD_.rotation_euler=(math.radians(-9),0,math.radians(-3-14*(1-k)))
    elif t<CUT[1]:
        use(SEAL); kn=sum(.12*math.exp(-(t-a)*9)*math.sin((t-a)*46)*(t>=a) for a in(10.62,11.25)); G.location=(0,0,kn); G.rotation_euler=(0,kn*.15,0); w_=t>=10.66; O['seal'].hide_render=w_; O['worn'].hide_render=not w_; u=e(t,10.66,12.3); O['worn'].scale=(1,1,1.10-.10*u)
        pr=.05*math.sin(t*2.2); OW.location=(-.05+pr*(t<10.6),0,0); O['seal'].scale=(1-.03*math.sin(t*2.2),1,1); g_=e(t,11.35,11.95); LF.scale=(max(1.30*g_,.01),1,1); LF.hide_render=g_<.02
        for o,t0 in zip(BD,(12.0,12.42)): u=t-t0; o.hide_render=u<0; o.location=(.36+.05*(t0>12.1),-2.40,max(.62-7*max(0,u-.12)**2,-1.50)); q_=e(u,.66,.80); o.scale=(1+.75*q_,1+.5*q_,1-.62*q_); o.location.z-=.02*q_
        O['led'].inputs['Emission Strength'].default_value=9.*(1 if t<12.45 else (.15+.85*(math.sin(t*61)>0))*(1-e(t,12.5,12.85)))
    elif t<CUT[2]: use(TANK); CARD_.location=(0,-60,0); setp(P,(0,.1,2.85),0,-6); surf(lambda X,Y:.006*np.sin(2.*X+1.5*t))
    elif t<CUT[3]: use(TANK,SEA); CARD_.location=(0,-60,0); setp(P,(.06*math.sin(t*5),.1,2.87),0,7,4*math.sin(t*5.2)); surf(lambda X,Y:.33*np.sin(1.9*X+.6*Y-6.5*t)+.10*np.sin(4.7*X-9*t+1))
    elif t<CUT[4]:
        use(TANK,SHOW); CARD_.location=(0,-60,0); setp(P,(0,.1,2.85),0,-6); surf(lambda X,Y:.035*np.sin(7*X+14*t)*np.cos(6*Y-11*t)); 
        for o in JET: x,y,ph=o['v']; u=(ph+t*2.6)%1; o.location=(x*(.95+.25*u),.1+y*(.95+.25*u)*.8,8.85-3.2*u)
    else:
        use(COAT_); q=t-CUT[4]; hp=abs(math.sin(q*3.6))*.26*(1-e(t,20.2,20.8)); P2.location=(-1.25,-1.,3.14+hp); P2.rotation_euler=(math.radians(84),math.radians(5*math.sin(q*3.6)*(1-e(t,20.2,20.8))),math.radians(10+6*math.sin(q*1.2))); SUB.location=(1.7-.62*q,0,2.35+.10*math.sin(q*2)); SUB.rotation_euler=(0,math.radians(3*math.sin(q*1.7)),math.radians(180)); PROP.rotation_euler=(q*13,0,0)
    camera_(t)
if __name__=='__main__':
    a=ARGV; pct=int(os.environ.get('BL_PCT','100')); out=os.environ.get('BL_OUT','/tmp/bl')
    if a[1]=='still': D=out+'/zstill'; shutil.rmtree(D,ignore_errors=True); F=[float(x) for x in a[2].split(',')]; pct=int(a[3]); spp=int(a[4]) if len(a)>4 else 8; jobs=[(x,f'{D}/t{x:06.2f}.png') for x in F]
    else: D=out+'/fr_wet'; spp=int(a[4]); jobs=[(f/FPS,f'{D}/f{f:04d}.png') for f in range(int(a[2])+int(a[5]),min(int(a[3]),N_),int(a[6]))]
    os.makedirs(D,exist_ok=True); s.render.resolution_x,s.render.resolution_y=1080,1920; s.render.resolution_percentage=pct; s.cycles.samples=spp
    for t,p in jobs:
        if os.path.exists(p): continue
        t0=time.time(); s.frame_set(round(t*FPS)); frame(t); s.render.filepath=p; bpy.ops.render.render(write_still=True); print('FR',p[-9:-4],round(time.time()-t0,2),flush=True)
