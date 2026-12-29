"""A pencil sketch becomes a table fan; its own wind takes the sketch away and shows the name. 1 unit = 1 cm. Everything is set by update(t).
python fan_film.py at t1,t2 pct spp outdir | anim first last spp outdir [pct] | pen | cues"""
from room import *
NAME,LINE='halvind','A quiet breeze.'
G=setup((.62,.70,.76),((.30,.27,.24),(.46,.42,.37)),wall=(.30,.33,.36)); S=G.S
CL=(.62,.17,.075); clay=mat('clay',CL,.38,0.,coat=.25,coat_r=.2); steel=mat('steel',(.80,.80,.81),.22,1.); cream=mat('cream',(.84,.80,.73),.4); graph=mat('graph',(.035,.04,.048),.45); ink=mat('ink',(.04,.06,.085),.6)
Y=-20.; F=empty('F'); F.location=(-9,Y,0); HD=empty('HD'); HD.parent=F; HD.location=(0,0,20.); ROT=empty('ROT'); ROT.parent=HD
def P_(o,p=None): o.parent=p or HD; return o
def cr(r,z,c,n=9): return [(r-c+c*math.sin(u),z-c+c*math.cos(u)) for u in np.linspace(0,math.pi/2,n)]
R=10.5
def ax(o): o.rotation_euler=(math.radians(90),0,0); return o      # lathes stand on +z; the fan's axis points at the viewer (-y)
def blade(k,m,n=5):
    "a broad soft blade: pitched, a little cupped"
    vs=[];fs=[]; NR,NT=44,20; a0=2*math.pi*k/n
    for sgn in(0,1):
        for i in range(NR):
            u=(i/(NR-1)); u=1-(1-u)**1.8; r=1.6+7.6*u; w=(.50+.34*math.sin(math.pi*min(1,u*.95+.08)))*(1 if u<.9 else math.sqrt(max(.004,1-((u-.9)/.1002)**2)))
            for j in range(NT):
                q=j/(NT-1)*2-1; a=a0+.42*u+q*w*.62; h=1.15*q*(1-.35*u)-.35*(q*q)*u; vs.append((r*math.cos(a),r*math.sin(a),h+(.13 if sgn else 0)))
    L=NR*NT
    for i in range(NR-1):
        for j in range(NT-1): b=i*NT+j; fs+=[(b,b+1,b+NT+1,b+NT),(L+b,L+b+NT,L+b+NT+1,L+b+1)]
    rim=[j for j in range(NT)]+[i*NT+NT-1 for i in range(1,NR)]+[(NR-1)*NT+j for j in range(NT-2,-1,-1)]+[i*NT for i in range(NR-2,0,-1)]
    fs+=[(p,L+p,L+q,q) for p,q in zip(rim,rim[1:]+rim[:1])]
    return mesh('blade',vs,fs,[m],sharp=50)

import json
import paper as PP
HERE=os.path.dirname(os.path.abspath(__file__))
T=dict(lift=3.75,land=4.75,base=4.95,stem=5.2,hoop=5.75,motor=6.9,blades=7.5,hub=8.5,grille=8.95,coat=10.1,dial=11.75,spin=11.9,wind=12.9); DUR=18.6
def setn(m,name,v): m.node_tree.nodes[name].outputs[0].default_value=v
def finish(name,col):
    "bare steel; the colour runs over it from left to right"
    m=mat(name,(.80,.80,.81),.22,1.,coat_r=.2); n=N(m); z=m.node_tree.nodes.new('ShaderNodeValue'); z.name='x'; z.outputs[0].default_value=-99; g=n.n('ShaderNodeNewGeometry').outputs['Position']; p=n.n('ShaderNodeSeparateXYZ',{0:g}).outputs
    w=n.n('ShaderNodeTexNoise',{'Vector':g,'Scale':.22,'Detail':1.}).outputs[0]; e=n.math('SUBTRACT',n.math('ADD',z.outputs[0],n.math('MULTIPLY',n.math('SUBTRACT',w,.5),3.)),n.math('ADD',p[0],n.math('MULTIPLY',p[2],.35))); f=n.n('ShaderNodeMapRange',{'Value':e,'From Min':0.,'From Max':.22}).outputs[0]
    n.l(n.n('ShaderNodeMix',{0:f,6:(.80,.80,.81,1),7:(*col,1)},data_type='RGBA').outputs[2],n.b.inputs['Base Color']); n.l(n.math('ADD',.22,n.math('MULTIPLY',f,.16)),n.b.inputs['Roughness']); n.l(n.math('SUBTRACT',1.,f),n.b.inputs['Metallic']); n.l(n.math('MULTIPLY',f,.25),n.b.inputs['Coat Weight']); return m
