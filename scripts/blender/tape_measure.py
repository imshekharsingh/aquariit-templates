"""Tape measure: why the metal tip is loose (Turns Out). Every move is timed in state(), the camera in CK, the voice in snd_tape_measure.py.
    python tape_measure.py still 0,2.6,9.5 30 6      python tape_measure.py anim 0 634 16 0 12"""
from workbench import *
import tape_blade
# Turns Out's own table: sage green, cream and forest, one marigold blade; tangerine only for the thickness
SAGE=mat('sage',(.27,.40,.27),.78,sheen=.2); bpy.data.objects['table'].data.materials[0]=SAGE; CREAM=mat('cream',(.88,.80,.64),.36,coat=.4); FOREST=mat('forest',(.012,.060,.040),.42,coat=.3); TANG=mat('tang',(1.,.20,.012),.35,coat=.4)
T=.24      # the hook's thickness, drawn a little thicker than life so the eye can measure it
TAPE=empty('TAPE')
bm=mat('blade',(1,1,1),.32,coat=.5,coat_r=.15); k=N(bm); im=k.n('ShaderNodeTexImage',{},extension='EXTEND'); im.image=bpy.data.images.load(tape_blade.draw()); k.l(im.outputs[0],k.b.inputs['Base Color'])
back=mat('bback',(.80,.80,.78),.4)
def blade(L=13.):
    nx,ny=130,16; v=[];f=[];ys=np.linspace(-1.25,1.25,ny+1); xs=np.linspace(-.30,-L,nx+1)
    for x in xs:
        a=.10+.26*smooth(-x,2.2,7.); v+=[(x,y,a*(y/1.25)**2) for y in ys]
    f=[(j*(ny+1)+i,j*(ny+1)+i+1,(j+1)*(ny+1)+i+1,(j+1)*(ny+1)+i) for j in range(nx) for i in range(ny)]
    o=mesh('blade',v,f,[bm,back],sharp=180); uv=o.data.uv_layers.new(); uv.data.foreach_set('uv',np.array([(-v[l.vertex_index][0]/20,.5-v[l.vertex_index][1]/2.5) for l in o.data.loops],'f').ravel())
    if o.data.polygons[0].normal.z<0: o.data.flip_normals()
    m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.035; m.offset=-1; m.material_offset=1; m.material_offset_rim=1; o.parent=TAPE; return o
BLO=blade(10.4); BX=np.array([v.co[:] for v in BLO.data.vertices]); BL_=empty('BL',TAPE); BLO.parent=BL_
HOOK=empty('HOOK',BL_)
def hook():
    z0=.10; r=.34; w=1.06; out=[(-2.05,z0),(-2.05,z0+T)]; 
    out+=[(T-r+r*math.sin(a),z0+T-r+r*math.cos(a)) for a in np.linspace(0,math.pi/2,12)]
    out+=[(T,-1.35),(T-.06,-1.42),(.06,-1.42),(0,-1.35)]; ri=.10; out+=[(-ri+ri*math.cos(a),z0-ri+ri*math.sin(a)) for a in np.linspace(0,math.pi/2,6)]
    n=len(out); v=[(x,y,z) for y in(-w,w) for x,z in out]; f=[tuple(range(n)),tuple(reversed(range(n,2*n)))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)]
    o=mesh('hook',v,f,[STEEL],sharp=35)
    import bmesh; b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free()
    for y in(-.52,.52):
        q=.23; pts=[(-1.12+q*math.cos(a),y+q*math.sin(a)) for a in np.linspace(math.pi/2,3*math.pi/2,14)]+[(-1.12+T+q*math.cos(a),y+q*math.sin(a)) for a in np.linspace(-math.pi/2,math.pi/2,14)]
        v=[(x,yy,z) for z in(-.3,.8) for x,yy in pts]; n=len(pts); c=mesh('cut',v,[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],[INK],smooth=False); c.hide_render=True; c.parent=HOOK
        m=o.modifiers.new('c','BOOLEAN'); m.object=c; m.operation='DIFFERENCE'; m.solver='EXACT'
    bev(o,.035,3,30); o.parent=HOOK
    for y in(-.52,.52):
        q=lathe('rivet',[(0,-.2),(.20,-.2),(.20,z0+T-.02),(.275,z0+T+.015),(.275,z0+T+.05),(.20,z0+T+.12),(0,z0+T+.14)],m=BRASS,seg=48); q.location=(-1.12,y,0); q.parent=BL_
