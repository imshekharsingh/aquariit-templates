"""A pencil sketch becomes a kettle, and its steam brings up the name. 1 unit = 1 cm. Everything is set by update(t).
python kettle_film.py at t1,t2 pct spp outdir | anim first last spp | plates outdir"""
from room import *
NAME,LINE='tessom','Slow mornings.'
G=setup((.70,.75,.80),((.34,.385,.43),(.38,.425,.47)),wall=(.21,.25,.29)); S=G.S
EN=(.030,.032,.036); ST=(.80,.81,.82); AMB=(1.,.27,.02)
steel=mat('steel',ST,.24,1.); graph=mat('graph',(.022,.023,.026),.5); ink=mat('ink',(.035,.038,.045),.6)
Y=-22.; K=empty('K'); K.location=(.2,Y,0)
def P_(o): o.parent=K; return o
def cr(r,z,c,n=9): return [(r-c+c*math.sin(u),z-c+c*math.cos(u)) for u in np.linspace(0,math.pi/2,n)]
RB,RT,ZB,ZT=7.5,5.35,1.45,20.2            # radius below and above, underside, top: a jug that narrows upwards
def side(z): return RB+(RT-RB)*(z-ZB)/(ZT-ZB)
RI=4.35; body=[(0,ZB),(RB-.35,ZB)]+[(side(ZB+.35)-.35+.35*math.sin(u),ZB+.35-.35*math.cos(u)) for u in np.linspace(0,math.pi/2,8)][1:]+[(side(z),z) for z in np.linspace(2.4,19.7,60)]+[(RT-.2+.2*math.cos(u),ZT-.2+.2*math.sin(u)) for u in np.linspace(.1,math.pi/2,7)]+[(x,ZT) for x in np.linspace(RT-.3,RI+.12,5)]+[(RI+.07,ZT-.05),(RI+.07,19.4),(0,19.4)]
LZ,LL,LA=13.6,2.75,math.radians(33)        # the lip: where it starts, how far it reaches, how wide it is
def lipped(x,y,z,k=1.):
    "the lip is drawn out of the rim: a pointed fold that grows towards the top"
    h=min(1,max(0,(z-LZ)/(ZT-LZ))); ra=math.hypot(x,y); an=abs(math.atan2(y,x)); w=min(1,max(0,(ra-RI-.12)/(RT-.3-RI-.12))) if z>19.3 else 1.
    q=max(0,1-an/LA); q=q**1.35*(1-.10*q); d=k*LL*h**1.7*q*w; return x+d*math.cos(an*.0),y*(1-.0*q),z+k*.28*h**3*q*w

DUR=20.4; T=dict(lift=3.75,land=4.75,spin=4.95,spout=6.75,arm=7.55,grip=7.95,lid=8.85,knob=9.45,coat=10.15,on=11.8,sun=11.9,still=13.3,steam=13.5)
def V4(m,name,v): n=m.node_tree.nodes.new('ShaderNodeValue'); n.name=name; n.outputs[0].default_value=v; return n.outputs[0]
def setn(m,name,v): m.node_tree.nodes[name].outputs[0].default_value=v
def finish(name,sweep):
    "bare steel; a clean line of matt graphite climbs over it from the foot; the body can be swept open round its axis"
    m=mat(name,ST,.22,1.,coat_r=.18); n=N(m); z=V4(m,'z',-9.); g=n.n('ShaderNodeNewGeometry').outputs['Position']; p=n.n('ShaderNodeSeparateXYZ',{0:g}).outputs
    e=n.math('SUBTRACT',z,p[2])
    f=n.n('ShaderNodeMapRange',{'Value':e,'From Min':0.,'From Max':.10}).outputs[0]
    n.l(n.n('ShaderNodeMix',{0:f,6:(*ST,1),7:(*EN,1)},data_type='RGBA').outputs[2],n.b.inputs['Base Color']); n.l(n.math('ADD',.24,n.math('MULTIPLY',f,.20)),n.b.inputs['Roughness']); n.l(n.math('SUBTRACT',1.,f),n.b.inputs['Metallic']); pass
    if sweep:
        a=V4(m,'sweep',0.); q=n.n('ShaderNodeSeparateXYZ',{0:n.n('ShaderNodeTexCoord').outputs['Object']}).outputs; an=n.math('MODULO',n.math('ADD',n.math('ARCTAN2',q[1],q[0]),2*math.pi),math.pi); n.l(n.math('LESS_THAN',an,a),n.b.inputs['Alpha'])
    return m
