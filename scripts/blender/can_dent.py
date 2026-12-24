"""Why a drink can's bottom is pushed in (Turns Out). Moves are timed in state(), the camera in CK, the voice in snd_can_dent.py. 1 unit = 1 cm
    python can_dent.py still 0,5.3,13.5 30 6      python can_dent.py anim 0 638 16 0 8"""
from workbench import *
SAGE=mat('sage',(.27,.40,.27),.78,sheen=.2); bpy.data.objects['table'].data.materials[0]=SAGE; CREAM=mat('cream',(.88,.80,.64),.36,coat=.4); FOREST=mat('forest',(.012,.060,.040),.42,coat=.3); TANG=mat('tang',(1.,.20,.012),.35,coat=.4); MARI=mat('mari',(1.,.56,.10),.30,coat=.5)
ALU=mat('alu',(.80,.81,.82),.22,1.); PAINT=mat('paint',(.86,.78,.60),.24,coat=.8,coat_r=.08,metal=0); PAINTG=mat('paintg',(.015,.085,.055),.24,coat=.8,coat_r=.08); INNER=mat('inner',(.66,.67,.66),.38,.6)
FPS_=24; END=26.6; e=lambda x,a,b: smooth(x,a,b)
RC,RB,HC=3.3,2.35,12.0
SEG=192
def shell(name,prof,mats,a0=0.,a1=360.,th=.07,idx=None,parent=None):
    "a thin turned wall. prof = (r,z,material) from bottom to top"
    full=a1-a0>=359.9; n=SEG if full else int(SEG*(a1-a0)/360)+1; an=np.radians(np.linspace(a0,a1,n,endpoint=not full)); v=[(r*math.cos(a),r*math.sin(a),z) for r,z,_ in prof for a in an]
    f=[];fi=[]
    for i in range(len(prof)-1):
        for j in range(n if full else n-1): k_=(j+1)%n; f.append((i*n+j,i*n+k_,(i+1)*n+k_,(i+1)*n+j)); fi.append(prof[i][2])
    o=mesh(name,v,f,mats,idx=fi,sharp=50); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=th; q.offset=-1; q.material_offset=0; o.parent=parent; return o
def arc(r0,z0,r1,z1,n,m,bow):
    "a rounded shoulder"
    return [(r0+(r1-r0)*(math.sin(t*math.pi/2) if bow else t),z0+(z1-z0)*(1-math.cos(t*math.pi/2) if bow else t),m) for t in np.linspace(0,1,n)]
def body(parent,cut=False,name='can'):
    p=[(RB+.02,0,0)]+arc(RB+.08,.02,RC,1.35,14,0,True)+[(RC,2.6,0),(RC,2.62,1),(RC,4.1,1),(RC,4.12,2),(RC,4.5,2),(RC,4.52,1),(RC,10.1,1)]
    p+=[(RC-.62*(1-math.cos(t))/1.,10.1+1.35*math.sin(t)*.9,1 if t<1.2 else 0) for t in np.linspace(.12,math.pi/2,12)]+[(RC-.64,11.55,0),(RC-.50,11.7,0),(RC-.52,11.85,0),(RC-.72,11.82,0),(RC-.80,11.35,0)]
    a=(0,360) if not cut else (200,340+0)      # the open half faces +y
    if cut: a=(170,370)
    o=shell(name,p,[ALU,PAINT,PAINTG],a[0],a[1],parent=parent)
    # lid
    if not cut:
        l=lathe(name+'lid',[(0,11.32),(RC-.80,11.32),(RC-.80,11.40),(0,11.40)],m=ALU,seg=128); l.parent=parent
        t=rbox(name+'tab',1.0,1.9,.10,.45,ALU,.03); t.location=(0,-.55,11.46); t.parent=parent; rv=lathe(name+'rv',[(0,11.4),(.2,11.4),(.2,11.62),(0,11.66)],m=ALU,seg=32); rv.parent=parent
    return o
