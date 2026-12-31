"""A ball of wool knits a jumper row by row, runs out, rolls away and pulls it all apart again. 14 s, 420 pictures, the last runs into the first.
python wool.py still <times> <pct> <spp>   |   anim <first> <end> <spp> [part parts]"""
import kit
from kit import *
from shoe import tube
S.view_settings.view_transform='Khronos PBR Neutral'; S.view_settings.look='None'; S.view_settings.exposure=0.; S.cycles.max_bounces=5
DUR=14.; SW,SH=.165,.128; NC,NR=23,26; ARM=16
# ------------------------------------------------------------ the jumper: which stitches, in which order
def cols(r):
    a=max(0,r-21); c=[k for k in range(a,NC-a)]
    if r<ARM: c=[k for k in c if k not in(4,18)]
    if r>=24: c=[k for k in c if abs(k-11)>3]
    return c
def place(r,c):
    x=(c-11)*SW; 
    if r<ARM and(c<4 or c>18): x+=math.copysign((ARM-r)*.017,x)
    return x,r*SH-NR*SH/2
def cream(r,c):
    d=abs(c-11)
    if r==1 or(r==23 and d<=3) or(r>23 and d==4): return True
    r-=3
    if r in(11,17): return d%2==0
    if r in(12,16): return True
    if r in(13,15): return d%4!=0
    if r==14: return d%4==2
    return False
ST=[(r,c) for r in range(NR) for c in (cols(r) if r%2==0 else cols(r)[::-1])]; N_=len(ST); PX=np.array([place(*q_) for q_ in ST])
TF=9.7; KEY=[(0,34),(1.,64),(3.,165),(5.5,325),(7.6,455),(TF,N_-1)]; UN0,UN1=11.45,13.75      # stitches done at a time; the pull
from scipy.interpolate import PchipInterpolator as PI
_f=PI([k[0] for k in KEY],[k[1] for k in KEY]); 
def done(t):
    if t<=TF: return float(_f(t))
    if t<UN0: return float(N_)
    u=min(1,(t-UN0)/(UN1-UN0)); return N_-(N_-KEY[0][1]+3.5)*(u*u*(3-2*u)*.7+.3*u) if t<UN1 else KEY[0][1]-3.5+3.5*(t-UN1)/(DUR-UN1)
def at_s(s): s=max(0,min(N_-1,s)); i=min(N_-2,int(s)); f=s-i; return PX[i]*(1-f)+PX[i+1]*f
def rad(s): p=min(1,max(0,s/N_)); return (.50**3*(1-p)+.10**3*p)**(1/3)
# where the ball is: on the row, then away over the right shoulder and down, then round to the start
G=np.arange(-1,DUR+1,1/240.); P0=[]
END=at_s(N_-1); START=at_s(KEY[0][1])
away=[(TF,*END),(TF+.35,END[0]-.70,END[1]+.12),(TF+.75,-2.50,.75),(TF+1.15,-2.62,-.75),(11.35,-2.42,-1.95),(11.9,-1.7,-2.65),(12.6,-.5,-2.80),(13.2,START[0]+.35,-2.75),(13.65,START[0]+.60,-2.25),(14.,*START)]
AX=PI([a[0] for a in away],[a[1] for a in away]); AY=PI([a[0] for a in away],[a[2] for a in away])
for g in G:
    t=g%DUR; P0.append(at_s(done(t)) if t<TF else (float(AX(t)),float(AY(t))))
P0=np.array(P0); k_=np.exp(-.5*(np.arange(-36,37)/9.)**2); k_/=k_.sum(); P1=np.stack([np.convolve(np.pad(P0[:,i],36,'edge'),k_,'valid') for i in(0,1)],1)
def bpos(t): return np.array([np.interp(t,G,P1[:,0]),np.interp(t,G,P1[:,1])])
Q=[]; q=Matrix.Identity(3)
for i in range(len(G)):
    Q.append(q.copy()); 
    if i+1<len(G):
        d=P1[i+1]-P1[i]; l=float(np.hypot(*d)); 
        if l>1e-7: q=Matrix.Rotation(l/rad(done(G[i]%DUR)),3,V((-d[1],d[0],0)).normalized()) @ q
# ------------------------------------------------------------ wool
def wool(name,c,scale=1.):
    m=mat(name,c,.85,sheen=.5); q=N(m); co=q.n('ShaderNodeTexCoord').outputs['Object']; nz=q.n('ShaderNodeTexNoise',{'Vector':co,'Scale':90.*scale,'Detail':3.}).outputs[0]; q.bump(nz,.55,.010); return m