BRASS=mat('brass',(.86,.58,.26),.28,1.)
hook()
def case(x=-9.2):
    g=empty('case',TAPE); g.location=(x,0,0)
    def slab(name,r,w,m,x0,x1,z0,z1,b):
        L=rrect(x0,x1,z0,z1,r,14); n=len(L); v=[(px,y,pz) for y in(-w,w) for px,pz in L]; o=mesh(name,v,[tuple(range(n)),tuple(reversed(range(n,2*n)))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)],[m],sharp=40)
        import bmesh; q=bmesh.new(); q.from_mesh(o.data); bmesh.ops.recalc_face_normals(q,faces=q.faces); q.to_mesh(o.data); q.free(); bev(o,b,5,40); o.parent=g; return o
    slab('body',1.9,1.75,CREAM,-6.6,0,-.30,6.1,.35); slab('lip',.3,1.5,FOREST,-.5,.35,-.28,.75,.12)
    for s in(-1,1):
        o=lathe('badge',[(0,0),(1.75,0),(1.75,.10),(1.62,.16),(0,.16)],m=FOREST,seg=96,bevel=.02); o.rotation_euler=(-s*math.pi/2,0,0); o.location=(-2.9,s*1.72,3.1); o.parent=g
        o=lathe('badge2',[(0,.1),(1.05,.1),(1.05,.2),(0,.2)],m=BUTTER,seg=96,bevel=.02); o.rotation_euler=(-s*math.pi/2,0,0); o.location=(-2.9,s*1.72,3.1); o.parent=g
    o=rbox('lock',1.3,1.5,.5,.3,FOREST,.1); o.location=(-1.35,0,5.6); o.rotation_euler=(0,.62,0); o.parent=g
case(-9.6)
def board(x1,z=2.,x0=-26.,y=4.6):
    o=rbox('board',x1-x0,y*2,z,.12,PINE,.09,seg=4); o.location=((x0+x1)/2,0,0); return o
TAPE.location=(0,0,2.04)
# things that belong on a workbench
PEN=None
def pencil(x,y,rz,m=FOREST):
    g=empty('pencil'); r=.36
    for nm,a,b,ra,rb,mm in(('w',0,8.2,r,r,m),('c',8.2,9.4,r,.09,PINE),('l',9.4,9.75,.09,.01,INK),('f',-.7,0,r*1.02,r*1.02,STEEL),('e',-1.3,-.7,r*.95,r*.95,PEARL)):
        o=lathe(nm,[(0,a),(ra,a),(rb,b),(0,b)],m=mm,seg=6 if nm=='w' else 40); o.parent=g
    g.rotation_euler=(math.pi/2,0,rz); g.location=(x,y,r*.93); return g
def screw(x,y,rz,s=1.):
    g=empty('screw'); o=lathe('sh',[(0,0),(.42,0),(.40,.08),(.16,.30)]+[(.16-.012*i+(.07 if i%2 else 0),.36+.105*i) for i in range(12)]+[(0,1.95)],m=BRASS,seg=40); o.parent=g; g.rotation_euler=(0,math.pi/2-.16,rz); g.location=(x,y,.42*s); g.scale=(s,)*3
def curl(x,y,rz,n=2.2,r0=.55,w=1.3):
    v=[];f=[];K=90
    for i in range(K+1):
        a=i/K*n*2*math.pi; r=r0*(1-.55*i/K); q=.9*i/K; v+=[(r*math.cos(a),q,r0+r*math.sin(a)),(r*math.cos(a),q+w,r0+r*math.sin(a))]
    f=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(K)]; o=mesh('curl',v,f,[PINE],sharp=180); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.03; o.location=(x,y,.0); o.rotation_euler=(0,0,rz)