NR,NA=26,144
class Bottom:
    def __init__(s,parent,m):
        f=[(i*NA+j,i*NA+(j+1)%NA,(i+1)*NA+(j+1)%NA,(i+1)*NA+j) for i in range(NR-1) for j in range(NA)]+[tuple(reversed(range(NA)))]; s.o=mesh('bottom',[(0,0,0)]*(NR*NA),f,[m],sharp=180); q=s.o.modifiers.new('s','SOLIDIFY'); q.thickness=.09; q.offset=0; s.o.parent=parent
        s.r=np.linspace(.10,RB+.03,NR); s.a=np.linspace(0,2*math.pi,NA,endpoint=False)
    def set(s,A,wob=0.):
        z=.05+A*np.clip(1-(s.r/RB)**2,0,1)**(.80 if A>0 else 1.)+wob*np.sin(s.r/RB*math.pi)**2; V=np.stack([s.r[:,None]*np.cos(s.a),s.r[:,None]*np.sin(s.a),np.repeat(z[:,None],NA,1)],-1); s.o.data.vertices.foreach_set('co',V.astype('f').ravel()); s.o.data.update()
def rock(g,A,th,az):
    "a can on a bulged bottom rolls on it; A<0 = how far it bulges"
    d=max(0,-A); RR=(RB*RB+d*d)/(2*d) if d>.02 else 1e6
    if d<=.02: g.location=(g['x'],g['y'],0); g.rotation_mode='QUATERNION'; g.rotation_quaternion=(1,0,0,0); return
    ax=Vector((math.cos(az),math.sin(az),0)); from mathutils import Quaternion as Q; q=Q(ax,th); c=Vector((0,0,RR-d+.05)); g.rotation_mode='QUATERNION'; g.rotation_quaternion=q; p=q@(-c); g.location=Vector((g['x'],g['y'],RR+.05))+p
# the fizz: marigold beads that push on everything, one mesh rebuilt each frame
rg=np.random.default_rng(4); BR=.40; NB=165; ZT=10.4
def _beads():
    P=[]; k_=0
    while len(P)<NB and k_<200000:
        k_+=1; r=(RC-.52)*math.sqrt(rg.random()); a=rg.random()*2*math.pi; p=np.array([r*math.cos(a),r*math.sin(a),rg.random()*9.])
        if p[1]<1.0 and all(((p-q)**2).sum()>(2.02*BR)**2 for q in P): P.append(p)
    return np.array(P)
BP=_beads(); NB=len(BP); bpy.ops.mesh.primitive_uv_sphere_add(segments=28,ring_count=16,radius=BR); _o=bpy.context.object; SV=np.array([v.co[:] for v in _o.data.vertices]); SF=[tuple(p.vertices) for p in _o.data.polygons]; bpy.data.objects.remove(_o,do_unlink=True)
FZ=mesh('fizz',[(0,0,0)]*(NB*len(SV)),[tuple(i+n*len(SV) for i in f) for n in range(NB) for f in SF],[MARI],sharp=180)
PHI=rg.random((NB,3))*2*math.pi; FQ=5+rg.random((NB,3))*5; KEY=rg.random(NB)
def fizz(t,A,fill,push):
    r=np.hypot(BP[:,0],BP[:,1]); z0=np.maximum(0,A*(1-(r/RB)**2))+BR+.16; z0=np.where(r<RB,np.where(A<0,A*(1-(r/RB)**2)+BR+.16,z0),BR+.22+.5*((r-RB)/(RC-RB))**2)
    top=1.2+(ZT-1.6)*fill; P=BP.copy(); P[:,2]=z0+BP[:,2]/9.*(top-z0); amp=.07+.13*push; J=amp*np.sin(PHI+FQ*t*(1+.6*push)); P+=J; P[:,2]=np.maximum(P[:,2],z0-.04)
    r2=np.hypot(P[:,0],P[:,1]); k=np.minimum(1,(RC-.10-BR)/np.maximum(r2,1e-6)); P[:,0]*=k; P[:,1]*=k; sc=np.clip((fill*1.25-KEY)/.12,0,1)
    FZ.data.vertices.foreach_set('co',(P[:,None]+SV[None]*sc[:,None,None]).astype('f').ravel()); FZ.data.update()