RED=wool('red',(.80,.105,.030)); CRM=wool('crm',(.90,.83,.70)); TEAL=wool('teal',(.03,.30,.33)); MUS=wool('mus',(.86,.50,.07))
def hidden(o): o.hide_render=True; return o
def leaf(m,name):
    "one stitch: two plump strands leaning together, each twisted from three threads"
    v=[];f=[]; nl,ns=22,18
    for sx in(-1,1):
        b=len(v)
        for i in range(nl):
            u=i/(nl-1); w=math.sin(math.pi*min(1,max(0,.04+.92*u)))**.55; x=sx*(.006+.066*u); y=-.088+.185*u; z=.030+.012*math.sin(math.pi*u)
            for j in range(ns):
                a=TAU*j/ns; r=.043*w*(1+.10*abs(math.cos(1.5*(a+sx*u*4.2)))-.05); v.append((x+r*math.cos(a)*.93,y+r*math.cos(a)*-.34*sx,z+r*math.sin(a)*.95))
        for i in range(nl-1): f+=[(b+i*ns+j,b+i*ns+(j+1)%ns,b+(i+1)*ns+(j+1)%ns,b+(i+1)*ns+j) for j in range(ns)]
        f+=[tuple(b+j for j in reversed(range(ns))),tuple(b+(nl-1)*ns+j for j in range(ns))]
    return hidden(mesh(name,v,f,[m],sharp=80))
LR,LC_=leaf(RED,'lr'),leaf(CRM,'lc')
def inst(src,par,x,y,z=0,rot=(0,0,0),s=1.):
    o=link(bpy.data.objects.new('i',src.data)); o.parent=par; o.location=(x,y,z); o.rotation_euler=rot; o.scale=(s,)*3; return o
SO=[inst(LC_ if cream(r,c) else LR,None,PX[i][0],PX[i][1],0) for i,(r,c) in enumerate(ST)]
def woolball(m,seed,n=64,th=.050,m2=None):
    r=np.random.default_rng(seed); obs=[ball('c',0,0,0,.95,m,1.,seg=32)]
    for i in range(n):
        ax=V(r.normal(size=3)).normalized(); e=ax.orthogonal().normalized(); g=ax.cross(e); off=r.uniform(-.55,.55)*.55; k=r.uniform(0,TAU); R_=math.sqrt(1-off*off)*(.965+.035*r.uniform()+(.014 if m2 and i%6==1 else 0)); pts=[]
        for a in np.linspace(0,TAU*1.02,60): pts.append(tuple(e*math.cos(a+k)*R_+g*math.sin(a+k)*R_+ax*(off+.05*math.sin(2*a))))
        obs.append(tube('w',pts,th,m2 if m2 and i%6==1 else m,seg=8))
    bpy.ops.object.select_all(action='DESELECT')
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active=obs[0]
    for o in obs:
        bpy.context.view_layer.objects.active=o
        for md in list(o.modifiers): bpy.ops.object.modifier_apply(modifier=md.name)
    bpy.context.view_layer.objects.active=obs[0]; bpy.ops.object.join(); return obs[0]
BL=woolball(wool('redb',(.80,.105,.030),.5),3,m2=wool('crmb',(.90,.83,.70),.5)); BL.rotation_mode='QUATERNION'
FL=mat('floor',(.42,.60,.66),.75); box('fl',0,0,-.2,60,60,.2,FL,b=0)
# around it: two more balls, two wooden needles, buttons
b2=woolball(TEAL,5); b2.scale=(.62,)*3; b2.location=(-2.05,-4.55,.62); b3=woolball(MUS,8); b3.scale=(.50,)*3; b3.location=(-.80,-4.95,.50)
WD=mat('needle',(.70,.42,.19),.45,coat=.3)
for i,(x,y,a) in enumerate([(1.55,-4.25,2.72),(1.65,-4.15,.52)]):
    e=empty('nd'); e.location=(x,y,.05+.085*i); e.rotation_euler=(0,0,a); tube('n',[(q_,0,0) for q_ in np.linspace(-1.35,1.25,30)],.042,WD).parent=e; ball('k',-1.38,0,.0,.10,mat('knob',(.95,.92,.85),.3,coat=.4),1.).parent=e
def button(x,y,r,c):
    m=mat('bt%.2f'%x,c,.3,coat=.4); o=lathe('b',[(0,.03),(r*.72,.03),(r*.80,.055),(r*.95,.055),(r,.03),(r,.0),(0,0)],seg=48,m=m); o.location=(x,y,.001); D_=mat('hole',(.05,.06,.08),.8)
    for j in range(4): a=TAU*j/4+.6; cyl('h',x+r*.22*math.cos(a),y+r*.22*math.sin(a),.030,r*.085,.004,D_,b=0,seg=16)
