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
tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.5,1.5,4.2); l.new(tc.outputs['Generated'],mp.inputs[0]); nz=n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=2.1; nz.inputs['Detail'].default_value=8; nz.inputs['Roughness'].default_value=.62; nz.inputs['Distortion'].default_value=.5; l.new(mp.outputs[0],nz.inputs['Vector'])
rp=n.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position=.36; rp.color_ramp.elements[0].color=(.010,.012,.035,1); rp.color_ramp.elements[1].position=.72; rp.color_ramp.elements[1].color=(.13,.11,.27,1); l.new(nz.outputs[0],rp.inputs[0])
dt=n.new('ShaderNodeVectorMath'); dt.operation='DISTANCE'; l.new(tc.outputs['Generated'],dt.inputs[0]); dt.inputs[1].default_value=Vector((-.12,1,.34)).normalized(); gl=n.new('ShaderNodeMapRange'); gl.inputs[1].default_value=.75; gl.inputs[2].default_value=0; gl.inputs[3].default_value=.0; gl.inputs[4].default_value=1; l.new(dt.outputs['Value'],gl.inputs[0])
pw=n.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=2.; l.new(gl.outputs[0],pw.inputs[0]); mu=n.new('ShaderNodeMath'); mu.operation='MULTIPLY'; l.new(pw.outputs[0],mu.inputs[0]); l.new(nz.outputs[0],mu.inputs[1])
hz=n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Generated'],hz.inputs[0]); hr=n.new('ShaderNodeMapRange'); hr.inputs[1].default_value=.16; hr.inputs[2].default_value=-.02; hr.inputs[3].default_value=0; hr.inputs[4].default_value=1; l.new(hz.outputs[2],hr.inputs[0])
def addc(a,fac,col):
    x=n.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='ADD'; x.clamp_factor=False; l.new(fac,x.inputs[0]); l.new(a,x.inputs[6]); x.inputs[7].default_value=(*col,1); return x.outputs[2]
c_=addc(rp.outputs[0],mu.outputs[0],(1.1,.95,2.3)); c_=addc(c_,hr.outputs[0],(.30,.20,.30)); l.new(c_,bg.inputs[0]); bg.inputs[1].default_value=.72
# ---------- ground: a wet road that splits the fields
def noisebump(m,sc,st,dist=.02,rough=None):
    N,L,b=nt(m); t=N.new('ShaderNodeTexCoord'); z=N.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=sc; z.inputs['Detail'].default_value=6; L.new(t.outputs['Object'],z.inputs['Vector']); q=N.new('ShaderNodeBump'); q.inputs['Strength'].default_value=st; q.inputs['Distance'].default_value=dist; L.new(z.outputs[0],q.inputs['Height']); L.new(q.outputs[0],b.inputs['Normal'])
    if rough:
        z2=N.new('ShaderNodeTexNoise'); z2.inputs['Scale'].default_value=rough[2]; L.new(t.outputs['Object'],z2.inputs['Vector']); r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.42; r.color_ramp.elements[0].color=(rough[0],)*3+(1,); r.color_ramp.elements[1].position=.60; r.color_ramp.elements[1].color=(rough[1],)*3+(1,); L.new(z2.outputs[0],r.inputs[0]); L.new(r.outputs[0],b.inputs['Roughness'])
    return m
