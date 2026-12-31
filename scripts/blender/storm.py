"""Storm. Where do you go? (Turns Out) You stop your bicycle in a storm; a small dog looks back at you from the basket. Three ways out: the tree, the bus shelter, the car. 1 unit = 1 m (dog: 1 cm).
Facts: US National Weather Service and IMD/NDMA: no isolated trees, no open shelters, not on two wheels; a building or a hard-topped car with the windows shut. No crouching advice: the two disagree."""
import os,sys,math,random,time
import numpy as np, bpy
from mathutils import Vector,Matrix
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); import sdf
E,C,U,B=sdf.ell,sdf.cap,sdf.U,sdf.rbox; D=bpy.data
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.use_denoising=True; S.render.resolution_x=1080; S.render.resolution_y=1920; S.cycles.max_bounces=5; S.cycles.transparent_max_bounces=12; S.cycles.sample_clamp_indirect=5
S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; rnd=random.Random(5); rg=np.random.default_rng(5)
def mat(n,c,r=.5,met=0,coat=0,em=0,sss=0,ec=None):
    m=D.materials.new(n); m.use_nodes=True; I=m.node_tree.nodes['Principled BSDF'].inputs; I['Base Color'].default_value=(*c,1); I['Roughness'].default_value=r; I['Metallic'].default_value=met; I['Coat Weight'].default_value=coat; I['Emission Color'].default_value=(*(ec or c),1); I['Emission Strength'].default_value=em
    if sss: I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=(1.,.4,.2)
    return m
def nt(m): return m.node_tree.nodes,m.node_tree.links,m.node_tree.nodes['Principled BSDF']
def lnk(o,par=None): S.collection.objects.link(o); o.parent=par; return o
def empty(loc=(0,0,0),par=None): o=lnk(D.objects.new('e',None),par); o.location=loc; return o
def box(c,s,m,bev=.01,rot=(0,0,0),par=None):
    bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.scale=s; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.location=c; o.rotation_euler=rot; o.parent=par; o.data.materials.append(m)
    if bev: q=o.modifiers.new('b','BEVEL'); q.width=bev; q.segments=4; q.limit_method='ANGLE'
    for p in o.data.polygons: p.use_smooth=True
    return o
def tube(ps,r,m,par=None,rad=None):
    c=D.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=5; sp=c.splines.new('NURBS'); sp.points.add(len(ps)-1); sp.order_u=3; sp.use_endpoint_u=True
    for i,(p,q) in enumerate(zip(sp.points,ps)): p.co=(*q,1); p.radius=rad[i] if rad else 1
    o=lnk(D.objects.new('t',c),par); c.materials.append(m); return o
def mesh(v,f,m,par=None):
    me=D.meshes.new('m'); me.from_pydata(v,[],f); me.materials.append(m); return lnk(D.objects.new('m',me),par)
def area(loc,to,size,en,col,par=None):
    l=D.lights.new('a','AREA'); l.size=size; l.energy=en; l.color=col; o=lnk(D.objects.new('a',l),par); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
FT=D.fonts.load(HERE+'/../cover/InterDisplay-Bold.otf')
def text(t,loc,size,m,par=None):
    c=D.curves.new('x','FONT'); c.body=t; c.font=FT; c.size=size; c.extrude=.02; c.align_x='CENTER'; c.align_y='CENTER'; o=lnk(D.objects.new('x',c),par); o.location=loc; o.rotation_euler=(math.pi/2,0,0); c.materials.append(m); return o
# ---------- sky: heavy cloud, lit from inside near the bolt
w=D.worlds.new('w'); S.world=w; w.use_nodes=True; n,l=w.node_tree.nodes,w.node_tree.links; bg=n['Background']
tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.5,1.5,4.2); l.new(tc.outputs['Generated'],mp.inputs[0]); nz=n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=2.1; nz.inputs['Detail'].default_value=12; nz.inputs['Roughness'].default_value=.62; nz.inputs['Distortion'].default_value=.12; l.new(mp.outputs[0],nz.inputs['Vector'])
rp=n.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position=.36; rp.color_ramp.elements[0].color=(.012,.013,.036,1); rp.color_ramp.elements[1].position=.72; rp.color_ramp.elements[1].color=(.125,.118,.275,1); l.new(nz.outputs[0],rp.inputs[0])
dt=n.new('ShaderNodeVectorMath'); dt.operation='DISTANCE'; l.new(tc.outputs['Generated'],dt.inputs[0]); dt.inputs[1].default_value=Vector((.105,1,.325)).normalized(); gl=n.new('ShaderNodeMapRange'); gl.inputs[1].default_value=.62; gl.inputs[2].default_value=0; gl.inputs[3].default_value=.0; gl.inputs[4].default_value=1; l.new(dt.outputs['Value'],gl.inputs[0])
pw=n.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=2.6; l.new(gl.outputs[0],pw.inputs[0]); mu=n.new('ShaderNodeMath'); mu.operation='MULTIPLY'; l.new(pw.outputs[0],mu.inputs[0]); l.new(nz.outputs[0],mu.inputs[1])
hz=n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Generated'],hz.inputs[0]); hr=n.new('ShaderNodeMapRange'); hr.inputs[1].default_value=.16; hr.inputs[2].default_value=-.02; hr.inputs[3].default_value=0; hr.inputs[4].default_value=1; l.new(hz.outputs[2],hr.inputs[0])
def addc(a,fac,col):
    x=n.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='ADD'; x.clamp_factor=False; l.new(fac,x.inputs[0]); l.new(a,x.inputs[6]); x.inputs[7].default_value=(*col,1); return x.outputs[2]
SK=n.new('ShaderNodeMix'); SK.data_type='FLOAT'; SK.inputs[0].default_value=.12; SK.inputs[2].default_value=0; l.new(mu.outputs[0],SK.inputs[3]); c_=addc(rp.outputs[0],SK.outputs[0],(1.9,1.9,3.5)); c_=addc(c_,hr.outputs[0],(.27,.17,.27)); l.new(c_,bg.inputs[0]); bg.inputs[1].default_value=.72
# ---------- ground: a wet road that splits the fields
def noisebump(m,sc,st,dist=.02,rough=None):
    N,L,b=nt(m); t=N.new('ShaderNodeTexCoord'); z=N.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=sc; z.inputs['Detail'].default_value=6; L.new(t.outputs['Object'],z.inputs['Vector']); q=N.new('ShaderNodeBump'); q.inputs['Strength'].default_value=st; q.inputs['Distance'].default_value=dist; L.new(z.outputs[0],q.inputs['Height']); L.new(q.outputs[0],b.inputs['Normal'])
    if rough:
        z2=N.new('ShaderNodeTexNoise'); z2.inputs['Scale'].default_value=rough[2]; L.new(t.outputs['Object'],z2.inputs['Vector']); r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.42; r.color_ramp.elements[0].color=(rough[0],)*3+(1,); r.color_ramp.elements[1].position=.60; r.color_ramp.elements[1].color=(rough[1],)*3+(1,); L.new(z2.outputs[0],r.inputs[0]); L.new(r.outputs[0],b.inputs['Roughness'])
    return m
def photo(m,name,size,dark=1.,tint=(1,1,1),bump=.4,dist=.01,rough=None,box_=0.,var=0):
    "a real photographed surface (CC0), laid on by position; dark = how much the rain darkens it"
    N,L,b=nt(m); t=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/size,)*3 if not isinstance(size,tuple) else size; L.new(t.outputs['Object'],mp.inputs[0]); out=[]
    for k in('col','h'):
        i=N.new('ShaderNodeTexImage'); i.image=D.images.load(f'{HERE}/storm_tex/{name}_{k}.jpg'); i.image.colorspace_settings.name='sRGB' if k=='col' else 'Non-Color'; L.new(mp.outputs[0],i.inputs[0]); out.append(i)
        if box_: i.projection='BOX'; i.projection_blend=box_
    x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; L.new(out[0].outputs[0],x.inputs[6]); x.inputs[7].default_value=(*[dark*q for q in tint],1); L.new(x.outputs[2],b.inputs['Base Color'])
    q=N.new('ShaderNodeBump'); q.inputs['Strength'].default_value=bump; q.inputs['Distance'].default_value=dist; L.new(out[1].outputs[0],q.inputs['Height']); L.new(q.outputs[0],b.inputs['Normal']); return N,L,b,t,out[1],q
