"""Why ketchup comes out all at once (Turns Out). The sauce is a real worked-out fluid (ketchup_flow.py, sauce.py), its skins lie in BL_KEEP. Moves in state(), camera in CK. 1 unit = 1 cm
    python ketchup.py still 0,5.3 30 12      python ketchup.py anim 0 528 16 0 8"""
from workbench import *
from ketchup_flow import CHIPS,MOUTH,FLOWS,KNOCK,GIVE,pour_at,shake_at,SHAKE0
from sauce_skin import skin; from ketchup_shape import *
KEEP=os.environ.get('BL_KEEP','/tmp/ket'); FPS_=24
SAGE=mat('sage',(.27,.40,.27),.78,sheen=.2); bpy.data.objects['table'].data.materials[0]=SAGE; FOREST=mat('forest',(.012,.085,.052),.35,coat=.4); CREAM=mat('cream',(.86,.80,.68),.24,coat=.7,coat_r=.06); PAPER=mat('paper',(.88,.82,.68),.6); CAP=mat('capm',(.90,.86,.76),.32,coat=.3)
k=N(CREAM); tc=k.n('ShaderNodeTexCoord').outputs['Object']; n_=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':4.5,'Detail':2.}).outputs[0]; w_=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':.7,'Detail':2.}).outputs[0]
k.l(k.ramp(k.math('ADD',n_,k.math('MULTIPLY',w_,.06)),[(.0,(.88,.82,.70)),(.70,(.82,.75,.61)),(.73,(.36,.23,.12)),(1.,(.30,.18,.08))]),k.b.inputs['Base Color']); k.bump(w_,.08,.12)
def sauce_mat():
    "tomato: deep red where thick, light comes through the thin edges, a smooth wet shine"
    m=mat('sauce',(.50,.012,.003),.17,coat=1.,coat_r=.05,sss=.35); b=m.node_tree.nodes['Principled BSDF']; b.inputs['Subsurface Radius'].default_value=(1.,.12,.05); b.inputs['Subsurface Scale'].default_value=.25; b.inputs['IOR'].default_value=1.40
    k=N(m); tc=k.n('ShaderNodeTexCoord').outputs['Object']; f=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':13.,'Detail':3.}).outputs[0]; k.l(k.ramp(f,[(.3,(.47,.010,.002)),(.7,(.53,.014,.003))]),b.inputs['Base Color']); return m
SAUCE=sauce_mat(); GL=mat('glass',(.95,.985,.97),.02,trans=1.,ior=1.46); clear(GL)
INSIDE=mat('inside',(.56,.008,.006),.5,sss=.25,ecol=(.9,.010,.012),emit=.165); INSIDE.node_tree.nodes['Principled BSDF'].inputs['Subsurface Scale'].default_value=.25      # behind glass it would look brown: no second shine, a little lift
def chip_mat():
    m=mat('chip',(.93,.56,.15),.5,sss=.18,coat=.22,coat_r=.3); b=m.node_tree.nodes['Principled BSDF']; b.inputs['Subsurface Radius'].default_value=(.6,.3,.08); b.inputs['Subsurface Scale'].default_value=.3
    k=N(m); tc=k.n('ShaderNodeTexCoord').outputs['Object']; oi=k.n('ShaderNodeObjectInfo').outputs['Random']; big=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':1.1,'Detail':3.,'W':oi},noise_dimensions='4D').outputs[0]; fine=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':7.,'Detail':4.}).outputs[0]
    at=k.n('ShaderNodeAttribute',attribute_name='brown').outputs['Fac']; q=k.math('ADD',k.math('ADD',k.math('MULTIPLY',at,.40),k.math('ADD',k.math('MULTIPLY',big,.62),k.math('MULTIPLY',oi,.26))),k.math('MULTIPLY',fine,.12))
    k.l(k.ramp(q,[(.34,(.97,.76,.34)),(.60,(.94,.60,.17)),(.86,(.78,.36,.06)),(1.,(.50,.18,.03))]),b.inputs['Base Color']); k.bump(k.math('ADD',fine,k.math('MULTIPLY',big,.6)),.35,.05); return m
