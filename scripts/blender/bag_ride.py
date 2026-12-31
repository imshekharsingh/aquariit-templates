"""You're a suitcase (Turns Out): a ride down the chute, under the scanner, into the wrong lane. One take, seen from the suitcase; 1 unit = 1 m.
Moves in state(); the way is PATH, the speed is SK (seconds, metres along the way). Honest: old tags CAN confuse the sorting (US DOT, Iberia); an unread tag goes to a hand check."""
import os,sys,math,random,time
import numpy as np, bpy
from mathutils import Vector,Matrix,Euler
from scipy.interpolate import CubicSpline,PchipInterpolator
HERE=os.path.dirname(os.path.abspath(__file__)); FPS_=24; D=bpy.data
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.use_denoising=True; S.render.resolution_x=1080; S.render.resolution_y=1920; S.cycles.max_bounces=5; S.cycles.sample_clamp_indirect=4; S.render.fps=FPS_
S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'
w=D.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.02,.035,.07,1); w.node_tree.nodes['Background'].inputs[1].default_value=.5
rnd=random.Random(4); ease=lambda t,a,b: (lambda x:x*x*(3-2*x))(max(0.,min(1.,(t-a)/(b-a))))
def mat(n,c,r=.5,met=0,coat=0,em=0):
    m=D.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; I=b.inputs; I['Base Color'].default_value=(*c,1); I['Roughness'].default_value=r; I['Metallic'].default_value=met; I['Coat Weight'].default_value=coat; I['Emission Color'].default_value=(*c,1); I['Emission Strength'].default_value=em; return m
em=lambda m,v: m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].__setattr__('default_value',v)
def lnk(o,par=None): S.collection.objects.link(o); o.parent=par; return o
def empty(loc=(0,0,0),par=None): o=lnk(D.objects.new('e',None),par); o.location=loc; return o
def box(c,s,m,bev=.01,rot=(0,0,0),par=None):
    bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.scale=s; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.location=c; o.rotation_euler=rot; o.parent=par; o.data.materials.append(m)
    if bev: q=o.modifiers.new('b','BEVEL'); q.width=bev; q.segments=4; q.limit_method='ANGLE'
    for p in o.data.polygons: p.use_smooth=True
    return o
def tube(ps,r,m,par=None):
    c=D.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=5; sp=c.splines.new('NURBS'); sp.points.add(len(ps)-1); sp.order_u=3; sp.use_endpoint_u=True
    for p,q in zip(sp.points,ps): p.co=(*q,1)
    o=lnk(D.objects.new('t',c),par); c.materials.append(m); return o
def cyl(c,r,h,m,axis='X',par=None):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,vertices=28); o=bpy.context.object; o.location=c; o.rotation_euler=(0,math.pi/2,0) if axis=='X' else (0,0,0); o.parent=par; o.data.materials.append(m); return o
FT=D.fonts.load(HERE+'/../cover/InterDisplay-Bold.otf')
def text(t,loc,size,m,par=None):
    c=D.curves.new('x','FONT'); c.body=t; c.font=FT; c.size=size; c.extrude=.004; c.align_x='CENTER'; c.align_y='CENTER'; o=lnk(D.objects.new('x',c),par); o.location=loc; o.rotation_euler=(math.pi/2,0,0); c.materials.append(m); return o
def area(loc,to,size,en,col,par=None):
    l=D.lights.new('a','AREA'); l.size=size; l.energy=en; l.color=col; o=lnk(D.objects.new('a',l),par); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