ROAD=mat('road',(.03,.03,.03),.3); N,L,b,t,hh,q=photo(ROAD,'asphalt_02',1.7,.30,(.92,.97,1.08),.75,.012)
z2=N.new('ShaderNodeTexNoise'); z2.inputs['Scale'].default_value=.75; z2.inputs['Detail'].default_value=3; L.new(t.outputs['Object'],z2.inputs['Vector']); mm=N.new('ShaderNodeMath'); mm.operation='MULTIPLY_ADD'; L.new(hh.outputs[0],mm.inputs[0]); mm.inputs[1].default_value=-.22; L.new(z2.outputs[0],mm.inputs[2])       # water stands where the stones are low
pu=N.new('ShaderNodeMapRange'); pu.interpolation_type='SMOOTHSTEP'; pu.inputs[1].default_value=.33; pu.inputs[2].default_value=.43; pu.inputs[3].default_value=0; pu.inputs[4].default_value=1; L.new(mm.outputs[0],pu.inputs[0])
rr=N.new('ShaderNodeMapRange'); rr.inputs[3].default_value=.30; rr.inputs[4].default_value=.035; L.new(pu.outputs[0],rr.inputs[0]); L.new(rr.outputs[0],b.inputs['Roughness'])
vo=N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=5.5; L.new(t.outputs['Object'],vo.inputs['Vector']); RIP=N.new('ShaderNodeMath'); RIP.operation='MULTIPLY_ADD'; RIP.inputs[1].default_value=46; RIP.inputs[2].default_value=0; L.new(vo.outputs['Distance'],RIP.inputs[0]); si=N.new('ShaderNodeMath'); si.operation='SINE'; L.new(RIP.outputs[0],si.inputs[0]); fa=N.new('ShaderNodeMapRange'); fa.inputs[1].default_value=.08; fa.inputs[2].default_value=.42; fa.inputs[3].default_value=1; fa.inputs[4].default_value=0; L.new(vo.outputs['Distance'],fa.inputs[0]); ml=N.new('ShaderNodeMath'); ml.operation='MULTIPLY'; L.new(si.outputs[0],ml.inputs[0]); L.new(fa.outputs[0],ml.inputs[1])
qb=N.new('ShaderNodeBump'); qb.inputs['Distance'].default_value=.0016; qb.inputs['Strength'].default_value=.5; L.new(ml.outputs[0],qb.inputs['Height']); mv=N.new('ShaderNodeMix'); mv.data_type='VECTOR'; L.new(pu.outputs[0],mv.inputs[0]); L.new(q.outputs[0],mv.inputs[4]); L.new(qb.outputs[0],mv.inputs[5]); L.new(mv.outputs[1],b.inputs['Normal'])
FIELD=noisebump(mat('field',(.024,.041,.018),.8),2.2,1.,.3)
mesh([(-90,-70,-.03),(90,-70,-.03),(90,120,-.03),(-90,120,-.03)],[(0,1,2,3)],FIELD); mesh([(-1.7,-4,0),(1.7,-4,0),(1.9,6,0),(9,8.0,0),(9,11.2,0),(-9,11.2,0),(-9,8.0,0),(-1.9,6,0)],[(0,1,2,3,4,5,6,7)],ROAD)
LINE=noisebump(mat('line',(.34,.34,.31),.35),40,.3,.004)
for y in(.8,2.9,5.0): mesh([(-.05,y,.004),(.05,y,.004),(.05,y+1.1,.004),(-.05,y+1.1,.004)],[(0,1,2,3)],LINE)
def blades(cnt,area_,h,m,wd=.012):
    v=np.zeros((cnt,3,3)); x=rg.uniform(area_[0],area_[1],cnt); y=rg.uniform(area_[2],area_[3],cnt); a=rg.uniform(0,math.pi,cnt); hh=h*rg.uniform(.5,1.2,cnt)
    v[:,0]=np.c_[x-wd*np.cos(a),y-wd*np.sin(a),0*x-.03]; v[:,1]=np.c_[x+wd*np.cos(a),y+wd*np.sin(a),0*x-.03]; v[:,2]=np.c_[x+h*rg.normal(.33,.35,cnt),y+h*rg.normal(0,.32,cnt),hh]; return mesh(v.reshape(-1,3).tolist(),[(3*i,3*i+1,3*i+2) for i in range(cnt)],m)
GR=mat('gr',(.055,.095,.036),.42)
for a in((-9,-2.1,1,7.8),(2.1,9,1,7.8)): blades(16000,a,.30,GR)
GR2=mat('gr2',(.075,.115,.040),.36); GR3=mat('gr3',(.036,.070,.030),.45); [blades(75000,(-6.2,.2,11.25,15.6),h_,m_,.0055) for h_,m_ in((.085,GR),(.070,GR2),(.10,GR3))]; blades(5000,(-6.2,.2,11.25,15.6),.17,GR2,.005); blades(26000,(-14,14,11.4,20),.12,GR); GF=mat('grf',(.050,.088,.036),.5); blades(9000,(-14,14,16,21),.16,GR); blades(52000,(-40,-6.2,3.5,26),.15,GF,.018); blades(26000,(-46,-14,-8,40),.17,GF,.030)
# ---------- 1 the tree
BARK=mat('bark',(.05,.04,.03),.6); photo(BARK,'bark_brown_02',(1/.9,1/.9,1/1.4),.42,(1,.95,.9),1.,.05,box_=.3); LEAF=mat('leaf',(.030,.062,.022),.38); T=empty((-4.3,14.2,0))
tube([(0,0,-.1),(.05,0,1.2),(-.05,0,2.4),(.05,.0,3.7),(.0,.0,5.2)],.30,BARK,T,[1.5,1.,.85,.6,.25])
for a,h,L_ in((.3,2.2,1.9),(2.6,2.4,2.0),(3.6,2.9,1.6),(5.4,2.7,1.7),(1.4,3.3,1.5)): tube([(0,0,h),(math.cos(a)*L_*.5,math.sin(a)*L_*.5,h+.7),(math.cos(a)*L_,math.sin(a)*L_,h+1.5)],.13,BARK,T,[1,.7,.3])
CL=[]; _r=np.random.default_rng(8)
for a_,h_,L_ in((.3,2.2,1.9),(2.6,2.4,2.0),(3.6,2.9,1.6),(5.4,2.7,1.7),(1.4,3.3,1.5),(0,3.8,.2)):
    e_=np.array((math.cos(a_)*L_,math.sin(a_)*L_,h_+1.5))
    for k_ in range(7): CL.append((tuple(e_*np.array((1.1,1.,1.))+_r.normal(0,1,3)*np.array((.62,.5,.62))+np.array((0,0,.35))),_r.uniform(.38,.85)))
for k_ in range(14): q_=_r.uniform(-1,1,3); CL.append(((q_[0]*2.0,q_[1]*1.2,5.2+q_[2]*1.05),_r.uniform(.4,.8)))
cnt=62000; k=rg.integers(0,len(CL),cnt); d=rg.normal(size=(cnt,3)); d/=np.linalg.norm(d,axis=1)[:,None]; R_=np.array([c[1] for c in CL])[k]*rg.uniform(.15,1.25,cnt)**.7; ctr=np.array([c[0] for c in CL])[k]+d*R_[:,None]*np.array([1.05,1,.82]); a1=rg.normal(size=(cnt,3)); a1/=np.linalg.norm(a1,axis=1)[:,None]; a2=np.cross(a1,d); s_=rg.uniform(.035,.075,cnt)[:,None]
v=np.stack([ctr-a1*s_,ctr+a2*s_*.5,ctr+a1*s_,ctr-a2*s_*.5],1).reshape(-1,3); mesh(v.tolist(),[(4*i,4*i+1,4*i+2,4*i+3) for i in range(cnt)],LEAF,T)
# ---------- 2 the bus shelter: a roof, a back wall, a bench, one warm lamp
G=empty((-.15,13.4,0)); MET=mat('met',(.10,.16,.20),.35,.6); PANE=mat('pane',(.30,.36,.38),.16,coat=.6); nt(PANE)[2].inputs['Alpha'].default_value=.55; WOOD=mat('wood',(.3,.15,.07),.4); photo(WOOD,'weathered_brown_planks',.8,.8,box_=.2); BULB=mat('bulb',(1.,.66,.30),.5,em=11)
[box((x,.60,1.25),(.035,.06,1.9),MET,0,par=G) for x in(-.45,.45)]; box((-.88,.585,1.35),(.56,.01,.80),mat('poster',(.42,.40,.34),.5),0,par=G)
for k_ in range(9): box((-.88,.578,1.66-.07*k_),(.42-.05*(k_%3),.004,.014),mat('ink',(.10,.11,.13),.6),0,par=G)
box((0,-.1,2.42),(2.9,1.7,.10),MET,.03,(math.radians(4),0,0),G); box((0,.62,1.25),(2.6,.04,1.9),PANE,.01,par=G)
for x in(-1.33,1.33):
    for y in(-.75,.62): box((x,y,1.2),(.08,.08,2.4),MET,.01,par=G)