for b in[(-2.2,3.05,.16,(.92,.88,.78)),(-1.70,3.35,.12,(.86,.50,.07)),(2.25,2.75,.13,(.03,.30,.33)),(1.9,3.3,.15,(.92,.88,.78))]: button(*b)
TH=mesh('th',[(0,0,0)]*(40*8),[(i*8+j,i*8+(j+1)%8,(i+1)*8+(j+1)%8,(i+1)*8+j) for i in range(39) for j in range(8)],[RED])
def rope(P,r=.026):
    P=np.array(P); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]); u=np.linspace(0,max(L[-1],1e-6),40); P=np.stack([np.interp(u,L,P[:,i]) for i in range(3)],1); T_=np.gradient(P,axis=0); T_/=np.maximum(np.linalg.norm(T_,axis=1),1e-9)[:,None]; n=np.cross(T_,[0,0,1.]); n/=np.maximum(np.linalg.norm(n,axis=1),1e-6)[:,None]; b=np.cross(T_,n); a=TAU*np.arange(8)/8
    v=(P[:,None]+r*(np.cos(a)[None,:,None]*n[:,None]+np.sin(a)[None,:,None]*b[:,None])).reshape(-1,3); TH.data.vertices.foreach_set('co',v.astype('f4').ravel()); TH.data.update()
_dn=np.array([done(g%DUR) for g in G]); UPT=np.interp(np.arange(N_),_dn[(G>=0)&(G<=TF)],G[(G>=0)&(G<=TF)],left=-9)
sl=bpy.data.lights.new('s','SUN'); so=link(bpy.data.objects.new('s',sl)); so.rotation_mode='QUATERNION'; so.rotation_quaternion=V((.55,-.32,-.74)).normalized().to_track_quat('-Z','Y'); sl.angle=.08; sl.color=(1.,.93,.82); sl.energy=2.7
W.inputs[0].default_value=(.66,.80,1.,1); W.inputs[1].default_value=.60
cam=camera(55)
def update(t):
    t=t%DUR; s=done(t); un=t>=UN0; b=bpos(t); R=rad(s if t<TF or un else N_); i_=int(np.searchsorted(G,t)); z=0.
    if TF<t<UN0: z=abs(math.sin((t-TF)*7))*.16*max(0,1-(t-TF)/.9)
    lay=.055*(1-float(smooth(t,TF,TF+.3))) if t<UN0 else 0
    BL.location=(b[0],b[1],R*1.0+z+lay); BL.scale=(R/1.04,)*3; BL.rotation_quaternion=Q[i_].to_quaternion()
    for i,o in enumerate(SO):
        if i>s-.4: o.hide_render=True; continue
        o.hide_render=False; u=1 if un else min(1,max(0,(t-UPT[i])/.26)); g=1+.35*math.sin(math.pi*u)*(1-u); w=0.
        if un: w=max(0,1-(s-i)/9)
        o.scale=(1-.25*w,1-.45*w,max(.15,(u*(2-u))*g*(1+.6*w)))
    a=at_s(min(N_-1,s-1)); 
    TH.data.materials[0]=CRM if cream(*ST[int(max(0,min(N_-1,s-1)))]) else RED
    if un or t>TF:
        slack=1-float(smooth(t,UN0-.15,UN0+.25)); d=b-a; w_=float(smooth(t,TF,TF+.8)); c_=(a+b)/2*(1-w_*slack)+np.array([-2.75,1.60])*w_*slack; pt=[]
        for u in np.linspace(0,1,24): p=(1-u)**2*a+2*u*(1-u)*c_+u*u*b; pt.append((p[0],p[1],.05+.075*min(1,6*u)*min(1,6*(1-u))+(R*.9-.05)*u*u+(.05*math.sin(math.pi*u) if un else 0)))
        rope(pt)
    else: rope([(*at_s(s-3+3*u),.045) for u in np.linspace(0,1,8)]+[(b[0],b[1],.06)])
    z_=float(smooth(t,.6,8.0))*(1-float(smooth(t,12.,13.95))); D=3.9+9.7*z_; tg=V((b[0]*(1-z_)*.92,(b[1]+.25)*(1-z_)-.52*z_,.1)); el=math.radians(50+14*z_); az=math.radians(-90-16*(1-z_)); aim(cam,tg+V((math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el)))*D,tg)
if __name__=='__main__': run(update,'/tmp/toy/wl')