ROAD=noisebump(mat('road',(.030,.032,.042),.3,coat=.5),60,.25,.01,(.04,.42,.9)); FIELD=noisebump(mat('field',(.045,.075,.035),.8),9,.8,.15)
mesh([(-90,-6,-.03),(90,-6,-.03),(90,120,-.03),(-90,120,-.03)],[(0,1,2,3)],FIELD); mesh([(-1.7,-4,0),(1.7,-4,0),(1.9,6,0),(9,8.0,0),(9,11.2,0),(-9,11.2,0),(-9,8.0,0),(-1.9,6,0)],[(0,1,2,3,4,5,6,7)],ROAD)
LINE=mat('line',(.75,.75,.70),.5)
for y in(.8,2.9,5.0): mesh([(-.05,y,.004),(.05,y,.004),(.05,y+1.1,.004),(-.05,y+1.1,.004)],[(0,1,2,3)],LINE)
def blades(cnt,area_,h,m):
    v=np.zeros((cnt,3,3)); x=rg.uniform(area_[0],area_[1],cnt); y=rg.uniform(area_[2],area_[3],cnt); a=rg.uniform(0,math.pi,cnt); hh=h*rg.uniform(.5,1.2,cnt); wd=.012
    v[:,0]=np.c_[x-wd*np.cos(a),y-wd*np.sin(a),0*x-.03]; v[:,1]=np.c_[x+wd*np.cos(a),y+wd*np.sin(a),0*x-.03]; v[:,2]=np.c_[x+rg.normal(.10,.06,cnt),y+rg.normal(0,.05,cnt),hh]; return mesh(v.reshape(-1,3).tolist(),[(3*i,3*i+1,3*i+2) for i in range(cnt)],m)
GR=mat('gr',(.07,.13,.05),.6)
for a in((-9,-2.1,1,7.8),(2.1,9,1,7.8),(-14,14,11.4,20)): blades(16000,a,.30,GR)
# ---------- 1 the tree
BARK=noisebump(mat('bark',(.055,.038,.028),.85),14,1.,.05); LEAF=mat('leaf',(.045,.10,.04),.5); T=empty((-4.3,14.2,0))
tube([(0,0,-.1),(.05,0,1.2),(-.05,0,2.4),(.05,.0,3.7),(.0,.0,5.2)],.30,BARK,T,[1.5,1.,.85,.6,.25])
for a,h,L_ in((.3,2.2,1.9),(2.6,2.4,2.0),(3.6,2.9,1.6),(5.4,2.7,1.7),(1.4,3.3,1.5)): tube([(0,0,h),(math.cos(a)*L_*.5,math.sin(a)*L_*.5,h+.7),(math.cos(a)*L_,math.sin(a)*L_,h+1.5)],.13,BARK,T,[1,.7,.3])
CL=[((0,0,5.3),1.5),((1.35,0,4.5),1.15),((-1.45,.1,4.6),1.2),((.7,.4,5.9),1.),((-.7,-.2,6.1),1.05),((1.9,-.2,3.8),.8),((-2.0,-.1,3.8),.85),((0,-.9,4.4),1.05)]
cnt=44000; k=rg.integers(0,len(CL),cnt); d=rg.normal(size=(cnt,3)); d/=np.linalg.norm(d,axis=1)[:,None]; R_=np.array([c[1] for c in CL])[k]*rg.uniform(.55,1.08,cnt)**.6; ctr=np.array([c[0] for c in CL])[k]+d*R_[:,None]*np.array([1.05,1,.82]); a1=rg.normal(size=(cnt,3)); a1/=np.linalg.norm(a1,axis=1)[:,None]; a2=np.cross(a1,d); s_=rg.uniform(.05,.10,cnt)[:,None]
v=np.stack([ctr-a1*s_,ctr+a2*s_*.5,ctr+a1*s_,ctr-a2*s_*.5],1).reshape(-1,3); mesh(v.tolist(),[(4*i,4*i+1,4*i+2,4*i+3) for i in range(cnt)],LEAF,T)
# ---------- 2 the bus shelter: a roof, a back wall, a bench, one warm lamp
G=empty((-.15,13.4,0)); MET=mat('met',(.10,.16,.20),.35,.6); PANE=mat('pane',(.35,.45,.50),.08,coat=1.); WOOD=mat('wood',(.30,.15,.07),.5,coat=.3); BULB=mat('bulb',(1.,.66,.30),.5,em=14)
box((0,-.1,2.42),(2.9,1.7,.10),MET,.03,(math.radians(4),0,0),G); box((0,.62,1.25),(2.6,.04,1.9),PANE,.01,par=G)
for x in(-1.33,1.33):
    for y in(-.75,.62): box((x,y,1.2),(.08,.08,2.4),MET,.01,par=G)