box((0,.30,.48),(2.0,.36,.07),WOOD,.02,par=G); [box((x,.30,.24),(.06,.30,.46),MET,.01,par=G) for x in(-.8,.8)]; box((0,-.1,2.33),(1.5,.09,.05),BULB,.01,par=G); SL=area((0,-.1,2.28),(0,0,0),1.2,60,(1.,.70,.40),G)
box((1.75,-.8,1.3),(.05,.05,2.6),MET,.005,par=G); box((1.75,-.83,2.45),(.42,.04,.42),mat('bus',(.05,.22,.60),.4,coat=.5),.03,par=G); text('BUS',(1.75,-.86,2.45),.16,mat('bw',(1,1,1),.5,em=1.2),G)
# ---------- 3 the car
CR=empty((2.72,10.7,0)); CR.rotation_euler=(0,0,math.radians(24)); import storm_car; PT=storm_car.build(sys.modules[__name__],CR)
# ---------- the bolt, far behind the tree
BOLT=mat('bolt',(.93,.95,1.),.5,em=60)
def frac(a,b,rough,n):
    ps=[np.array(a,float),np.array(b,float)]
    for k in range(n):
        q=[ps[0]]
        for u,v_ in zip(ps,ps[1:]): L_=np.linalg.norm(v_-u); q+=[(u+v_)/2+np.r_[rg.normal(0,rough*L_),0,rg.normal(0,rough*.35*L_)],v_]
        ps=q
    return ps
