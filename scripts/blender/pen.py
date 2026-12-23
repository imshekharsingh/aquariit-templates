from lib import *; import hello, random
S=reset(720,1280); random.seed(4)
# ---------- materials
def lacquer(n,c,r=.18): return mat(n,c,r,0,coat=1.,coat_r=.03)
petrol=lacquer('petrol',(.004,.085,.095)); coral=mat('coral',(.60,.035,.012),.55,spec=.3); k=N(coral); tc=k.n('ShaderNodeTexCoord').outputs['Object']; mp=k.n('ShaderNodeMapping',{'Vector':tc,'Scale':(6,6,90)}).outputs[0]; k.bump(k.n('ShaderNodeTexNoise',{'Vector':mp,'Scale':1.,'Detail':2.}).outputs[0],.25,.004)
ivory=mat('ivory',(.90,.82,.68),.45,coat=.2)
def brushed(n,c,r,sc=(1,1,60),st=.08):
    m=mat(n,c,r,1); k=N(m); tc=k.n('ShaderNodeTexCoord'); mp=k.n('ShaderNodeMapping',{'Vector':tc.outputs['Object'],'Scale':sc}); nz=k.n('ShaderNodeTexNoise',{'Vector':mp.outputs[0],'Scale':6.,'Detail':3.}); k.bump(nz.outputs[0],st,.004); return m
brass=brushed('brass',(.86,.56,.22),.2); steel=brushed('steel',(.72,.74,.77),.16); spr=mat('spring',(.80,.81,.84),.14,1); dark=mat('darkm',(.05,.055,.06),.35,1)
inkm=mat('ink',(.012,.03,.62),.12,0,coat=1.,emit=.05,ecol=(.02,.08,1.))
tubem=mat('tube',(.93,.97,1.),.03,0,trans=1.,ior=1.25)
# ---------- pen
camy=mat('camy',(.72,.30,.012),.32,coat=.6,coat_r=.1)
PEN=empty('PEN'); PEN.rotation_mode='QUATERNION'
def P(o,p=PEN): o.parent=p; return o
A0,A1=-14,194   # kept part of the shell, the window faces -y
# lower barrel + nose, one lathe
P(lathe('nose',[(.17,0),(.21,0),(.30,.55),(.44,1.45),(.53,2.2),(.53,2.3),(.40,2.3),(.40,1.35),(.30,1.2),(.30,1.05),(.17,.45)],A0,A1,m=steel,cut=coral,bevel=.012))
g=[(.40,2.3),(.53,2.3)]
for i in range(14):
    z=2.45+i*.16; g+=[(.545,z),(.565,z+.03),(.565,z+.09),(.545,z+.12)]
g+=[(.57,4.8),(.60,5.2),(.60,6.5),(.40,6.5)]
P(lathe('grip',g,A0,A1,m=petrol,cut=coral,bevel=.008))
P(lathe('band',[(.40,6.5),(.63,6.5),(.63,6.56),(.615,6.6),(.63,6.64),(.63,6.8),(.40,6.8)],A0,A1,m=brass,cut=coral,bevel=.01))
P(lathe('upper',[(.42,6.8),(.60,6.8),(.60,9.5),(.575,12.55),(.42,12.55)],A0,A1,m=petrol,cut=coral,bevel=.012))
P(lathe('liner',[(.395,6.8),(.42,6.8),(.42,12.55),(.395,12.55)],A0,A1,m=ivory,cut=coral))
P(lathe('linerlow',[(.375,1.4),(.40,1.4),(.40,6.8),(.375,6.8)],A0,A1,m=ivory,cut=coral))
P(lathe('collar',[(.25,12.55),(.60,12.55),(.60,12.7),(.55,12.86),(.42,12.93),(.25,12.93)],A0,A1,m=brass,cut=coral,bevel=.015))
nk=mat('nkl',(.62,.56,.47),.6)
P(lathe('linernose',[(.155,.0),(.172,.0),(.172,.45),(.302,1.05),(.302,1.19),(.285,1.19),(.285,1.06),(.155,.46)],A0,A1,m=nk,cut=nk))
# stop fins: slots at 45-90 / 135-180, fins between, ends sloped
FB=10.142
for a in(1,91):
    P(bev(ringz('fin',.335,.40,lambda x,a=a:FB+.12*(x-a)/43,lambda x:12.3,16,a,a+43,brass),.012))