CHIP=chip_mat(); r_=random.Random(5); CH=[]
from mathutils import noise as nz
def chip(i,c):
    "a cut potato stick: soft uneven sides, browned along its edges and at both ends"
    x,y,z,qw,qx,qy,qz,l,w,h=c; bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.name=f'chip{i}'; me=o.data
    import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if abs((e.verts[0].co-e.verts[1].co).x)>.5],cuts=26); bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if abs((e.verts[0].co-e.verts[1].co).x)<1e-5],cuts=6,use_grid_fill=True); br=bm.verts.layers.float.new('brown'); s=i*7.3; bow=r_.uniform(-.42,.42); sag=r_.uniform(-.22,.10); tip=r_.uniform(.0,.22)
    for v in bm.verts:
        p=np.array(v.co)*(l,w,h); a=np.abs(np.array(v.co))*2; ed=max(a[1],0)**6*max(a[2],0)**6; en=max(0,1-(l/2-abs(p[0]))/.55); R=.24; q=np.abs(p)-(np.array((l,w,h))/2-R); o_=np.maximum(q,0); n=np.linalg.norm(o_)
        if n>R: p=np.sign(p)*(np.minimum(np.abs(p),np.array((l,w,h))/2-R)+o_/n*R)
        d=nz.noise(Vector((p[0]*.7+s,p[1]*.9,p[2]*.9)))*.10+nz.noise(Vector((p[0]*2.1,p[1]*2.1+s,p[2]*2.1)))*.035; dn=o_/n if n>1e-6 else np.zeros(3); f=np.sign(p)*np.where(a>.99,1,0); f=f/max(1,np.linalg.norm(f)); p=p+f*(d-.02); th=1-tip*max(0,2*p[0]/l)**2; p[1]*=th; p[2]*=th; b_=1-(2*p[0]/l)**2; p[1]+=bow*(b_-.6)*l/7; p[2]+=sag*(b_-.6)*l/7
        v.co=Vector(p); v[br]=min(1,.75*ed+.8*en**2)
    bm.to_mesh(me); bm.free(); me.materials.append(CHIP); smooth_(o,180); o.rotation_mode='QUATERNION'; o.rotation_quaternion=(qw,qx,qy,qz); o.location=(x,y,z); return o