def bolt(a,b,r,dep=0):
    ps=frac(a,b,.13,6 if dep==0 else 5-dep); c=D.curves.new('b','CURVE'); c.dimensions='3D'; c.bevel_depth=r; sp=c.splines.new('POLY'); sp.points.add(len(ps)-1)
    for i,(p,q) in enumerate(zip(sp.points,ps)): p.co=(*q,1); p.radius=min(1,.15+i/9)*(1-.25*i/len(ps)) if dep==0 else 1-.85*i/len(ps)
    c.materials.append(BOLT); lnk(D.objects.new('b',c))
    if dep<2:
        for i in rg.choice(range(len(ps)//6,int(len(ps)*.8)),(5,2)[dep],replace=False): bolt(ps[i],ps[i]+np.r_[rg.choice((-1,1))*rg.uniform(2,6),0,-rg.uniform(2.5,7)]*(1 if dep==0 else .4),r*.42,dep+1)
rg=np.random.default_rng(21); bolt((6.2,62,21.2),(8.6,62,0),.030)
# far fields: hedges and trees against the sky, paler with distance
for yy,hh_,col in((95,3.2,(.030,.036,.052)),(55,2.0,(.015,.019,.026))):
    xs=np.linspace(-90,90,900); zz=hh_*(.35+.5*np.abs(np.interp(xs,np.linspace(-90,90,80),rg.random(80)))+.25*np.interp(xs,np.linspace(-90,90,420),rg.random(420))); mesh([(a_,yy,-.1) for a_ in xs]+[(a_,yy,q) for a_,q in zip(xs,zz)],[(i,i+1,901+i,900+i) for i in range(899)],mat('far',(0,0,0),1.,em=1.,ec=col))
# the same hedge all the way round, for every view that isn't the first one
HZ=(.092,.088,.135)
def hazed(m,d=70.):
    "the rain between you and the far ground: the farther, the more it takes the colour of the air"
    n=m.node_tree; N,L=n.nodes,n.links; o=next(q for q in N if q.type=='OUTPUT_MATERIAL'); old=o.inputs[0].links[0].from_socket; c=N.new('ShaderNodeCameraData'); a=N.new('ShaderNodeMath'); a.operation='DIVIDE'; a.inputs[1].default_value=-d; e=N.new('ShaderNodeMath'); e.operation='EXPONENT'; b=N.new('ShaderNodeMath'); b.operation='SUBTRACT'; b.inputs[0].default_value=1.
    em=N.new('ShaderNodeEmission'); em.inputs[0].default_value=(*HZ,1); mx=N.new('ShaderNodeMixShader'); L.new(c.outputs['View Distance'],a.inputs[0]); L.new(a.outputs[0],e.inputs[0]); L.new(e.outputs[0],b.inputs[1]); L.new(b.outputs[0],mx.inputs[0]); L.new(old,mx.inputs[1]); L.new(em.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],o.inputs[0])
def woods(R_,hh,col,seed,n_):
    "one soft layer of round tree crowns, standing in the mist"
    g=np.random.default_rng(seed); A=np.linspace(math.radians(32),math.radians(-212),5200); z=np.full(len(A),.30*hh)
    for a_ in np.linspace(A[-1],A[0],n_)+g.normal(0,.012,n_): h_=hh*g.uniform(.55,1.); w_=h_*g.uniform(.34,.60)/R_; u=(A-a_)/w_; z=np.maximum(z,h_*np.clip(1-np.abs(u)**2.3,0,1)**.5*(abs(u)<1))
    z*=1+.05*np.interp(A,np.linspace(A[-1],A[0],2600),g.normal(0,1,2600))+.04*np.interp(A,np.linspace(A[-1],A[0],900),g.normal(0,1,900))
    m=mat('wood',(0,0,0),1.,em=1.,ec=col); T=m.node_tree; N,L=T.nodes,T.links; ge=N.new('ShaderNodeNewGeometry'); sp=N.new('ShaderNodeSeparateXYZ'); mr=N.new('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; mr.inputs[1].default_value=-.2; mr.inputs[2].default_value=hh*.8; mc=N.new('ShaderNodeMix'); mc.data_type='RGBA'; mc.inputs[6].default_value=(*(np.array(HZ)*.62+np.array(col)*.38),1); mc.inputs[7].default_value=(*col,1)
    L.new(ge.outputs['Position'],sp.inputs[0]); L.new(sp.outputs[2],mr.inputs[0]); L.new(mr.outputs[0],mc.inputs[0]); L.new(mc.outputs[2],N['Principled BSDF'].inputs['Emission Color'])
    mesh([(R_*math.cos(q),12+R_*math.sin(q),-.1) for q in A]+[(R_*math.cos(q),12+R_*math.sin(q),w_) for q,w_ in zip(A,z)],[(i,i+1,5201+i,5200+i) for i in range(5199)],m)
blades(30000,(.2,1.75,11.25,15.6),.085,GR,.0055); blades(24000,(.2,1.75,11.25,15.6),.075,GR2,.0055); hazed(FIELD); hazed(GF); woods(82,8.5,(.105,.095,.150),5,210); woods(60,6.0,(.058,.060,.090),6,190); woods(42,3.6,(.026,.034,.042),7,170)
# ---------- your bicycle
BK=empty((0,0,0)); STL=noisebump(mat('stl',(.62,.64,.67),.20,1),300,.05,.0006); GRIP=mat('grip',(.32,.13,.055),.55,coat=.3); FR=mat('fr',(.02,.20,.22),.3,coat=.8)
tube([(-.33,-.24,1.00),(-.30,-.10,1.03),(-.20,.03,1.06),(0,.06,1.06),(.20,.03,1.06),(.30,-.10,1.03),(.33,-.24,1.00)],.0125,STL,BK)
for s in(-1,1): tube([(s*.312,-.14,1.021),(s*.322,-.19,1.012),(s*.331,-.255,.998)],.020,GRIP,BK); tube([(s*.27,-.02,1.035),(s*.315,-.10,.985),(s*.335,-.22,.955)],.006,STL,BK)
box((0,.05,1.03),(.05,.09,.05),STL,.015,par=BK); tube([(0,.05,1.02),(0,.10,.70),(0,.17,.3)],.022,FR,BK)
bpy.ops.mesh.primitive_uv_sphere_add(radius=.032,segments=32,ring_count=16); o=bpy.context.object; o.location=(-.155,.02,1.085); o.scale=(1,1,.75); o.parent=BK; o.data.materials.append(mat('bell',(.62,.64,.66),.16,1)); [setattr(p,'use_smooth',True) for p in o.data.polygons]
WK=[noisebump(mat('wk',c_w,.42,coat=.25),160,.35,.0012) for c_w in((.105,.058,.026),(.080,.043,.019),(.135,.078,.036))]; BA=empty((0,.27,.80),BK)       # the basket, woven
sq=lambda a,g,o=0.:((.155*g+o)*math.copysign(abs(math.cos(a))**.75,math.cos(a)),(.115*g+o)*math.copysign(abs(math.sin(a))**.75,math.sin(a)))
NS=44
for j in range(37):
    z=.004+j*.0056; g=1+.10*z/.21; tube([(*sq(a,g,.0034*math.cos(a*NS/2+j*math.pi)),z+rg.normal(0,.0006)) for a in np.linspace(0,2*math.pi,NS*4+1)],.0029*rg.uniform(.86,1.1),WK[rg.integers(3)],BA)
for a in np.linspace(0,2*math.pi,NS+1)[:-1]: tube([(*sq(a+math.pi/NS*0,1.),0),(*sq(a,1.10),.214)],.0030,WK[rg.integers(3)],BA)
for k in range(3): tube([(*sq(a,1.105,.0062*math.cos(a*17+k*2.094)),.216+.0062*math.sin(a*17+k*2.094)) for a in np.linspace(0,2*math.pi,321)],.0050,WK[k],BA)
import pup; DOG=pup.build(sys.modules[__name__],BK,(0,.255,1.075))
# ---------- rain
rg=np.random.default_rng(5); RAIN=mat('rain',(.80,.85,1.),.2,em=.55); vs=[];fs=[]
for i in range(1500):
    y=rg.uniform(.5,11)**1.0; x=rg.uniform(-1,1)*(.6+y*.62); z=1.5+rg.uniform(-1,1)*(.7+y*.95); ln=rg.uniform(.12,.30)*(.5+y*.12); wd=.0007+.00055*y; q=len(vs); vs+=[(x-wd,y,z),(x+wd,y,z),(x+wd-ln*.13,y,z-ln),(x-wd-ln*.13,y,z-ln)]; fs.append((q,q+1,q+2,q+3))
rn=mesh([v for v in vs],fs,RAIN); RV=np.array(vs).reshape(-1,4,3); rn.visible_shadow=False; rn.hide_render=True      # the rain is drawn in storm_post.py, lit by what is behind it
N_,L_,b_=nt(RAIN); b_.inputs['Alpha'].default_value=.34
# ---------- numbers and light
NUM=mat('num',(1.,.60,.06),.5,em=6.)
for t,p in(('1',(-3.7,12.2,3.55)),('2',(-.15,12.2,3.55)),('3',(3.55,12.2,3.55))): text(t,p,1.15,NUM).hide_render=True      # drawn in storm_post.py
FT2=area((3.5,16,7.5),(-4.3,14.2,4.5),3,1100,(.80,.84,1.)); FT2.visible_glossy=False; FC=area((.4,7.2,2.6),(2.7,10.7,.6),1.2,95,(.84,.88,1.)); FC.visible_glossy=False; FL=area((-9,30,17),(-2,8,1),9,9000,(.80,.84,1.)); FL.visible_glossy=False; area((-1.4,-.9,2.3),(0,.2,1.05),.6,58,(1.,.87,.72),BK); area((-.42,-1.05,2.25),(0,.2,1.08),.30,5,(.92,.95,1.),BK); area((1.3,1.6,1.9),(0,.25,1.05),.5,56,(.74,.80,1.),BK); area((2.2,-1.2,3.),(0,3,0),2.,16,(.56,.66,.95))
c=D.cameras.new('c'); CAM=lnk(D.objects.new('c',c)); S.camera=CAM; c.sensor_fit='VERTICAL'; c.sensor_height=36; c.lens=23; c.clip_start=.02; CAM.location=(0,-.47,1.50); CAM.rotation_euler=(Vector((0,3.2,1.02))-CAM.location).to_track_quat('-Z','Y').to_euler(); c.dof.use_dof=True; c.dof.focus_distance=.80; c.dof.aperture_fstop=9

WAT=mat('wat',(1,1,1),.0); nt(WAT)[2].inputs['Transmission Weight'].default_value=1; nt(WAT)[2].inputs['IOR'].default_value=1.33
def beads(P_,N_v,R_,par):
    "standing drops: flattened balls on a surface"
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1); o0=bpy.context.object; bv=np.array([v.co for v in o0.data.vertices]); bf=np.array([p.vertices[:] for p in o0.data.polygons]); D.objects.remove(o0); V=[];F=[]
    for i,(p,nn,r) in enumerate(zip(P_,N_v,R_)): nn=nn/np.linalg.norm(nn); q=bv*r; q=q-np.outer(q@nn,nn)*.45; V.append(p+q); F.append(bf+i*len(bv))
    o=mesh(np.concatenate(V).tolist(),np.concatenate(F).tolist(),WAT,par); [setattr(p,'use_smooth',True) for p in o.data.polygons]; o.visible_shadow=False; return o
_t=rg.uniform(0,1,260); _w=np.array([(-.33,-.24,1.00),(-.30,-.10,1.03),(-.20,.03,1.06),(0,.06,1.06),(.20,.03,1.06),(.30,-.10,1.03),(.33,-.24,1.00)]); _i=np.clip((_t*6).astype(int),0,5); _f=(_t*6-_i)[:,None]
_dg=bpy.context.evaluated_depsgraph_get(); _bar=[o for o in BK.children if o.type=='CURVE' and o.data.materials[0]==STL][0].evaluated_get(_dg).to_mesh(); _v=np.array([v.co for v in _bar.vertices]); _n=np.array([v.normal for v in _bar.vertices]); _k=np.where(_n[:,2]>.15)[0]; _k=_k[rg.integers(0,len(_k),230)]; beads(_v[_k],_n[_k],.0006+.0018*rg.random(230)**2.5,BK)
_d=rg.normal(size=(70,3)); _d[:,2]=abs(_d[:,2]); _d/=np.linalg.norm(_d,axis=1)[:,None]; beads(np.array((-.155,.02,1.085))+_d*np.array((.032,.032,.024)),_d,.0006+.0014*rg.random(70)**2,BK)
def drops_on(o,cnt,r0,r1,lift,up=-.2,eyes=()):
    me=o.data; me.calc_loop_triangles(); V=np.array([v.co for v in me.vertices]); T_=np.array([t.vertices for t in me.loop_triangles]); A,B1,C1=V[T_[:,0]],V[T_[:,1]],V[T_[:,2]]; cr=np.cross(B1-A,C1-A); ar=np.linalg.norm(cr,axis=1); nn=cr/ar[:,None]; w=ar*(nn[:,2]>up); k=rg.choice(len(T_),cnt,p=w/w.sum()); P_=(A+B1+C1)[k]/3+nn[k]*lift
    keep=np.all([np.linalg.norm(P_-np.array(e),axis=1)>2.6 for e in eyes],0) if eyes else np.ones(cnt,bool); return beads(P_[keep],nn[k][keep],(r0+(r1-r0)*rg.random(cnt)**3)[keep],o)
_h=[o for o in DOG.head.children if o.type=='MESH' and o.data.materials[0].name.startswith('fur') and len(o.children)][0]
for _s,_e in DOG.ears: drops_on(_e.children[0],60,.05,.15,.6,-.6)
# ---------- moments
IN=empty((2.45,10.85,0)); _d=Vector((-5.85,2.15,0)); IN.rotation_euler=(0,0,math.atan2(_d.y,_d.x)-math.pi/2)
PNT=mat('pntin',(.22,.022,.020),.3,coat=1.); SEAT=mat('seat',(.13,.075,.04),.42); photo(SEAT,'fabric_leather_02',.55,.42,(.80,.74,.72),.8,.004,box_=.25); LIN=mat('lin',(.03,.032,.04),.7)
def PR(c,h,r):
    "a plate standing in xz with round corners"
    c=np.array(c,float)
    def f(p): q=p-c; a=np.abs(q[:,[0,2]])-(np.array((h[0],h[2]))-r); d=np.linalg.norm(np.maximum(a,0),axis=1)+np.minimum(a.max(1),0)-r; return np.maximum(d,np.abs(q[:,1])-h[1])
    return f
sdf.sculpt('fr',sdf.sub(.02,PR((0,0,.95),(1.6,.09,1.3),.03),PR((0,0,.93),(.50,.4,.60),.16)),(-1.65,-.12,-.4),(1.65,.12,2.3),.022,LIN,IN)
sdf.sculpt('fr2',sdf.sub(.01,PR((0,.10,.93),(.56,.03,.66),.18),PR((0,.1,.93),(.505,.4,.605),.16)),(-.6,.05,.2),(.6,.15,1.65),.014,PNT,IN)
SEO=sdf.sculpt('se',sdf.sub(.012,U(.06,B((0,-.42,.32),(.64,.36,.15),.09),B((0,-.42,.455),(.55,.31,.030),.030)),*[C((x_,-.80,.500),(x_,-.02,.500),.007,.007) for x_ in(-.42,-.21,0.,.21,.42)],C((-.60,-.13,.497),(.60,-.13,.497),.007,.007)),(-.7,-.85,.1),(.7,0,.6),.012,SEAT,IN)
SEV=np.array([v.co for v in SEO.data.vertices]); SEN=np.array([v.normal for v in SEO.data.vertices])
DOOR=empty((.53,.12,0),IN); sdf.sculpt('do',sdf.sub(.02,PR((-.53,0,.93),(.525,.035,.63),.17),PR((-.53,0,1.24),(.42,.3,.24),.09)),(-1.1,-.06,.25),(.02,.06,1.62),.016,PNT,DOOR); PN2=mat('wg',(.02,.025,.03),.03); nt(PN2)[2].inputs['Alpha'].default_value=.10; nt(PN2)[2].inputs['Specular IOR Level'].default_value=.06; box((-.53,0,1.24),(.86,.008,.50),PN2,0,par=DOOR); TR=noisebump(mat('trim',(.045,.046,.052),.62),240,.35,.0012); CLO=noisebump(mat('cloth',(.085,.080,.078),.85),420,.6,.001); CHI=mat('chi',(.62,.63,.65),.18,1); RUB2=mat('rub2',(.012,.012,.013),.5)
sdf.sculpt('card',sdf.U(.03,PR((-.53,-.042,.655),(.485,.022,.330),.13),sdf.rbox((-.60,-.085,.735),(.30,.055,.030),.028)),(-1.06,-.17,.28),(0,.0,1.02),.011,TR,DOOR)
sdf.sculpt('clo',PR((-.53,-.062,.875),(.41,.010,.070),.045),(-1.0,-.09,.77),(-.08,-.03,.98),.010,CLO,DOOR); sdf.sculpt('clo2',PR((-.60,-.062,.55),(.32,.010,.115),.06),(-1.0,-.09,.40),(-.2,-.03,.70),.010,CLO,DOOR)
sdf.sculpt('rubr',sdf.sub(.004,PR((-.53,-.036,1.24),(.452,.016,.268),.105),PR((-.53,-.036,1.24),(.418,.05,.236),.085)),(-1.02,-.06,.94),(-.04,-.01,1.54),.009,RUB2,DOOR)
box((-.22,-.075,.880),(.135,.012,.062),RUB2,.02,par=DOOR); tube([(-.170,-.080,.880),(-.215,-.100,.884),(-.275,-.098,.880)],.0085,CHI,DOOR,[1.2,1.,.9])       # the handle, in its dish
bpy.ops.mesh.primitive_cylinder_add(radius=.030,depth=.022,location=(-.80,-.075,.555),rotation=(math.pi/2,0,0)); o=bpy.context.object; o.parent=DOOR; o.data.materials.append(CHI); tube([(-.80,-.092,.555),(-.835,-.105,.62),(-.850,-.108,.655)],.0075,CHI,DOOR); bpy.ops.mesh.primitive_uv_sphere_add(radius=.017,location=(-.850,-.125,.660)); o=bpy.context.object; o.parent=DOOR; o.data.materials.append(RUB2)     # the window winder
for q_ in((-.94,.36,-.12,.36),): tube([(q_[0],-.066,.405),((q_[0]+q_[2])/2,-.068,.392),(q_[2],-.066,.405)],.0022,CHI,DOOR)
box((-.96,-.045,1.0),(.010,.010,.05),RUB2,.004,par=DOOR)
LI=area((0,-.8,1.55),(0,.3,.6),.5,30,(1.,.84,.64),IN); LO=area((.9,.7,2.3),(0,2.6,.2),1.2,95,(.80,.84,1.),IN)
LI.visible_glossy=LO.visible_glossy=False
LE=area((-.22,-.98,1.42),(0,-.3,.6),.13,2.2,(1.,.93,.82),IN); LE.visible_transmission=False; nt(PNT)[2].inputs['Metallic'].default_value=.35
INS=[o for o in IN.children_recursive]; BIKE=[o for o in BK.children_recursive if o not in DOG.all]; CARO=[o for o in CR.children_recursive]; NUMS=[o for o in D.objects if o.type=='FONT' and o.data.materials and o.data.materials[0]==NUM]
BG0,FL0=.72,FL.data.energy; BO=nt(BOLT)[2].inputs['Emission Strength']
BOS=[o for o in D.objects if o.type=='CURVE' and o.data.materials and o.data.materials[0]==BOLT]; SHEL=list(G.children_recursive)
def strike(v):
    BO.default_value=60*v; SK.inputs[0].default_value=.12+.55*v
    for o in BOS: o.hide_render=v<.12
def flash(t,ts):
    "a strike flickers: up in one frame, two weaker ones after it"
    v=0
    for a in ts:
        u=t-a
        if u>=0: v+=math.exp(-u*9)+.7*math.exp(-abs(u-.13)*30)+.4*math.exp(-abs(u-.24)*30)
    return min(1.6,v)
def rainfall(t,dry=False):
    z=RV.copy(); y=z[:,:1,1]; h=1.4+1.9*y; dz=(t*9.)%1e3; base=1.5-.7-y*.95; q=(z[:,:1,2]-base-dz)%h; z[:,:,2]+=q+base-z[:,:1,2]; 
    if dry: Mi=np.array(IN.matrix_world.inverted()); l=z[:,0]@Mi[:3,:3].T+Mi[:3,3]; z[l[:,1]<.45]=(0,0,-50)
    rn.data.vertices.foreach_set('co',z.reshape(-1)); rn.data.update()
def look(t):
    "she looks back at you, jumps at the bolt, checks the tree and the car, and asks you"
    f=flash(t,[.62]); bg.inputs[1].default_value=.80+.12*f; FL.data.energy=FL0*(.55+1.6*f); strike(f)
    show(ins=0); DOG.sit(t,DOG.act_look); CAM.location=(0+.006*math.sin(t*1.3),-.47,1.50+.004*math.sin(t*2.1)); 
def leap(t):
    f=flash(t,[3.92]); bg.inputs[1].default_value=1.05+3.2*f; FL.data.energy=FL0*(4.0+5.*f); strike(0); near(HIT,f); ember(6.1+t if t<3.92 else t-3.92); lamp(0)
    show(car=0,bike=0)
    M=IN.matrix_world; a=78-78*smooth(t,3.62,3.85); DOOR.rotation_euler=(0,0,math.radians(-a)); LO.hide_render=False
    DOG.run(t,IN); press(t); water(t); k=smooth(t,3.35,3.8); w=smooth(t,2.1,3.65); c.lens=146-120*w+3*k; shake=.03*math.exp(-9*max(0,t-3.85))*math.sin((t-3.85)*50) if t>3.85 else 0
    F_=1-smooth(t,1.55,3.30); p0=(-.42*F_,-1.02-.03*k+1.85*F_,1.0-.10*F_+.02*k+shake); p=M@Vector(p0); qy=4.2-2.6*w-2.0*k; w2=smooth(t,2.75,3.45); dy_=DOG.y-p0[1]; ax=((DOG.x-p0[0])/dy_+.026*(1-smooth(t,1.7,2.5)))*(1-w2); tz=p0[2]+(qy-p0[1])*(-(p0[2]-.46)/dy_+(.05-.17*math.exp(-((t-2.2)/.30)**2))*18/c.lens); q=M@Vector((p0[0]*(1-w2)*1.+ax*(qy-p0[1])+.02*k,qy,(.42+.30*w+.03*k)*w2+tz*(1-w2))); CAM.location=p; CAM.rotation_euler=(q-p).to_track_quat('-Z','Y').to_euler(); c.dof.focus_distance=max(.5,(M@Vector((0,DOG.y,.5))-p).length); c.dof.aperture_fstop=5-1.2*smooth(t,3.9,4.4)
smooth=lambda x,a,b: (lambda v:v*v*(3-2*v))(max(0,min(1,(x-a)/(b-a))))
HOME=IN.matrix_world.copy() if 0 else None
def show(car=1,bike=1,ins=1,shel=1):
    for L_,v in((CARO,car),(BIKE,bike),(INS,ins),(SHEL,shel)):
        for o in L_: o.hide_render=not v
def nearbolt(a,b,r,ln=1.,keep=None):
    "a strike close by: one thick channel, thin arms"
    n0=set(D.objects); q=RG2; ps=frac2(a,b,.10,6); L_=[(ps,r)]
    for i in q.choice(range(8,len(ps)-6),5,replace=False): L_.append((frac2(ps[i],ps[i]+ln*np.r_[q.normal(0,1.2),q.normal(0,.5),-q.uniform(.8,2.2)],.13,4),r*.38))
    if keep: L_=[([keep(p) for p in ps],r_) for ps,r_ in L_]
    for ps,r_ in L_:
        cc=D.curves.new('nb','CURVE'); cc.dimensions='3D'; cc.bevel_depth=r_; sp=cc.splines.new('POLY'); sp.points.add(len(ps)-1)
        for i,(p,v) in enumerate(zip(sp.points,ps)): p.co=(*v,1); p.radius=1 if r_==r else 1-.8*i/len(ps)
        cc.materials.append(BOLT); lnk(D.objects.new('nb',cc))
    return [o for o in D.objects if o not in n0]
RG2=np.random.default_rng(4)
def frac2(a,b,rough,n):
    ps=[np.array(a,float),np.array(b,float)]
    for k in range(n):
        q=[ps[0]]
        for u,v_ in zip(ps,ps[1:]): L_=np.linalg.norm(v_-u); q+=[(u+v_)/2+RG2.normal(0,rough*L_,3)*np.array((1,1,.3)),v_]
        ps=q
    return ps
_q=lambda z:(-4.3+.41*(np.interp(z,[0,1.2,2.4],[.44,.29,.25])+.05),14.2-.91*(np.interp(z,[0,1.2,2.4],[.44,.29,.25])+.05),z); HIT=nearbolt((-3.6,13.7,12),_q(2.7),.030)+nearbolt(_q(2.7),_q(.05),.018,.4); _P=(-1.50,12.60); SIDE=nearbolt((-2.2,12.9,13),(*_P,2.5),.028)+nearbolt((*_P,2.5),(*_P,.02),.017,.35)+nearbolt((-1.45,12.62,2.36),(-.30,13.28,2.30),.011,.18)+nearbolt((_P[0],_P[1],.16),(-1.0,13.62,.50),.011,.07)
ARC=[]
def outside(p):
    'on the skin of the car, never inside'
    v=IN.matrix_world.inverted()@Vector(p); v.y=max(.26,v.y); v.z=max(1.02,v.z); return np.array(IN.matrix_world@v)
bpy.context.view_layer.update()
for a_ in(((-.40,.30,1.72),(-.34,.32,1.25),(-.30,.30,.85)),((.36,.30,1.72),(.33,.32,1.3),(.36,.30,.85)),((-.48,.30,1.50),(.05,.33,1.45),(.50,.30,1.42))):
    n0=set(D.objects); q=[IN.matrix_world@Vector(v) for v in a_]; nearbolt(q[0],q[1],.003,.18,outside); nearbolt(q[1],q[2],.003,.18,outside); ARC+=[o for o in D.objects if o not in n0]
NEAR=HIT+SIDE+ARC
def near(which,f):
    for o in NEAR: o.hide_render=not(o in which and f>.15)
    BO.default_value=60*max(f,.2)
near([],0)
def ride(x,y,a):
    "you on the bicycle: where it stands and where it points"
    BK.location=(x,y,0); BK.rotation_euler=(0,0,math.radians(a)); bpy.context.view_layer.update(); return BK.matrix_world.copy()
def eye(M,t,to=(0,3.2,1.02),lens=23):
    CAM.location=M@Vector((.006*math.sin(t*1.3),-.47,1.50+.004*math.sin(t*2.1))); CAM.rotation_euler=((M@Vector(to))-CAM.location).to_track_quat('-Z','Y').to_euler(); c.lens=lens
BE=(-1.9,8.9,22.); lerp=lambda a,b,k:tuple(p+(q-p)*k for p,q in zip(a,b))
DL=area((-2.4,11.2,2.6),(-3.2,12.9,.2),.9,60,(.86,.90,1.)); DL.visible_glossy=False       # keeps the dog readable at the tree
def home(): return IN.matrix_world@Vector((0,5.3,-.035))
def tree(t):
    "you make for the tree. It's hit before you get there. The dog jumps out in fright, you swing round to the roof: you haven't seen it"
    show(ins=0); T_=1.0; f=flash(t,[T_]); near(HIT,f if t<T_+.42 else 0); strike(0); a=smooth(t,-.7,1.15); b=smooth(t,1.62,2.35); jolt=math.exp(-max(0,t-T_)*7)*math.sin((t-T_)*44) if t>T_ else 0
    pos=lerp(lerp((0,0,0),BE,a),(-.35,11.0,-2.),b); pos=(pos[0]-.25*smooth(t,T_,T_+.5)*(1-b)*0,pos[1]-.30*smooth(t,T_+.05,T_+.5)*(1-b),pos[2]+2.2*jolt)
    H_=home(); LP=1.30; w0=(lerp(lerp((0,0,0),BE,smooth(LP,-.7,1.15)),(-.35,11.0,-2.),0)); A=ride(w0[0],w0[1]-.25,w0[2])@Vector((0,.255,1.075-.265)); M=ride(*pos); dp=smooth(t,2.05,2.25)*(1-smooth(t,2.62,2.85)); eye(M,t,(0,3.2-2.2*dp,1.02+.06*jolt-.10*dp),23+5*a*(1-b)+5*dp)
    bg.inputs[1].default_value=.80+2.4*f; FL.data.energy=FL0*(1.8+4.*f); TLT.data.energy=900*f; ember(t-T_)
    for o,(v,p0) in zip(SPK,SPV): u=t-T_; o.hide_render=not(0<u<.75); o.location=p0+v*max(0,u)+Vector((0,0,-4.9*max(0,u)**2)) ; o.scale=(lambda k_:(k_,k_,k_*4.5))(max(.01,1-u/.75)*.7); o.rotation_euler=(v+Vector((0,0,-9.8*max(0,u)))).to_track_quat('Z','Y').to_euler()
    if t<LP: d=smooth(t,T_,T_+.07); DOG.sit(t,lambda x:(-14+4*math.sin(x*2),-5+15*smooth(x,T_,T_+.08),3,5*smooth(x,T_,T_+.08)*(1-smooth(x,LP-.12,LP)),smooth(x,T_,T_+.06)*(1-smooth(x,LP-.14,LP-.05)),0,.8)); c.dof.focus_distance=2.; c.dof.aperture_fstop=11; return
    G1=lerp(tuple(A),tuple(H_),.5); u=(t-LP)/.32; v=(t-LP-.34)/.24
    if u<1: k=u; p=lerp(tuple(A),(G1[0],G1[1],0),k); DOG.stand(t,(p[0],p[1],A[2]*(1-k)+.75*k*(1-k)),yaw=150,legs=42*math.cos(k*3.1),air=1-k*.6,pit=-18*(1-2*k))
    elif v<1: k=max(0,v); p=lerp((G1[0],G1[1],0),(H_[0],H_[1],0),k); DOG.stand(t,(p[0],p[1],.6*k*(1-k)),yaw=150-60*k,legs=38*math.sin(k*6),air=.8*(1-k),pit=10-20*k)
    else: scared(t)
    c.dof.focus_distance=max(.8,(H_-CAM.location).length); c.dof.aperture_fstop=11
SCAR=mat('scar',(.05,.02,.01),.8,em=0,ec=(1.,.33,.05)); _tr=lambda z,o=0.,e=0.:(-4.3+(.41+o)*(e+np.interp(z,[-.1,1.2,2.4,3.7],[.44,.29,.245,.18])),14.2-.91*(e+np.interp(z,[-.1,1.2,2.4,3.7],[.44,.29,.245,.18])),z); TLT=area((-3.7,12.9,2.2),(-4.2,14,1.6),.5,0,(.9,.93,1.)); TLT.visible_glossy=False
def _crack():
    "a jagged split that follows the bark: thin, wide, thin, with side splits and scorched bark round it"
    g=np.random.default_rng(12); a0=math.atan2(-.91,.41); rad=lambda z:np.interp(z,[-.1,1.2,2.4,3.7],[.44,.29,.245,.18])
    def P(z,a,o): r=rad(z)+o; return (-4.3+r*math.cos(a0+a),14.2+r*math.sin(a0+a),z)
    def strip(pts,wd,off,m):
        v=[]; f=[]
        for k,((z,a),w) in enumerate(zip(pts,wd)): r=rad(z); v+=[P(z,a-w/r,off),P(z,a+w/r,off)]; f+=[(2*k-2,2*k-1,2*k+1,2*k)] if k else []
        mesh(v,f,m)
    z=2.85; a=.05; L=[]
    while z>.04: L.append((z,a)); st=g.uniform(.03,.11); z-=st; a+=g.normal(0,.12)-(a*.12); a=max(-.42,min(.42,a))
    w=np.array([.003+.017*math.sin(math.pi*min(1,k/(len(L)-1)))**.6*g.uniform(.35,1.25) for k in range(len(L))]); CH=mat('char',(.006,.005,.005),.95)
    strip(L,w+.018+.022*g.random(len(L)),.010,CH); strip(L,w,.014,SCAR)
    for k in g.choice(range(3,len(L)-5),9,replace=False):
        z,a=L[k]; sd=g.choice([-1,1]); B=[(z,a)]
        for q in range(g.integers(3,6)): z-=g.uniform(.02,.07); a+=sd*g.uniform(.03,.16); B.append((z,a))
        bw=np.linspace(.008,.0015,len(B)); strip(B,bw+.012,.010,CH); strip(B,bw,.014,SCAR)
_n0=set(D.objects); _crack(); CRK=[o for o in D.objects if o not in _n0]; T_n=SCAR.node_tree; _N,_K=T_n.nodes,T_n.links; EMB=_N.new('ShaderNodeMath'); EMB.operation='MULTIPLY'; _no=_N.new('ShaderNodeTexNoise'); _no.inputs['Scale'].default_value=9; _no.inputs['Detail'].default_value=6; _tc=_N.new('ShaderNodeTexCoord'); _mr=_N.new('ShaderNodeMapRange'); _mr.inputs[1].default_value=.40; _mr.inputs[2].default_value=.66; _mr.inputs[3].default_value=.04; _mr.inputs[4].default_value=1.6
_K.new(_tc.outputs['Object'],_no.inputs['Vector']); _K.new(_no.outputs[0],_mr.inputs[0]); _K.new(_mr.outputs[0],EMB.inputs[0]); _K.new(EMB.outputs[0],_N['Principled BSDF'].inputs['Emission Strength'])
def ember(u):
    "u = seconds since the strike: white hot, then orange, then a dull ember that smokes"
    for o in CRK: o.hide_render=u<0
    v=0 if u<0 else 30*math.exp(-u*3.2)+3.2*math.exp(-u*.75)+.22; EMB.inputs[1].default_value=v; k=math.exp(-max(0,u)*.9); _N['Principled BSDF'].inputs['Emission Color'].default_value=(1.,.10+.32*k,.015+.10*k**3,1); smoke(u)
SMK=[]; _sm=mat('smk',(.0,.0,.0),1.); _sn,_sl=_sm.node_tree.nodes,_sm.node_tree.links; _sn.clear(); _o=_sn.new('ShaderNodeOutputMaterial'); _mx=_sn.new('ShaderNodeMixShader'); _em=_sn.new('ShaderNodeEmission'); _em.inputs[0].default_value=(.36,.35,.46,1); _em.inputs[1].default_value=.42; _tr2=_sn.new('ShaderNodeBsdfTransparent'); _c=_sn.new('ShaderNodeTexCoord'); _g=_sn.new('ShaderNodeTexGradient'); _g.gradient_type='SPHERICAL'; _n2=_sn.new('ShaderNodeTexNoise'); _n2.inputs['Scale'].default_value=2.4; _n2.inputs['Detail'].default_value=5; _oi=_sn.new('ShaderNodeObjectInfo'); _ad=_sn.new('ShaderNodeVectorMath'); _m1=_sn.new('ShaderNodeMath'); _m1.operation='MULTIPLY'; _m2=_sn.new('ShaderNodeMath'); _m2.operation='MULTIPLY'; _mp=_sn.new('ShaderNodeMapRange'); _mp.inputs[1].default_value=.38; _mp.inputs[2].default_value=.72
_sl.new(_c.outputs['Object'],_g.inputs[0]); _sl.new(_c.outputs['Object'],_ad.inputs[0]); _sl.new(_oi.outputs['Location'],_ad.inputs[1]); _sl.new(_ad.outputs[0],_n2.inputs['Vector']); _sl.new(_n2.outputs[0],_mp.inputs[0]); _sl.new(_g.outputs['Fac'],_m1.inputs[0]); _sl.new(_mp.outputs[0],_m1.inputs[1]); _sl.new(_m1.outputs[0],_m2.inputs[0]); _sl.new(_oi.outputs['Alpha'],_m2.inputs[1]); _sl.new(_m2.outputs[0],_mx.inputs[0]); _sl.new(_tr2.outputs[0],_mx.inputs[1]); _sl.new(_em.outputs[0],_mx.inputs[2]); _sl.new(_mx.outputs[0],_o.inputs[0])
for i_ in range(16):
    bpy.ops.mesh.primitive_plane_add(size=2); o=bpy.context.object; o.data.materials.append(_sm); o.hide_render=True; o.visible_shadow=o.visible_glossy=o.visible_diffuse=False; SMK.append(o)
def smoke(u):
    for i,o in enumerate(SMK):
        t0=.15+i*.16; L_=2.2; k=((u-t0)%(16*.16))/L_ if u>t0 else 2; o.hide_render=not(0<k<1)
        if 0<k<1: z=.9+1.5*((i*.618)%1); o.location=(-4.12+.5*k*k+.10*math.sin(i*2.1+k*4),13.72-.05*k,z+1.25*k); r=.13+.42*k; o.scale=(r,r*1.5,r); o.color=(1,1,1,.85*min(1,k*6)*(1-k)**1.3*(1 if u<3 else .6)); o.rotation_euler=(CAM.location-o.location).to_track_quat('Z','Y').to_euler()
SPM=mat('spk',(1,.5,.1),.5,em=4.5,ec=(1.,.26,.04)); SPK=[]; SPV=[]
for i_ in range(46):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=.012); o=bpy.context.object; o.data.materials.append(SPM); o.hide_render=True; SPK.append(o); SPV.append((Vector((RG2.normal(.4,1.5),-abs(RG2.normal(.6,1.1)),RG2.normal(1.6,1.3))),Vector((-4.1,13.7,RG2.uniform(.8,2.6)))))
def scared(t,look=0):
    "pressed low into the grass, shivering"
    H_=home(); DOG.stand(t,(H_[0]+.004*math.sin(t*70),H_[1],0),yaw=70-40*look,hy=6*math.sin(t*2.1),nod=5,crouch=1.3,lift=0,legs=8)
