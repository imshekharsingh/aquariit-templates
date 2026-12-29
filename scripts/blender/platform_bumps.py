"""The yellow bumps on a platform are a warning you can feel (Turns Out). The shoe is the one from laces_undone.py. Moves in state(), camera in CK. 1 unit = 1 cm; the track is at -y
    python platform_bumps.py still 0,5.3 30 12      python platform_bumps.py anim 0 384 16 0 8"""
import laces_undone as LU
from workbench import *
FPS_=24; e=lambda x,a,b: smooth(x,a,b)
bpy.data.objects['table'].hide_render=True
EDGE,Y0,Y1,PX,HD=-60.,-20.,20.,6.67,.55      # the drop; the bumps lie from Y0 to Y1; their spacing and height
def stone(name,c,sc=3.,rough=.75,st=.25,spec=.10):
    m=mat(name,c,rough); k=N(m); tc=k.n('ShaderNodeTexCoord').outputs['Object']; f=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':sc,'Detail':6.}).outputs[0]; g=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':.035,'Detail':3.}).outputs[0]; q=k.math('ADD',k.math('MULTIPLY',f,.55),k.math('MULTIPLY',g,.45))
    k.l(k.ramp(q,[(.33,tuple(x*(1-spec*2) for x in c)),(.5,c),(.67,tuple(min(1,x*(1+spec)) for x in c))]),k.b.inputs['Base Color']); k.bump(f,st,.05); return m
PAVE=stone('pave',(.155,.165,.155)); COPE=stone('cope',(.27,.275,.25)); BAL=stone('ballast',(.055,.065,.058),.35,.9,1.,.35); RAIL=mat('rail',(.55,.55,.53),.25,1.); FOREST=mat('forest',(.012,.085,.052),.3,coat=.6); CREAM=mat('cream',(.86,.80,.68),.35,coat=.4)
def yellow():
    "painted rubber: scuffed on the tops, a little dirt round every bump"
    m=mat('yellow',(1.,.56,.015),.5,coat=.12); k=N(m); tc=k.n('ShaderNodeTexCoord').outputs['Object']; f=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':1.6,'Detail':6.}).outputs[0]; g=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':.07,'Detail':3.}).outputs[0]; d=k.n('ShaderNodeAttribute',attribute_name='dirt').outputs['Fac']
    q=k.math('ADD',k.math('MULTIPLY',d,.55),k.math('MULTIPLY',k.math('ADD',f,g),.35)); k.l(k.ramp(q,[(.25,(1.,.60,.025)),(.45,(.97,.52,.015)),(.75,(.60,.30,.02)),(1.,(.33,.17,.02))]),k.b.inputs['Base Color']); k.bump(f,.18,.04); return m
def stones():
    "track stones, about four centimetres, dark so that words read on them"
    m=mat('ballast2',(.05,.055,.05),.9); k=N(m); tc=k.n('ShaderNodeTexCoord').outputs['Object']; w=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':.5,'Detail':3.}).outputs[1]; v=k.n('ShaderNodeVectorMath',{0:tc,1:k.n('ShaderNodeVectorMath',{0:w,1:(1.6,1.6,1.6)},operation='MULTIPLY').outputs[0]},operation='ADD').outputs[0]
    a=k.n('ShaderNodeTexVoronoi',{'Vector':v,'Scale':.24},feature='DISTANCE_TO_EDGE').outputs['Distance']; c=k.n('ShaderNodeSeparateXYZ',{'Vector':k.n('ShaderNodeTexVoronoi',{'Vector':v,'Scale':.24}).outputs['Color']}).outputs[0]
    edge=k.math('MINIMUM',k.math('MULTIPLY',a,4.),1.); k.l(k.ramp(k.math('MULTIPLY',edge,k.math('ADD',k.math('MULTIPLY',c,.6),.4)),[(0.,(.006,.007,.006)),(.45,(.035,.038,.034)),(1.,(.085,.087,.075))]),k.b.inputs['Base Color']); k.bump(k.math('ADD',edge,k.math('MULTIPLY',c,.7)),1.,1.4); return m