CO=finish('claycoat',CL)
HOOP=ax(P_(lathe('hoop',[(R-.45,-2.3),(R-.05,-2.55),(R+.35,-2.3),(R+.5,0),(R+.35,2.3),(R-.05,2.55),(R-.45,2.3),(R-.25,0)],seg=260,m=CO,sharp=70)))
MOT=empty('MOT'); MOT.parent=HD; ax(P_(lathe('motor',[(0,-5.),(1.6,-5.),(2.3,-4.6),(2.6,-3.6),(2.6,-1.3),(0,-1.3)],seg=120,m=CO),MOT))
SPK=[]
for i in range(3): a=math.radians(90+120*i); SPK.append(P_(tube('spoke',[(2.3*math.cos(a),1.7,2.3*math.sin(a)),((R-.2)*math.cos(a),1.7,(R-.2)*math.sin(a))],.20,CO,16)))
BL=[]
for k in range(5): E_=empty('B%d'%k); E_.parent=ROT; ax(P_(blade(0,cream),E_)); BL.append(E_)
HUB=ax(P_(lathe('hub',[(0,-.8),(2.1,-.8),(2.1,.9)]+cr(2.1,1.5,.45)[::-1]+[(0,1.5)],seg=120,m=steel),ROT))
GR=empty('GR'); GR.parent=HD
for r in(3.2,4.7,6.2,7.7,9.2,R-.1): tube('wire',[(r*math.cos(a),-2.42,r*math.sin(a)) for a in np.linspace(0,2*math.pi,140)],.055,steel,10,cyc=True).parent=GR
for i in range(6): a=math.pi*i/3+.3; tube('wire',[(1.7*math.cos(a),-2.42,1.7*math.sin(a)),((R-.1)*math.cos(a),-2.42,(R-.1)*math.sin(a))],.055,steel,10).parent=GR
ax(lathe('badge',[(0,2.36),(1.75,2.36),(1.75,2.5),(1.65,2.58),(0,2.58)],seg=90,m=CO)).parent=GR
STEM=tube('stem',[(0,0,1.2),(0,0,20-R-.3)],.62,steel,32); STEM.parent=F
BASE=lathe('base',[(0,.05),(7.2,.05),(7.4,.2)]+cr(7.4,1.25,.22)[::-1]+[(0,1.25)],seg=220,m=CO); BASE.parent=F
DIAL=empty('DIAL'); DIAL.parent=F; DIAL.location=(3.6,-3.2,0); lathe('dial',[(0,1.2),(1.1,1.2),(1.1,1.75),(1.0,1.85),(0,1.85)],seg=80,m=steel).parent=DIAL; rbox('notch',.12,.7,.05,.03,graph,0,z0=1.85).parent=DIAL; DIAL.children[1].location=(0,.6,0)
def grow(o,a,b): o.hide_render=b-a<1e-3; o.data.bevel_factor_mapping_start=o.data.bevel_factor_mapping_end='SPLINE'; o.data.bevel_factor_start,o.data.bevel_factor_end=max(0,a),min(1,b)
# ---------- the loose sheet, its tape, and the drawing that lies on it
npy=HERE+'/paper.npy'
if not os.path.exists(npy): np.save(npy,PP.run())
CL_=np.load(npy); NX,NZ=PP.NX,PP.NZ; FL=np.stack(np.meshgrid(np.linspace(PP.X0,PP.X1,NX),np.linspace(PP.Z0,PP.Z1,NZ)),-1)
UP=8.
def cloth(t):
    f=(t-T['wind'])*30
    if f<=0: return CL_[0]*0+np.stack([FL[...,0],np.full((NZ,NX),PP.WALL),FL[...,1]],-1)
    i=min(int(f),len(CL_)-2); return CL_[i]+(CL_[i+1]-CL_[i])*min(1,f-i)