SH=mat('shell',(.92,.26,.06),.28,coat=.6); BLK=mat('blk',(.025,.027,.03),.55); RUB=mat('rub',(.035,.038,.045),.7); STL=mat('stl',(.62,.65,.70),.32,1); SLD=mat('sld',(.45,.49,.55),.30,1); YEL=mat('yel',(.95,.62,.03),.45); WAL=mat('wal',(.10,.15,.22),.8); GRY=mat('gry',(.10,.10,.11),.8)
# ---------- the way
P=[(0,-3,13.2),(0,-1,13.2),(0,.1,13.12),(.05,1.05,11.9),(.45,2.3,9.4),(1.35,3.9,6.7),(1.65,5.8,4.2),(.95,8.0,2.0),(.25,10.3,.5),(0,12.4,.03),(0,14.2,0),(0,16,0),(0,18,0),(0,19.6,0),(.30,20.5,0),(.86,21.7,0),(1.12,22.9,0),(1.12,25,0),(1.12,29,0),(1.12,33,0)]
_u=np.r_[0,np.cumsum([np.linalg.norm(np.subtract(b,a)) for a,b in zip(P,P[1:])])]; _c=PchipInterpolator(_u,np.array(P)) if 0 else CubicSpline(_u,np.array(P)); _q=np.linspace(0,_u[-1],4000); _x=_c(_q); _l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(_x,axis=0),axis=1))]
S0=float(np.interp(0,_x[:,1],_l)); YS=16.0; SSTOP=float(np.interp(YS,_x[:,1],_l))-S0
def at(s):
    "place, forward, right, up on the way, s metres after the lip; it leans into the bends"
    q=np.interp(s+S0,_l,_q); p=Vector(_c(q)); f=Vector(_c(q,1)).normalized(); a=Vector(_c(q-.6,1)).normalized(); b=Vector(_c(q+.6,1)).normalized(); turn=(b.x-a.x)
    r=f.cross(Vector((0,0,1))).normalized(); u=r.cross(f); lean=max(-.5,min(.5,turn*1.1)) if p.z>.15 else 0; M=Matrix.Rotation(lean,3,f); return p,f,M@r,M@u
def frame3(s): p,f,r,u=at(s); return p,Matrix((r,f,u)).transposed()
SK=PchipInterpolator([-.5,0,.35,.8,1.3,1.9,2.35,2.7,3.05,3.35,4.45,4.62,4.9,5.3,5.8,6.5],[-.9,-.05,.6,2.9,7.7,14.8,SSTOP-4.0,SSTOP-1.3,SSTOP-.3,SSTOP,SSTOP,SSTOP+.35,SSTOP+2.2,SSTOP+4.2,SSTOP+6.3,SSTOP+8.6])
# ---------- the chute: a steel slide in a dark shaft, with lights that rush past
def sweep(a,b,prof,m,step=.25,closed=False):
    n=int((b-a)/step); vs=[];fs=[]; k=len(prof)
    for i in range(n+1):
        p,f,r,u=at(a+(b-a)*i/n)
        for x,z in prof: vs.append(tuple(p+r*x+u*z))
    for i in range(n):
        for j in range(k if closed else k-1): fs.append((i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j))
    me=D.meshes.new('s'); me.from_pydata(vs,[],fs); o=lnk(D.objects.new('s',me)); me.materials.append(m)
    for q in me.polygons: q.use_smooth=True
    return o
LIP=-2.4; END=float(np.interp(12.6,_x[:,1],_l))-S0
sweep(LIP,END,[(-.62,.50),(-.60,.30),(-.52,.09),(-.36,.0),(.36,.0),(.52,.09),(.60,.30),(.62,.50)],SLD)
for x in(-.62,.62): sweep(LIP,END,[(x+.035*math.cos(a),.51+.035*math.sin(a)) for a in np.linspace(0,2*math.pi,9)],YEL if x<0 else YEL)
SHAFT=mat('shaft',(.045,.065,.10),.55); sweep(LIP,END-.6,[(1.75*math.cos(a),.95+1.75*math.sin(a)) for a in np.linspace(0,2*math.pi,17)[:-1]],SHAFT,closed=True)
LAMP=mat('lamp',(.72,.88,1.),.5,em=9.); LAMO=mat('lampo',(1.,.45,.10),.5,em=9.)
for i,s in enumerate(np.arange(.9,END-.7,1.15)):
    p,f,r,u=at(s); c=p+u*.95; tube([tuple(c+r*1.66*math.cos(a)+u*1.66*math.sin(a)) for a in np.linspace(math.radians(18),math.radians(162),15)],.030,LAMO if i%4==3 else LAMP)
    tube([tuple(p+r*x+u*.012) for x in(-.40,0,.40)],.010,GRY)