# ---- set 1: a can on its lid, a bead in the dent; it flips and stands
G1=empty('G1'); body(G1,name='c1'); B1=Bottom(G1,ALU); B1.set(1.25)
BEAD=lathe('bead',[(0,-.8)]+[(.8*math.sin(t),-.8*math.cos(t)) for t in np.linspace(.05,math.pi,48)],m=TANG,seg=80)
G1B=empty('G1B'); body(G1B,name='c1b'); Bottom(G1B,ALU).set(1.25); G1B.rotation_euler=(math.pi/2,0,.75); G1B.location=(-8.5,-9.5,RC)
# ---- set 2: the can cut open
G2=empty('G2'); G2['x']=0.; G2['y']=0.; body(G2,True,'c2'); B2=Bottom(G2,TANG); FZ.parent=G2
# ---- set 3: two closed cans
G3=empty('G3'); G3['x']=4.5; G3['y']=0.; body(G3,name='c3'); B3=Bottom(G3,TANG); G4=empty('G4'); body(G4,name='c4'); Bottom(G4,ALU).set(1.25)
def haze():
    "beyond the table the camera sees the table's own colour, not a grey sky; the light in the room stays the same"
    w=S.world.node_tree; out=next(n for n in w.nodes if n.type=='OUTPUT_WORLD'); old=out.inputs[0].links[0].from_socket; b=w.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value=(.335,.47,.335,1); b.inputs[1].default_value=1.; lp=w.nodes.new('ShaderNodeLightPath'); mx=w.nodes.new('ShaderNodeMixShader'); w.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]); w.links.new(old,mx.inputs[1]); w.links.new(b.outputs[0],mx.inputs[2]); w.links.new(mx.outputs[0],out.inputs[0])
CUTS=[0,6.85,17.65,20.65,END]
def dome(r): return .05+1.25*max(0,1-(r/RB)**2)**.80
def state(t):
    n=max(i for i in range(4) if t>=CUTS[i]); vis=lambda o,k:[setattr(x,'hide_render',not k) for x in[o]+list(o.children_recursive)]
    vis(G1,n==0); vis(G1B,n==0); BEAD.hide_render=n!=0; vis(G2,n in(1,2)); vis(G3,n==3); vis(G4,n==3)
    if n==0:
        u=max(0,t-.22); H=11.85; r=1.5*math.exp(-u/5.); a=.6+34*(1-math.exp(-u/5.))
        # the dent's floor, seen upside down; the bead's centre sits off the slope
        d=1e-3; sl=(dome(r+d)-dome(max(0,r-d)))/(2*d); nz=1/math.sqrt(1+sl*sl); nr=-sl*nz; zc=H-dome(r)+.8*nz+.05; rc=max(0,r-.8*abs(nr)*.9)
        drop=14*max(0,.22-t)**1*1.6; hop=.55*abs(math.sin(u*11))*math.exp(-6*u) if u>0 else 0
        BEAD.location=(rc*math.cos(a),rc*math.sin(a),zc+drop+hop); BEAD.rotation_euler=(3*a,2*a,0)
        f=e(t,4.95,6.05); up=t-4.95; w_=min(1,max(0,up/1.10)); G1.rotation_euler=(math.pi*(1-f),0,.4); hgt=5.2*4*w_*(1-w_)
        c=5.925; G1.location=(0,-c*math.sin(math.pi*(1-f))*-1,c+hgt-c*math.cos(math.pi*(1-f)))
        if up>0: v=min(up,1.4); BEAD.location=(rc*math.cos(a)+3.2*v,rc*math.sin(a)+4.2*v,max(.8,zc+4.5*v-19*v*v)); 
        if t>6.05: q=t-6.05; G1.rotation_euler=(.05*math.exp(-6*q)*math.sin(26*q),0,.4)
    if n in(1,2):
        A=1.25*(1-e(t,11.25,12.2))-.95*e(t,12.55,13.25)+2.20*e(t,16.72,17.02); A+=.10*math.exp(-7*max(0,t-17.02))*math.sin(34*max(0,t-17.02)) if t>17.02 else 0
        push=e(t,8.2,9.0)*(.55+.45*math.sin(t*6.5)**2); fill=.18+.82*e(t,7.0,9.2)
        if n==2: A-=.10*max(0,math.sin((t-17.9)*5.6))**3; push=1.
        B2.set(A); fizz(t,A,fill,push); amp=.30*e(t,13.2,14.0)*(1-e(t,16.72,17.05)); G2['x']=0.; rock(G2,min(0,A),amp*math.sin((t-13.2)*5.2),.25+.25*math.sin((t-13)*1.3))
    if n==3:
        tt=t-20.65; B3.set(-.95); rock(G3,-.95,.30*math.cos(tt*4.6)*math.exp(-tt*.10),1.35+.5*math.sin(tt*1.7)); G3.location.x+=0
        s_=e(t,22.35,22.6)*(1-e(t,23.75,24.0)); G4.location=(-4.3,0,3.0*s_+.9*s_*math.sin(t*32)); G4.rotation_euler=(0,.10*s_*math.sin(t*32+1),2.6)
    return n