# clip
cl=[(0,0,12.35),(0,.28,12.4),(0,.36,12.2),(0,.33,11),(0,.26,9.6),(0,.20,9.1),(0,.27,8.85)]
c=tube('clip',cl,.055,brass); c.data.splines[0].use_smooth=True; c.data.extrude=.07; c.rotation_euler=(0,0,math.radians(-62)); c.location=(.52*math.cos(math.radians(28)),.52*math.sin(math.radians(28)),0); P(c)
tri=lambda x:2*abs((x/45.)%1-.5)  # 1 at 0, 0 at 22.5
AMP=.17
BTN=P(empty('BTN')); CAM=P(empty('CAM')); REF=P(empty('REF'))
P(ringz('crown',.17,.325,lambda x:11.25+AMP*(1-tri(x)),lambda x:11.8,720,m=steel),BTN)
P(lathe('push',[(0,11.75),(.325,11.75),(.325,11.86),(.235,11.98),(.235,14.1),(.215,14.19),(.15,14.25),(0,14.27)],m=steel,bevel=.01),BTN)
P(ringz('camtop',.17,.325,lambda x:10.75,lambda x:11.25-AMP+AMP*tri(x+22.5),720,m=camy),CAM)   # peaks meet peaks at rest
P(lathe('camcore',[(0,10.2),(.20,10.2),(.20,10.36),(.325,10.46),(.325,10.76),(.16,10.76),(.16,11.3),(.1,11.42),(0,11.45)],m=brass,bevel=.012),CAM)
for i in range(4):
    a=67.5+90*i-15
    P(bev(ringz('lug',.31,.385,lambda x:10.42,lambda x,a=a:10.86+.085*(x-a)/30,12,a,a+30,camy),.014),CAM)
# refill (hangs under the cam)
P(lathe('rtube',[(.165,3.9),(.21,3.9),(.21,10.2),(.165,10.2)],m=tubem),REF)
INK=P(lathe('ink',[(0,3.7),(.163,3.7),(.163,9.05),(.12,9.0),(0,8.97)],m=inkm),REF)
P(lathe('grease',[(0,9.0),(.10,9.02),(.163,9.08),(.163,9.4),(0,9.36)],m=mat('grease',(.9,.62,.12),.2,trans=.6)),REF)
P(lathe('shoulder',[(.0,3.55),(.20,3.55),(.345,3.6),(.345,3.72),(.25,3.78),(.25,4.02),(.0,4.02)],m=brass,bevel=.012),REF)
P(lathe('stem',[(0,1.0),(.13,1.0),(.15,1.08),(.15,3.56),(0,3.56)],m=steel),REF)
P(lathe('tipm',[(.03,.27),(.062,.25),(.075,.33),(.13,.75),(.13,1.02),(.03,1.02)],-0,180,m=steel,cut=brass,bevel=.004),REF)
P(lathe('tipink',[(0,.3),(.032,.3),(.032,1.0),(0,1.0)],m=inkm),REF)
import mathutils
bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=.066); BALL=bpy.context.object; BALL.data.shade_smooth(); BALL.data.materials.append(mat('ball',(.25,.33,.75),.12,1)); BALL.location=(0,0,.245); P(BALL,REF)
BALLZ=.245-.066
# spring with two true helices as shape keys
def helix(z0,z1,n=10.5,r=.265,wr=.034,ns=600,nc=10):
    v=[]
    for i in range(ns+1):
        u=i/ns; a=2*math.pi*n*u; e=.05; uu=(u-e)/(1-2*e); z=z0+wr+(z1-z0-2*wr)*min(1,max(0,uu)) if 0<=uu<=1 else (z0+wr if u<.5 else z1-wr)
        z+= (0)
        for j in range(nc):
            b=2*math.pi*j/nc; rr=r+wr*math.cos(b); v.append((rr*math.cos(a),rr*math.sin(a),z+wr*math.sin(b)))
    return v