def lamp(v): BULB.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=11*v; SL.data.energy=60*v; SL.hide_render=v<.01
def sparks(t,T_,at,spread=1.,size=.28):
    for i,(o,(v,p0)) in enumerate(zip(SPK,SPV)): u=t-T_; o.hide_render=not(0<u<.75); o.location=Vector(at)+Vector((v.x*.6,v.y*.6,v.z*.35))*spread*max(0,u)+Vector((.5*((i%7)/7-.5),0,-4.9*max(0,u)**2)); o.scale=(lambda k_:(k_,k_,k_*4.5))(max(.01,1-u/.75)*size); o.rotation_euler=Vector((v.x*.6*spread,v.y*.6*spread,v.z*.35*spread-9.8*max(0,u))).to_track_quat('Z','Y').to_euler()
def collar(v): b=DOG.RB.node_tree.nodes['Principled BSDF'].inputs; b['Emission Color'].default_value=(1.,.05,.03,1); b['Emission Strength'].default_value=2.2*v
TLG=area(tuple(CR.matrix_world@Vector((0,2.3,.85))),tuple(CR.matrix_world@Vector((0,5.0,.0))),.7,0,(1.,.10,.05)); TLG.visible_glossy=False
def clear_dog(t):
    "no arm of the strike may touch the dog in the picture"
    from bpy_extras.object_utils import world_to_camera_view as wv
    bpy.context.view_layer.update(); d_=wv(S,CAM,home()+Vector((0,0,.15)))
    for o in SIDE:
        P_=[wv(S,CAM,Vector(p.co[:3])) for p in o.data.splines[0].points]
        if min(math.hypot((q.x-d_.x)*.5625,q.y-d_.y) for q in P_ if q.z>0)<.055: o.hide_render=True; print('kept off the dog:',o.name,round(o.data.bevel_depth,4))
