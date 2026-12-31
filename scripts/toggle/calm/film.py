"""Headphones on, world off. A stone in a field of noise puts headphones on and everything goes calm. 12 s, 360 pictures, goes round.
python calm.py still <times> <pct> <spp> | anim <first> <end> <spp> [part parts]"""
import sys,os; _A=sys.argv[:]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'head_parts.py')).read())
S.view_settings.view_transform='Khronos PBR Neutral'; S.view_settings.look='None'
DUR=12.; r_=np.random.default_rng(4); K.location=(0,0,0)
stone=mat('stone',(.86,.84,.80),.55); q=N(stone); q.bump(q.n('ShaderNodeTexNoise',{'Vector':q.n('ShaderNodeTexCoord').outputs['Object'],'Scale':.5,'Detail':4.}).outputs[0],.10,.10)
u=np.linspace(-math.pi/2,math.pi/2,50); EGG=lathe('egg',[(max(0,5.2*math.cos(a)*(1-.06*math.sin(a))),9.6+9.6*math.sin(a)) for a in u],seg=120,m=stone,sharp=180)
HEADK=int(os.environ.get('HEAD','1')); BZ=0.
if HEADK:
    bpy.data.objects.remove(EGG); BZ=13.; bpy.ops.object.select_all(action='DESELECT'); parts=[]      # a plain head: no face, only its shape; z 0 is the ear
    for (x,y,z),(a,b,c),tilt in [((0,.9,3.7),(5.35,6.5,7.1),0),((0,-1.3,.2),(4.7,5.2,7.6),.10),((0,-2.1,-4.0),(3.75,3.8,4.2),.2),((0,1.2,-9.),(3.0,3.1,8.),-.12),((0,1.6,-14.2),(9.6,6.8,3.9),0),((0,1.5,-13.2),(6.2,4.8,4.6),0)]:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=40); o=bpy.context.object; o.scale=(a,b,c); o.location=(x,y,z); o.rotation_euler=(tilt,0,0); parts.append(o)
    for o in parts: o.select_set(True)
    bpy.context.view_layer.objects.active=parts[0]; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); bpy.ops.object.join(); h=bpy.context.object; h.name='head'
    m=h.modifiers.new('r','REMESH'); m.mode='VOXEL'; m.voxel_size=.28; m.use_smooth_shade=True; m=h.modifiers.new('s','SMOOTH'); m.factor=.5; m.iterations=110
    for md in list(h.modifiers): bpy.ops.object.modifier_apply(modifier=md.name)
    import bmesh; bm=bmesh.new(); bm.from_mesh(h.data); g=bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,-12.75),plane_no=(0,0,1),clear_inner=True); bmesh.ops.contextual_create(bm,geom=[e for e in g['geom_cut'] if isinstance(e,bmesh.types.BMEdge)]); bm.to_mesh(h.data); bm.free()
    h.data.materials.clear(); h.data.materials.append(stone); EGG=empty('K0'); h.parent=EGG; EGG.location=(0,0,BZ); BZ-=ZC; BAND.location.z-=2.3; PAD.location.z-=2.3
PITCH=3.5; hs=1.62
pm=mat('pin',(.8,.8,.8),.42,coat=.25); q=N(pm); oi=q.n('ShaderNodeObjectInfo').outputs['Color']; q.l(oi,q.b.inputs['Base Color'])
src=rbox('pin',2*hs,2*hs,30,.42,pm,.22,z0=-30); src.hide_render=True; src.location=(0,0,-500)
HOT=np.array([(.86,.13,.035),(.93,.45,.06),(.90,.30,.30),(.95,.78,.58),(.80,.08,.10)]); CALM=np.array([(.030,.085,.22),(.045,.14,.30),(.022,.06,.17)])
PIN=[]
for a in range(-24,30):
    for b in range(-16,36):
        o=link(bpy.data.objects.new('p',src.data)); x,y=a*PITCH,b*PITCH; PIN.append(o); o.location=(x,y,0)
        if abs(x-y*.42)>38+max(0,y)*.12 or not -36<x*.407+y*.914<88: bpy.data.objects.remove(PIN.pop())