bodyM,coatM=finish('bodyfin',True),finish('fin',False)
BODY=P_(lathe('body',body,seg=360,m=bodyM,sharp=38)); BODY.shape_key_add(name='b'); LIP=BODY.shape_key_add(name='lip')
LIP.data.foreach_set('co',[c for v in BODY.data.vertices for c in lipped(*v.co)])
FOOT=P_(lathe('foot',[(0,0),(7.6,0),(7.72,.12)]+cr(7.72,1.05,.16)[::-1]+[(5.2,1.05),(5.2,1.5),(0,1.5)],seg=220,m=graph))
LID=P_(lathe('lid',[(0,19.55),(RI,19.55)]+cr(RI,ZT,.07,5)[::-1]+[(0,ZT)],seg=220,m=coatM))
def disc(nm,r,y,m,h=.06): o=P_(lathe(nm,[(0,0),(r,0),(r,h*.6),(r-h*.4,h),(0,h)],seg=90,m=m)); o.rotation_euler=(math.pi/2,0,0); o.location=(0,y,ZD); return o
ZD=4.1; touchM=mat('touch',(.62,.63,.65),.4,emit=0.,ecol=AMB); RIM=disc('rim',.60,-side(ZD)+.03,graph,.07); DOT=disc('dot',.44,-side(ZD)+.02,touchM,.10); TL=math.atan((RB-RT)/(ZT-ZB)); RIM.rotation_euler=DOT.rotation_euler=(math.pi/2-TL,0,0)
def rc(P,r,n=12):
    "a path with rounded corners"
    P=[np.array(p,float) for p in P]; o=[P[0]]
    for a_,p,b_ in zip(P,P[1:],P[2:]):
        u,v=(a_-p)/np.linalg.norm(a_-p),(b_-p)/np.linalg.norm(b_-p); c=p+(u+v)*r
        o+=[c-v*r*math.cos(q)-u*r*math.sin(q) for q in np.linspace(0,math.pi/2,n)]
    return np.array(o+[P[-1]])