from mathutils import Matrix
CK={0:[(0,(4.4,12.6,22.0),(0,0,12.4),52,(0,1.0,12.),.36,-9),(3.0,(3.0,12.2,21.6),(0,0,12.5),56,(0,1.0,12.),.36,-5),(4.7,(3.2,17.5,22.),(0,0,11.9),48,(0,1.0,11.),.45,-4),(5.6,(3.6,27,18.),(0,0,10.6),42,(0,2.5,7.),.6,-3),(6.85,(3.6,27.6,16.6),(0,0,8.4),44,(0,2.5,7.),.6,-3)],
 1:[(6.85,(6.5,27.5,14.5),(0,0,7.0),47,(0,.8,6),.6,-6),(10.4,(3.5,26.5,12.5),(0,0,7.0),47,(0,.8,5),.6,-3),(12.3,(2.8,17.2,4.6),(0,0,3.3),47,(0,.8,1.6),.45,-2),(13.3,(2.3,17.4,4.6),(0,0,3.4),47,(0,.8,1.6),.45,-2),(15.0,(0.,25.5,8.8),(0,0,6.9),46,(0,.8,2.6),.55,0),(17.65,(-1.,24.4,8.4),(0,0,6.6),47,(0,.8,2.6),.55,1)],
 2:[(17.65,(3.4,14.,6.8),(0,0,2.9),56,(0,.6,1.6),.36,-6),(20.65,(1.6,12.6,5.8),(0,0,2.8),58,(0,.6,1.6),.36,-2)],
 3:[(20.65,(3.5,33.,16.),(0,0,6.2),36,(0,2.5,5),.7,-4),(END,(1.0,31.5,14.),(0,0,5.9),37,(0,2.5,5),.7,-1)]}
KS={n:[spline([k[0] for k in K],[np.ravel(k[i]) for k in K]) for i in range(1,7)] for n,K in CK.items()}
def camera_(t,n): p,g,l,f,a,r=[k(t) for k in KS[n]]; view(p,g,float(l[0]),f,float(a[0]),float(r[0]))
MOV=[BEAD,G1,G2,G3,G4,CAM]
def frame(f,pct,spp,path_):
    for o in MOV+[cd]: o.animation_data_clear()
    S.frame_set(f)
    for d in(-1,1):
        g=f+d*.25; n=max(i for i in range(4) if f/FPS_>=CUTS[i]); t=max(CUTS[n],min(CUTS[n+1]-1e-3,g/FPS_)); state(t); camera_(t,n)
        for o in MOV: key(o,g,'location'); key(o,g,'rotation_quaternion' if o.rotation_mode=='QUATERNION' else 'rotation_euler')
        cd.dof.keyframe_insert('focus_distance',frame=g); cd.dof.keyframe_insert('aperture_fstop',frame=g); cd.keyframe_insert('lens',frame=g)
    S.frame_set(f); S.render.resolution_percentage=pct; S.cycles.samples=spp; S.render.filepath=path_; q=time.time(); bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-q,1),flush=True)
if __name__=='__main__':
    light(); bg.inputs[0].default_value=(.86,.92,.90,1); haze(); bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'; S.render.use_motion_blur=True; S.render.motion_blur_shutter=.3
    a=sys.argv[1:]; base=os.environ.get('BL_OUT','/tmp/w')
    if a[0]=='still': fr=[round(float(x)*FPS_) for x in a[1].split(',')]; pct,spp,o=int(a[2]),int(a[3]),f'{base}/still'
    else: p,m=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); fr=range(int(a[1])+p,int(a[2]),m); pct,spp,o=int(os.environ.get('BL_PCT','100')),int(a[3]),f'{base}/fr_can_dent'
    os.makedirs(o,exist_ok=True)
    for f in fr:
        path_=f'{o}/f{f:04d}.png'
        if not os.path.exists(path_): frame(f,pct,spp,path_)