L0=helix(1.22,3.55); f=[(i*10+j,i*10+(j+1)%10,(i+1)*10+(j+1)%10,(i+1)*10+j) for i in range(600) for j in range(10)]
SP=mesh('spring',L0,f,[spr]); P(SP); SP.shape_key_add(name='a'); kb=SP.shape_key_add(name='b'); kb.data.foreach_set('co',[x for p in helix(1.22,2.55) for x in p]); kb.slider_max=2
# ---------- click mechanics:  (cam depth, cam rot, button depth)
def click(t,t0,out):
    """out=True: ends extended. returns cam depth, rot(0..45)"""
    REST,FULL=(0.,.95) ; HOLD=.70
    a,b=(REST,HOLD) if out else (HOLD,REST)
    d=.36 if out else .22
    u=t-t0
    if u<=0: return a,0
    if u<d:
        x=(u/d)**1.7; z=a+(FULL-a)*x; r=22.5*smooth(u,d*.86,d*1.0); return z,r
    if u<d+.07: return FULL,22.5
    u-=d+.07; T=.10
    if u<T: x=(u/T)**2; return FULL+(b-FULL)*x,22.5+22.5*smooth(u,T*.45,T)
    w=u-T; amp=.035 if out else .05
    return b+amp*math.exp(-w*16)*math.sin(w*70)*(1 if out else 1),45
CL=[(.12,True),(1.50,False),(2.02,True)]
def mech(t):
    z,r,rr=0,0,0
    for t0,o in CL:
        if t>=t0: z,q=click(t,t0,o); r=rr+q; rr+=45
    x=(r%45); g=AMP*(1-abs(x-22.5)/22.5)   # crowns mesh in mid-turn
    return z,r,z+g*1.0-0.0
# ---------- paper + desk
paper=mat('paper',(.80,.73,.61),.72,sheen=.2); k=N(paper); tc=k.n('ShaderNodeTexCoord').outputs['Object']
nz=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':9.,'Detail':3.,'Roughness':.7}).outputs[0]; k.bump(nz,.35,.012)
sep=k.n('ShaderNodeSeparateXYZ',{'Vector':tc}); 
def cell(s): 
    x=k.math('SUBTRACT',k.math('FRACT',k.math('DIVIDE',s,.62)),.5); return k.math('MULTIPLY',x,x)
dd=k.math('ADD',cell(sep.outputs[0]),cell(sep.outputs[1])); dot=k.math('LESS_THAN',dd,.0030)
mx=k.n('ShaderNodeMix',{0:k.math('MULTIPLY',dot,.55)},data_type='RGBA'); mx.inputs[6].default_value=(.80,.73,.61,1); mx.inputs[7].default_value=(.30,.33,.38,1); k.l(mx.outputs[2],k.b.inputs['Base Color'])
cover=mat('cover',(.36,.045,.03),.5)
# open notebook: two pages with a soft curl to the gutter
def page(x0,x1,g):
    nx,ny=80,6; v=[];f=[]
    for i in range(nx+1):
        x=x0+(x1-x0)*i/nx; d=abs(x-g); z=.0-0.55*math.exp(-d/.5)
        for j in range(ny+1): v.append((x,-9+21*j/ny,z))
    for i in range(nx):
        for j in range(ny): q=i*(ny+1)+j; f.append((q,q+ny+1,q+ny+2,q+1) if x1>x0 else (q,q+1,q+ny+2,q+ny+1))
    return mesh('page',v,f,[paper])
GUT=-4.6; page(GUT,9.4,GUT); page(GUT,-18.6,GUT)
for i in range(1,7):
    for x0,x1 in((GUT+.1,9.4+.02*i),(-18.6-.02*i,GUT-.1)):
        o=rbox('leaf',x1-x0,21+.02*i,.06,.15,paper,0,z0=-.12*i-.0); o.location=((x0+x1)/2,1.5,-.05)
