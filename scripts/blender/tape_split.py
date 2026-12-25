"""Why clear tape tears to a point (Turns Out). Moves are timed in state(), the camera in CK, the voice in snd_tape_split.py. 1 unit = 1 cm
    python tape_split.py still 0,5.3,13.5 30 6      python tape_split.py anim 0 552 16 0 8"""
from workbench import *
SAGE=mat('sage',(.27,.40,.27),.78,sheen=.2); bpy.data.objects['table'].data.materials[0]=SAGE; CARD=mat('card',(.50,.30,.155),.82); SIDE=mat('side',(.62,.29,.13),.85); INSIDE=mat('inside',(.10,.055,.026),.9); PAPER=mat('paper',(.88,.86,.80),.6); PRINT=mat('print',(.02,.03,.03),.6)
k=N(CARD); tc=k.n('ShaderNodeTexCoord').outputs['Object']; mp=k.n('ShaderNodeMapping'); k.l(tc,mp.inputs[0]); mp.inputs['Scale'].default_value=(1.,.16,1.); w_=k.n('ShaderNodeTexNoise',{'Vector':mp.outputs[0],'Scale':9.,'Detail':5.}).outputs[0]; f_=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':34.,'Detail':2.}).outputs[0]      # brown board: long paper fibres, faint ribs, small dark specks
k.l(k.ramp(k.math('ADD',k.math('MULTIPLY',w_,.75),k.math('MULTIPLY',f_,.25)),[(.25,(.40,.225,.110)),(.45,(.50,.300,.155)),(.62,(.57,.355,.195)),(.80,(.42,.240,.120))]),k.b.inputs['Base Color']); wv=k.n('ShaderNodeTexWave',{'Vector':tc,'Scale':1.1}); wv.bands_direction='Y'; k.bump(k.math('ADD',k.math('MULTIPLY',wv.outputs[1],.35),f_),.10,.10); k.b.inputs['Specular IOR Level'].default_value=.2
FPS_=24; END=24.; e=lambda x,a,b: smooth(x,a,b); S.cycles.transparent_max_bounces=24
# ---------- one box, closed with a strip of clear tape that runs away from us (+y) ----------
TOP=8.; plate('body',[rrect(-6.5,6.5,-9.5,9.5,.12)],TOP-.45,SIDE,.06); plate('dark',[rrect(-6.1,6.1,-9.1,9.1,.1)],.02,INSIDE,.004).location.z=TOP-.43
FLAP=[]
for sg in(-1,1): o=plate(f'flap{sg}',[rrect(*((0,6.51) if sg<0 else (-6.51,0)),-9.56,9.56,.10)],.36,CARD,.05); o.location=(sg*6.56,0,TOP-.18); FLAP.append(o)      # two flaps that meet under the tape, hinged at the box's sides
def on_flap(o): o.parent=FLAP[1]; o.location=(o.location.x-6.56,o.location.y,.18+o.location.z); return o
on_flap(plate('label',[rrect(1.75,5.75,-7.6,-2.4,.18)],.012,PAPER,.003))
for x0,x1,y0,y1 in((2.1,4.1,-3.25,-3.0),(2.1,5.0,-3.75,-3.5),(2.1,3.5,-4.25,-4.0),(2.1,5.4,-4.72,-4.67)): on_flap(plate('line',[[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]],.006,PRINT,.001)).location.z+=.012
bx=2.15; q0=np.random.default_rng(11)
while bx<5.2: w0=float(q0.choice([.05,.09,.15])); on_flap(plate('bar',[[(bx,-7.1),(bx+w0,-7.1),(bx+w0,-5.2),(bx,-5.2)]],.006,PRINT,.001)).location.z+=.012; bx+=w0+float(q0.choice([.06,.09,.13]))
W=2.4; Y0,Y1=-9.,8.6      # the strip: width, where it starts and ends on the lid
def film(name,haze,edge):
    "clear tape: you see straight through it, its edges and torn sides are white, it shines like glass; vertex colour r = nearness to an edge, g = the fold"
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; k=N(m); o=next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL'); b=k.b; b.inputs['Base Color'].default_value=(.93,.95,.90,1); b.inputs['Roughness'].default_value=.06; b.inputs['Coat Weight'].default_value=1.; b.inputs['Coat Roughness'].default_value=.03
    at=k.n('ShaderNodeAttribute'); at.attribute_name='look'; sp=k.n('ShaderNodeSeparateColor',{0:at.outputs['Color']}); lw=k.n('ShaderNodeLayerWeight',{0:.35}); a=k.math('ADD',k.math('ADD',haze,k.math('MULTIPLY',sp.outputs[0],edge)),k.math('MULTIPLY',lw.outputs['Facing'],.35)); a=k.math('MINIMUM',k.math('ADD',a,k.math('MULTIPLY',sp.outputs[1],.9)),1.)
    c=k.n('ShaderNodeMix'); c.data_type='RGBA'; k.l(sp.outputs[1],c.inputs[0]); c.inputs[6].default_value=(.93,.95,.90,1); c.inputs[7].default_value=(1.,.17,.015,1); k.l(c.outputs[2],b.inputs['Base Color'])
    mx=k.n('ShaderNodeMixShader',{0:a}); k.l(k.n('ShaderNodeBsdfTransparent',{0:(.97,.98,.95,1)}).outputs[0],mx.inputs[1]); k.l(b.outputs[0],mx.inputs[2]); k.l(mx.outputs[0],o.inputs[0]); return m
