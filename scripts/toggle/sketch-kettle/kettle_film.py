"""A pencil sketch becomes a kettle, and its steam brings up the name. 1 unit = 1 cm. Everything is set by update(t).
python kettle_film.py at t1,t2 pct spp outdir | anim first last spp | plates outdir"""
from room import *
NAME,LINE='tessom','Slow mornings.'
G=setup((.80,.755,.68),((.20,.125,.070),(.34,.225,.135)),wall=(.30,.27,.23)); S=G.S
EN=(.018,.075,.058); ST=(.80,.80,.80); BR=(.86,.62,.32)
green=mat('green',EN,.34,0.,coat=.35,coat_r=.18); steel=mat('steel',ST,.22,1.); brass=mat('brass',BR,.24,1.); graph=mat('graph',(.03,.032,.032),.5); ink=mat('ink',(.035,.045,.04),.6)
wood=mat('wood',(.40,.22,.11),.42); n=N(wood); c=n.n('ShaderNodeTexCoord').outputs['Object']; g=n.n('ShaderNodeTexNoise',{'Vector':n.n('ShaderNodeMapping',{'Vector':c,'Scale':(2.2,2.2,.18)}).outputs[0],'Scale':1.6,'Detail':4.}).outputs[0]; n.l(n.ramp(g,[(.3,(.27,.135,.062)),(.7,(.50,.30,.165))]),n.b.inputs['Base Color'])
Y=-22.; K=empty('K'); K.location=(-1.6,Y,0)
def P_(o): o.parent=K; return o
def cr(r,z,c,n=9): return [(r-c+c*math.sin(u),z-c+c*math.cos(u)) for u in np.linspace(0,math.pi/2,n)]
def side(z): return 9.2-1.9*((z-1.)/12.)**1.6          # the body narrows gently to the shoulder
body=[(0,1.1),(8.6,1.1)]+[(9.2-.5+.5*math.sin(u),1.6-.5*math.cos(u)) for u in np.linspace(0,math.pi/2,8)][1:]+[(side(z),z) for z in np.linspace(2,12.4,24)]
sh=side(12.4); body+=[(sh-1.5+1.5*math.cos(u),12.4+1.5*math.sin(u)) for u in np.linspace(.12,math.pi/2,12)]+[(5.2,14.0),(5.1,13.9),(4.7,13.9),(4.7,13.5),(0,13.5)]

DUR=20.4; T=dict(lift=3.75,land=4.75,spin=4.95,spout=6.75,arm=7.55,grip=7.95,lid=8.85,knob=9.45,coat=10.45,sun=11.7,still=13.3,steam=13.5)
def V4(m,name,v): n=m.node_tree.nodes.new('ShaderNodeValue'); n.name=name; n.outputs[0].default_value=v; return n.outputs[0]
def setn(m,name,v): m.node_tree.nodes[name].outputs[0].default_value=v
def finish(name,sweep):
    "bare steel; green enamel climbs over it from the foot, as if the kettle were dipped; the body can be swept open round its axis"
    m=mat(name,ST,.22,1.,coat_r=.18); n=N(m); z=V4(m,'z',-9.); g=n.n('ShaderNodeNewGeometry').outputs['Position']; p=n.n('ShaderNodeSeparateXYZ',{0:g}).outputs
    w=n.n('ShaderNodeTexNoise',{'Vector':g,'Scale':.22,'Detail':1.}).outputs[0]; e=n.math('SUBTRACT',n.math('ADD',z,n.math('MULTIPLY',n.math('SUBTRACT',w,.5),2.6)),p[2])
    f=n.n('ShaderNodeMapRange',{'Value':e,'From Min':0.,'From Max':.22}).outputs[0]
    n.l(n.n('ShaderNodeMix',{0:f,6:(*ST,1),7:(*EN,1)},data_type='RGBA').outputs[2],n.b.inputs['Base Color']); n.l(n.math('ADD',.22,n.math('MULTIPLY',f,.12)),n.b.inputs['Roughness']); n.l(n.math('SUBTRACT',1.,f),n.b.inputs['Metallic']); n.l(n.math('MULTIPLY',f,.35),n.b.inputs['Coat Weight'])
    if sweep:
        a=V4(m,'sweep',0.); q=n.n('ShaderNodeSeparateXYZ',{0:n.n('ShaderNodeTexCoord').outputs['Object']}).outputs; an=n.math('MODULO',n.math('ADD',n.math('ARCTAN2',q[1],q[0]),2*math.pi),math.pi); n.l(n.math('LESS_THAN',an,a),n.b.inputs['Alpha'])
    return m