def shel(t):
    "a roof, a lamp, a bench. It comes down the shelter's own post and the lamp dies"
    T_=.72; f=flash(t,[T_]); strike(0); near(SIDE,f if t<T_+.45 else 0); ember(1.85+t); show(ins=0,bike=0); scared(t+3,.5); sw=float(t>=1.40); TLG.data.energy=70; j_=math.exp(-max(0,t-T_)*7)*math.sin((t-T_)*44)*.06 if t>T_ else 0
    lamp((.86+.14*math.sin(t*37)*math.sin(t*23)) if t<T_ else max(0,.9*math.exp(-(t-T_)*9)*(math.sin((t-T_)*70)>-.2))); sparks(t,T_+.03,(-.55,13.25,2.3)); collar(math.exp(-((t-.36)/.13)**2)+math.exp(-((t-1.12)/.12)**2))
    e0=smooth(t,-.30,.30); go_=0 if t<1.40 else .62+.40*smooth(t,1.15,2.05); CAM.location=(.35+.45*e0+.10*go_,12.6+1.02*e0-.98*go_,1.50+j_); q=Vector((-2.5,12.72,1.10)).lerp(Vector((.0,14.,1.5)),1-e0).lerp(Vector((3.15,10.35,.95)),sw); CAM.rotation_euler=(q-CAM.location).to_track_quat('-Z','Y').to_euler(); c.lens=24; c.dof.focus_distance=3.; c.dof.aperture_fstop=9; bg.inputs[1].default_value=.80+2.4*f; FL.data.energy=FL0*(.9+4*f)
    if t<T_+.45: clear_dog(t)