GL=area('glint',(-5,24,30),(0,0,TOP),1.,2600,(1,.98,.94)); GL.data.shape='RECTANGLE'; GL.data.size=16.; GL.data.size_y=2.2; GL.visible_diffuse=False; GL.visible_camera=False; GL.visible_transmission=False      # a window's shine that glides along the tape
CLEAR=film('clear',.10,.80)
class Sheet:
    def __init__(s,name,nu,nv):
        s.nu,s.nv=nu,nv; s.o=mesh(name,[(0,0,0)]*(nu*nv),[(i*nv+j,i*nv+j+1,(i+1)*nv+j+1,(i+1)*nv+j) for i in range(nu-1) for j in range(nv-1)],[CLEAR],sharp=180); s.a=s.o.data.color_attributes.new('look','FLOAT_COLOR','POINT')
    def set(s,P,C): s.o.data.vertices.foreach_set('co',P.astype('f').ravel()); c=np.ones((len(P),4),'f'); c[:,:2]=C; s.a.data.foreach_set('color',c.ravel()); s.o.data.update()
WHOLE=Sheet('whole',260,25); PEEL,LEFT_,RIGHT,REST=Sheet('peel',260,25),Sheet('left',90,9),Sheet('right',90,9),Sheet('rest',60,25)
q_=np.random.default_rng(3); JAG=np.convolve(q_.normal(0,1,900),np.ones(7)/7,'same')*.035      # a torn side is never quite straight
def half(y,s0,s1): return W/2*np.clip(1-(y-s0)/max(1e-3,s1-s0),0,1)+np.interp(y,np.linspace(-12,12,900),JAG)*((y>s0+.1)&(y<s1-.15))
def laid(g,up,wave):
    "the whole strip, free: it hangs flat over the left flap (up = how high), its near end curled"
    v=np.linspace(-1,1,25); X=-3.55+W/2*v[None]+np.zeros((len(g),1)); z=TOP+.03+up+wave*.35*np.sin(g*.33+.6)+.022*np.maximum(0,-4.6-g)**2.2; return np.stack([X,np.broadcast_to((g*.93-.3)[:,None],X.shape),np.broadcast_to(z[:,None],X.shape)],-1).reshape(-1,3)