rbox('cover',28.8,21.8,.14,.3,cover,.04,z0=-1.0).location=(-4.6,1.5,0)
wood=mat('wood',(.2,.09,.04),.38,coat=.25,coat_r=.25); k=N(wood); tc=k.n('ShaderNodeTexCoord').outputs['Object']; mp=k.n('ShaderNodeMapping',{'Vector':tc,'Scale':(.05,.9,1)}).outputs[0]
nz=k.n('ShaderNodeTexNoise',{'Vector':mp,'Scale':1.4,'Detail':4.,'Distortion':.6}).outputs[0]; k.l(k.ramp(nz,[(.3,(.075,.028,.012)),(.52,(.20,.085,.035)),(.7,(.30,.14,.06))]),k.b.inputs['Base Color'])
rbox('desk',160,110,2,1,wood,.1,z0=-3).location=(0,30,0)
wall=mat('wall',(.42,.20,.12),.9); mesh('wall',[(-200,86,-60),(200,86,-60),(200,86,160),(-200,86,160)],[(0,1,2,3)],[wall])
# background still life, seen soft
glass=mat('glass',(.75,.9,.95),.02,trans=1,ior=1.45)
def at(o,x,y,z=-1,s=1): o.location=(x,y,z); o.scale=(s,s,s); return o
at(lathe('bottle',[(0,.4),(2.5,.4),(2.7,.6),(2.7,3.6),(2.2,4.2),(1.4,4.5),(1.4,5.2),(1.2,5.2),(1.2,4.3),(2.4,3.5),(2.4,.8),(0,.8)],m=glass),-5.6,25,-1.4,1.15); at(lathe('binc',[(0,.82),(2.38,.82),(2.38,2.9),(0,2.9)],m=inkm),-5.6,25,-1.4,1.15); at(lathe('bcap',[(0,4.9),(1.7,4.9),(1.7,6.3),(1.55,6.45),(0,6.45)],m=brass,bevel=.05),-5.6,25,-1.4,1.15)
for i,(w,d,h,col,rz) in enumerate([(20,15,2.6,(.02,.12,.14),4),(18.5,14,2.0,(.62,.30,.06),-5),(17,12.5,2.3,(.07,.10,.17),7)]):
    z=-1+[0,2.65,4.7][i]; b=rbox('bk',w,d,h,.3,mat('bk%d'%i,col,.6,sheen=.4),.06); b.location=(13,33,z); b.rotation_euler=(0,0,math.radians(rz))
    q=rbox('pg',w-.5,d-.2,h-.5,.1,paper,0); q.location=(13,32.8,z+.25); q.rotation_euler=(0,0,math.radians(rz))
at(lathe('mug',[(0,0),(3.2,0),(3.6,.4),(3.8,7.6),(3.55,7.6),(3.35,.7),(0,.5)],m=mat('mug',(.82,.70,.52),.25,coat=.6),bevel=.05),12.5,33,6.0)
lampm=mat('lamp',(1,.6,.25),.5,emit=9.,ecol=(1,.52,.18)); at(lathe('shade',[(0,0),(4.6,0),(7.5,-7.5),(7.2,-7.5),(4.4,-.3),(0,-.3)],m=mat('shade',(.9,.55,.25),.6,emit=1.6,ecol=(1,.45,.14))),1.5,60,13.5); at(lathe('bulb',[(0,-2),(1.8,-3),(1.8,-5),(0,-6)],m=lampm),1.5,60,13.5); tube('lpole',[(1.5,60,-1),(1.5,60,13.5)],.45,brass); at(lathe('lbase',[(0,0),(5,0),(5,.7),(1,1.4),(0,1.4)],m=brass),1.5,60)
# ---------- light
bg=S.world.node_tree.nodes['Background']; bg.inputs[0].default_value=(.55,.42,.36,1); bg.inputs[1].default_value=.22
LT=empty('LT')
area('key',(-24,-16,30),(0,1,6),13,15500,(1,.80,.56))
area('fill',(20,-26,14),(0,1,6),16,3000,(.55,.75,1.))
area('rim',(16,22,24),(0,1,7),5,9500,(1,.72,.42),sy=16)
area('strip',(-4,-13,15),(0,0,6),3,1500,(1,.93,.84),sy=12)
area('lampl',(1.5,59,7),(1.5,75,0),6,9000,(1,.5,.2))
# ---------- writing
XY,LEN=hello.path(1200); SC=.98; XY=XY*SC; XY[:,0]-=2.5; XY[:,1]-=.9
INKZ=.012
W0,W1=2.98,4.92
inkline=tube('line',[(x,y,.002) for x,y in XY],.052,inkm,seg=12,rad=[.55+.55*min(1,i/25)*min(1,(1199-i)/60+.15) for i in range(1200)]); inkline.scale=(1,1,.22); inkline.data.bevel_factor_mapping_end='SPLINE'
LEAN=Vector((.25,.27,1)).normalized(); Q=Vector((0,0,1)).rotation_difference(LEAN)
curv=np.gradient(np.unwrap(np.arctan2(np.gradient(XY[:,1]),np.gradient(XY[:,0])))); sp=1/(1+14*np.abs(curv)); sp=np.convolve(np.pad(sp,20,'edge'),np.ones(41)/41,'valid'); ct=np.r_[0,np.cumsum(1/sp)][:1200]; ct/=ct[-1]
def prog(t):
    u=min(1,max(0,(t-W0)/(W1-W0))); u=u+.0*u; e=.06; u=u*u/(2*e)/(1-e) if u<e else ((u-e/2)/(1-e) if u<1-e else 1-(1-u)**2/(2*e)/(1-e)); return float(np.interp(u,ct,np.linspace(0,1,1200)))