def car(t):
    "the door shuts, it hits the roof, the light runs down the metal. You breathe out. Then the window: somebody is missing"
    f=flash(t,[.80]); LE.visible_glossy=False; show(car=0,bike=0); strike(0); near(ARC,flash(t,[.80,.97])); ember(3.8+t); lamp(0); collar(math.exp(-((t-2.0)/.18)**2)); M=IN.matrix_world; DOOR.rotation_euler=(0,0,math.radians(-78+78*smooth(t,.05,.42))); H_=home()
    g_=smooth(t,2.1,2.45); DOG.stand(t+1.2,tuple(H_),yaw=math.degrees(math.atan2(2.45-H_[0],H_[1]-10.85))*(.4+.6*g_),hy=8*math.sin(t*1.7),crouch=1.2*(1-g_),nod=5-9*g_)
    bg.inputs[1].default_value=1.0+3.*f; FL.data.energy=FL0*(2.4+4*f); w=smooth(t,1.42,2.35); sh=.03*math.exp(-9*max(0,t-.80))*math.sin((t-.80)*50) if t>.80 else .012*math.sin(t*40)*math.exp(-((t-.45)/.08)**2)
    p=M@Vector((0,-1.10+.42*w,1.10+.20*w+sh)); q=M@Vector((0,1.4+4.6*w,1.02-.72*w)); CAM.location=p; CAM.rotation_euler=(q-p).to_track_quat('-Z','Y').to_euler(); c.lens=24+44*w; c.dof.focus_distance=1.3+5.*w; c.dof.aperture_fstop=5