YEL=yellow()
def slab(name,x0,x1,y0,y1,z0,z1,m,b=.25): o=rbox(name,x1-x0,y1-y0,z1-z0,.3,m,b,3); o.location=((x0+x1)/2,(y0+y1)/2,z0); return o
for i in range(-5,6): slab(f'cope{i}',i*76-37.8,i*76+37.8,EDGE,Y0-.2,-30,0,COPE,.7)
for i in range(-8,9):
    for j in range(5): slab(f'p{i}{j}',i*45-22.3+(j%2)*22.5,i*45+22.3+(j%2)*22.5,Y1+.2+j*45,Y1+44.8+j*45,-5,0,PAVE)
slab('base',-420,420,Y1+.1,300,-20,-4.5,BAL)
def bumps():
    "one tile of the strip with its flat-topped domes, repeated"
    n=6; R=[(1.75,0.),(1.70,.10),(1.52,.36),(1.38,.49),(1.18,HD),(0,HD)]; v=[];f=[];di=[]; seg=28; h=n*PX/2; 
    for a in range(n):
        for b in range(n):
            cx,cy=-h+PX*(a+.5)+0,-h+PX*(b+.5); cx+=PX/2*(b%2)-PX/4; s0=len(v)
            for r,z in R[:-1]: v+=[(cx+r*math.cos(t),cy+r*math.sin(t),z) for t in np.linspace(0,2*math.pi,seg,endpoint=False)]; di+=[1.-z/HD*.95]*seg
            v.append((cx,cy,HD)); di.append(.0); L=len(R)-1
            f+=[(s0+i*seg+j,s0+i*seg+(j+1)%seg,s0+(i+1)*seg+(j+1)%seg,s0+(i+1)*seg+j) for i in range(L-1) for j in range(seg)]+[(s0+(L-1)*seg+j,s0+(L-1)*seg+(j+1)%seg,s0+L*seg) for j in range(seg)]
    me=mesh('domes',v,f,[YEL],sharp=50); me.data.attributes.new('dirt','FLOAT','POINT').data.foreach_set('value',di); return me
D0=bumps(); W6=6*PX
for i in range(-6,7):
    o=D0 if i==0 else link(bpy.data.objects.new(f'd{i}',D0.data)); o.location=(i*W6,0,0); slab(f'y{i}',i*W6-W6/2+.06,i*W6+W6/2-.06,Y0,Y1,-3,0,YEL,.08)
def dome_h(x,y,r=1.75):
    "how high a ball of radius r rides over the bumps"
    if not Y0-1<y<Y1+1: return 0.
    b=math.floor((y+W6/2)/PX); z=0.
    for q in(b-1,b,b+1):
        if not 0<=q<6: continue
        cy=-W6/2+PX*(q+.5); sh=PX/2*(q%2)-PX/4; cx=round((x-sh-PX/2)/PX)*PX+PX/2+sh; d=math.hypot(x-cx,y-cy); z=max(z,HD if d<1.2 else HD-(r-math.sqrt(max(0,r*r-(d-1.2)**2))) if d-1.2<r else 0)
    return max(0.,z)