box((0,.30,.48),(2.0,.36,.07),WOOD,.02,par=G); [box((x,.30,.24),(.06,.30,.46),MET,.01,par=G) for x in(-.8,.8)]; box((0,-.1,2.33),(1.5,.09,.05),BULB,.01,par=G); area((0,-.1,2.28),(0,0,0),1.2,95,(1.,.66,.34),G)
box((1.75,-.8,1.3),(.05,.05,2.6),MET,.005,par=G); box((1.75,-.83,2.45),(.42,.04,.42),mat('bus',(.05,.22,.60),.4,coat=.5),.03,par=G); text('BUS',(1.75,-.86,2.45),.16,mat('bw',(1,1,1),.5,em=1.2),G)
# ---------- 3 the car
CR=empty((3.0,10.7,0)); CR.rotation_euler=(0,0,math.radians(20)); PT=mat('paint',(.36,.045,.035),.25,coat=1.); GLS=mat('gls',(.02,.02,.025),.05,coat=1.,em=.0); DK=mat('dk',(.015,.015,.018),.6); CHR=mat('chr',(.7,.7,.72),.15,1)
low=U(.20,B((0,0,.62),(.84,2.0,.27),.16),B((0,.15,.74),(.80,1.72,.20),.15)); wheel=lambda y:C((-1.2,y,.33),(1.2,y,.33),.385); low=sdf.sub(.03,low,wheel(-1.27),wheel(1.27))
slope=lambda p: np.maximum((-(p[:,1]+.98)*.74+(p[:,2]-.95)*.67),((p[:,1]-1.62)*.88+(p[:,2]-.95)*.45)); cab=sdf.inter(.10,B((0,.32,1.14),(.70,1.45,.36),.17),slope)
sdf.sculpt('car',U(.06,low,cab),(-1.1,-2.3,0),(1.1,2.3,1.8),.03,PT,CR)
def win(p): x,y,z=np.abs(p[:,0]),p[:,1],p[:,2]; side=np.maximum.reduce([.955-z,z-1.375,np.abs(np.abs(y-.32)-.50)-.42,.40-x]); fr=np.maximum.reduce([.965-z,z-1.385,x-.56,y+.30]); return np.minimum(side,fr)
sdf.sculpt('win',sdf.inter(.02,sdf.off(cab,.008),win),(-1.,-2.,.8),(1.,2.,1.6),.02,GLS,CR)
for y in(-1.27,1.27):
    for x in(-.72,.72): 
        bpy.ops.mesh.primitive_torus_add(major_radius=.25,minor_radius=.085,major_segments=48); o=bpy.context.object; o.location=(x,y,.335); o.rotation_euler=(0,math.pi/2,0); o.parent=CR; o.data.materials.append(DK); bpy.ops.mesh.primitive_cylinder_add(radius=.20,depth=.12); o=bpy.context.object; o.location=(x,y,.335); o.rotation_euler=(0,math.pi/2,0); o.parent=CR; o.data.materials.append(CHR)