def block(x0,x1,y0,y1,z0,z1,m=PINE,r=.12):
    o=rbox('block',x1-x0,y1-y0,z1-z0,r,m,.09,seg=4); o.location=((x0+x1)/2,(y0+y1)/2,z0); return o

import json
FPS_=24; END=26.4
CUTS=[0,11.45,14.75,18.62,21.55,END]
e=lambda x,a,b: smooth(x,a,b)
LB=block(-26,-8,-4.6,4.6,0,2.); LB.name='LB'; WALLB=block(0,7,-8,1.9,0,4.6,CREAM,.3); BLK=block(-8,0,-2.6,2.6,0,2.); STAND=block(-20,-9.2,-3,3,0,1.74,FOREST,.3)
def label(txt,size,loc,m,rz=math.pi,parent=None):
    c=bpy.data.curves.new('txt','FONT'); c.body=txt; c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=.012; c.font=bpy.data.fonts.load(str(HERE.parent/'cover'/'InterDisplay-Bold.otf')); c.materials.append(m); o=link(bpy.data.objects.new('txt',c)); o.location=loc; o.rotation_euler=(0,0,rz); o.parent=parent; return o
FLO=empty('floor'); l1=label('8 cm',1.9,(-4,0,.02),FOREST,parent=FLO)
for a,b in((-7.75,-6.5),(-1.5,-.25)):
    o=rbox('ln',b-a,.12,.02,.05,FOREST,.005); o.location=((a+b)/2,0,.0); o.parent=FLO
for x,s_ in((-7.8,1),(-.2,-1)): o=mesh('ar',[(x,0,.022),(x+s_*.5,.32,.022),(x+s_*.5,-.32,.022)],[(0,1,2)],[FOREST],smooth=False); o.parent=FLO
l2=label('8 cm',1.9,(4,0,2.0),FOREST,parent=None); l2.parent=BLK; l2.location=(0,0,2.01)
# the tip's thickness, in the one hot colour
TH=rbox('thick',T+.05,2.2,1.86,.02,TANG,.02); TH.parent=HOOK; TH.location=(T/2,0,-1.47)
GAPS=[rbox('gap',T,.40,.16,.03,TANG,.03) for _ in range(2)]
PIN=empty('pin'); o=lathe('p1',[(0,0),(.26,.62),(.30,.75),(.26,.9),(0,.95)],m=TANG,seg=48,sharp=60); o.parent=PIN
PENC=pencil(0,0,0); PENC.rotation_mode='QUATERNION'; PD=Vector((-.66,-.72,-.10)).normalized(); PENC.rotation_quaternion=PD.to_track_quat('Z','Y')
SETA=[]; SETD=[]
def mark(L,fn):
    a=set(S.collection.objects); fn(); L+=[o for o in S.collection.objects if o not in a]
def pa(): pencil(-13.5,7.6,2.5,TANG if 0 else FOREST); screw(-4.6,6.6,.6); screw(-7.6,8.4,.9); curl(-6.2,-5.4,.8); curl(2.0,7.2,.3)
def pd(): screw(3.0,3.8,.7); curl(2.8,-3.4,2.4); screw(-3.2,5.6,2.5); curl(-7.4,5.2,.4)
mark(SETA,pa); mark(SETD,pd)
def slide(t,h,hold,k=1.):
    "one knock: the tip slides in, waits, springs back and settles"
    a=e(t,h,h+.13)-e(t,h+.13+hold,h+.27+hold); u=t-(h+.27+hold); return -T*k*(a+(0 if u<0 else .30*math.exp(-9*u)*abs(math.sin(u*24))))
HITS=((.12,.42),(1.25,.10),(1.85,.10),(3.05,.16),(4.15,.10),(5.10,.10))
def hits(t):
    s=max(-T,sum(slide(t,h,w,1 if i<4 else .7) for i,(h,w) in enumerate(HITS))); r=sum(0 if t<h else .06*math.sin((t-h)*34)*math.exp(-6*(t-h)) for h,_ in HITS[:3]); return s,r
