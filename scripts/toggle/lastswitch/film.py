"""Last switch: a floor of light switches with one missing. Small ones drop in, click and light up; the small floor becomes the big one. 10 s, 300 pictures.
python lastswitch.py still <times> <pct> <spp>   |   anim <first> <end> <spp> [part parts]"""
import kit
from kit import *
S.view_settings.view_transform='Khronos PBR Neutral'; S.view_settings.look='None'; S.view_settings.exposure=.0; PD=5.5; DUR=2*PD; n=5; LN=math.log(n); S.cycles.max_bounces=6
# ------------------------------------------------------------ one switch: a plate and a rocker (1 x 1, top of the plate at z=0)
def sup(w,k,m): 
    "a square with round corners: half width w, corner k"
    p=[]
    for cx,cy,a0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
        for a in np.radians(np.linspace(a0,a0+90,m)): p.append((cx*(w-k)+k*math.cos(a),cy*(w-k)+k*math.sin(a)))
    return p
def rings(name,rs,mats,idx=None,cap=True):
    "rs: list of (half width, corner, z)"
    m=10; q=4*m; v=[(x,y,z) for w,k,z in rs for x,y in sup(w,k,m)]; f=[];ix=[]
    for i in range(len(rs)-1): f+=[(i*q+j,i*q+(j+1)%q,(i+1)*q+(j+1)%q,(i+1)*q+j) for j in range(q)]; ix+=[idx[i] if idx else 0]*q
    if cap: f.append(tuple((len(rs)-1)*q+j for j in range(q))); ix.append(idx[-1] if idx else 0)
    return mesh(name,v,f,mats,ix,sharp=50)
def fil(w,k,z0,r,s=6): 
    "a soft top edge ending at height z0"
    return [(w-r+r*math.cos(a),max(.004,k-r+r*math.cos(a)),z0-r+r*math.sin(a)) for a in np.linspace(0,math.pi/2,s)]
TH=.13
def onv(q): return q.n('ShaderNodeSeparateColor',{0:q.n('ShaderNodeObjectInfo').outputs['Color']}).outputs[0]
# the plate: cool porcelain; when on, warm light spreads out of it from under the rocker
cream=mat('plate',(.8,.76,.7),.30,coat=.35,coat_r=.16,sss=.06); q=N(cream); on=onv(q); co=q.n('ShaderNodeSeparateXYZ',{0:q.n('ShaderNodeTexCoord').outputs['Object']}).outputs
rr_=q.math('SQRT',q.math('ADD',q.math('POWER',q.math('MULTIPLY',co[0],1.12),2.),q.math('POWER',co[1],2.))); gl_=q.n('ShaderNodeMapRange',{'Value':rr_,'From Min':.13,'From Max':.56,'To Min':1.,'To Max':.03},interpolation_type='SMOOTHERSTEP').outputs[0]
q.b.inputs['Emission Color'].default_value=(1.,.50,.16,1); q.l(q.math('MULTIPLY',on,q.math('ADD',q.math('MULTIPLY',gl_,.74),.06)),q.b.inputs['Emission Strength'])
q.l(q.n('ShaderNodeMix',{0:on,6:(.16,.25,.50,1),7:(.93,.80,.62,1)},data_type='RGBA').outputs[2],q.b.inputs['Base Color'])
well=mat('well',(.03,.025,.03),.6); RW_,RH_=.125,.205
def rrect(w,h,k,m=8):
    p=[]
    for cx,cy,a0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
        for a in np.radians(np.linspace(a0,a0+90,m)): p.append((cx*(w-k)+k*math.cos(a),cy*(h-k)+k*math.sin(a)))
    return p
def loft(name,secs,mats,ix,cap=True):
    q=len(secs[0][0]); v=[(x,y,z) for pts,z in secs for x,y in pts]; f=[];id_=[]
    for i in range(len(secs)-1): f+=[(i*q+j,i*q+(j+1)%q,(i+1)*q+(j+1)%q,(i+1)*q+j) for j in range(q)]; id_+=[ix[i]]*q
    if cap: f.append(tuple((len(secs)-1)*q+j for j in range(q))); id_.append(ix[-1])
    return mesh(name,v,f,mats,id_,sharp=50)
ed=[(sup(w,k,10),z) for w,k,z in [(.488,.075,-TH)]+fil(.488,.075,0.,.026,9)]; sq_=[(sup(.42,.05,10),.001)]
# from the square edge to the rocker's opening
op=[(rrect(RW_+.030,RH_+.030,.045,10),.004),(rrect(RW_+.022,RH_+.022,.040,10),-.010),(rrect(RW_+.022,RH_+.022,.040,10),-.10)]
PL=loft('plate',ed+sq_+op,[cream,well],[0]*(len(ed)+len(sq_)+1)+[1,1])
rk=mat('rocker',(.86,.84,.80),.22,coat=.5,coat_r=.08); q=N(rk); on=onv(q); q.b.inputs['Emission Color'].default_value=(1.,.62,.32,1); q.l(q.math('MULTIPLY',on,.55),q.b.inputs['Emission Strength'])
rd=mat('band',(.80,.07,.015),.3,coat=.4); q=N(rd); q.b.inputs['Emission Color'].default_value=(1.,.09,.015,1); q.l(q.math('MULTIPLY',onv(q),1.1),q.b.inputs['Emission Strength'])
def rkz(y): return .050-1.05*y*y      # a shallow bend, pressed at one end
_r=[(rrect(RW_,RH_,.028,8),-.08),(rrect(RW_,RH_,.028,8),.018)]+[(rrect(RW_-d,RH_-d,.028-d*.5,8),.018+zz) for d,zz in((.004,.010),(.010,.016),(.020,.020))]
RK=loft('rocker',_r,[rk],[0]*6)
MK=loft('mark',[(rrect(RW_+.0015,.030,.004,8),-.05),(rrect(RW_+.0015,.030,.004,8),.030),(rrect(RW_-.006,.026,.004,8),.0385)],[rd],[0]*3); MK.data.transform(Matrix.Translation((0,-RH_+.034,0)))
st=mat('screw',(.75,.70,.62),.45,.6); _s=[lathe('sc',[(0,-.01),(.030,-.01),(.030,.004),(.024,.011),(0,.012)],seg=28,m=st,sharp=40) for _ in(0,1)]
SC_=[]
for o,x in zip(_s,(-.30,.30)): o.data.transform(Matrix.Translation((x,0,.004))); SC_.append(o)
def slot():
    v=[];f=[]
    for x,a in((-.30,.35),(.30,-.6)):
        c,s_=math.cos(a),math.sin(a); k=len(v)
        for u_,w_ in((-.021,-.0045),(.021,-.0045),(.021,.0045),(-.021,.0045)): v.append((x+u_*c-w_*s_,u_*s_+w_*c,.0168))
        f.append((k,k+1,k+2,k+3))
    return mesh('slot',v,f,[mat('slot',(.05,.045,.045),.7)],[0,0])