HL=mat('hl',(1.,.90,.70),.5,em=26); BL=mat('bl',(1.,.42,.03),.5,em=16)
for x in(-.58,.58): sdf.sculpt('h',E((x,-1.985,.70),(.15,.05,.085)),(x-.2,-2.1,.55),(x+.2,-1.85,.85),.012,HL,CR); box((x*1.30,-1.90,.69),(.07,.07,.06),BL,.02,par=CR); area((x,-2.12,.70),(x*1.4,-8,.0),.25,40,(1.,.88,.66),CR)
box((0,-2.0,.52),(.95,.05,.13),DK,.03,par=CR); area((0,.2,1.36),(0,.2,.7),.5,9,(1.,.75,.45),CR)
# ---------- the bolt, far behind the tree
BOLT=mat('bolt',(.88,.86,1.),.5,em=60)
def bolt(a,b,r,dep=0):
    a,b=np.array(a,float),np.array(b,float); ps=[a]; m=26 if dep==0 else 14
    for i in range(1,m): ps.append(a+(b-a)*i/m+np.r_[rg.normal(0,.022*np.linalg.norm(b-a)),0,rg.normal(0,.008*np.linalg.norm(b-a))])
    ps.append(b); c=D.curves.new('b','CURVE'); c.dimensions='3D'; c.bevel_depth=r; sp=c.splines.new('POLY'); sp.points.add(len(ps)-1)
    for i,(p,q) in enumerate(zip(sp.points,ps)): p.co=(*q,1); p.radius=1-.6*i/len(ps)
    c.materials.append(BOLT); lnk(D.objects.new('b',c))
    if dep<2:
        for i in rg.choice(range(2,m-1),3-dep,replace=False): bolt(ps[i],ps[i]+np.r_[rg.uniform(-1,1)*7,0,-rg.uniform(5,9)]*(1 if dep==0 else .5),r*.45,dep+1)
bolt((-3.8,62,21),(-9.5,62,0),.14)
# ---------- your bicycle
BK=empty((0,0,0)); STL=mat('stl',(.72,.74,.78),.18,1); GRIP=mat('grip',(.32,.13,.055),.55,coat=.3); FR=mat('fr',(.02,.20,.22),.3,coat=.8)
tube([(-.33,-.24,1.00),(-.30,-.10,1.03),(-.20,.03,1.06),(0,.06,1.06),(.20,.03,1.06),(.30,-.10,1.03),(.33,-.24,1.00)],.0125,STL,BK)
for s in(-1,1): tube([(s*.312,-.14,1.021),(s*.322,-.19,1.012),(s*.331,-.255,.998)],.020,GRIP,BK); tube([(s*.27,-.02,1.035),(s*.315,-.10,.985),(s*.335,-.22,.955)],.006,STL,BK)
box((0,.05,1.03),(.05,.09,.05),STL,.015,par=BK); tube([(0,.05,1.02),(0,.10,.70),(0,.17,.3)],.022,FR,BK)
bpy.ops.mesh.primitive_uv_sphere_add(radius=.032,segments=32,ring_count=16); o=bpy.context.object; o.location=(-.155,.02,1.085); o.scale=(1,1,.75); o.parent=BK; o.data.materials.append(mat('bell',(.85,.55,.15),.15,1)); [setattr(p,'use_smooth',True) for p in o.data.polygons]
WK=noisebump(mat('wk',(.25,.125,.05),.6,coat=.25),40,.3,.004); BA=empty((0,.27,.80),BK)       # the basket, woven
for j in range(15):
    z=j*.015; g=1+.10*j/14; pts=[(.155*g*math.cos(a)*(abs(math.cos(a))**-.25 if abs(math.cos(a))>.01 else 1)+.0,(.115*g*math.sin(a)*(abs(math.sin(a))**-.25 if abs(math.sin(a))>.01 else 1)),z+.006*math.sin(a*22+j*math.pi)*.7) for a in np.linspace(0,2*math.pi,177)]; tube(pts,.0046 if j<14 else .0095,WK,BA)
for a in np.linspace(0,2*math.pi,45)[:-1]:
    q=lambda g,z:(.155*g*math.cos(a)*(abs(math.cos(a))**-.25 if abs(math.cos(a))>.01 else 1),.115*g*math.sin(a)*(abs(math.sin(a))**-.25 if abs(math.sin(a))>.01 else 1),z); tube([q(1.,0),q(1.10,.21)],.0042,WK,BA)