for i,c in enumerate(CHIPS): CH.append(chip(i,c))
PLATE=lathe('plate',[(0,.5),(6.2,.5),(6.7,.54),(7.4,.80),(8.7,1.46),(8.95,1.50),(9.1,1.42),(8.9,1.22),(7.5,.42),(6.9,.12),(6.5,0),(0,0)],m=CREAM,seg=200,sharp=60)
# ---------- the bottle: its mouth is the origin, its body goes up along z ----------
BOT=empty('bottle'); BOT.rotation_mode='QUATERNION'
o=lathe('glass',smoothprof(OUT)+smoothprof(INN),m=GL,seg=180,sharp=70); o.parent=BOT
LAB=lathe('label',[(3.065,11.4),(3.085,11.42),(3.085,17.2),(3.065,17.22)],m=PAPER,seg=180); LAB.parent=BOT; BAND=lathe('band',[(3.087,13.2),(3.10,13.22),(3.10,14.9),(3.087,14.92)],m=FOREST,seg=180); BAND.parent=BOT
def inner(z): return float(np.interp(z,[p[1] for p in reversed(INN)],[p[0] for p in reversed(INN)]))
ISM=smoothprof(INN)[::-1]; FULL=lathe('full',[(0,2.4)]+[(float(np.interp(z,[p[1] for p in ISM],[p[0] for p in ISM]))-.03,z) for z in np.linspace(2.4,15.5,90)]+[(0,15.5)],m=INSIDE,seg=140,sharp=180); FULL.parent=BOT
FULL0=lathe('full0',[(0,.30),(.55,.32),(.9,.42),(1.06,.62)]+[(float(np.interp(z,[p[1] for p in ISM],[p[0] for p in ISM]))-.03,z) for z in np.linspace(.8,15.5,110)]+[(0,15.5)],m=INSIDE,seg=140,sharp=180); FULL0.parent=BOT      # the tidy pour: the neck stays full
FULL3=lathe('full3',[(0,10.75)]+[(float(np.interp(z,[p[1] for p in ISM],[p[0] for p in ISM]))-.03,z) for z in np.linspace(10.75,17.,60)]+[(0,17.)],m=INSIDE,seg=140,sharp=180); FULL3.parent=BOT      # behind the neck that really flows
AN=np.linspace(0,2*math.pi,180,endpoint=False); LID=mesh('lid',[((1.52+(.035 if (j//2)%2 and 0<i<4 else 0)-(.12 if i in(0,4) else 0))*math.cos(a),(1.52+(.035 if (j//2)%2 and 0<i<4 else 0)-(.12 if i in(0,4) else 0))*math.sin(a),z) for i,z in enumerate((1.62,1.5,.6,-.12,-.24)) for j,a in enumerate(AN)]+[(0,0,-.25)],[(i*180+j,i*180+(j+1)%180,(i+1)*180+(j+1)%180,(i+1)*180+j) for i in range(4) for j in range(180)]+[(4*180+j,4*180+(j+1)%180,900) for j in range(180)],[CAP],sharp=40); LID.parent=BOT
SK=mesh('skin',[(0,0,0),(1,0,0),(0,1,0)],[(0,1,2)],[SAUCE]); LAST=[None]; BULGE=SWING=FREE=0.
def sauce(name,i):
    "the skin of picture i of a shot"
    if LAST[0]==(name,i): return
    LAST[0]=(name,i); p=f'{KEEP}/{name}/s{i:04d}.npz'
    if not os.path.exists(p):
        X=np.load(f'{KEEP}/{name}/p{i:04d}.npy').astype(float); v,f=skin(X,X.min(0)-1,X.max(0)+1); np.savez(p,v=v,f=f)
    z=np.load(p); me=bpy.data.meshes.new('skin'); v,f=z['v'].copy(),z['f']; inside=np.zeros(len(v),bool)
    if name!='pour':      # where it lies against the glass it takes the glass's own smooth inside
        if name=='shake': m_,d_=np.array((0,0,19.)),np.array((0,0,1.))
        else: m_,d_=np.array(MOUTH[name][0],float),np.array(MOUTH[name][1],float); d_/=np.linalg.norm(d_)
        s_=(v-m_)@d_; s_=np.maximum(s_,-18.5) if name=='shake' else s_; ax0=(v-m_)@d_; ax=m_+np.outer(s_,d_); rv=v-(m_+np.outer(ax0,d_)); r=np.linalg.norm(rv,axis=1); R=np.interp(-s_,[q[1] for q in ISM],[q[0] for q in ISM])-.03; inside=(s_<-.05)&(r<R+.5); g_=.55 if name=='shake' else .30; inside|=(name=='shake'); w=np.clip((r-(R-g_))/(g_*.6),0,1)*inside*np.clip((-s_-.05)/.2,0,1); new=r+(R-r)*w; v=(ax+rv*(new/np.maximum(r,1e-6))[:,None]).astype('f4')
    if name=='neck' and BULGE>0: s_=(v-m_)@d_; r=np.linalg.norm(v-m_-np.outer(s_,d_),axis=1); k_=np.clip(1-(r/1.12)**2.6,0,1)**.62*np.exp(np.minimum(s_,0)/.8); S_=max(.3,float(s_.max())); q_=np.clip(s_/(.75*S_),0,1); w_=v-m_-np.outer(s_,d_); r_c=np.linalg.norm(w_-w_[s_>.5*S_].mean(0),axis=1) if (s_>.5*S_).any() else r; k_=k_*(1-FREE)+q_*q_*(3-2*q_)*(.45+.55*np.clip(1-(r_c/1.25)**2,0,1))*FREE; v=(v+np.outer(BULGE*k_,d_)+np.outer(SWING*k_*np.clip((s_+BULGE*k_)/.9,0,1.5),(d_[2],0,-d_[0]))).astype('f4'); inside&=((v-m_)@d_<.07)      # a knock pushes it out of the mouth, and it holds
    me.vertices.add(len(v)); me.vertices.foreach_set('co',v.ravel()); me.loops.add(f.size); me.loops.foreach_set('vertex_index',f.ravel()); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start',np.arange(0,f.size,3,dtype='i4')); me.update(); me.validate(); me.shade_smooth(); me.materials.append(SAUCE); me.materials.append(INSIDE); me.polygons.foreach_set('material_index',inside[f].all(1).astype('i4')); old=SK.data; SK.data=me; bpy.data.meshes.remove(old)
def haze():
    w=S.world.node_tree; out=next(n for n in w.nodes if n.type=='OUTPUT_WORLD'); old=out.inputs[0].links[0].from_socket; b=w.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value=(.335,.47,.335,1); b.inputs[1].default_value=1.; lp=w.nodes.new('ShaderNodeLightPath'); mx=w.nodes.new('ShaderNodeMixShader'); w.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]); w.links.new(old,mx.inputs[1]); w.links.new(b.outputs[0],mx.inputs[2]); w.links.new(mx.outputs[0],out.inputs[0])
CUTS=[0,3.3,9.85,14.1,19.7]; END=CUTS[-1]; NECK=Vector((0,0,20.)); e=lambda x,a,b: smooth(x,a,b)
def place(m,d,roll=0): d=Vector(d).normalized(); BOT.location=m; BOT.rotation_quaternion=(-d).to_track_quat('Z','Y')
def jolt(u):
    "each knock: the bottle draws back, shoots forward and stops dead -> bottle's shift, how far the sauce comes out, how far it swings (cm)"
    j=b=w=0.
    for (A,H,P,Q),q in zip(JOLT,KNOCK):
        x=u-q; j+=-A*e(x,-.26,-.09)*(1-e(x,-.09,.0))+(A*.55*math.exp(-9*x)*math.cos(15*x) if x>0 else A*.55*e(x,-.05,.0))
        if x>0: r=1-math.exp(-26*x); b+=r*(H+P*math.exp(-1.9*x)*(.6+.4*math.cos(14.*x))); w+=r*(.15*H+Q*math.exp(-1.7*x)*math.sin(12.*x))
    return j,b,w
JOLT=[(1.6,.4,1.35,.5),(2.2,.35,1.7,.62),(3.4,.5,1.9,.4)]      # bottle's draw-back, what stays out, the wobble, the swing
def state(t):
    n=max(i for i in range(4) if t>=CUTS[i]); u=t-CUTS[n]; i=int(round(u*24)); pile=n in(0,3)
    for o in CH+[PLATE]: o.hide_render=not pile
    LID.hide_render=n!=2; FULL.hide_render=n!=0; FULL0.hide_render=n!=3; FULL3.hide_render=n!=1; SK.parent=None; SK.matrix_basis=Matrix(); SK.hide_render=False
    if n==0: place(*MOUTH['flood']); sauce('flood',i+FLOWS['flood']['skip'])
    if n==1:
        d=np.array(MOUTH['neck'][1]); d/=np.linalg.norm(d); j,bu,sw=jolt(u); m=NECK+Vector(d*j); place(m,d); SK.location=m; global BULGE,SWING,FREE; FREE=e(u,GIVE+.12,GIVE+.55); BULGE=bu*(1-e(u,GIVE+.25,GIVE+1.2)); SWING=sw*(1-e(u,GIVE+.1,GIVE+.8)); LAST[0]=None; sauce('neck',min(92,max(0,i-round((GIVE-.1)*24))))
    if n==2:
        (x,_,z),th=shake_at(u); up=Matrix.Translation((x,0,.03+z+1.7*e(u,2.25,2.7)))@Matrix.Translation((0,0,8))@Matrix.Rotation(th,4,'Y')@Matrix.Translation((0,0,-8)); m=up@Vector((0,0,19)); place(m,up.to_3x3()@Vector((0,0,1))); SK.matrix_basis=up; sauce('shake',max(0,i-round(SHAKE0*24)))
        on=e(u,-.7,1.7); LID.location=(0,0,-(1-on)*3.4); LID.rotation_euler=(0,0,-5.*e(u,1.5,2.15))
    else: LID.location=(0,0,0)
    if n==3: m,d,_=pour_at(u); place(m,d); sauce('pour',min(i,178)+FLOWS['pour']['skip'])
    return n
CK={0:[(0,(6.,-50,32.),(.2,0,5.3),56,(0,-2,4),.5,-1),(3.3,(5.,-46,29.),(.4,0,4.9),57,(0,-3,3.5),.5,0)],
 1:[(3.3,(2.5,-33,35.),(.2,0,21.6),66,(0,-1,20),.4,0),(9.85,(1.5,-30.5,33.5),(.6,0,21.),66,(0,-1,20),.4,0)],
 2:[(9.85,(4.,-56,40.),(0,0,11.5),55,(0,-3,10),.6,0),(14.1,(3.,-54,38.5),(0,0,11.4),55,(0,-3,10),.6,0)],
 3:[(14.1,(6.,-50,32.),(.2,0,5.3),56,(0,-2,4),.5,1),(17.2,(3.,-47,30.),(.2,0,5.2),56,(0,-3,3.5),.5,0),(19.7,(0.,-43,27.),(.1,0,4.7),60,(0,-3,3.5),.5,0)]}
KS={n:[spline([k[0] for k in K],[np.ravel(k[i]) for k in K]) for i in range(1,7)] for n,K in CK.items()}
def camera_(t,n): p,g,l,f,a,r=[k(t) for k in KS[n]]; view(p,g,float(l[0]),f,float(a[0]),float(r[0]))
MOV=[BOT,LID,SK,CAM]
def frame(f,pct,spp,path_):
    for o in MOV+[cd]: o.animation_data_clear()
    S.frame_set(f); T=f/FPS_; n=max(i for i in range(4) if T>=CUTS[i]-1e-6)
    for d in(-1,1):
        g=f+d*.25; t=max(CUTS[n],min(CUTS[n+1]-1e-3,T+d*.25/FPS_)); state_(t); camera_(t,n)
        for o in MOV: key(o,g,'location'); key(o,g,'rotation_quaternion' if o.rotation_mode=='QUATERNION' else 'rotation_euler')
    S.frame_set(f); state(T+1e-6); S.frame_set(f); S.render.resolution_percentage=pct; S.cycles.samples=spp; S.render.filepath=path_; q=time.time(); bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-q,1),flush=True)
def state_(t):      # the same moves, without changing the sauce's skin
    global sauce; k=sauce; sauce=lambda *a: None; state(t); sauce=k
if __name__=='__main__':
    light(); bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'; S.render.use_motion_blur=True; S.render.motion_blur_shutter=.35; bg.inputs[0].default_value=(.86,.92,.90,1); haze(); S.cycles.transparent_max_bounces=16
    a=sys.argv[1:]; base=os.environ.get('BL_OUT','/tmp/w')
    if a[0]=='still': fr=[round(float(x)*FPS_) for x in a[1].split(',')]; pct,spp,o=int(a[2]),int(a[3]),f'{base}/still'
    else: p,m=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); fr=range(int(a[1])+p,int(a[2]),m); pct,spp,o=int(os.environ.get('BL_PCT','100')),int(a[3]),f'{base}/fr_ketchup'
    os.makedirs(o,exist_ok=True)
    for f in fr:
        path_=f'{o}/f{f:04d}.png'
        if a[0]=='still' or not os.path.exists(path_): frame(f,pct,spp,path_)