bodyM,coatM=finish('bodyfin',True),finish('fin',False)
BODY=P_(lathe('body',body,seg=220,m=bodyM,sharp=30)); FOOT=P_(lathe('foot',[(0,.0),(7.9,.0),(8.0,.1),(8.0,1.12),(0,1.12)],seg=180,m=graph))
LID=P_(lathe('lid',[(0,13.6),(4.55,13.6),(4.62,13.7),(4.62,14.05)]+cr(4.62,14.35,.22)[::-1][1:]+[(0,14.5)],seg=180,m=coatM)); KF=P_(lathe('knobfoot',[(0,14.4),(.55,14.4),(.55,14.8),(0,14.8)],seg=64,m=steel)); KF.parent=LID
KN=P_(lathe('knob',[(0,14.8),(1.25,14.8),(1.35,14.9)]+cr(1.35,16.3,.16)[::-1]+[(0,16.3)],seg=90,m=wood)); KN.rotation_mode='XYZ'
SPP=cat([(7.9,0,3.4),(10.4,0,4.1),(12.0,0,6.6),(12.7,0,10.),(13.8,0,13.3),(16.4,0,14.9)],110); SW=1.35-.80*np.linspace(0,1,110)**.75
SPO=P_(tube('spout',SPP,1.,coatM,32,rad=SW)); HOLE=P_(tube('mouth',[tuple(SPP[-1]+(SPP[-2]-SPP[-1])*.3),tuple(SPP[-1]+(SPP[-1]-SPP[-2])*.02)],.40,mat('hole',(.01,.01,.01),.8),24))
HP=cat([(-7.0,0,12.2),(-10.2,0,12.9),(-12.6,0,12.1),(-13.5,0,9.9),(-13.4,0,7.2),(-13.1,0,4.4)],120)
ARM=P_(tube('arm',HP[:36],.42,steel,24)); GRIP=P_(tube('grip',HP[32:],1.,wood,32,rad=np.full(88,.74))); COL=P_(tube('collar',[tuple(HP[30]),tuple(HP[33])],.80,steel,32))
def grow(o,a,b): o.hide_render=b-a<1e-3; o.data.bevel_factor_mapping_start=o.data.bevel_factor_mapping_end='SPLINE'; o.data.bevel_factor_start,o.data.bevel_factor_end=max(0,a),min(1,b)
# ---------- the drawing: page lines (ghost) and the same lines as wires that step off the page
UP=5.; KX=K.location.x
def sides(P,w): t=np.gradient(P,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; q=np.c_[-t[:,2],0*t[:,0],t[:,0]]*np.asarray(w)[:,None]; return P+q,P-q
a,b=sides(SPP,SW); c,d=sides(HP,np.r_[np.full(32,.42),np.full(88,.74)]); prof=[(r,z) for r,z in body[1:-5]]
RAW=[('body',[(-r,0,z) for r,z in prof[::-1]]+[(r,0,z) for r,z in prof],2.),('foot',[(-8,0,1.1),(-8,0,0),(8,0,0),(8,0,1.1)],.45),('spout',[*a[6:],*b[::-1][:-2]],.85),('handle',[*c[4:],*d[::-1][:-4]],.8),('lid',[(-4.62,0,14.),(-4.62,0,14.3),(-4.4,0,14.5),(4.4,0,14.5),(4.62,0,14.3),(4.62,0,14.)],.32),('knob',[(-1.35,0,14.85),(-1.35,0,16.2),(-1.25,0,16.3),(1.25,0,16.3),(1.35,0,16.2),(1.35,0,14.85),(-1.35,0,14.85)],.26)]
def even(P,st=.3): P=np.array(P,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; q=np.linspace(0,s[-1],max(8,int(s[-1]/st))); return np.stack([np.interp(q,s,P[:,i]) for i in range(3)],1)
lineM,guideM=pencil('line',.95),pencil('guide',.58); wireM=mat('wirem',(.05,.055,.05),.4); STK=[]; t=-.35; gapt=.06
tot=sum(q[2] for q in RAW); k_=(3.35+.35-gapt*(len(RAW)-1))/tot
for nm,P,w in RAW:
    p=even(P); s=dict(n=nm,p=p,a=t,b=t+w*k_); t=s['b']+gapt; g=tube('ink_'+nm,[(x+KX,-.05,z+UP) for x,y,z in p],.062,lineM,12); s['ink']=g; s['wire']=tube('wire_'+nm,p-np.array([0,0,0]),.066,wireM.copy(),12); s['wire'].parent=K; STK.append(s)
GD=[tube('gd',[(x+KX,-.05,z+UP) for x,z in P],.024,guideM,8) for P in ([(0,-2),(0,20)],[(-18,0),(20,0)],[(-12,14.),(20,14.)],[(16.4,17),(16.4,-2)],[(-17,0),(-17,14.)],[(-17.6,0),(-16.4,0)],[(-17.6,14),(-16.4,14)],[(9.2*math.cos(u),8+9.2*math.sin(u)) for u in np.linspace(0,2*math.pi,90)])]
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
D_=V((.66,.60,-.46)).normalized(); SUN=sunlight(D_,3.4,(1.,.86,.66)); U_=V((D_.y,-D_.x,0)).normalized(); W_=U_.cross(D_).normalized(); W_=W_ if W_.z>0 else -W_
SOFT=area('soft',(-70,-80,75),(0,-8,16),70,1,(1.,.95,.88)); FRONT=area('front',(20,-90,18),(0,Y,8),40,1,(1.,.93,.84)); area('rim',(70,-20,50),(0,-15,12),30,7000,(1.,.9,.75)); gob=mat('gobo',(.1,)*3,1); BARS=[]
for A_,B_ in(((-300,-24,-200,200),(-300,-30,-200,200)),((24,300,-200,200),(24,300,-200,200)),((-24,24,30,200),(-30,24,13,200)),((-24,24,-200,-30),(-30,24,-200,-30)),((-1.,1.,-30,30),(-4,-2.4,-30,13)),((-24,24,3,5),(-30,24,13,14))):
    q=lambda c,r:[tuple(c-D_*95+U_*x+W_*z) for x,z in((r[0],r[2]),(r[1],r[2]),(r[1],r[3]),(r[0],r[3]))]; a_,b_=q(V((0,0,18)),A_),q(V((0,Y,10)),B_); o=mesh('bar',a_,[(0,1,2,3)],[gob]); o.visible_camera=o.visible_glossy=o.visible_diffuse=False; BARS.append((o,np.array(a_),np.array(b_)))
# ---------- the mark and the name, printed; only the 'brand' plate shows them, post brings them up with the steam
BR=[]; k=.60; cx,cz=2.6,46.4; f=lambda x,z:(cx+(x-.6)*k,-.07,cz+z*k); P=[f(r,z) for r,z in prof]+[f(-r,z) for r,z in prof[::-1]]
BR+=[mesh('mk',P,[tuple(range(len(P)))],[ink],smooth=False),tube('mk',[f(p[0],p[2]) for p in SPP],k,ink,16,rad=1.45-.75*np.linspace(0,1,110)**.8),tube('mk',[f(*p) for p in cat([(-6.9,11.6),(-10.6,12.6),(-13.2,11.4),(-14.,8.6),(-13.6,4.6)],80)],.80*k,ink,16),mesh('mk',[f(*p) for p in((-1.6,15.0),(1.6,15.0),(1.6,16.9),(-1.6,16.9))],[(0,1,2,3)],[ink],smooth=False),text(NAME,8.3,(cx,-.05,37.0),ink),text(LINE,2.3,(cx,-.05,32.9),ink)]
cam=camera(70)
#    t    x     y    z    h   az  el
CK=[(0,-4.6,0,15.5,29,-7,3),(.4,-3.2,0,11.5,33,-6.5,3),(.75,1.2,0,10.5,37,-5.5,3),(1.2,1.6,0,12.,49,-4.5,3),(1.75,2.6,0,13.5,52,-4,3),(2.3,-1.6,0,14.,62,-3,3),(3.4,-.2,0,14.,66,-3,3),(4.7,-.6,Y*.8,10.5,58,2,4),(5.7,-1.2,Y,8.6,44,12,8),(6.6,1.,Y,8.6,42,22,9),(7.2,8.6,Y,9.2,33,26,6),(7.8,2.,Y,9.6,44,4,6),(8.4,-9.,Y,9.6,34,-16,6),(9.2,-2.6,Y,14.,31,-4,15),(9.95,-1.6,Y,13.6,31,6,15),(10.8,-.6,Y,10.,52,14,7),(11.7,.2,Y,11.5,58,11,6),(13.3,1.6,-10,26.5,76,5,3),(20.4,1.6,-10,26.5,76,5,3)]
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
    end=dict(body=T['spin']+1.6,foot=T['spin']+.2,spout=T['spout']+.75,handle=T['grip']+.5,lid=T['lid']+.38,knob=T['knob']+.4)
    for s in STK:
        x=1. if t>s['b'] else ez(max(0,(t-s['a'])/(s['b']-s['a']))); grow(s['ink'],0,x)
        if gone: s['ink'].hide_render=True
        W=s['wire']; al=1-smooth(t,end[s['n']]-.15,end[s['n']]+.2); W.hide_render=not fl or al<=0; W.location=(0,(-Y-.05)*(1-u),UP*(1-u)+1.6*math.sin(math.pi*u)*(1-u)); W.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=al*smooth(t,T['lift'],T['lift']+.35)
        if s['n']=='body': W.rotation_euler=(0,0,th)
    BODY.hide_render=th<=0; setn(bodyM,'sweep',th+(.01 if th>=math.pi-.002 else 0))
    p=pop(t,T['spin']-.1,.45); FOOT.hide_render=p<=0; FOOT.scale=(max(p,.01),)*2+(max(min(p,1),.01),)
    x=smooth(t,T['spout'],T['spout']+.9); grow(SPO,0,x); HOLE.hide_render=x<1
    x=smooth(t,T['arm'],T['arm']+.5); grow(ARM,0,x); x=smooth(t,T['grip'],T['grip']+.7); grow(GRIP,0,x); COL.hide_render=x<=.01
    LID.hide_render=KF.hide_render=t<T['lid']; LID.location=(0,0,drop(t,T['lid'],.38,20.))
    x=smooth(t,T['knob'],T['knob']+.75); KN.hide_render=t<T['knob']-.01; KN.location=(0,0,9.*(1-smooth(t,T['knob'],T['knob']+.38))+.85*(1-x)); KN.rotation_euler=(0,0,-9.*(1-x))
    z=-1.5+19.5*smooth(t,T['coat'],T['coat']+1.25); setn(bodyM,'z',z); setn(coatM,'z',z)
    s=smooth(t,T['sun'],T['still'])
    for o,a_,b_ in BARS: o.data.vertices.foreach_set('co',(a_+(b_-a_)*s).ravel()); o.data.update()
    SUN.data.energy=3.4+.8*s; SOFT.data.energy=26000-14500*s; SOFT.data.color=(1-.07*s,.95+.01*s,.88+.12*s); FRONT.data.energy=7500*s; G.bg.inputs[0].default_value=(.80-.02*s,.76+.02*s,.70+.06*s,1); G.bg.inputs[1].default_value=.34-.14*s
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