TIPOFF=.70 # extended depth
def penpos(t):
    u=prog(t); i=u*1199; x=np.interp(i,range(1200),XY[:,0]); y=np.interp(i,range(1200),XY[:,1])
    h=2.1*(1-smooth(t,2.5,W0))+ .55*smooth(t,W1+.02,W1+.5)
    tip=Vector((x+.25*smooth(t,W1,W1+.6),y,.03+h)); return tip-Q@Vector((0,0,BALLZ-TIPOFF)), tip, u
def slowtip(t):   # the camera follows the word, not every stroke
    w=0;v=Vector((0,0,0))
    for k in range(-12,13):
        g=math.exp(-(k/6)**2); v+=penpos(t+k*.075)[1]*g; w+=g
    v/=w; return Vector((v.x*.75+.3,v.y*.7,1.0))
cam=camera(90); cd=cam.data; cd.dof.use_dof=True; cd.dof.aperture_blades=9
# camera keys: time, look point along the pen axis (z), offset direction, distance ; fades to world framing
KZ=spline([0,.72,1.42,1.8,2.5,2.96],[11.05,10.9,2.9,2.05,.9,-.35])
KD=spline([0,.72,1.08,1.45,2.1,2.5,3.0],[12.5,11.3,15,14.5,13.0,12.5,13.5])
KA=spline([0,.8,1.45,2.45,3.1],[-24,-14,8,14,2]) # azimuth
KE=spline([0,.8,1.45,2.45,3.1],[20,14,6,8,24])
def camst(t):
    p,tip,u=penpos(t); L=p+Q@Vector((0,0,float(KZ(t)))); a,e,d=math.radians(KA(t)),math.radians(KE(t)),float(KD(t))
    pos=L+Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*d
    foc=L+Vector((0,-.25,0))
    w=smooth(t,3.0,5.5)
    WT=Vector((1.45,2.0,5.5)); WP=Vector((-3.0,-42.5,18.2))
    fw=slowtip(t); q=smooth(t,2.7,3.35); L2=L.lerp(fw,q); pos=pos.lerp(fw+(pos-L),q)
    return pos.lerp(WP,w),L2.lerp(WT,w),foc.lerp(tip+Vector((0,-.1,.5)),smooth(t,2.45,3.2))
def state(t):
    p,tip,u=penpos(t); PEN.location=p; PEN.rotation_quaternion=Q
    z,r,b=mech(t); CAM.location=(0,0,-z); CAM.rotation_euler=(0,0,math.radians(r)); BTN.location=(0,0,-b); REF.location=(0,0,-z)
    kb.value=z/1.0; BALL.rotation_euler=(u*60,u*25,0)
    inkline.data.bevel_factor_end=max(u,.0001); inkline.hide_render=u<=0.0005
    INK.scale=(1,1,1-.012*u)
    a,b,f=camst(t); roll=-7*(1-smooth(t,.7,1.5)); aim(cam,a,b,roll); cd.dof.focus_distance=(f-a).length
    d=(b-a).length; cd.dof.aperture_fstop=.55*(1+.0*d) if d<20 else .55
END=5.8
for f in range(0,int(END*FPS)+2):
    t=f/FPS; state(t)
    key(PEN,f,'location','rotation_quaternion'); key(CAM,f,'location','rotation_euler'); key(BTN,f,'location'); key(REF,f,'location'); key(BALL,f,'rotation_euler'); key(INK,f,'scale'); kb.keyframe_insert('value',frame=f)
    inkline.data.keyframe_insert('bevel_factor_end',frame=f); inkline.keyframe_insert('hide_render',frame=f); key(cam,f,'location','rotation_quaternion'); cd.dof.keyframe_insert('focus_distance',frame=f); cd.dof.keyframe_insert('aperture_fstop',frame=f)
S.render.use_motion_blur=True; S.render.motion_blur_shutter=.5
main(None,'pen')