plane('ballast',-900,900,-1200,EDGE,-95,stones()); slab('wall',-600,600,EDGE-.5,EDGE+3,-95,-30.2,stone('face',(.22,.25,.21)),.2)
for y in(-98,-242): slab('rail',-700,700,y-3.4,y+3.4,-80,-65,RAIL,1.)
r2=random.Random(4)
for i in range(-9,10): slab(f'sl{i}',i*62-12,i*62+12,-300,-66,-88,-80,stone('sleeper',(.085,.08,.065)) if i==-9 else bpy.data.materials['sleeper'],.6)
# ---------- a leg in each shoe ----------
DEN=LU.cloth('denim',(.004,.011,.034),(.013,.032,.092),(.060,.105,.20),.13,.4); from mathutils import noise as nz
NA=96; ZS=np.concatenate([[8.9,8.7,8.75],np.linspace(9.2,112,170)]); LEGS=[]
class Leg:
    "a trouser leg from the shoe to the hip; it follows both, so it never tears while stepping"
    def __init__(s,seed):
        A=2*np.pi*np.arange(NA)/NA; s.P=np.zeros((len(ZS),NA,2)); uv=np.zeros((len(ZS),NA,2))
        for j,z in enumerate(ZS):
            for i,a in enumerate(A):
                fold=math.exp(-max(0,z-9)/9); r=(7.6+.034*(z-9)) if j>1 else 7.2; r+=.75*fold*math.sin(z*.95+1.2*math.sin(a)+.6)*(.6+.4*math.cos(a+1))+.6*nz.noise(Vector((math.cos(a)*1.3,math.sin(a)*1.3,z*.10+seed)))+.2*nz.noise(Vector((math.cos(a)*3,math.sin(a)*3,z*.3)))
                g=min(1,(z-9)/60) if z>9 else 0; s.P[j,i]=(r*(.74+.16*g)*math.cos(a),r*math.sin(a)); uv[j,i]=(a*7.4,z)
        n=NA; f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(ZS)-1) for i in range(n)]+[tuple(range((len(ZS)-1)*n,len(ZS)*n))]
        s.o=mesh('leg',np.concatenate([s.P,np.broadcast_to(ZS[:,None,None],(len(ZS),n,1))],2).reshape(-1,3),f,[DEN],sharp=180); me=s.o.data; l=np.empty(len(me.loops),int); me.loops.foreach_get('vertex_index',l); U=uv.reshape(-1,2)[l].copy(); q=np.arange(len(l)); wrap=(l%n==0)&((q%4==1)|(q%4==2))&(q<(len(ZS)-1)*n*4); U[wrap,0]=2*math.pi*7.4; me.uv_layers.new(name='uv').data.foreach_set('uv',U.astype('f').ravel()); s.o.shape_key_add(name='Basis'); s.k=s.o.shape_key_add(name='end'); LEGS.append(s)
    def put(s,shoe,hip,which):
        M=Matrix.Translation(shoe.location)@shoe.rotation_euler.to_matrix().to_4x4(); a=np.array(M@Vector((0,8.9,9))); up=np.array(M.to_3x3()@Vector((0,0,1))); h=np.array(hip); t=np.clip((ZS-9)/(ZS[-1]-9),-.01,1); kn=np.sin(np.pi*np.clip(t,0,1))**1.0*max(0,1-abs(h[2]-a[2])/103.)*60
        C=a+(h-a)*t[:,None]+up*0; C[:,1]-=kn; low=ZS<9.3; C[low]=a+np.outer(ZS[low]-9,up); V=np.concatenate([C[:,None,:2]+s.P,np.broadcast_to(C[:,None,2:],(len(ZS),NA,1))],2)
        s.o.data.shape_keys.key_blocks[which].data.foreach_set('co',V.astype('f').ravel())
R_=LU.ropes(LU.CUTS[1]+.05,1)
for b,C in zip(LU.HALF,R_):
    V,P,D=b.line(C)
    for kb in b.o.data.shape_keys.key_blocks: kb.data.foreach_set('co',V.astype('f').ravel())
    b.o.data.vertices.foreach_set('co',V.astype('f').ravel()); b.tip.location=P; b.tip.rotation_quaternion=Vector(D).to_track_quat('Z','Y')