def even(P,st=.3): P=np.array(P,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; q=np.linspace(0,s[-1],max(8,int(s[-1]/st))); return np.stack([np.interp(q,s,P[:,i]) for i in range(3)],1)
TIP=lipped(side(ZT-.1),0,ZT)
sl=[(x,w_) for x,w_ in zip(np.linspace(RI+.75,TIP[0]-.42,24),.62*np.linspace(1,0,24)**.8*np.clip(np.linspace(0,5,24),0,1)**.5)]; sl=[(x,-w_) for x,w_ in sl]+[(x,w_) for x,w_ in sl[::-1]][1:-1]; HOLE=P_(mesh('mouth',[(x,y,ZT+.02+.30*max(0,(x-RI-.6)/(TIP[0]-RI-.6))**1.0) for x,y in sl],[tuple(range(len(sl)))],[mat('hole',(.008,.008,.009),.8)],smooth=False))
HT=.27; HP=even(rc([(-4.9,0,18.7),(-10.6,0,18.7),(-12.1,0,5.6)],1.25),.12)      # one flat bent strip, open below
GRIP=P_(tube('grip',HP,.5,coatM,8)); PRF=bpy.data.curves.new('prf','CURVE'); PRF.dimensions='2D'; q=PRF.splines.new('POLY'); pp=[(sx*(.95-.1)+.1*math.cos(u),sy*(HT-.1)+.1*math.sin(u)) for sx,sy,u0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)) for u in np.radians(np.linspace(u0,u0+90,7))]
q.points.add(len(pp)-1); q.points.foreach_set('co',[v for x,y in pp for v in(x,y,0,1)]); q.use_cyclic_u=True; PO=link(bpy.data.objects.new('prf',PRF)); PO.location=(0,0,-500); GRIP.data.bevel_mode='OBJECT'; GRIP.data.bevel_object=PO; GRIP.data.use_fill_caps=True
def grow(o,a,b): o.hide_render=b-a<1e-3; o.data.bevel_factor_mapping_start=o.data.bevel_factor_mapping_end='SPLINE'; o.data.bevel_factor_start,o.data.bevel_factor_end=max(0,a),min(1,b)
# ---------- the drawing: page lines (ghost) and the same lines as wires that step off the page
UP=5.; KX=K.location.x
def sides(P,w): t=np.gradient(P,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; q=np.c_[-t[:,2],0*t[:,0],t[:,0]]*np.asarray(w)[:,None]; return P+q,P-q
c,d=sides(HP,np.full(len(HP),HT)); ring=[(.6*math.cos(u),0,ZD+.6*math.sin(u)) for u in np.linspace(0,2*math.pi,40)]
j=lambda q:q[q[:,0]<-RT-.12]
prof=[(x,z) for x,z in body if z<ZT and x>RI+.3]; prof=[(x,z) for x,z in prof[1:]]
lp=[(side(z)+LL*((z-LZ)/(ZT-LZ))**1.7*.9,0,z+.28*((z-LZ)/(ZT-LZ))**3) for z in np.linspace(LZ,ZT-.12,30)]
RAW=[('body',[(-RT+.3,0,ZT)]+[(-r,0,z) for r,z in prof[::-1]]+[(r,0,z) for r,z in prof]+[(RT-.3,0,ZT),(-RT+.3,0,ZT)],1.9),('foot',[(-7.7,0,1.05),(-7.7,0,0),(7.7,0,0),(7.7,0,1.05),(-7.7,0,1.05)],.65),('spout',lp+[(RT-.3,0,ZT)],.5),('handle',[*j(d),*j(c)[::-1]],1.05),('lid',[(-RI,0,ZT),(-RI,0,19.55),(RI,0,19.55),(RI,0,ZT)],.35),('knob',ring,.25)]
lineM,guideM=pencil('line',.95),pencil('guide',.58); wireM=mat('wirem',(.05,.055,.05),.4); STK=[]; t=-.35; gapt=.06
tot=sum(q[2] for q in RAW); k_=(3.35+.35-gapt*(len(RAW)-1))/tot
for nm,P,w in RAW:
    p=even(P); s=dict(n=nm,p=p,a=t,b=t+w*k_); t=s['b']+gapt; g=tube('ink_'+nm,[(x+KX,-.05,z+UP) for x,y,z in p],.050,lineM,12); s['ink']=g; s['wire']=tube('wire_'+nm,p-np.array([0,0,0]),.055,wireM.copy(),12); s['wire'].parent=K; STK.append(s)
GD=[tube('gd',[(x+KX,-.05,z+UP) for x,z in P],.022,guideM,8) for P in ([(0,-2),(0,23)],[(-18,0),(18,0)],[(-16,ZT),(16,ZT)],[(-17,0),(-17,ZT)],[(-17.6,0),(-16.4,0)],[(-17.6,ZT),(-16.4,ZT)],[(side(-2),-2),(side(24),24)],[(-side(-2),-2),(-side(24),24)])]
PEN=empty('PEN'); PEN.rotation_mode='QUATERNION'
for o in(lathe('pb',[(0,3.1),(.40,3.1),(.40,17.2),(0,17.2)],seg=6,m=mat('lac',EN,.28,coat=.5),sharp=20),lathe('pw',[(0,.45),(.075,.45),(.40,3.1),(0,3.1)],seg=48,m=mat('pwood',(.62,.42,.25),.6)),lathe('pl',[(0,0),(.075,.45),(0,.46)],seg=24,m=mat('lead',(.04,.04,.045),.35)),lathe('pe',[(0,17.2),(.40,17.2),(.40,18.),(.3,18.2),(0,18.2)],seg=48,m=steel)): o.parent=PEN
def ez(x): return x*x*(3-2*x)
def pen_at(t):
    pr=STK[0]
    for s in STK:
        if t<s['a']: u=smooth(t,pr['b'],s['a']); return V(pr['p'][-1]).lerp(V(s['p'][0]),u),.7*math.sin(math.pi*u)
        if t<=s['b']: q=ez((t-s['a'])/(s['b']-s['a']))*(len(s['p'])-1); i=int(q); j=min(i+1,len(s['p'])-1); return V(s['p'][i]).lerp(V(s['p'][j]),q-i),0.
        pr=s
    return V(pr['p'][-1]),0.
# ---------- light: the morning sun climbs until it lies on the kettle and the page above rests in shade
D_=V((.66,.60,-.46)).normalized(); SUN=sunlight(D_,3.4,(1.,.955,.90)); U_=V((D_.y,-D_.x,0)).normalized(); W_=U_.cross(D_).normalized(); W_=W_ if W_.z>0 else -W_
SOFT=area('soft',(-70,-80,75),(0,-8,16),70,1,(.95,.975,1.)); FRONT=area('front',(20,-90,18),(0,Y,8),40,1,(.97,.98,1.)); area('rim',(70,-20,50),(0,-15,12),30,9000,(.95,.98,1.)); gob=mat('gobo',(.1,)*3,1); BARS=[]
for A_,B_ in(((-300,-24,-200,200),(-300,-30,-200,200)),((24,300,-200,200),(24,300,-200,200)),((-24,24,30,200),(-30,24,13,200)),((-24,24,-200,-30),(-30,24,-200,-30)),((-1.,1.,-30,30),(-4,-2.4,-30,13)),((-24,24,3,5),(-30,24,13,14))):
    q=lambda c,r:[tuple(c-D_*95+U_*x+W_*z) for x,z in((r[0],r[2]),(r[1],r[2]),(r[1],r[3]),(r[0],r[3]))]; a_,b_=q(V((0,0,18)),A_),q(V((0,Y,10)),B_); o=mesh('bar',a_,[(0,1,2,3)],[gob]); o.visible_camera=o.visible_glossy=o.visible_diffuse=False; BARS.append((o,np.array(a_),np.array(b_)))
# ---------- the mark and the name, printed; only the 'brand' plate shows them, post brings them up with the steam
BR=[]; k=.46; cx,cz=1.4,44.0; f=lambda P:[(cx+p[0]*k,cz+p[-1]*k) for p in P]; w=.21
m2=lambda P,q:[(p[0],p[-1]) for p in rc([(x,0,z) for x,z in P],q)]
oq=m2([(0,1.),(-7.,1.),(-5.1,19.8),(8.3,19.8),(5.55,14.6),(7.,1.),(0,1.)],.9); BR+=[flat([('line',f(oq+oq[1:2]),w),('line',f(m2([(-5.2,18.2),(-10.7,18.2),(-12.,6.)],1.4)),w),('area',f([(.68*math.cos(u),4.6+.68*math.sin(u)) for u in np.linspace(0,2*math.pi,60)[:-1]]))],-.05,ink),text(NAME,8.3,(cx,-.05,37.0),ink),text(LINE,2.8,(cx,-.05,32.4),ink)]
cam=camera(70)
#    t    x     y    z    h   az  el
CK=[(0,-2.6,0,17.,34,-7,3),(.4,.6,0,13.5,40,-6.5,3),(.75,1.6,0,14.,44,-5.5,3),(1.2,1.4,0,14.,51,-4.5,3),(1.75,2.6,0,13.5,52,-4,3),(2.3,-1.6,0,14.,62,-3,3),(3.4,-.2,0,14.,66,-3,3),(4.7,-.6,Y*.8,10.5,58,2,4),(5.7,-1.2,Y,8.6,44,12,8),(6.5,3.,Y,13.,38,22,12),(7.1,5.4,Y,16.6,25,24,14),(7.8,-1.,Y,11.6,42,6,8),(8.4,-9.,Y,9.6,34,-16,6),(9.2,-2.6,Y,14.,31,-4,15),(9.9,-1.6,Y,12.6,33,6,13),(10.5,-.6,Y,10.6,48,14,8),(11.2,.2,Y,9.6,46,11,6),(11.8,.5,Y,7.8,33,10,5.5),(12.05,.6,Y,8.6,35,9.5,5.4),(13.3,1.6,-10,26.5,76,5,3),(20.4,1.6,-10,26.5,76,5,3)]
CAM=spline([q[0] for q in CK],[(q[1],q[2],q[3],math.log(q[4]),q[5],q[6]) for q in CK])
def pop(t,a,d=.32): x=min(1,max(0,(t-a)/d)); return 1+2.2*(x-1)**3+1.2*(x-1)**2 if x>0 else 0.
def drop(t,a,d,h):                  # falls, touches, one small settle
    x=(t-a)/d; return h*(1-x*x) if 0<=x<1 else (h if x<0 else .035*h*max(0,math.sin(math.pi*min(1,(t-a-d)/.13))))
def update(t):
    tip,up=pen_at(t); w=smooth(t,3.4,3.95); PEN.location=V((tip.x+KX,-.10-up,tip.z+UP))+V((30,-26,16))*w; PEN.rotation_quaternion=V((.40+.03*math.sin(t*3.1),-.66,.52+.04*math.sin(t*4.3+1))).to_track_quat('Z','X')
    for o in PEN.children: o.hide_render=w>=1
    u=smooth(t,T['lift'],T['land']); fl=t>=T['lift']; th=math.pi*smooth(t,T['spin'],T['spin']+1.75)
    setn(lineM,'a',.95-.66*smooth(t,T['lift'],T['lift']+.4)-.29*smooth(t,T['sun'],T['still']-.3)); setn(guideM,'a',.58-.24*smooth(t,T['lift'],T['land'])-.34*smooth(t,T['sun'],T['still']-.3))
    gone=t>=T['still']-.3
    for g in GD: g.hide_render=gone
    end=dict(body=T['spin']+1.6,foot=T['spin']+.2,spout=T['spout']+.35,handle=T['arm']+.9,lid=T['lid']+.38,knob=T['knob']+.4)
    for s in STK:
        x=1. if t>s['b'] else ez(max(0,(t-s['a'])/(s['b']-s['a']))); grow(s['ink'],0,x)
        if gone: s['ink'].hide_render=True
        W=s['wire']; al=1-smooth(t,end[s['n']]-.15,end[s['n']]+.2); W.hide_render=not fl or al<=0; W.location=(0,(-Y-.05)*(1-u),UP*(1-u)+1.6*math.sin(math.pi*u)*(1-u)); W.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=al*smooth(t,T['lift'],T['lift']+.35)
        if s['n']=='body': W.rotation_euler=(0,0,th)
    BODY.hide_render=th<=0; setn(bodyM,'sweep',th+(.01 if th>=math.pi-.002 else 0))
    p=pop(t,T['spin']-.1,.45); FOOT.hide_render=p<=0; FOOT.scale=(max(p,.01),)*2+(max(min(p,1),.01),)
    x=(t-T['spout'])/.62; LIP.value=0 if x<=0 else 1. if x>=1 else 1+2.0*(x-1)**3+1.0*(x-1)**2; HOLE.hide_render=x<.8
    grow(GRIP,0,smooth(t,T['arm'],T['arm']+1.05))
    LID.hide_render=t<T['lid']; LID.location=(0,0,drop(t,T['lid'],.42,16.))
    p=pop(t,T['knob'],.32)
    for o in(RIM,DOT): o.hide_render=p<=0; o.scale=(max(p,.01),max(p,.01),1)
    DOT.location.y=-side(ZD)+.02+.03*math.sin(math.pi*smooth(t,T['on']-.12,T['on']+.16))
    on=smooth(t,T['on'],T['on']+.18); q=touchM.node_tree.nodes['Principled BSDF'].inputs; q['Emission Strength'].default_value=.4*on; q['Base Color'].default_value=(.62+.38*on,.63-.55*on,.65-.65*on,1)
    z=-1.+22*smooth(t,T['coat'],T['coat']+1.5); setn(bodyM,'z',z); setn(coatM,'z',z)
    s=smooth(t,T['sun'],T['still'])
    for o,a_,b_ in BARS: o.data.vertices.foreach_set('co',(a_+(b_-a_)*s).ravel()); o.data.update()
    SUN.data.energy=3.4+.8*s; SOFT.data.energy=26000-14500*s; FRONT.data.energy=7500*s; G.bg.inputs[0].default_value=(.66,.79,.96,1); G.bg.inputs[1].default_value=.34-.14*s
    for o in BR: o.hide_render=True
    x,y,z,h,az,el=(float(q) for q in CAM(t)); look(cam,(x,y,z),math.exp(h),az,el,.3 if y>-1 else .25+.55*(1-smooth(math.exp(h),30,70)))
def go(frames,out,pct,spp):
    S.render.resolution_percentage=pct; S.cycles.samples=spp; os.makedirs(out,exist_ok=True)
    for f in frames:
        p=f'{out}/f{f:04d}.png'
        if os.path.exists(p): continue
        t=time.time(); S.frame_set(f); update(f/FPS); S.render.filepath=p; bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-t,1),flush=True)