sm=mat('sheet2',(.90,.90,.885),.8,0.,trans=0.); SHEET=mesh('loose',cloth(0).reshape(-1,3),[(j*NX+i,j*NX+i+1,(j+1)*NX+i+1,(j+1)*NX+i) for j in range(NZ-1) for i in range(NX-1)],[sm],sharp=180); q=SHEET.modifiers.new('sub','SUBSURF'); q.levels=q.render_levels=1
tapeM=mat('tape',CL,.5,alpha=.92); TAPE=[(-15.4,62.4,38),(15.4,62.4,-38)]; TO=[mesh('tape',[(0,0,0)]*4,[(0,1,2,3)],[tapeM],smooth=False) for _ in TAPE]
def on(P,x,z,off):
    "a point of the drawing, wherever the paper has gone"
    u=np.clip((np.asarray(x)-PP.X0)/(PP.X1-PP.X0)*(NX-1),0,NX-1.001); v=np.clip((np.asarray(z)-PP.Z0)/(PP.Z1-PP.Z0)*(NZ-1),0,NZ-1.001); i,j=u.astype(int),v.astype(int); a,b=(u-i)[:,None],(v-j)[:,None]
    p=(P[j,i]*(1-a)+P[j,i+1]*a)*(1-b)+(P[j+1,i]*(1-a)+P[j+1,i+1]*a)*b; n=np.cross(P[j,i+1]-P[j,i],P[j+1,i]-P[j,i]); n/=np.linalg.norm(n,axis=1)[:,None]+1e-9; return p+n*off