SA=LU.SHOE; LA,LB=Leg(1.),Leg(5.); SB=empty('shoeB')
for o in list(SA.children): c=link(o.copy()); c.parent=SB
SB.scale=(-1,1,1)
# ---------- the white cane ----------
CANE=empty('cane'); CANE.rotation_mode='QUATERNION'; WH_=mat('canew',(.93,.93,.90),.28,coat=.7,coat_r=.08); TIPM=mat('tipm',(.88,.88,.85),.5); GRIP=mat('grip',(.02,.022,.022),.7)
for o in(lathe('ball',[(0,-1.75)]+[(1.75*math.sin(a)*(1.12 if .6<a<2.5 else 1),-1.75*math.cos(a)) for a in np.linspace(.12,2.85,30)]+[(.62,1.95),(.62,3.2),(0,3.2)],m=TIPM,seg=64,sharp=60),lathe('ferr',[(0,3.),(.95,3.),(.98,3.1),(.98,6.2),(.78,6.5),(0,6.5)],m=GRIP,seg=48),lathe('shaft',[(0,6.2),(.64,6.2),(.66,150),(0,150)],m=WH_,seg=48)): o.parent=CANE
TRAIN=empty('train')      # it gives the legs no light of its own, or they change colour as it passes
for nm,z0,z1,m in(('t1',-42,2,mat('under',(.02,.03,.025),.6)),('t2',2,34,FOREST),('t3',34,40,CREAM),('t4',40,330,FOREST)): o=slab(nm,-900,900,EDGE-300,EDGE-9,z0,z1,m,.4); o.parent=TRAIN; o.visible_diffuse=o.visible_shadow=False
CUTS=[0,2.45,6.35,9.1,11.95,16.0]; END=CUTS[-1]; NS=len(CUTS)-1
def tip(u):
    "where the cane's tip is: it sweeps over smooth stone, runs onto the bumps, stops and stays"
    k=1-e(u,2.1,3.3); return (11*math.sin(u*math.pi-.9)+4)*k+1.5*(1-k),40-14*e(u,.0,2.2)-13.5*e(u,2.0,3.3)
def hold_cane(x,y,z,lx=0.): CANE.location=(x,y,z+1.75); CANE.rotation_quaternion=Vector((lx,.72,.92)).to_track_quat('Z','Y')
def step(u,a,b,p0,p1,h,ob,tw=0.):
    "one step from p0 to p1; heel first going forward, ball first going back"
    q=min(1,max(0,(u-a)/(b-a))); w=e(q,0,1); ob.location=(p0[0]+(p1[0]-p0[0])*w,p0[1]+(p1[1]-p0[1])*w,HD_(p0,p1,w)+h*math.sin(math.pi*q)**1.2); ob.rotation_euler=(tw*math.sin(math.pi*q)*(1-q*.4),0,0)
def HD_(p0,p1,w): on=lambda y: HD if Y0-8<y<Y1+4 else 0.; return on(p0[1])*(1-w)+on(p1[1])*w
def state(t):
    n=max(i for i in range(NS) if t>=CUTS[i]); u=t-CUTS[n]; pair=n in(0,3,4); SA.rotation_euler=SB.rotation_euler=(0,0,0)
    for o in SA.children: o.hide_render=n in(1,3)
    for b in LU.HALF: b.o.hide_render=b.tip.hide_render=n!=0 and n!=4
    LA.o.hide_render=n in(1,3); LB.o.hide_render=n in(1,2,3)
    for o in SB.children: o.hide_render=n in(1,2,3)
    for o in CANE.children: o.hide_render=n not in(1,3)
    for o in TRAIN.children: o.hide_render=n!=4
    TRAIN.location=(0,0,0)
    if n==0:      # a step onto the yellow
        SB.location=(10,36,0); step(u,-.4,.42,(-9,34),(-9,-3),9.,SA,-.35); step(u,.7,1.5,(10,36),(10,0),7.,SB,-.30)
    if n==1:      # the cane sweeps over smooth stone, meets the bumps, clatters, stops
        x,y=tip(u); hold_cane(x,y,dome_h(x,y),-x*.010)
    if n==2: q=u; SA.location=(0,-2,HD+3.2*(1-e(q,.0,.55))); SA.rotation_euler=(-.16*(1-e(q,.1,.75))+.05*math.sin(math.pi*min(1,max(0,(q-1.)/.8))),0,0)      # the sole comes down on them
    if n==3: x,y=tip(9.); hold_cane(x,y,dome_h(x,y),0.); SB.location=SA.location=(0,500,0)
    if n==4:
        step(u,.1,.9,(-9,-3),(-9,42),7.,SA,.22); step(u,.75,1.55,(10,0),(10,43),7.,SB,.22); TRAIN.location=(-2600+1500*max(0,u-1.0),0,0) if u<2.4 else (-2600+1500*1.4+1500*(1-math.exp(-(u-2.4)*.8))/.8,0,0)
    return n