def spring(t,h,a,f=5.,d=3.2):
    u=t-h; return 0 if u<0 else a*math.sin(u*2*math.pi*f)*math.exp(-d*u)
def state(t):
    n=max(i for i in range(5) if t>=CUTS[i]); st={}
    tx,tz,s,r,bl=0,0,0,0,0
    if n==0:
        tx=-4.9+4.9*e(t,3.5,7.62); s,r=hits(t); s=min(s,-T-tx) if tx>-T-.02 else s; s=max(s,-T)
    if n==1: tx=.95-.95*e(t,12.05,12.75); tz=1.7*(1-e(t,11.35,12.1)); s=max(-T,-tx) if tx<T else -T
    if n==2: s=-T*(1-e(t,15.80,16.50)+e(t,17.05,17.55)-e(t,17.75,18.30))
    if n==3: tz=30
    if n==4: bl=-9.05*e(t,22.3,24.7)**2; u=t-24.7; s=-T if u<0 else -T*(.5+.5*math.cos(u*2*math.pi*7.5))*math.exp(-4*u); r=0 if u<0 else .05*math.sin(u*47)*math.exp(-5*u); tx=.0 if u<0 else -.18*math.sin(min(1,u/.5)*math.pi)*math.exp(-2*u)
    TAPE.location=(tx,0,2.04+tz); th_=spring(t,.14,.017)+spring(t,1.27,.010)+spring(t,1.87,.010)+spring(t,7.62,.006) if n==0 else spring(t,12.75,.006) if n==1 else spring(t,24.7,.03,6,5) if n==4 else 0; pv=-8 if n<2 else -10.5; BL_.rotation_euler=(0,th_,0); BL_.location=(bl+pv-pv*math.cos(th_),0,pv*math.sin(th_)); HOOK.location=(s,0,0); HOOK.rotation_euler=(r*.6,r*.4,r*.5)
    th=0
    if n==0: th=e(t,8.45,8.95)
    if n==1: th=e(t,12.95,13.35)
    if n==2: th=1
    TH.scale=(1,1,max(.001,th)); TH.hide_render=th<.01
    for i,g in enumerate(GAPS):
        w=max(.001,(T+s)/T); g.scale=(w,1,1); g.location=(-.895+(T+s)/2-.02,(-.52,.52)[i],2.04+.17); g.hide_render=n!=2 or w<.03
    PIN.location=(-8,1.62 if n==0 else 1.62,2.03+ (3.5*(1-e(t,9.75,10.2)) if n==0 else 3.5*(1-e(t,13.55,14.0)))); 0
    tip=Vector((-4.9+T+s,.25,2.04-.72)); hold=0
    for h,w in HITS[:3]: hold=max(hold,math.exp(-((t-h-.1)/.09)**2) if t<h+.1 else 1 if t<h+w else math.exp(-((t-h-w)/.13)**2))
    PENC.location=tip-PD*(9.75+.02+(1.1+6*e(t,2.2,3.0))*(1-hold)); PENC.hide_render=not(n==0 and t<3.05)
    vis=lambda o,k: [setattr(x,'hide_render',not k) for x in([o]+list(o.children_recursive)) if x.name[:3]!='cut']
    vis(LB,n in(0,3)); vis(WALLB,n in(0,3)); vis(BLK,n in(1,2,3)); vis(STAND,n in(1,2)); vis(FLO,n==3); l2.hide_render=n!=3; vis(PIN,(n==0 and t>9.6) or (n==1 and t>13.4))
    for o in SETA: o.hide_render=n not in(0,3) or o.name.startswith('cut')
    for o in SETD: o.hide_render=n not in(1,2,4)
    BLK.location=(-4,0,4.0*(1-e(t,19.3,20.5)**1.5) if n==3 and t<20.5 else 0)
    if n==4: TAPE.location.z=.32
    return n