GW=np.linspace(Y0,Y1,260); edge_=np.clip(1-np.minimum(W/2*(1-abs(np.linspace(-1,1,25)))[None],np.minimum(GW-Y0,Y1-GW)[:,None])/.07,0,1); WHOLE.set(laid(GW,.03,.12),np.stack([edge_.ravel(),0*edge_.ravel()],-1))
def set_tape(front,s0,s1,r,th,fold=0.,tail=22.,lift=0.,free=0.,turn=0.):
    "front: how far the peel has run; between s0 and s1 the two tears run in to a point; r, th: how wide and how far the tape turns back; lift: the torn-off piece flies away with the hand"
    s1_=min(s1,Y1); f=min(front,s1_); torn=front>s1_; g=np.r_[np.linspace(f-tail,f-5,90)[:-1],np.linspace(f-5,f,171)]; d=f-g; arc=r*th; an=np.minimum(d,arc)/r; y=f+r*np.sin(an); z=r*(1-np.cos(an)); ov=np.maximum(0,d-arc); y=y+ov*math.cos(th); z=z+ov*math.sin(th)-.0022*ov**2*0+.010*ov**1.6*0
    z=z+.016*np.sin(ov*.9)*np.minimum(ov,1); h=np.maximum(half(g,s0,s1),.004); v=np.linspace(-1,1,25); cup=.05*np.minimum(ov,3)/3
    X=h[:,None]*v[None]; dy=(front-s1_)*math.cos(th)+lift*.2 if torn else 0; dz=(front-s1_)*math.sin(th)+lift if torn else 0
    P=np.stack([X,np.broadcast_to((y+dy)[:,None],X.shape),(z+dz)[:,None]+cup[:,None]*(v[None]**2)+TOP+.012],-1).reshape(-1,3); near=np.clip(1-(h[:,None]*(1-abs(v[None])))/.07,0,1); P=P*(1-free)+laid(g,2.6+.5*math.sin(turn*1.3),1.)*free if free else P; fo=np.exp(-((d-arc*.5)/(arc*.42+.05))**2)*fold*(not torn); PEEL.set(P,np.stack([near.ravel(),np.broadcast_to(fo[:,None],X.shape).ravel()],-1))
    for S_,sg in((LEFT_,-1),(RIGHT,1)):
        yy=np.linspace(min(s0,f),f,90); a=half(yy,s0,s1); b=np.full(90,W/2); u=np.linspace(0,1,9); X=sg*(a[:,None]+(b-a)[:,None]*u[None]); curl=.10*np.exp(-((u[None]*(b-a)[:,None])/.10)**2)*((b-a)[:,None]>.03); n=np.clip(1-np.minimum(u[None],1-u[None])*(b-a)[:,None]/.06,0,1)
        S_.set(np.stack([X,np.broadcast_to(yy[:,None],X.shape),curl+TOP+.012],-1).reshape(-1,3),np.stack([n.ravel(),0*n.ravel()],-1)); S_.o.hide_render=f<=s0+.02
    yy=np.linspace(f,Y1,60); X=np.broadcast_to((W/2*v)[None],(60,25)); n=np.clip(1-(W/2*(1-abs(v)))/.05,0,1); REST.set(np.stack([X,np.broadcast_to(yy[:,None],X.shape),np.full(X.shape,TOP+.012)],-1).reshape(-1,3),np.stack([np.broadcast_to(n[None],X.shape).ravel(),np.zeros(X.size)],-1)); REST.o.hide_render=f>=Y1-.02
def haze():
    "beyond the table the camera sees the table's own colour, not a grey sky; the light in the room stays the same"
    w=S.world.node_tree; out=next(n for n in w.nodes if n.type=='OUTPUT_WORLD'); old=out.inputs[0].links[0].from_socket; b=w.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value=(.335,.47,.335,1); b.inputs[1].default_value=1.; lp=w.nodes.new('ShaderNodeLightPath'); mx=w.nodes.new('ShaderNodeMixShader'); w.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]); warm=w.nodes.new('ShaderNodeBackground'); warm.inputs[0].default_value=(.95,.86,.66,1); m0=w.nodes.new('ShaderNodeMixShader'); w.links.new(lp.outputs['Is Transmission Ray'],m0.inputs[0]); w.links.new(old,m0.inputs[1]); w.links.new(warm.outputs[0],m0.inputs[2]); w.links.new(m0.outputs[0],mx.inputs[1]);      # what shows through the tea is warm light
    w.links.new(b.outputs[0],mx.inputs[2]); w.links.new(mx.outputs[0],out.inputs[0])
CUTS=[0,3.4,10.2,13.05,18.0,END]
def state(t):
    n=max(i for i in range(5) if t>=CUTS[i])
    if n==0: f=-4.2+9.6*e(t,-.6,1.9)+30*max(0,t-1.62)**2; set_tape(f,-4.,4.6,.30,2.72)                      # the tears are already running; the point snaps free
    if n==1: f=-3.4+1.1*e(t,3.6,5.8)+4.6*e(t,6.9,9.6); set_tape(f,-2.0,4.9,1.1-.80*e(t,3.9,5.3),2.62,fold=e(t,4.6,5.4))      # the fold, and the way it shrinks
    if n==2: f=-5.2+.25*e(t,10.3,11.2)+9.95*e(t,11.4,12.15)+30*max(0,t-12.05)**2; set_tape(f,-4.2,4.6,.30,2.72)      # "you're pulling too fast": one quick rip
    if n==3:
        u=min(1,max(0,(t-13.05)/3.1)); f=-3.0+11.8*(.9*u+.1*u*u*(3-2*u));      # slowly, one even pull, already on its way
        f=min(f,Y1-.03) if t<16.14 else Y1+.0001; fr=e(t,16.1,17.0); set_tape(f,99,100,.95,3.02,tail=f-Y0,free=fr,turn=max(0,t-16.6))
    if n==4: f=-5.6+.5*e(t,18.3,19.3)+10.4*e(t,19.55,20.3)+30*max(0,t-20.2)**2; set_tape(f,-4.6,4.9,.32,2.72)      # and the friend rips it again, beside the whole strip
    WHOLE.o.hide_render=n!=4; op=math.radians(13)*e(t,16.7,17.75) if n==3 else 0.
    for sg,o in zip((-1,1),FLAP): o.rotation_euler=(0,sg*op,0)
    GL.location=(-5,24+[5*math.sin(t*.9),4-3*(t-3.4)/2,5*math.sin((t-10.2)*.9+1.),9-14*e(t,10.2,17.),6*math.sin((t-18)*.8)][n],30); GL.rotation_mode='QUATERNION'; GL.rotation_quaternion=(Vector((0,0,TOP))-GL.location).to_track_quat('-Z','Y')
    return n