CK={0:[(0,(5,6,152.),(0,-34,0),27,(0,-5,3),.5,-1),(2.45,(2,-3,150.),(0,-39,0),27,(0,-5,3),.5,0)],
 1:[(2.45,(46,82,62.),(-2,8,4),44,(0,25,1),.6,0),(6.35,(42,76,58.),(-2,-1,3),46,(0,6,1),.6,0)],
 2:[(6.35,(44,52,17.),(2,-1,1.5),43,(2,4,1),.5,0),(9.1,(42,49,15.),(2,-1,1.2),45,(2,4,1),.5,0)],
 3:[(9.1,(96,54,74.),(9,-4,-2),31,(0,5,0),.6,0),(11.95,(90,46,68.),(9,-9,-4),31,(0,0,0),.6,0)],
 4:[(11.95,(2,-3,150.),(0,-39,0),27,(0,-5,3),.5,0),(13.55,(2,38,151.),(0,0,0),27,(0,40,3),.5,0),(16.0,(2,41,152.),(0,2,0),27,(0,40,3),.5,0)]}
KS={n:[spline([k[0] for k in K],[np.ravel(k[i]) for k in K]) for i in range(1,7)] for n,K in CK.items()}
def legs(t,n,which):
    'the hips are just behind the eyes in the two shots looking down, above the shoe in the close one'
    if n in(0,4): y=float(KS[n][0](t)[1]); LA.put(SA,(-9.5,y+36,106),which); LB.put(SB,(9.5,y+36,106),which)
    if n==2: LA.put(SA,(SA.location[0],14,112),which)
def camera_(t,n): p,g,l,f,a,r=[k(t) for k in KS[n]]; view(p,g,float(l[0]),f,float(a[0]),float(r[0]))
MOV=[SA,SB,CANE,TRAIN,CAM]
def frame(f,pct,spp,path_):
    for o in MOV+[cd]+[L.o.data.shape_keys for L in LEGS]: o.animation_data_clear()
    S.frame_set(f); T=f/FPS_; n=max(i for i in range(NS) if T>=CUTS[i]-1e-6)
    for d in(-1,1):
        t=max(CUTS[n],min(CUTS[n+1]-1e-3,T+d*.25/FPS_)); state(t); camera_(t,n)
        legs(t,n,0 if d<0 else 1)
        for L in LEGS: L.k.value=(d+1)/2; L.k.keyframe_insert('value',frame=f+d*.25)
        for o in MOV: key(o,f+d*.25,'location'); key(o,f+d*.25,'rotation_quaternion' if o.rotation_mode=='QUATERNION' else 'rotation_euler')
    for L in LEGS: L.o.data.update()
    S.frame_set(f); S.render.resolution_percentage=pct; S.cycles.samples=spp; S.render.filepath=path_; q=time.time(); bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-q,1),flush=True)
if __name__=='__main__':
    light((.70,-.28,-.78),2.4); LU.haze(); next(n for n in S.world.node_tree.nodes if n.type=='BACKGROUND' and n!=bg).inputs[0].default_value=(.66,.50,.36,1); bg.inputs[0].default_value=(.86,.92,.90,1); bg.inputs[1].default_value=.5; sun.energy=3.4; bpy.data.lights['kick'].energy*=.15; bpy.data.lights['kick'].color=(1,.95,.9); sun.angle=.05; bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'; S.render.use_motion_blur=True; S.render.motion_blur_shutter=.35
    a=sys.argv[1:]; base=os.environ.get('BL_OUT','/tmp/w')
    if a[0]=='still': fr=[round(float(x)*FPS_) for x in a[1].split(',')]; pct,spp,o=int(a[2]),int(a[3]),f'{base}/still'
    else: p,m=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); fr=range(int(a[1])+p,int(a[2]),m); pct,spp,o=int(os.environ.get('BL_PCT','100')),int(a[3]),f'{base}/fr_platform_bumps'
    os.makedirs(o,exist_ok=True)
    for f in fr:
        path_=f'{o}/f{f:04d}.png'
        if a[0]=='still' or not os.path.exists(path_): frame(f,pct,spp,path_)