def press(t):
    "every paw that stands on the seat dents it, and the dog comes down as far as the seat gives"
    v=SEV.copy(); r=DOG.root
    if t>3.54:
        bpy.context.view_layer.update(); IMI=IN.matrix_world.inverted(); T=[]
        for s_,yy,e in DOG.legs: T.append(np.array(IMI@(e.matrix_world@Vector((0,-1.4,-11.4)))))
        low=min(p[2] for p in T); near_=SEV[(abs(SEV[:,0]-T[0][0])<.2)&(abs(SEV[:,1]+.4)<.35)]; top=np.percentile(near_[:,2],97); q=smooth(t,3.54,3.66); r.location.z+=(top-.014-low)*q
        for p in T:
            if p[2]-low<.03: d=np.hypot(SEV[:,0]-p[0],SEV[:,1]-p[1]); up=SEN[:,2]>.2; v[:,2]-=np.where(up,q*(.021*np.exp(-(d/.032)**2)+.008*np.exp(-(d/.11)**2)),0)
    SEO.data.vertices.foreach_set('co',v.reshape(-1)); SEO.data.update()
DRO=None
def water(t):
    "the shake throws water: each drop leaves from the coat along the turn of the head"
    global DRO
    if DRO: me=DRO.data; D.objects.remove(DRO); D.meshes.remove(me); DRO=None
    if t<4.40: return
    g=np.random.default_rng(77); n_=1000; t0=g.uniform(4.40,5.2,n_); a=g.uniform(0,2*math.pi,n_); sp=g.uniform(.7,2.4,n_); u=t-t0; ok=(u>0)&(u<.5); IMW=IN.matrix_world; ctr=IMW.inverted()@(DOG.head.matrix_world@Vector((0,0,2)))
    P=np.c_[ctr[0]+.10*np.cos(a)+sp*np.cos(a)*u,ctr[1]-.05-g.uniform(-.2,2.6,n_)*u,ctr[2]+.09*np.sin(a)+sp*np.sin(a)*u-4.9*u*u]; V=np.c_[sp*np.cos(a),-.5+0*a,sp*np.sin(a)-9.8*u]; P,V=P[ok],V[ok]; r_=(.0010+.0034*g.random(n_)**4)[ok]; vs=[]; fs=[]
    for p,v_,r1 in zip(P,V,r_):
        d=v_/np.linalg.norm(v_); s1=np.cross(d,(0,1,.1)); s1/=np.linalg.norm(s1); s2=np.cross(d,s1); L1=r1*min(2.6,1+np.linalg.norm(v_)*.35); i=len(vs); vs+=[p-d*L1]
        for q in range(1,6): b_=math.pi*q/6; vs+=[p-d*L1*math.cos(b_)+r1*math.sin(b_)*(math.cos(b)*s1+math.sin(b)*s2) for b in np.linspace(0,2*math.pi,11)[:-1]]
        vs+=[p+d*L1]; fs+=[(i,i+1+(b+1)%10,i+1+b) for b in range(10)]+[(i+1+10*q+b,i+1+10*q+(b+1)%10,i+11+10*q+(b+1)%10,i+11+10*q+b) for q in range(4) for b in range(10)]+[(i+51,i+41+b,i+41+(b+1)%10) for b in range(10)]
    if vs: DRO=mesh([tuple(x) for x in vs],fs,DRW,IN); [setattr(p,'use_smooth',True) for p in DRO.data.polygons]; DRO.visible_shadow=False
DRW=mat('drw',(.95,.97,1.),.0); _b=nt(DRW)[2].inputs; _b['Transmission Weight'].default_value=1.; _b['IOR'].default_value=1.33
# the film: scene, from, to, how fast (1 = as built)
FILM=[('look',0,3.15,1.45),('tree',0,2.85,1.),('shel',0,1.96,1.),('car',0,2.75,1.),('leap',.45,5.30,1.)]
def timeline(fps):
    o=[]
    for m_,a_,b_,v_ in FILM: o+=[(m_,a_+i*v_/fps) for i in range(int(round((b_-a_)/v_*fps)))]
    return o
def CLOSE():
    'a look at the dog alone: CLOSE=1'
    if os.environ.get('CLOSE'): c.lens=62; CAM.rotation_euler=(Vector((0,.23,1.075))-CAM.location).to_track_quat('-Z','Y').to_euler()
if __name__=='__main__':
    a=sys.argv; ember(-1)
    if a[1]=='anim':        # GitHub: python storm.py anim <first> <frames> <samples> <part> <parts>; each picture gets its last step (words, rain, glow) here too
        import storm_film; TL=timeline(24); base=os.environ.get('BL_OUT','/tmp/w')+'/fr_storm'; os.makedirs(base,exist_ok=True); S.render.resolution_percentage=int(os.environ.get('BL_PCT','100')); S.cycles.samples=int(a[4]); SC=dict(look=look,tree=tree,shel=shel,car=car,leap=leap); last=None; assert int(a[3])<=len(TL),len(TL)
        for i in range(int(a[2])+int(a[5]),int(a[3]),int(a[6])):
            m_,t=TL[i]; p=f'{base}/f{i:04d}.png'; raw=f'{base}/../raw{i:04d}.png'
            if os.path.exists(p): continue
            if m_!=last: TLG.data.energy=0; LE.visible_glossy=True; lamp(1.); collar(0); DOOR.rotation_euler=(0,0,0); [setattr(o,'hide_render',True) for o in SPK]; ember(-1); last=m_
            t0=time.time(); SC[m_](t); S.render.filepath=raw; bpy.ops.render.render(write_still=True); storm_film.go((i,m_,t,raw,base,24)); os.replace(f'{base}/{i:04d}.png',p); os.remove(raw); print('FR',i,round(time.time()-t0,1),flush=True)
        sys.exit()
    S.render.resolution_percentage=int(a[1]); S.cycles.samples=int(a[2]); bpy.context.view_layer.update(); out=a[3]; os.makedirs(out,exist_ok=True); fn={'film':None,'look':look,'tree':tree,'shel':shel,'car':car,'leap':leap}[a[4]]
    if a[4]=='film':        # python storm.py pct spp out film <fps> <part> <parts>
        TL=timeline(int(a[5])); SC=dict(look=look,tree=tree,shel=shel,car=car,leap=leap); last=None
        for i in range(int(a[6]),len(TL),int(a[7])):
            m_,t=TL[i]; p=f'{out}/{i:04d}.png'
            if os.path.exists(p): continue
            if m_!=last: TLG.data.energy=0; LE.visible_glossy=True; lamp(1.); collar(0); DOOR.rotation_euler=(0,0,0); [setattr(o,'hide_render',True) for o in SPK]; ember(-1); last=m_
            t0=time.time(); SC[m_](t); S.render.filepath=p; bpy.ops.render.render(write_still=True); print('FR',i,m_,round(t,2),round(time.time()-t0,1),flush=True)
        sys.exit()
    fr=[round(float(x)*24) for x in a[5].split(',')] if '-' not in a[5] else range(int(a[5].split('-')[0])+int(a[6]),int(a[5].split('-')[1]),int(a[7]))
    for f in fr:
        p=f'{out}/{a[4]}{f:04d}.png'
        if os.path.exists(p): continue
        t=time.time(); fn(f/24); CLOSE(); S.render.filepath=p; bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-t,1),flush=True)