CK={0:[(0,(5.5,-24,27.),(.1,.3,8.2),50,(0,0,8.),.5,-3),(3.4,(4.,-25,26.),(.1,.7,8.2),51,(0,2,8.),.5,-1)],
 1:[(3.4,(-7.,-15.,19.),(.9,1.1,8.4),53,(0,-1.4,8.2),.35,0),(6.6,(-6.,-15,18.6),(.9,1.5,8.4),53,(0,-1,8.2),.35,0),(10.2,(-4.,-15,20.5),(.5,3.2,8.2),53,(0,2.4,8.2),.4,0)],
 2:[(10.2,(5.5,-24,27.),(.1,.3,8.2),50,(0,0,8.),.5,-3),(13.05,(4.4,-24.6,26.4),(.1,.6,8.2),51,(0,1.5,8.),.5,-1)],
 3:[(13.05,(4.2,-24.4,26.4),(0.,0.,8.5),49,(0,-1,8.),.5,-1),(15.,(3.,-25,27.),(-.2,.5,8.6),48,(0,3,8.),.5,0),(18.,(2.,-26,28.),(-.6,.9,9.),46,(-1,0,9.),.6,1)],
 4:[(18.,(4.0,-26,28.),(-.9,.6,8.4),47,(-1,0,8.),.5,-1),(END,(2.5,-26,28.),(-1.1,.6,8.4),47,(-1,0,8.),.5,0)]}
KS={n:[spline([k[0] for k in K],[np.ravel(k[i]) for k in K]) for i in range(1,7)] for n,K in CK.items()}
def camera_(t,n): p,g,l,f,a,r=[k(t) for k in KS[n]]; view(p,g,float(l[0]),f,float(a[0]),float(r[0]))
MOV=[CAM]+FLAP
def frame(f,pct,spp,path_):
    for o in MOV+[cd]: o.animation_data_clear()
    S.frame_set(f); T=f/FPS_; n=max(i for i in range(5) if T>=CUTS[i]-1e-6)
    for d in(-1,1):
        g=f+d*.25; t=max(CUTS[n],min(CUTS[n+1]-1e-3,T+d*.25/FPS_)); state(t); camera_(t,n)
        for o in MOV: key(o,g,'location'); key(o,g,'rotation_quaternion' if o.rotation_mode=='QUATERNION' else 'rotation_euler')
        cd.dof.keyframe_insert('focus_distance',frame=g); cd.dof.keyframe_insert('aperture_fstop',frame=g); cd.keyframe_insert('lens',frame=g)
    S.frame_set(f); state(max(CUTS[n],T)); S.render.resolution_percentage=pct; S.cycles.samples=spp; S.render.filepath=path_; q=time.time(); bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-q,1),flush=True)
if __name__=='__main__':
    light(); bg.inputs[0].default_value=(.86,.92,.90,1); haze(); bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'; S.render.use_motion_blur=True; S.render.motion_blur_shutter=.3
    a=sys.argv[1:]; base=os.environ.get('BL_OUT','/tmp/w')
    if a[0]=='still': fr=[round(float(x)*FPS_) for x in a[1].split(',')]; pct,spp,o=int(a[2]),int(a[3]),f'{base}/still'
    else: p,m=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); fr=range(int(a[1])+p,int(a[2]),m); pct,spp,o=int(os.environ.get('BL_PCT','100')),int(a[3]),f'{base}/fr_tape_split'
    os.makedirs(o,exist_ok=True)
    for f in fr:
        path_=f'{o}/f{f:04d}.png'
        if not os.path.exists(path_): frame(f,pct,spp,path_)
