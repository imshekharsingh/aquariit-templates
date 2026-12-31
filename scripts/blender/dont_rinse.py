"""Don't rinse after brushing (Turns Out): water tears the see-through mint coat off a tooth; spit, stop, and it stays on. 1 unit = about 1 mm on the teeth, 1 cm at the basin (BX).
Moves in state(), camera in CK. Honest: rinsing washes the fluoride away; nothing about holes or cures. The bare tooth is matt and clean, never brown."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from c3_table import *
import sdf
bpy.data.objects.remove(bpy.data.objects['table'])
FPS_=24; e=smooth; E,C,U=sdf.ell,sdf.cap,sdf.U; BX=130.
CUTS=[0,5.75,8.2,11.65,15.25,17.4]; NS=len(CUTS)-1
def reveal(m):
    "a tooth that is glossy under its coat and matt where the water has bared it (EDGE = height of the coat's torn rim)"
    k=N(m); z=k.n('ShaderNodeSeparateXYZ',{'Vector':k.n('ShaderNodeNewGeometry').outputs['Position']}).outputs[2]; v=k.n('ShaderNodeValue'); v.outputs[0].default_value=20.
    b=k.math('MINIMUM',k.math('MAXIMUM',k.math('MULTIPLY',k.math('SUBTRACT',z,v.outputs[0]),1.6),0.),1.)
    nz=k.n('ShaderNodeTexNoise',{'Vector':k.n('ShaderNodeTexCoord').outputs['Object'],'Scale':.9,'Detail':4.}).outputs[0]; dull=k.ramp(nz,[(.35,(.62,.58,.50)),(.65,(.72,.68,.60))])
    mx=k.n('ShaderNodeMix'); mx.data_type='RGBA'; ci=[i for i in mx.inputs if i.type=='RGBA']; ci[0].default_value=(.97,.96,.93,1); k.l(dull,ci[1]); k.l(b,mx.inputs[0]); k.l([o for o in mx.outputs if o.type=='RGBA'][0],k.b.inputs['Base Color'])
    k.l(k.math('ADD',k.math('MULTIPLY',b,.66),.17),k.b.inputs['Roughness']); k.l(k.math('SUBTRACT',1.,b),k.b.inputs['Coat Weight']); return v
def glaze(n,lo,hi):
    m=mat(n,(.16,.80,.64),.05,coat=1.,coat_r=.02); k=N(m); lw=k.n('ShaderNodeLayerWeight',{'Blend':.42}).outputs[1]; k.l(k.math('ADD',k.math('MULTIPLY',k.math('POWER',lw,1.6),hi-lo),lo),k.b.inputs['Alpha']); return m
GLZ=glaze('glaze',.05,.95); GLR=glaze('glazer',.05,.97); GUM=mat('gum',(.80,.20,.20),.3,coat=.6,sss=.3); WAT=mat('water',(.72,.92,1.),.0,trans=1.,ior=1.33); clear(WAT)
XS=(-18.6,-12.4,-6.2,0,6.2,12.4,18.6); YS=lambda x:.024*x*x
def tooth(g=0):
    f=U(1.5,sdf.rbox((0,0,2.4),(2.4,2.4,3.0),1.5),*[E((sx*1.15,sy*1.05,5.0),(1.2,1.2,.95)) for sx in(-1,1) for sy in(-1,1)]); return sdf.off(sdf.sub(.5,f,E((0,0,6.5),(.8,.75,.8))),g)
EDGE={}; SHELL={}
for x in XS:
    m=mat('tm%d'%x,(.97,.96,.93),.18,coat=1.,coat_r=.04,sss=.25); EDGE[x]=reveal(m)
    o=sdf.sculpt('t',tooth(),(-3.4,-3.4,-2),(3.4,3.4,7.4),.09,m); s=sdf.sculpt('g',sdf.sub(.05,tooth(.34),tooth(.06)),(-3.6,-3.6,-1),(3.6,3.6,7.8),.09,GLZ); SHELL[x]=s
    for q in(o,s): q.location=(x,YS(x),0); q.rotation_euler=(0,0,math.radians(-x*1.2))
sdf.sculpt('gum',U(2.2,*[E((x,YS(x),-1.4),(4.1,3.3,2.7)) for x in(-24.8,)+XS+(24.8,)],sdf.rbox((0,4,-14),(30,7.0,12.5),2.5)),(-28,-4.4,-22),(28,16,2.4),.2,GUM)
LIVE=[]
def live(n,f,lo,hi,res,m,loc=(0,0,0),rz=0.):
    o=sdf.sculpt(n,f,lo,hi,res,m)
    if o: o.location=loc; o.rotation_euler=(0,0,rz); LIVE.append(o)
def coat(x,p,t):
    "the torn coat: its rim runs down the tooth, thick and wavy, and it leaves in runs over the gum. p 0 whole .. 1.4 gone"
    SHELL[x].hide_render=p>0; EDGE[x].outputs[0].default_value=20. if p<=0 else 7.6-9.*p
    if p<=0 or p>=1.22: return
    ed=7.6-9.*p; w=min(1.,p*4)
    rim=lambda q: q[:,2]-(ed+w*(.75*np.sin(q[:,0]*2.1+.6+x)+.45*np.sin(q[:,0]*4.3+q[:,1])+.25*q[:,0]))
    d=max(0.,p-.45)*7.; runs=[C((a,-2.75,1.6-max(0,p-.9)*9),(a+.1,-3.05,1.4-d*b),.30,.42) for a,b in((-1.6,.75),(-.2,.5),(1.3,1.))] if p>.45 else []
    live('coat',sdf.inter(.35,sdf.sub(.05,U(.5,tooth(.34+.06*w),*runs),tooth(.03)),rim),(-3.8,-4.0,-8),(3.8,3.8,8.2),.10,GLR,(x,YS(x),0),math.radians(-x*1.2))
rr=np.random.default_rng(3); ARM=[(rr.uniform(0,2*math.pi),rr.uniform(2.2,3.8),rr.uniform(0,1),rr.uniform(.0,.9)) for _ in range(18)]; DROP=[(rr.uniform(0,2*math.pi),rr.uniform(5,15),rr.uniform(6,17),rr.uniform(0,1),rr.uniform(.09,.30)) for _ in range(46)]
DR=[lathe('dr',[(math.sin(u)*d[4],-math.cos(u)*d[4]) for u in np.linspace(0,math.pi,14)],m=WAT,seg=20,sharp=180) for d in DROP]
def stream(x,t,on):
    "an arc of water from the right that lands on the tooth at x; on 0..1 = how far it has come"
    y=YS(x); sx=11.5+x*.5; A=lambda q:(x+(sx+3-x)*(1-q),y-.4*(1-q),6.+7.6*(1-q*q)); W=lambda q:.95-.12*q+.09*math.sin(q*15-t*26)+.05*math.sin(q*31-t*41); qs=[q for q in np.linspace(-.35,.95,22) if q<on*1.3-.35+.01]
    if len(qs)<2: return
    p=[C(A(q),A(q+.062),W(q),W(q+.062)) for q in qs]
    if on>=1:
        p+=[E((x,y,6.05),(2.3,2.1,.55))]
        for a,L,ph,z in ARM:
            u=(t*3.2+ph)%1; l=L*(.45+.75*u); p.append(C((x+.6*math.cos(a),y+.6*math.sin(a),6.1),(x+l*math.cos(a),y+l*.9*math.sin(a),6.5+z*math.sin(math.pi*u)-.30*l*u),.42,.17*(1-.6*u)))
    live('stream',U(.55,*p),(x-5,y-5,4.2),(sx+4,y+5,17.5),.12,WAT)
def drops(x,t,t0,t1):
    for o,(a,v,w,ph,s) in zip(DR,DROP):
        T_=.62; n=math.floor((t+ph*T_)/T_); u=(t+ph*T_)-n*T_; b=t-u; o.hide_render=not(t0<=b<t1); aa=a+n*1.7; o.location=(x+v*math.cos(aa)*u,YS(x)+v*.7*math.sin(aa)*u,6.3+w*u-45*u*u)
# ---------- the basin: spit goes in, the glass comes down, the mouthwash waits
CER=mat('cer',(.90,.87,.80),.12,coat=1.,coat_r=.04); CHR=mat('chr',(.8,.8,.8),.15,1.); MINT=mat('mint',(.35,.85,.72),.4,coat=.4,sss=.25); BR=mat('brush',(1.,.33,.03),.25,coat=.8); BRI=mat('bri',(.95,.94,.90),.6)
B=empty('B'); B.location=(BX,0,0)
f=sdf.sub(1.6,sdf.rbox((0,2,-7.5),(30,19,7.5),2.),E((-5,-1,3.),(16.5,13.,12.5))); bs=sdf.sculpt('basin',f,(-31,-18,-15.2),(31,22,.4),.28,CER,B)
dn=lathe('drain',[(0,-9.25),(1.9,-9.25),(2.2,-9.05),(2.5,-9.25),(2.5,-9.7),(0,-9.7)],m=mat('drn',(.55,.57,.58),.38,1.),seg=64); dn2=lathe('hole',[(0,-9.2),(1.5,-9.2),(1.5,-9.3),(0,-9.3)],m=mat('dk',(.02,.025,.03),.6),seg=64); dn2.location=(-5,-1,0); dn2.parent=B; dn.location=(-5,-1,0); dn.parent=B
glm=mat('glass',(.86,.95,.97),.03,coat=1.,coat_r=.02); k=N(glm); lw=k.n('ShaderNodeLayerWeight',{'Blend':.35}).outputs[1]; k.l(k.math('ADD',k.math('MULTIPLY',k.math('POWER',lw,2.),.75),.07),k.b.inputs['Alpha'])
GS=empty('GS',B); g=lathe('tumbler',[(0,0),(3.0,0),(3.2,.3),(3.75,10.4),(3.6,10.55),(3.45,10.4),(2.95,.9),(0,.8)],m=glm,seg=96,sharp=60); g.parent=GS
wl=lathe('wl',[(0,.85),(2.9,.95),(3.28,6.8),(0,6.8)],m=WAT,seg=96,sharp=60); wl.parent=GS
BS=empty('BS',B); h=tube('hd',[(-9,0,.55),(-2,0,.7),(4,0,.6),(9,0,.75)],.55,BR,24); h.parent=BS; hh=rbox('hh',4.2,1.5,.6,.6,BR,.2,8); hh.location=(8.6,0,.6); hh.parent=BS
for i in range(9):
    for j in range(3): o=lathe('bt',[(0,0),(.2,0),(.2,1.25),(0,1.3)],m=BRI,seg=12); o.location=(6.9+.42*i,-.45+.45*j,1.1); o.parent=BS
BS.location=(-13,15.5,0); BS.rotation_euler=(0,0,math.radians(8))
MW=mat('mw',(.34,.12,.66),.05,trans=.75,ior=1.35,coat=1.); BO=empty('BO',B); b_=lathe('bottle',[(0,0),(3.6,0),(4.1,.5),(4.1,10.5),(3.6,12.4),(1.9,13.8),(1.8,15.2),(0,15.2)],m=MW,seg=96,sharp=50); b_.parent=BO; b_=lathe('cap',[(0,14.6),(2.2,14.6),(2.3,14.8),(2.3,17.6),(2.1,17.9),(0,17.9)],m=CER,seg=96,sharp=50); b_.parent=BO; b_=lathe('label',[(4.12,3.),(4.14,3.),(4.14,9.4),(4.12,9.4)],m=BRI,seg=96); b_.parent=BO
def spit(t):
    "one dollop of foam falls in, flattens and slides to the drain"
    q=t-6.12
    if q<0 or t>8.3: return
    q0=min(1,q/.22); z=14*(1-q0*q0); k=e(q,.2,.42); sl=e(q,.45,2.0); bx=-5+6.8*(1-sl)*1.; by=-1.-4.2*(1-sl)
    ell=((bx+5)/16.5)**2+((by+1)/13.)**2; bz=3-12.5*math.sqrt(max(0,1-ell)); s=1-.45*sl; c=(bx,by,bz+.7*s+z)
    r_=[E(c,(2.1*s*(1+.55*k),2.0*s*(1+.45*k),1.75*s*(1-.45*k)))]+[E((c[0]+1.7*s*(1+.6*k)*math.cos(a),c[1]+1.6*s*(1+.5*k)*math.sin(a),c[2]-.2*k*s+.3*math.sin(a*3)),(.95*s,.9*s,.8*s*(1-.3*k))) for a in np.linspace(0,2*math.pi,8)[:-1]]
    if sl>.02: r_.append(C((c[0],c[1],c[2]-.4),(c[0]+4*(sl if sl<.5 else 1-sl)*1.2,c[1]-3*(sl if sl<.5 else 1-sl)*1.2,c[2]+.1),1.0*s,.35))
    live('foam',U(.6,*r_),(c[0]-6,c[1]-6,c[2]-3),(c[0]+7,c[1]+5,c[2]+4),.11,MINT,(BX,0,0))
CK_=empty('CK_',B); CK_.location=(17.5,21.0,14.5); o=lathe('face',[(0,0),(6.0,0),(6.0,.8),(0,.8)],m=BRI,seg=128,sharp=60); o.rotation_euler=(math.radians(90),0,0); o.parent=CK_; o.location=(0,.8,0); o=lathe('ringc',[(5.8,-.2),(6.7,-.2),(6.9,.2),(6.9,1.2),(5.8,1.2)],m=BR,seg=128,sharp=60); o.rotation_euler=(math.radians(90),0,0); o.parent=CK_; o.location=(0,.8,0)
INK_=mat('inkc',(.03,.05,.07),.5)
for i in range(12): o=rbox('tk',.34 if i%3 else .5,1.0 if i%3 else 1.4,.12,.1,INK_,.03,4); an=i*math.pi/6; o.rotation_euler=(math.radians(90),an,0); o.location=(4.9*math.sin(an),-.05,4.9*math.cos(an)); o.parent=CK_
def hand(n,L,w,y): h_=empty(n,CK_); q_=rbox(n+'b',w,L,.2,w/2.1,INK_ if n=='HH' else BR,.05,6); q_.rotation_euler=(math.radians(90),0,0); q_.location=(0,y,L/2-.5); q_.parent=h_; return h_
HH=hand('HH',3.3,.75,-.2); HM=hand('HM',4.9,.5,-.5)
WALL=mat('bgm',(.10,.34,.50),.8)
def sweep(): return mesh('sweep',[(x,y,z) for y,z in [(-90,-30),(40,-30)]+[(40+40*math.sin(a),10-40*math.cos(a)) for a in np.linspace(.05,math.pi/2,30)]+[(80,160)] for x in(-260,380)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(32)],[WALL],sharp=60)
sweep(); light(k=2.); area('front',(6,-40,26),(0,0,4),22,5200,(1,.98,.95)); area('back',(0,40,40),(0,60,10),40,9000,(1,.95,1)); bg.inputs[0].default_value=(.85,.93,1,1)
SUN0=sun.energy; BK_=area('bkey',(BX-28,-20,46),(BX,0,0),22,12000,(1,.97,.92)); area('bback',(BX+10,30,50),(BX,60,5),50,12000,(.85,.95,1))
MOON=lathe('moon',[(0,0),(2.3,0),(2.3,.2),(0,.2)],m=mat('moon',(1,1,1),.9,emit=2.6,ecol=(1.,.95,.78)),seg=96); MOON.rotation_euler=(math.radians(90),0,0)
LT={o.name:(o,o.data.energy,tuple(o.data.color)) for o in S.objects if o.type=='LIGHT'}
def dusk(u):
    "evening, then night, while the coat stays on: u in seconds, or None for daylight"
    ev=0. if u is None else e(u,-.3,.9); ni=0. if u is None else e(u,1.1,2.5); mix=lambda a,b,w: tuple(x+(y-x)*w for x,y in zip(a,b))
    WALL.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*mix(mix((.10,.34,.50),(.62,.26,.16),ev),(.018,.045,.13),ni),1)
    for n in('key','kick','front','back','sun'):
        o,en,c=LT[n]; o.data.energy=en*(1+(.5 if n=='back' else .38)*ev)*(1-.80*ni); o.data.color=mix(mix(c,(1.,.60,.32) if n=='back' else (1.,.93,.87),ev),(.55,.72,1.),ni)
    bg.inputs[1].default_value=.6*(1-.65*ni); MOON.hide_render=u is None; u=u or 0; b=MOON.active_material.node_tree.nodes['Principled BSDF']
    if u<1.25: MOON.location=(-5.,39,10.5-15.5*(u/1.25)**1.3); b.inputs['Emission Color'].default_value=(1.,.42,.10,1)      # the sun goes down
    else: q=(u-1.25)/2.2; MOON.location=(-9+16*q,39,-5+15*math.sin(min(1,q*1.15)*math.pi/2)); b.inputs['Emission Color'].default_value=(1.,.95,.78,1)      # the moon comes up
GL_=area('glint',(0,-26,22),(0,0,4),5,0,(1,1,1),sy=26); GL_.rotation_mode='XYZ'
K=lambda *a:a
CK={0:[K(0,(3,-41,16),(.2,0,7.4),62),K(2.6,(3,-43,16.6),(.4,0,7.7),61),K(3.7,(5,-50,18),(2.4,0,8.0),58),K(5.75,(5.5,-52,18.5),(2.6,0,8.2),58)],
 1:[K(5.75,(BX-6,-56,47),(BX+3,1,10.5),50),K(8.2,(BX-4,-53,43),(BX+4,2,11.),50)],
 2:[K(8.2,(-13,-40,14),(-8.6,0,7.6),58),K(11.65,(8,-40,15),(5.4,0,7.6),58)],
 3:[K(11.65,(BX+6,-46,20),(BX+12.3,14,13.),56),K(15.25,(BX+9,-44,19),(BX+12.3,14,13.),56)],
 4:[K(15.25,(1,-39,15),(0,0,7.4),58),K(17.4,(2,-45,16.5),(0,0,7.8),58)]}
KS={n:[spline([q[0] for q in c],[np.ravel(q[i]) for q in c]) for i in range(1,4)] for n,c in CK.items()}
FOC={0:(0,-2,5),1:(BX+2,0,1),2:None,3:(BX+13,14,6),4:(0,-2,5)}
def camera_(t,n):
    p,g_,l=[k(t) for k in KS[n]]; f=FOC[n] or (float(g_[0]),-2,5); view(p,g_,float(l[0]),f,1.0 if n in(0,2,4) else .9,-2 if n in(0,2) else 0)
def hop(t,t0,h=.5): u=t-t0; return h*abs(math.sin(u*13))*math.exp(-9*u) if u>0 else 0.
def state(t,live_=True):
    n=max(i for i in range(NS) if t>=CUTS[i]); u=t-CUTS[n]
    # the glass: tipped as it poured, upright by the time it lands
    q=e(t,6.35,7.05); GS.location=(13.5+17*(1-q),15.5-3*(1-q),9*(1-q)**1.3+hop(t,7.05)); GS.rotation_euler=(0,math.radians(-62*(1-e(t,6.3,6.95))),0); a=(.16*math.exp(-3.2*(t-7.05))*math.sin(15*(t-7.05)) if t>7.05 else 0); wl.rotation_euler=(0,a,0)
    s=e(t,11.75,12.2); o=e(t,13.55,14.6); BO.location=(7+24*(1-s),13.5,hop(t,12.2,.3))
    if n!=3: BO.location.x=200
    if n==3: GS.location=(300,0,0)
    sw=e(t,13.45,15.0) if n==3 else 0; so.rotation_quaternion=Vector((.80-1.5*sw,.55 if n==3 else -.55,-.62)).to_track_quat('-Z','Y'); CK_.location.z=14.5 if n==3 else 300; sun.energy=3.9 if n==3 else SUN0; sun.color=(1,.96-.10*sw,.90-.30*sw); BK_.data.energy=4200-2000*sw if n==3 else 12000
    a=-sw*2*math.pi*4-t*.02; HM.rotation_euler=(0,-a+.9,0); HH.rotation_euler=(0,-a/12-1.1,0)
    GL_.data.energy=7000*math.sin(math.pi*max(0,min(1,u/3.4 if n==2 else min(.5,u/1.9)))) if n in(2,4) else 0; GL_.location.x=(-20+30*u/3.4) if n==2 else (-16+30*u/1.9)
    dusk(u if n==2 else None)
    if n==3: sun.energy=3.9; sun.color=(1,.96-.10*sw,.90-.30*sw)
    if n==2: GL_.data.energy=9000*e(u,1.0,2.0); GL_.data.color=(.62,.78,1.); GL_.location.x=-16+34*e(u,.9,3.45)
    else: GL_.data.color=(1,1,1)
    if live_:
        for o_ in LIVE: d=o_.data; bpy.data.objects.remove(o_); bpy.data.meshes.remove(d)
        LIVE.clear(); tx=6.2*e(t,2.85,3.45); w=n==0
        for x in XS: SHELL[x].hide_render=False; EDGE[x].outputs[0].default_value=20.
        if w:
            coat(0,1.4*(max(0,t-.28)/2.0)**.8,t); coat(6.2,1.4*(max(0,t-3.35)/2.0)**.8,t); stream(tx,t,min(1.,.55+t/.45)); drops(tx,t,.22,5.8)
        else:
            for o_ in DR: o_.hide_render=True
        if n==1: spit(t)
    return n
MOV=[CAM,GS,BO,wl,HH,HM,MOON]
def frame(f,pct,spp,path_):
    for o in MOV+[cd]: o.animation_data_clear()
    T=f/FPS_; n=max(i for i in range(NS) if T>=CUTS[i]-1e-6)
    for d in(-1,1):
        t=max(CUTS[n],min(CUTS[n+1]-1e-3,T+d*.25/FPS_)); state(t,False); camera_(t,n)
        for o in MOV: key(o,f+d*.25,'location','rotation_quaternion' if o.rotation_mode=='QUATERNION' else 'rotation_euler')
        cd.keyframe_insert('lens',frame=f+d*.25)
    state(min(CUTS[n+1]-1e-3,max(CUTS[n],T))); S.frame_set(f); S.render.resolution_percentage=pct; S.cycles.samples=spp; S.render.filepath=path_; q=time.time(); bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-q,1),flush=True)
if __name__=='__main__':
    bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'; S.render.use_motion_blur=True; S.render.motion_blur_shutter=.35; S.cycles.transparent_max_bounces=16
    a=sys.argv[1:]; base=os.environ.get('BL_OUT','/tmp/w')
    if a[0]=='still': fr=[round(float(x)*FPS_) for x in a[1].split(',')]; pct,spp,o=int(a[2]),int(a[3]),f'{base}/still_rinse'
    else: p,m=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); fr=range(int(a[1])+p,int(a[2]),m); pct,spp,o=int(os.environ.get('BL_PCT','100')),int(a[3]),f'{base}/fr_dont_rinse'
    os.makedirs(o,exist_ok=True)
    for f in fr:
        path=f'{o}/f{f:04d}.png'
        if a[0]=='still' or not os.path.exists(path): frame(f,pct,spp,path)