P_=np.array([o.location[:2] for o in PIN]); n_=len(PIN); RR=np.hypot(P_[:,0],P_[:,1]); AN=np.arctan2(P_[:,1],P_[:,0])
W1=r_.integers(9,20,n_)*2*math.pi/DUR; F1=r_.uniform(0,2*math.pi,n_); W2=r_.integers(14,30,n_)*2*math.pi/DUR; F2=r_.uniform(0,2*math.pi,n_); AMP=r_.uniform(.55,1.25,n_); H0=HOT[r_.choice(5,n_,p=[.34,.24,.17,.15,.10])]; C0=CALM[r_.integers(0,3,n_)]
sm=lambda x,a,b: (lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
ON,UP1,DN1,OFF=1.05,4.6,7.6,10.4
def quiet(t):
    "how calm it is at every pillar, 0 noise, 1 calm, and the ring that runs out"
    ring=lambda t0,v: (t-t0)*v
    c=sm(ring(ON,34.)-RR+3,0,7) if t<OFF else 1-sm(ring(OFF,60.)-RR+3,0,8)
    c=c*(t>ON); b=np.exp(-((RR-ring(ON,34.))/3.2)**2)*(t>ON)*(t<OFF)
    if t>UP1: side=sm(P_[:,0]*.92-P_[:,1]*.25,1,9); o=sm(ring(UP1+.12,48.)-RR+3,0,8)*(1-sm(ring(DN1,40.)-RR+3,0,7)); c=c*(1-side*o); b=b+np.exp(-((RR-ring(DN1,40.))/3.2)**2)*(t>DN1)*side
    return c,b
def back(x): x=min(1,max(0,x)); return 1+2.2*(x-1)**3+1.2*(x-1)**2
bg=S.world.node_tree.nodes['Background']; bg.inputs[0].default_value=(.70,.80,1.,1); bg.inputs[1].default_value=.45
SUN=sunlight(V((.55,.62,-.60)).normalized(),3.0,(1.,.95,.88),2.5); area('rim',(60,40,50),(0,0,10),40,16000,(.8,.9,1.))
cam=camera(70)
def update(t):
    t=t%DUR; c,b=quiet(t); near=sm(np.hypot(P_[:,0]/(2.1 if HEADK else 1),P_[:,1]),6.5,11.)
    hn=AMP*(4.6+3.0*np.sin(W1*t+F1)+2.0*np.sin(W2*t+F2)); hc=.55*np.sin(RR*.26-2*math.pi*t*4/DUR)
    h=((1-c)*hn+c*hc+2.4*b)*near-.02; k=np.clip(hn/11,0,1)[:,None]; hot=H0*(.62+.55*k); cal=C0*(1+.5*np.sin(RR*.26-2*math.pi*t*4/DUR))[:,None]; cc=np.clip(c,0,1)[:,None]; col=hot*(1-cc)+cal*cc+b[:,None]*np.array([.10,.20,.28])
    for o,z,q in zip(PIN,h,col): o.location[2]=float(z); o.color=(float(q[0]),float(q[1]),float(q[2]),1)
    ns=1. if t<ON or t>OFF+.2 else 0.; EGG.rotation_euler=(.05*ns*math.sin(2*math.pi*30/DUR*t),.05*ns*math.sin(2*math.pi*26/DUR*t+1),0)
    tt=t if t<OFF else t-DUR; y_=min(1,max(0,(tt+.75)/(ON+.75))); TOP_=25.; z=TOP_*(1-y_**2.4) if tt<ON else .5*math.sin((t-ON)*16)*math.exp(-(t-ON)*7); z=z if t<OFF or t>DUR-.6 else TOP_*sm(t,OFF,OFF+.8)
    lift=back((t-UP1)/.40)*(1-sm(t,DN1-.18,DN1)) if t>UP1 else 0.; lift+=.035*math.sin((t-UP1)*7)*(UP1+.4<t<DN1-.2); an=-.30*lift+(.14*math.sin(1.7*t+1)*min(1,z/12) if z>.6 else 0); px=-6. if lift else 0.
    K.rotation_euler=(0,an,0); pz=ZC; K.location=(px-(px*math.cos(an)+pz*math.sin(an)),0,z+BZ+pz-(-px*math.sin(an)+pz*math.cos(an))); spread=sm(z,.5,7.)
    for sd,E_,D in EAR: E_.location=(sd*.9*spread,0,ZC); E_.rotation_euler=(0,sd*math.pi/2-(.16*lift if sd>0 else 0),0)
    g_=float(np.average(c,weights=np.exp(-RR/40))); bg.inputs[0].default_value=(1.0+(.08-1.0)*g_,.62+(.17-.62)*g_,.42+(.42-.42)*g_,1); bg.inputs[1].default_value=.55+.25*g_
    look(cam,(0,0,(15.5 if HEADK else 9.5)+.6*math.sin(2*math.pi*t/DUR)),64-2*math.cos(2*math.pi*t/DUR),-24+5*math.sin(2*math.pi*t/DUR),26,.5)
exec(open(os.path.join(HERE if 'HERE' in dir() else os.path.dirname(os.path.abspath(__file__)),'runner.py')).read())
if __name__=='__main__': run('/tmp/hp/out')