import pup; DOG=pup.build(sys.modules[__name__],BK,(0,.255,1.075))
# ---------- rain
RAIN=mat('rain',(.80,.85,1.),.2,em=.55); vs=[];fs=[]
for i in range(1500):
    y=rg.uniform(.5,11)**1.0; x=rg.uniform(-1,1)*(.6+y*.62); z=1.5+rg.uniform(-1,1)*(.7+y*.95); ln=rg.uniform(.12,.30)*(.5+y*.12); wd=.0007+.00055*y; q=len(vs); vs+=[(x-wd,y,z),(x+wd,y,z),(x+wd-ln*.13,y,z-ln),(x-wd-ln*.13,y,z-ln)]; fs.append((q,q+1,q+2,q+3))
rn=mesh([v for v in vs],fs,RAIN); RV=np.array(vs).reshape(-1,4,3); rn.visible_shadow=False
N_,L_,b_=nt(RAIN); b_.inputs['Alpha'].default_value=.34
# ---------- numbers and light
NUM=mat('num',(1.,.60,.06),.5,em=6.)
for t,p in(('1',(-3.7,12.2,3.55)),('2',(-.15,12.2,3.55)),('3',(3.55,12.2,3.55))): text(t,p,1.15,NUM)
FL=area((-9,30,17),(-2,8,1),9,9000,(.72,.70,1.)); FL.visible_glossy=False; area((-1.4,-.9,2.3),(0,.2,1.05),.8,26,(1.,.80,.60)); area((1.3,1.6,1.9),(0,.25,1.05),.5,16,(.60,.68,1.)); area((2.2,-1.2,3.),(0,3,0),2.,30,(.5,.58,.95))
c=D.cameras.new('c'); CAM=lnk(D.objects.new('c',c)); S.camera=CAM; c.sensor_fit='VERTICAL'; c.sensor_height=36; c.lens=23; c.clip_start=.02; CAM.location=(0,-.47,1.50); CAM.rotation_euler=(Vector((0,3.2,1.02))-CAM.location).to_track_quat('-Z','Y').to_euler(); c.dof.use_dof=True; c.dof.focus_distance=.80; c.dof.aperture_fstop=9

# ---------- moments
IN=empty((2.45,10.85,0)); _d=Vector((-6.75,3.35,0)); IN.rotation_euler=(0,0,math.atan2(_d.y,_d.x)-math.pi/2)
PNT=mat('pntin',(.34,.03,.022),.3,coat=1.); SEAT=noisebump(mat('seat',(.13,.075,.04),.5,coat=.15),90,.35,.003); LIN=mat('lin',(.03,.032,.04),.7)
def PR(c,h,r):
    "a plate standing in xz with round corners"
    c=np.array(c,float)
    def f(p): q=p-c; a=np.abs(q[:,[0,2]])-(np.array((h[0],h[2]))-r); d=np.linalg.norm(np.maximum(a,0),axis=1)+np.minimum(a.max(1),0)-r; return np.maximum(d,np.abs(q[:,1])-h[1])
    return f