def even(P,st=.35): P=np.array(P,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; q=np.linspace(0,s[-1],max(8,int(s[-1]/st))); return np.c_[np.interp(q,s,P[:,0]),np.interp(q,s,P[:,1])]
Cc=lambda r,a0=90,a1=-270,n=160:[(r*math.cos(math.radians(q)),20+r*math.sin(math.radians(q))) for q in np.linspace(a0,a1,n)]
def bl(k):
    o=[];a0=2*math.pi*k/5
    for sg in(1,-1):
        q=[]
        for i in range(40): u=i/39; r=2.1+7.1*u; w=(.50+.34*math.sin(math.pi*min(1,u*.95+.08)))*(1 if u<.9 else math.sqrt(max(.0,1-((u-.9)/.1)**2))); an=a0+.42*u+sg*w*.62; q.append((r*math.cos(an),20+r*math.sin(an)))
        o+=q if sg>0 else q[::-1]
    return o
RAW=[('hoop',Cc(R+.5),.9),('hoop2',Cc(R-.45),.72),('hub',Cc(2.1),.32)]+[('blade%d'%k,bl(k),.24) for k in(1,0,4,3,2)]+[('stem',[(-.62,20-R-.5),(-.62,1.25)],.2),('stem2',[(.62,1.25),(.62,20-R-.5)],.0),('base',[(-7.4,.1),(-7.4,1.),(-7.2,1.25),(7.2,1.25),(7.4,1.),(7.4,.1),(-7.4,.1)],.42)]
GD=[Cc(9.2),[(0,-1.5),(0,36)],[(-13.5,20),(13.5,20)],[(-13.5,.1),(13.5,.1)],[(-13.2,.1),(-13.2,20)],[(-13.7,.1),(-12.7,.1)],[(-13.7,20),(-12.7,20)]]
lineM,guideM=pencil('line',.95,(.07,.08,.10)),pencil('guide',.55,(.07,.08,.10)); wireM=mat('wirem',(.045,.05,.06),.4); STK=[]; tt=-.35; tot=sum(q[2] for q in RAW); k_=(3.35+.35-.05*(len([1 for q in RAW if q[2]])-1))/tot
for nm,P,w in RAW:
    p=even(P); w0=w if w else None; a_=tt if w else STK[-1]['a']+.02; b_=tt+w*k_ if w else STK[-1]['b']; tt=b_+.05 if w else tt
    s=dict(n=nm,p=p,a=a_,b=b_,pen=bool(w)); s['ink']=tube('ink_'+nm,[(x,-.1,z+UP) for x,z in p],.062,lineM,12); s['wire']=tube('wire_'+nm,[(x,0,z) for x,z in p],.066,wireM.copy(),12); s['wire'].parent=F; STK.append(s)
GO=[(tube('gd',[(x,-.1,z+UP) for x,z in even(P)],.024,guideM,8),even(P)) for P in GD]
PEN=empty('PEN'); PEN.rotation_mode='QUATERNION'
for o in(lathe('pb',[(0,3.1),(.40,3.1),(.40,17.2),(0,17.2)],seg=6,m=mat('lac',CL,.28,coat=.5),sharp=20),lathe('pw',[(0,.45),(.075,.45),(.40,3.1),(0,3.1)],seg=48,m=mat('pwood',(.62,.42,.25),.6)),lathe('pl',[(0,0),(.075,.45),(0,.46)],seg=24,m=mat('lead',(.04,.04,.045),.35)),lathe('pe',[(0,17.2),(.40,17.2),(.40,18.),(.3,18.2),(0,18.2)],seg=48,m=steel)): o.parent=PEN
def ez(x): return x*x*(3-2*x)
def pen_at(t):
    L=[s for s in STK if s['pen']]; pr=L[0]
    for s in L:
        if t<s['a']: u=smooth(t,pr['b'],s['a']); return V(pr['p'][-1]).lerp(V(s['p'][0]),u),.7*math.sin(math.pi*u)
        if t<=s['b']: q=ez((t-s['a'])/(s['b']-s['a']))*(len(s['p'])-1); i=int(q); j=min(i+1,len(s['p'])-1); return V(s['p'][i]).lerp(V(s['p'][j]),q-i),0.
        pr=s
    return V(pr['p'][-1]),0.
# ---------- light through a slatted blind
D_=V((.66,.62,-.42)).normalized(); sunlight(D_,3.3,(1.,.93,.82)); area('soft',(-70,-80,75),(0,-8,16),70,26000,(.95,.98,1.)); area('rim',(70,-20,50),(0,-15,12),30,6500,(1.,.95,.88)); G.bg.inputs[0].default_value=(.74,.80,.86,1); G.bg.inputs[1].default_value=.34
U_=V((D_.y,-D_.x,0)).normalized(); W_=U_.cross(D_).normalized(); W_=W_ if W_.z>0 else -W_; gob=mat('gobo',(.1,)*3,1); C_=V((0,0,26))-D_*95
for x0,x1,z0,z1 in [(-300,-30,-200,200),(30,300,-200,200),(-30,30,38,200),(-30,30,-200,-36)]+[(-30,30,z,z+1.7) for z in range(-36,38,7)]:
    o=mesh('bar',[C_+U_*x+W_*z for x,z in((x0,z0),(x1,z0),(x1,z1),(x0,z1))],[(0,1,2,3)],[gob]); o.visible_camera=o.visible_glossy=o.visible_diffuse=False
# ---------- the name on the wall, behind the sheet
cx,cz,k=2.,52.5,.52; H_=lambda P:[(cx+x*k,-.1,cz+z*k) for x,z in P]
J=lambda P:[(p[0],p[2]) for p in H_(P)]; an=np.linspace(0,2*math.pi,181)
flat([('line',J([(7.*math.cos(a),7.*math.sin(a)) for a in an]),.19),('line',J([(0,-7.),(0,-11.)]),.19),('line',J([(-4.6,-11.),(4.6,-11.)]),.19)]+[('line',J([(4.9*u*math.cos(b+.95*u),4.9*u*math.sin(b+.95*u)) for u in np.linspace(0,1,40)]),.19) for b in(2*math.pi*i/3+.5 for i in range(3))]+[('area',J([(.4*math.cos(a),.4*math.sin(a)) for a in an[:-1]]))],-.02,ink)
text(NAME,7.6,(cx,-.02,38.4),ink); text(LINE,2.2,(cx,-.02,34.6),ink)
NM=[o for o in bpy.data.objects if o.name.split('.')[0] in('mk',NAME,LINE)]
cam=camera(70); X=-9.
CK=[(0,.3,0,28.,47,-6,3),(1.3,0.,0,28.,43,-5,3),(2.,0.,0,27.5,41,-4,3),(2.75,0.,0,23.5,45,-3,3),(3.45,0.,0,25.5,56,-3,3),(4.75,-6.,Y*.8,17.,52,6,4),(5.6,X+1,Y,12.,46,14,6),(6.7,X+1.5,Y,18.5,38,38,5),(7.8,X+.5,Y,20.5,34,20,3),(8.7,X+.5,Y-2,20.2,33,-16,3),(9.7,X+.8,Y,19.,42,-22,5),(10.6,X+2,Y,16.5,54,-6,6),(11.35,X+2.6,Y,7.,28,10,14),(12.,X+2.6,Y,8.,30,10,13),(13.1,-1.,-9,31.5,80,4,3),(15.2,-1.,-9,31.8,78,3.6,3),(19.6,-.8,-9,31.8,72,3,3)]
CAM=spline([q[0] for q in CK],[(q[1],q[2],q[3],math.log(q[4]),q[5],q[6]) for q in CK])
def pop(t,a,d=.32): x=min(1,max(0,(t-a)/d)); return 1+2.2*(x-1)**3+1.2*(x-1)**2 if x>0 else 0.
# the blades: angle against time (they speed up), as keys so that the blur between frames is real
SPD=.78                              # radians a frame at full speed
ANG=np.cumsum([SPD*ez(min(1,max(0,(f/30-T['spin'])/1.5))) for f in range(int(DUR*30)+3)])
for f in range(len(ANG)): ROT.rotation_euler[1]=float(ANG[f]); ROT.keyframe_insert('rotation_euler',index=1,frame=f)
for act in bpy.data.actions:
    for fc in (act.fcurves if hasattr(act,'fcurves') else [c for l in act.layers for st in l.strips for bag in st.channelbags for c in bag.fcurves]):
        for kp in fc.keyframe_points: kp.interpolation='LINEAR'
def update(t):
    tip,up=pen_at(t); w=smooth(t,3.42,3.97); PEN.location=V((tip.x,-.20-up,tip.y+UP))+V((30,-26,16))*w; PEN.rotation_quaternion=V((.44+.03*math.sin(t*3.1),-.66,.48+.04*math.sin(t*4.3+1))).to_track_quat('Z','X')
    for o in PEN.children: o.hide_render=w>=1
    u=smooth(t,T['lift'],T['land']); fl=t>=T['lift']; setn(lineM,'a',.95-.55*smooth(t,T['lift'],T['lift']+.4)); setn(guideM,'a',.55-.2*u)
    P=cloth(t); mv=t>T['wind']
    for o in NM: o.hide_render=not mv
    for o in(SHEET,*TO): o.hide_render=t>T['wind']+3.2
    SHEET.data.vertices.foreach_set('co',P.astype('f4').ravel()); SHEET.data.update()
    for o,(x,z,r) in zip(TO,TAPE):
        a=math.radians(r); e=np.array([[-3.2,-.9],[3.2,-.9],[3.2,.9],[-3.2,.9]])@np.array([[math.cos(a),math.sin(a)],[-math.sin(a),math.cos(a)]]); lim=np.c_[np.clip(x+e[:,0],PP.X0,PP.X1),np.clip(z+e[:,1],PP.Z0,PP.Z1)]; q=on(P,lim[:,0],lim[:,1],.035); ov=np.c_[x+e[:,0],z+e[:,1]]-lim
        ex=P[-1,-1]-P[-1,-2]; ez_=P[-1,-1]-P[-2,-1]; q=q+ov[:,:1]*(ex/np.linalg.norm(ex))+ov[:,1:]*(ez_/np.linalg.norm(ez_)); o.data.vertices.foreach_set('co',q.astype('f4').ravel()); o.data.update()
    def lay(o,p):
        if mv or o.get('m'): q=on(P,p[:,0],p[:,1]+UP,.05); o.data.splines[0].points.foreach_set('co',np.c_[q,np.ones(len(q))].ravel()); o.data.update_tag(); o['m']=1
    end=dict(hoop=T['hoop']+.8,hoop2=T['hoop']+.8,hub=T['hub']+.25,stem=T['stem']+.45,stem2=T['stem']+.45,base=T['base']+.2)
    for s in STK:
        x=1. if t>s['b'] else ez(max(0,(t-s['a'])/(s['b']-s['a']))); grow(s['ink'],0,x); lay(s['ink'],s['p'])
        W=s['wire']; e=end.get(s['n'],T['blades']+.6); al=1-smooth(t,e-.12,e+.2); W.hide_render=not fl or al<=0; W.location=(9*(1-u),(-Y-.1)*(1-u),UP*(1-u)+1.6*math.sin(math.pi*u)*(1-u)); W.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=al*smooth(t,T['lift'],T['lift']+.35)
    for o,p in GO: lay(o,p)
    if t>T['wind']+3.2:
        for o in[s['ink'] for s in STK]+[g for g,_ in GO]: o.hide_render=True
    p=pop(t,T['base'],.45); BASE.hide_render=p<=0; BASE.scale=(max(p,.01),)*2+(max(min(p,1),.01),)
    grow(STEM,0,smooth(t,T['stem'],T['stem']+.55)); p=pop(t,T['stem']+.1,.35)
    for o in DIAL.children: o.hide_render=p<=0
    DIAL.scale=(max(p,.01),)*3; DIAL.rotation_euler=(0,0,-1.5*smooth(t,T['dial'],T['dial']+.18))
    x=smooth(t,T['hoop'],T['hoop']+1.); HOOP.hide_render=x<=0; HOOP.scale=(1,1,max(x*(1+.06*math.sin(math.pi*x)),.004))
    x=smooth(t,T['motor'],T['motor']+.5); MOT.location=(0,26*(1-x),0); 
    for o in MOT.children: o.hide_render=x<=0
    for i,o in enumerate(SPK): grow(o,0,smooth(t,T['motor']+.35+.06*i,T['motor']+.75+.06*i))
    for i,E_ in enumerate(BL):
        x=smooth(t,T['blades']+.08,T['blades']+.95); s_=smooth(t,T['blades']-.05,T['blades']+.3); E_.rotation_euler=(0,-2*math.pi*i/5*x,0); E_.scale=(max(s_,.01),)*3
        for o in E_.children: o.hide_render=s_<=0
    x=smooth(t,T['hub'],T['hub']+.35); HUB.hide_render=x<=0; HUB.location=(0,-9*(1-x),0)
    x=(t-T['grille'])/.5; y=1-smooth(t,T['grille'],T['grille']+.5); GR.location=(0,-22*y,0)
    for o in GR.children: o.hide_render=x<=0
    setn(CO,'x',-26+48*smooth(t,T['coat'],T['coat']+1.15))
    HD.rotation_euler=(0,0,math.radians(12*smooth(t,9.5,10.6)+68*smooth(t,12.35,13.15)-34*smooth(t,15.2,17.2)+20*smooth(t,17.4,19.8)))
    x,y,z,h,az,el=(float(q) for q in CAM(t)); h=math.exp(h); look(cam,(x,y,z),h,az,el,.3 if y>-1 else .25+.55*(1-smooth(h,30,60)))
def go(frames,out,pct,spp):
    S.render.resolution_percentage=pct; S.cycles.samples=spp; os.makedirs(out,exist_ok=True); S.render.motion_blur_shutter=.7; S.render.motion_blur_position='START'
    for f in frames:
        p=f'{out}/f{f:04d}.png'
        if os.path.exists(p): continue
        t=time.time(); S.render.use_motion_blur=f/FPS>T['spin']; S.frame_set(f); update(f/FPS); S.render.filepath=p; bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-t,1),flush=True)
A=sys.argv
if A[1]=='cues': json.dump([(s['n'],round(s['a'],3),round(s['b'],3)) for s in STK if s['pen']],open(HERE+'/strokes_fan.json','w'))
if A[1]=='pen':
    from bpy_extras.object_utils import world_to_camera_view as wc
    for t in np.arange(0,3.4,.1): update(float(t)); bpy.context.view_layer.update(); c=wc(S,cam,PEN.location); print(round(float(t),1),'OUT' if not(.04<c.x<.96 and .04<c.y<.96) else '',round(c.x,2),round(c.y,2))
if A[1]=='at': go([round(float(x)*FPS) for x in A[2].split(',')],A[5],int(A[3]),int(A[4]))
if A[1]=='anim': go(range(int(A[2]),int(A[3]),int(os.environ.get('STEP','1'))),A[5],int(A[6]) if len(A)>6 else 100,int(A[4]))