W_=lambda t,dx=0,k=1: (t,(-2.4+dx,.1+16.1*k,1.9+16.9*k),(-4.4,.1,2.1),43,(-4,.6,2.1),.5,4)
CK={0:[(0,(-1.0,5.9,8.3),(-5.35,-.05,1.95),64,(-5.4,.2,2.35),.40,-10),(2.7,(-1.4,5.0,7.6),(-5.4,-.05,1.98),68,(-5.4,.2,2.35),.40,-7),(4.6,(-1.2,12.2,12.8),(-3.6,-.2,1.9),47,(-3.4,.3,2.1),.50,0),(7.5,(-3.6,9.6,9.2),(-1.5,-.1,1.9),56,(-.6,.2,2.2),.40,3),(8.8,(-3.9,9.0,8.8),(-1.5,-.1,1.8),56,(-.5,.3,2.1),.38,3),W_(10.6),W_(11.45,-.2,.99)],
 1:[(11.45,(6.2,9.6,9.0),(-1.3,0,2.1),52,(-.4,.3,2.1),.45,-5),(12.9,(5.0,9.0,8.6),(-1.2,0,1.9),54,(-.3,.4,2.0),.40,-3),W_(14.1),W_(14.75,-.2,.99)],
 2:[(14.75,(2.6,5.2,9.6),(-.85,.05,2.0),82,(-.8,0,2.35),.30,-3),(18.62,(1.7,4.2,8.6),(-.75,.05,2.05),86,(-.8,0,2.35),.28,-7)],
 3:[W_(18.62,-.2,1.0),W_(21.55,-.9,.93)],
 4:[(21.55,(3.0,15.5,13.5),(-8.6,0,2.9),44,(-6.5,1,1.5),.7,-4),(24.8,(.6,14.2,11.8),(-12.0,0,2.5),43,(-9.6,1.4,1.5),.5,-3),(26.4,(.2,13.9,11.5),(-12.1,0,2.5),43,(-9.6,1.4,1.5),.5,-3)]}
KS={n:[spline([k[0] for k in K],[np.ravel(k[i]) for k in K]) for i in range(1,7)] for n,K in CK.items()}
def camera_(t,n):
    p,g,l,f,a,r=[k(t) for k in KS[n]]; view(p,g,float(l[0]),f,float(a[0]),float(r[0]))
MOV=[TAPE,BL_,HOOK,TH,PIN,PENC,BLK]+GAPS+[CAM]
def frame(f,pct,spp,path):
    for o in MOV+[cd]: o.animation_data_clear()
    S.frame_set(f); n=state(f/FPS_); b=BL_.location.x; X=BX.copy(); X[:,0]=np.maximum(X[:,0],-10.6-b); BLO.data.vertices.foreach_set('co',X.astype('f').ravel()); BLO.data.update()
    for d in(-1,1):
        g=f+d*.25; t=max(CUTS[n],min(CUTS[n+1]-1e-3,g/FPS_)); state(t); camera_(t,n)
        for o in MOV: key(o,g,'location')
        for o in(HOOK,BL_): key(o,g,'rotation_euler')
        for o in GAPS+[TH]: key(o,g,'scale')
        key(CAM,g,'rotation_quaternion'); cd.dof.keyframe_insert('focus_distance',frame=g); cd.dof.keyframe_insert('aperture_fstop',frame=g); cd.keyframe_insert('lens',frame=g)
    state(f/FPS_); S.frame_set(f); S.render.resolution_percentage=pct; S.cycles.samples=spp; S.render.filepath=path; q=time.time(); bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-q,1),flush=True)
if __name__=='__main__':
    light(); bg.inputs[0].default_value=(.86,.92,.90,1); bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'; S.render.use_motion_blur=True; S.render.motion_blur_shutter=.3
    a=sys.argv[1:]; base=os.environ.get('BL_OUT','/tmp/w')
    if a[0]=='still': fr=[round(float(x)*FPS_) for x in a[1].split(',')]; pct,spp,o=int(a[2]),int(a[3]),f'{base}/still'
    else: p,m=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); fr=range(int(a[1])+p,int(a[2]),m); pct,spp,o=int(os.environ.get('BL_PCT','100')),int(a[3]),f'{base}/fr_tape'
    os.makedirs(o,exist_ok=True)
    for f in fr:
        path=f'{o}/f{f:04d}.png'
        if not os.path.exists(path): frame(f,pct,spp,path)