for s in(1.,4.5,8,11.5,14.):
    p,f,r,u=at(s); area(tuple(p+u*2.2),tuple(p+f*.8),.8,55,(.72,.86,1.))
# ---------- the hall (all from YS, where you stop)
def belt(ps,wd,rail=True,mk=1):
    V=[Vector(p) for p in ps]; vs=[];fs=[]
    for i in range(len(V)):
        d=(V[min(len(V)-1,i+1)]-V[max(0,i-1)]).normalized(); n=Vector((d.y,-d.x,0)); vs+=[tuple(V[i]-n*wd/2),tuple(V[i]+n*wd/2)]
    for i in range(len(V)-1): fs.append((2*i,2*i+1,2*i+3,2*i+2))
    me=D.meshes.new('b'); me.from_pydata(vs,[],fs); o=lnk(D.objects.new('b',me)); me.materials.append(RUB)
    for s in(0,1):
        q=[(vs[2*i+s][0],vs[2*i+s][1],.05) for i in range(len(V)) if wd>1 or i>7 or abs(vs[2*i+s][0])>.45]; tube(q,.035,STL)
    for i in range(1,len(V),2):
        a,b=Vector(vs[2*i]),Vector(vs[2*i+1]); h=Vector((0,0,.006)); tube([tuple(a*.94+b*.06+h),tuple(a*.06+b*.94+h)],.008,GRY)
Y=lambda y:YS+y
belt([(0,Y(-3.8+i*.25),0) for i in range(26)],1.02)
sm=lambda a:a*a*(3-2*a)
for s in(-1,1): belt([(s*(.12+1.0*sm(min(1,i/14))),Y(2.3+i*.27),.002) for i in range(48)],.92)
box((0,Y(3),-.06),(14,26,.04),mat('fl',(.06,.08,.11),.35),0)
HO,TO=1.85,2.02     # tunnel height, sign height
for c,sz in(((0,Y(6.2),HO/2),(1.10,.3,HO)),((-3.2,Y(6.2),HO/2),(3.0,.3,HO)),((3.2,Y(6.2),HO/2),(3.0,.3,HO)),((0,Y(6.2),HO+1.5),(12,.3,3.0))): box(c,sz,WAL,0)
box((0,Y(1.2),3.25),(9,10.4,.06),WAL,0)
for x in(-2.6,2.6): box((x,Y(1.2),1.6),(.1,10.4,3.3),WAL,0)
for i in range(7): tube([(-2.5,Y(-3+1.3*i),0),(-2.5,Y(-3+1.3*i),3.2),(2.5,Y(-3+1.3*i),3.2),(2.5,Y(-3+1.3*i),0)],.04,STL)
TL=mat('tl',(.8,.9,1.),.5,em=5.)
for y in(4.2,5.2): box((0,Y(y),3.1),(2.2,.07,.04),TL,.01)
WARM=mat('warm',(1.,.62,.22),.6,em=3.2)
LG=mat('lg',(1.,.80,.42),.5,em=9.); LC=mat('lc',(.75,.86,1.),.5,em=2.6); text('GOA',(-1.12,Y(6.0),TO),.42,LG); text('HAND CHECK',(1.14,Y(6.0),TO),.20,LC)
for s,m in((-1,YEL),(1,STL)):
    for a,b in(((s*1.12-.56,HO/2),(.07,HO)),((s*1.12+.56,HO/2),(.07,HO)),((s*1.12,HO),(1.19,.07))): box((a[0],Y(6.03),a[1]),(b[0],.07,b[1]),m,.02)