sdf.sculpt('fr',sdf.sub(.02,PR((0,0,.95),(1.6,.09,1.3),.03),PR((0,0,.93),(.50,.4,.60),.16)),(-1.65,-.12,-.4),(1.65,.12,2.3),.022,LIN,IN)
sdf.sculpt('fr2',sdf.sub(.01,PR((0,.10,.93),(.56,.03,.66),.18),PR((0,.1,.93),(.505,.4,.605),.16)),(-.6,.05,.2),(.6,.15,1.65),.014,PNT,IN)
sdf.sculpt('se',U(.08,B((0,-.42,.30),(.62,.34,.16),.10),B((-.24,-.42,.44),(.10,.30,.05),.045),B((.24,-.42,.44),(.10,.30,.05),.045)),(-.7,-.85,.1),(.7,0,.6),.02,SEAT,IN)
DOOR=empty((.53,.12,0),IN); sdf.sculpt('do',sdf.sub(.02,PR((-.53,0,.93),(.525,.035,.63),.17),PR((-.53,0,1.24),(.42,.3,.24),.09)),(-1.1,-.06,.25),(.02,.06,1.62),.016,PNT,DOOR); PN2=mat('wg',(.5,.6,.7),.02,coat=1.); nt(PN2)[2].inputs['Alpha'].default_value=.16; box((-.53,0,1.24),(.86,.008,.50),PN2,0,par=DOOR); box((-.53,-.045,.80),(.62,.05,.10),LIN,.02,par=DOOR)
LI=area((0,-.7,1.5),(0,1,.7),.5,14,(1.,.80,.58),IN); LO=area((.9,.7,2.3),(0,2.6,.2),1.2,95,(.80,.84,1.),IN)
LI.visible_glossy=LO.visible_glossy=False
INS=[o for o in IN.children_recursive]; BIKE=[o for o in BK.children_recursive if o not in DOG.all]; CARO=[o for o in CR.children_recursive]; NUMS=[o for o in D.objects if o.type=='FONT' and o.data.materials and o.data.materials[0]==NUM]
BG0,FL0=.72,FL.data.energy; BO=nt(BOLT)[2].inputs['Emission Strength']
BOS=[o for o in D.objects if o.type=='CURVE' and o.data.materials and o.data.materials[0]==BOLT]; SHEL=list(G.children_recursive)
def strike(v):
    BO.default_value=70*v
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
    f=flash(t,[.62]); bg.inputs[1].default_value=.50+.75*f; FL.data.energy=FL0*(.55+1.6*f); strike(f); rainfall(t)
    for o in INS: o.hide_render=True
    DOG.sit(t,DOG.act_look); CAM.location=(0+.006*math.sin(t*1.3),-.47,1.50+.004*math.sin(t*2.1)); 
def leap(t):
    f=flash(t,[3.52]); bg.inputs[1].default_value=.50+1.0*f; FL.data.energy=FL0*(.6+2.*f); strike(0); rainfall(t,True)
    for o in BIKE+CARO+NUMS+SHEL: o.hide_render=True
    M=IN.matrix_world; a=78-78*smooth(t,3.22,3.45); DOOR.rotation_euler=(0,0,math.radians(-a)); LO.hide_render=False
    DOG.run(t,IN); k=smooth(t,2.95,3.4); w=smooth(t,1.4,3.1); c.lens=78-52*w+3*k; shake=.03*math.exp(-9*max(0,t-3.45))*math.sin((t-3.45)*50) if t>3.45 else 0
    p=M@Vector((.0,-1.02-.12*k,1.00+.02*k+shake)); q=M@Vector((.02*k,4.2-2.6*w-2.0*k,.60+.12*w+.03*k)); CAM.location=p; CAM.rotation_euler=(q-p).to_track_quat('-Z','Y').to_euler(); c.dof.focus_distance=max(.5,(M@Vector((0,DOG.y,.5))-p).length); c.dof.aperture_fstop=5
smooth=lambda x,a,b: (lambda v:v*v*(3-2*v))(max(0,min(1,(x-a)/(b-a))))
if __name__=='__main__':
    a=sys.argv; S.render.resolution_percentage=int(a[1]); S.cycles.samples=int(a[2]); bpy.context.view_layer.update(); out=a[3]; os.makedirs(out,exist_ok=True); fn={'look':look,'leap':leap}[a[4]]
    fr=[round(float(x)*24) for x in a[5].split(',')] if '-' not in a[5] else range(int(a[5].split('-')[0])+int(a[6]),int(a[5].split('-')[1]),int(a[7]))
    for f in fr:
        p=f'{out}/{a[4]}{f:04d}.png'
        if os.path.exists(p): continue
        t=time.time(); fn(f/24); S.render.filepath=p; bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-t,1),flush=True)