SL_=slot()
base=mat('base',(0.,0.,0.),1.,spec=0.,emit=1.,ecol=(.0035,.0060,.0170))
for o in(PL,RK,MK,SL_,*SC_): o.hide_render=True
class Sw:
    def __init__(s,par,x,y):
        s.e=empty('s',par); s.x,s.y=x,y; s.o=[]
        for src in(PL,*SC_,SL_,RK,MK): o=link(bpy.data.objects.new('i',src.data)); o.parent=s.e; s.o.append(o)
        s.set(0,0,0,1,1)
    def set(s,z,rx,ry,tilt,on,show=True):
        s.e.location=(s.x,s.y,z); s.e.rotation_euler=(rx,ry,0)
        for i,o in enumerate(s.o): o.hide_render=not show; o.color=(on,0,0,1); 
        for o in s.o[4:]: o.rotation_euler=(-.15*tilt,0,0)
# ------------------------------------------------------------ the order: round the rim, then inwards
def ring(r):
    c=[(x,r) for x in range(-r,r+1)]+[(r,y) for y in range(r-1,-r-1,-1)]+[(x,-r) for x in range(r-1,-r-1,-1)]+[(-r,y) for y in range(-r+1,r)]; return c
ORD=[]; rr=random.Random(5)
for r in(2,1):
    c=ring(r); k=len(c)//4; w=[c[(j*k+i)%len(c)] for i in range(k) for j in(0,2,1,3)]; ORD+=w      # four sides at once
assert len(set(ORD))==24
u=np.arange(24)/23.; LAND=-1.25+(5.05+1.25)*(u**.80); LAND=[float(x) for x in LAND]           # seconds in the level's own time
LV=[]
for k in range(4):
    e=empty('lv'); L_=[Sw(e,x,y) for x,y in (ORD if k else ring(1)+ring(2))]; b=rings('base',[(2.5,.02,-TH)],[base]); b.parent=e; LV.append((e,L_,b))
FALL=1.05; OFF=2.92
def pose(sw,a,sc):
    "a: seconds after touching the floor; sc: size of this floor in the picture"
    if a<-FALL: sw.set(0,0,0,0,0,False); return
    if a<0: h=5.6*(1-((a+FALL)/FALL)**2)/sc; f=-a/FALL; sw.set(h,.9*f*sw.wx,.9*f*sw.wy,-1,0); return
    z=.16*abs(math.sin(math.pi*a/.17))*(1-a/.17) if a<.17 else 0; ck=smooth(a,.19,.25); o=smooth(a,.21,.62); push=-.035*math.sin(math.pi*min(1,max(0,(a-.17)/.13)))
    sw.set(z+push,0,0,-1+2*ck,o)
for e,L_,b in LV:
    for i,sw in enumerate(L_): r2=random.Random(i*7+1); sw.wx,sw.wy=r2.uniform(-1,1),r2.uniform(-1,1)
# ------------------------------------------------------------ light: a cool evening, one soft window
sl=bpy.data.lights.new('s','SUN'); so=link(bpy.data.objects.new('s',sl)); so.rotation_mode='QUATERNION'; so.rotation_quaternion=V((.30,-.20,-.93)).normalized().to_track_quat('-Z','Y'); sl.angle=math.radians(38); sl.specular_factor=.2; sl.energy=2.15; sl.color=(1.,.97,.93)
W.inputs[0].default_value=(.42,.50,.80,1); W.inputs[1].default_value=.42; cam=camera(70)
def update(t):
    t=(t+OFF)%DUR; cy=int(t//PD); t-=cy*PD; z=t/PD; z=z-.018*math.sin(TAU*z)
    for k,(e,L_,b) in enumerate(LV):
        sc=n**(z+1-k); e.scale=(sc,)*3
        if k==0: [sw.set(0,0,0,1,1) for sw in L_]; continue
        tt=t+(2-k)*PD; m_=-1 if (k+cy)%2 else 1
        for sw,la,(ox,oy) in zip(L_,LAND,ORD): sw.x,sw.y=(ox,oy) if m_>0 else (-oy,ox); pose(sw,tt-la,sc)
    el=math.radians(61); d=11.2; a=math.radians(0); tg=V((0,-.10,0)); aim(cam,tg+V((math.sin(a)*math.cos(el),-math.cos(a)*math.cos(el),math.sin(el)))*d,tg)
if __name__=='__main__': run(update,'/tmp/toy/lt')