STR=[]
for i in range(9):
    e=empty((.62+i*.125,Y(6.12),HO-.04)); box((0,0,-.62),(.118,.012,1.24),BLK,.004,par=e); STR.append(e)
# behind the wall: the bright lane to Goa on the left, your dark lane on the right
box((-1.1,Y(17),1.6),(4.4,.05,4.6),WARM,0); box((.10,Y(11.5),.42),(.12,10.2,.84),WAL,.02); box((2.0,Y(11.5),1.6),(.1,10.4,3.6),WAL,0); box((0,Y(11.5),3.25),(9,10.4,.06),WAL,0); box((1.3,Y(16.8),1.6),(2.4,.1,3.6),WAL,0); box((-3.2,Y(11.5),1.6),(.1,10.4,3.6),WAL,0)
area((-1.5,Y(11),2.9),(-1.1,Y(10),0),2.4,200,(1.,.66,.30)); area((1.6,Y(9.6),2.6),(1.1,Y(9.4),.5),.6,14,(.5,.66,1.))
# ---------- the scanner
for x in(-.86,.86): box((x,Y(1.75),1.05),(.15,.4,2.2),STL,.04)
SZ=2.17; box((0,Y(1.75),SZ),(1.87,.42,.36),STL,.05); box((0,Y(1.53),SZ),(1.45,.03,.26),BLK,.02)
AMB=mat('amb',(1.,.42,.06),.5,em=7.); GRN=mat('grn',(.15,1.,.35),.5,em=5.); RED=mat('red',(1.,.05,.03),.5,em=14.)
SAY=[text(t,(0,Y(1.505),SZ),.185,m) for t,m in(('GOA',GRN),('OSLO',AMB),('GOA or OSLO?',AMB))]
box((0,Y(1.6),SZ-.205),(1.52,.03,.018),RED,0)
for x in(-.765,.765): box((x,Y(1.6),1.0),(.018,.03,1.85),RED,0)
RL=area((0,Y(1.5),1.75),(0,Y(.1),.85),.5,16,(1.,.10,.06)); BEAM=box((0,Y(.05),.9),(1.5,.012,.004),RED,0)
area((1.6,Y(.6),2.9),(0,Y(1),.2),1.5,30,(.55,.72,1.)); area((-1.14,Y(5.6),1.6),(-.6,Y(3.),0),1.,60,(1.,.62,.26)); area((0,Y(4.3),3.0),(0,Y(4.6),0),2,60,(.6,.75,1.))
# the arm that decides for you
box((0,Y(3.55),.20),(.13,.30,.40),YEL,.04); ARM=empty((0,Y(3.5),.34)); box((0,.62,0),(.07,1.30,.22),YEL,.03,par=ARM)
for y in(.25,.6,.95): box((0,y,0),(.076,.10,.225),BLK,.004,(.5,0,0),par=ARM)
# ---------- bags
def tagmesh(img,par,wd=.185,h=.31,n=22):
    vs=[(s*wd/2,0,h*i/n) for i in range(n+1) for s in(-1,1)]; me=D.meshes.new('g'); me.from_pydata(vs,[],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)]); uv=me.uv_layers.new(); 
    for l in me.loops: uv.data[l.index].uv=((l.vertex_index%2),(l.vertex_index//2)/n)
    m=mat('tag',(1,1,1),.6); t=m.node_tree.nodes.new('ShaderNodeTexImage'); t.image=D.images.load(f'{HERE}/bag_ride/{img}.png'); m.node_tree.links.new(t.outputs[0],m.node_tree.nodes['Principled BSDF'].inputs['Base Color']); me.materials.append(m)
    o=lnk(D.objects.new('g',me),par); [setattr(p,'use_smooth',True) for p in me.polygons]; q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.003; return o
def bend(o,lean,cur,wav,ph,h=.31,n=22):
    "a strip of paper held at its foot: lean, a curl, and a wave that runs up it"
    y=z=0.; co=[]
    for i in range(n+1):
        v=i/n; a=lean+cur*v+wav*v*math.sin(ph-v*5.5); tw=wav*.35*v*math.sin(ph*.8-v*3)
        for s in(-1,1): co+=[s*.0925*math.cos(tw),y+s*.0925*math.sin(tw),z]
        y+=math.sin(a)*h/n; z+=math.cos(a)*h/n
    o.data.vertices.foreach_set('co',co); o.data.update()
def wheels(p,wx,y0,y1):
    for x in(-wx,wx):
        for y in(y0,y1): cyl((x,y,.05),.05,.04,BLK,par=p)
def hard(col,L=.62,W=.44,H=.62):
    "a hard case standing up, with ribs, a handle on top and four wheels"
    p=empty(); m=mat('h',col,.3,coat=.6); box((0,0,.09+H/2),(L,W*.62,H),m,.06,par=p)
    for i in range(6): box((-L*.36+i*L*.144,0,.09+H/2),(.03,W*.62+.022,H*.86),m,.010,par=p)
    tube([(-.09,0,H+.08),(-.09,0,H+.15),(.09,0,H+.15),(.09,0,H+.08)],.014,BLK,p); wheels(p,L*.38,-.10,.10); return p
def duffel(col):
    p=empty(); m=mat('d',col,.85); o=cyl((0,0,.24),.235,.66,m,par=p); q=o.modifiers.new('b','BEVEL'); q.width=.07; q.segments=5; q.limit_method='ANGLE'; [setattr(f,'use_smooth',True) for f in o.data.polygons]
    for x in(-.15,.15): tube([(x,-.24,.18),(x,-.20,.42),(x*.7,-.06,.60),(x*.7,.06,.60),(x,.20,.42),(x,.24,.18)],.018,BLK,p)
    tube([(-.3,0,.477),(.3,0,.477)],.010,STL,p); return p
def trunk(col):
    "the old hand of the slow lane: ten tags"
    p=empty(); m=mat('t',col,.55,coat=.2); lea=mat('lea',(.18,.07,.03),.5); box((0,0,.30),(.78,.40,.54),m,.05,par=p)
    for x in(-.24,.24): box((x,0,.30),(.06,.415,.555),lea,.01,par=p)
    tube([(-.11,0,.57),(-.10,0,.665),(.10,0,.665),(.11,0,.57)],.02,lea,p); out=[]
    for i in range(10):
        e=empty((-.36+.08*i,-.21-.004*(i%3),.60),p); e.rotation_euler=(math.radians(180-6-(i%3)*5),0,math.radians(180+rnd.uniform(-9,9))); o=tagmesh('old%d'%(i%6),e); bend(o,.02,.25,0,0); e.rotation_euler.y=math.radians(rnd.uniform(-16,16)); out.append(e)
    return p
B1=hard((.03,.30,.72)); B2=duffel((.10,.22,.13)); B3=hard((.75,.05,.16),.5,.42,.54); B4=duffel((.55,.38,.10)); B5=hard((.80,.78,.72),.56,.42,.70); OLDIE=trunk((.36,.19,.09))
# ---------- you
RIG=empty(); BAG=empty((0,0,0),RIG)
box((0,-.42,.36),(.74,1.15,.72),SH,.09,par=BAG)
for x in(-.27,-.18,-.09,0,.09,.18,.27): box((x,-.42,.722),(.035,1.02,.03),SH,.012,par=BAG)
tube([(-.13,-.02,.70),(-.13,-.0,.82),(-.10,.0,.845),(.10,.0,.845),(.13,-.0,.82),(.13,-.02,.70)],.018,BLK,BAG); box((0,0,.845),(.2,.045,.045),BLK,.018,par=BAG)
TG=[]
for x,img,yaw in((-.20,'goa',14),(.20,'oslo',-18)):
    e=empty((x,.02,.87),BAG); e.rotation_euler=(0,0,math.radians(yaw)); TG.append(tagmesh(img,e)); tube([(x*.55,0,.845),(x*.8,-.01,.90),(x,.02,.885)],.006,BLK,BAG)
KL=area((-.9,-1.5,2.3),(0,.1,.8),1.2,28,(1.,.93,.84),RIG); area((.2,-1.3,1.9),(0,-.3,.7),.5,7,(1.,.95,.9),RIG)
cd=D.cameras.new('c'); CAM=lnk(D.objects.new('c',cd)); CAM.rotation_mode='QUATERNION'; S.camera=CAM; cd.sensor_fit='VERTICAL'; cd.sensor_height=36; cd.dof.use_dof=True; cd.dof.focus_distance=1.7; cd.dof.aperture_fstop=7; cd.clip_start=.03
nz=lambda t,k: math.sin(t*k)+.6*math.sin(t*k*1.73+1.3)+.35*math.sin(t*k*2.9+.4)
hit=lambda t,t0,f,d: math.exp(-(t-t0)*d)*math.sin((t-t0)*f) if t>t0 else 0.
def place(o,x,y,rz=0,z=0): o.location=(x,Y(y),z); o.rotation_euler=(0,0,math.radians(rz))
def fork(y,s):
    "place on a branch, y metres after the stop"
    a=sm(max(0,min(1,(y-2.3)/(14*.27)))); return s*(.12+1.0*a)*(1 if y>2.3 else 0)
T_LAND,T_STOP,T_SHOVE=2.42,3.2,5.0
def state(t):
    s=float(SK(t)); v=float(SK(t,1)); acc=float(SK(t+.04,1)-SK(t-.04,1))/.08; p,M=frame3(s); RIG.location=p; RIG.rotation_mode='QUATERNION'; RIG.rotation_quaternion=M.to_quaternion(); sp=min(1,abs(v)/9)
    lat=float((at(s+.5)[1]-at(s-.5)[1]).x)*min(1,v/4)
    # the case rattles, slides outward in the bends, thumps at the bottom, is shoved by the arm
    BAG.location=(-.16*lat+.006*sp*nz(t,41)+.07*hit(t,T_SHOVE,17,5),.05*hit(t,T_STOP,15,4.5),.010*sp*abs(nz(t,37))+.05*abs(hit(t,T_LAND,19,6)))
    BAG.rotation_euler=(math.radians(1.1*sp*nz(t,33)-7*hit(t,T_LAND,19,6)-3.5*hit(t,T_STOP,15,4.5)),math.radians(1.3*sp*nz(t,29+3)-9*lat+6*hit(t,T_SHOVE,17,5)),math.radians(-13*lat+1.*sp*nz(t,23)-9*hit(t,T_SHOVE,17,5)))
    # the tags: laid back by the wind, thrown forward when it brakes
    for k,o in enumerate(TG):
        wind=min(1.,max(0,v)/8); lean=.16-.95*wind+.55*max(0,min(1,-acc/14))+.5*hit(t,T_STOP,13+k,3.2)+.4*hit(t,T_SHOVE,15,4); bend(o,lean,.35-1.0*wind,.10+1.0*wind,t*(16+30*wind)+k*2.1)
    # you look a little ahead, and later than the case: that is what the stomach feels
    ps,Ms=frame3(s-.10*sp); _,Ma=frame3(s+1.0+.8*sp); q=Ms.to_quaternion().slerp(Ma.to_quaternion(),.45); R=q.to_matrix()
    bob=Vector((-.05*lat+.010*sp*nz(t+.3,19)+.045*hit(t,T_SHOVE,12,4),-.98-.10*max(-1,min(1,acc/14))+.09*hit(t,T_STOP,9,3.5),1.45+.012*sp*nz(t,21)-.12*hit(t,T_LAND,13,5)))
    CAM.location=ps+R@bob; look=Vector((0,1.6,1.12+.16*(1-sp)*0))-Vector((0,-.98,1.45)); roll=math.radians(2.0*sp*nz(t,9)*.5+10*lat+5*hit(t,T_SHOVE,12,4))
    CAM.rotation_quaternion=(R@look.to_track_quat('-Z','Y').to_matrix()@Matrix.Rotation(roll,3,'Z')).to_quaternion(); cd.lens=20.5-4.2*ease(v,2,9)
    # the scanner reads: Goa. Oslo. Goa or Oslo?
    on=t>T_STOP-.1; ph=0 if 3.42<t<3.72 else 1 if 3.72<=t<4.02 else 2 if t>=4.02 else -1
    for i,o in enumerate(SAY): o.location.z=SZ if i==ph else -5
    b=ease(t,3.3,3.72)-ease(t,3.72,4.1); BEAM.location.z=.86+.34*b if 3.28<t<4.14 else -5; RL.data.energy=16+34*(3.28<t<4.14)
    ARM.rotation_euler=(0,0,math.radians(-8+46*ease(t,4.66,4.86)))      # it swings across the way to Goa
    for i,e in enumerate(STR): d=(s-SSTOP)-(6.12+.45); e.rotation_euler=(1.35*ease(s-SSTOP,4.75,5.75)*math.exp(-max(0,d)*1.1)+.04*math.sin(t*6+i),0,math.radians(7*math.sin(i*2.3)))
    # the others: they were quicker
    yb=4.35+ease(t,3.7,5.4)*6.5; place(B1,fork(yb,-1),yb,4); yb=4.7+ease(t,4.3,6.3)*5.0; place(B2,fork(yb,1),yb,-8)
    for k,(o,t0) in enumerate(((B3,5.05),(B5,5.35),(B4,5.6))): yb=5.0+(t-t0)*7.5; place(o,-1.12,yb if t>t0 else 60,12*k-10)
    place(OLDIE,1.16,10.6,-7)
MOV=[RIG,BAG,CAM,ARM,B1,B2,B3,B4,B5]+STR
def key(o,f):
    for a in('location','rotation_quaternion' if o.rotation_mode=='QUATERNION' else 'rotation_euler'): o.keyframe_insert(a,frame=f)
def frame(f,pct,spp,path_):
    for o in MOV+[cd]: o.animation_data_clear()
    last=None
    for d in(-1,1):
        state(f/FPS_+d*.25/FPS_)
        for o in MOV: 
            if o.rotation_mode=='QUATERNION' and d>0 and o.rotation_quaternion.dot(KQ[o.name])<0: o.rotation_quaternion.negate()
            KQ[o.name]=o.rotation_quaternion.copy(); key(o,f+d*.25)
        cd.keyframe_insert('lens',frame=f+d*.25)
    state(f/FPS_); S.frame_set(f); S.render.resolution_percentage=pct; S.cycles.samples=spp; S.render.filepath=path_; q=time.time(); bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-q,1),flush=True)
KQ={}
if __name__=='__main__':
    bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'; S.render.use_motion_blur=True; S.render.motion_blur_shutter=.4
    a=sys.argv[1:]; base=os.environ.get('BL_OUT','/tmp/w')
    if a[0]=='still': fr=[round(float(x)*FPS_) for x in a[1].split(',')]; pct,spp,o=int(a[2]),int(a[3]),f'{base}/still_bag'
    else: p,m=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); fr=range(int(a[1])+p,int(a[2]),m); pct,spp,o=int(os.environ.get('BL_PCT','100')),int(a[3]),f'{base}/fr_bag_ride'
    os.makedirs(o,exist_ok=True)
    for f in fr:
        path=f'{o}/f{f:04d}.png'
        if a[0]=='still' or not os.path.exists(path): frame(f,pct,spp,path)