A=sys.argv
if A[1]=='cues': import json; json.dump([(s['n'],round(s['a'],3),round(s['b'],3)) for s in STK],open('strokes_kettle.json','w'))
if A[1]=='pen':                     # is the pencil's tip inside the picture while it draws?
    from bpy_extras.object_utils import world_to_camera_view as wc
    for t in np.arange(0,3.4,.1): update(float(t)); bpy.context.view_layer.update(); c=wc(S,cam,PEN.location); print(round(float(t),1),'OUT' if not(.04<c.x<.96 and .04<c.y<.96) else '',round(c.x,2),round(c.y,2))
if A[1]=='at': go([round(float(x)*FPS) for x in A[2].split(',')],A[5],int(A[3]),int(A[4]))
if A[1]=='anim': go(range(int(A[2]),int(A[3]),int(os.environ.get('STEP','1'))),A[5],int(A[6]) if len(A)>6 else 100,int(A[4]))
if A[1]=='plates':                  # the last scene stands still: one picture without and one with the name, a little larger for the slow push in post
    update(T['still']); S.render.resolution_percentage=int(A[3]); S.cycles.samples=48
    for nm in('plate','brand'):
        for o in BR: o.hide_render=nm=='plate'
        shot(S,nm,A[2],48)

if A[1]=='tip':
    from bpy_extras.object_utils import world_to_camera_view as wc
    update(T['still']); bpy.context.view_layer.update(); c=wc(S,cam,K.matrix_world@V((TIP[0]-.7,0,ZT+.25))); print('TIP',c.x*1080,(1-c.y)*1920)
