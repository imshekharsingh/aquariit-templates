"""Is a stronger robot vacuum worth it?  python3 rv.py still <t,..> <pct> [spp] | anim <a> <b> <spp> <part> <parts>"""
import sys,os,time,shutil; ARGV=sys.argv; sys.argv=[ARGV[0]]; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'techlook'))
from pad_parts import *
from soft import woven,cushion,loop
FPS=24; DUR=28.1; N_=round(DUR*FPS); e=lambda t,a,b: float(smooth_np((t-a)/(b-a))); mix=lambda a,b,k: np.array(a,float)*(1-k)+np.array(b,float)*k
def names(): return set(s.collection.objects)
n0=names()
m_=nbump(mat('swd',TEAL,.42,coat=.25,coat_r=.3),60,.08,.005); th=np.linspace(0,math.pi/2,24); pf=[(-70.,0.)]+[(16+12*math.sin(q),12*(1-math.cos(q))) for q in th]+[(28.,80.)]; SW=mesh('sw_',[(x,y,z) for y,z in pf for x in(-90,90)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pf)-1)],[m_])
lamp((0,-3,1),k=.90); area('wallglow',(6,11,10),(3,26,9),5,420,(1,.62,.32))
def show(E,on): [setattr(o,'hide_render',not on) for o in E.children_recursive]
def group(name):
    "everything made between group(name) and .done() hangs on one empty"
    E=empty(name); q=names()
    def done(): [setattr(o,'parent',E) for o in names()-q-{E} if o.parent is None]; return E
    return done
def far(tgt,az,el,wide,foc=None,fs=.9,dist=55.):
    "a long lens from far away: near and far things keep their size; wide = how much of the desk fits across"
    a_,b_=math.radians(az),math.radians(el); T_=np.array(tgt,float); shoot(T_+dist*np.array((math.sin(a_)*math.cos(b_),-math.cos(a_)*math.cos(b_),math.sin(b_))),T_,20.25*dist/wide,foc or tuple(tgt),fs)
def hop(t,a,b,n,h=.22): u=min(max((t-a)/(b-a),0),1)*n; i=min(int(u),n-1); v=u-i; w=v*v*(3-2*v); return (i+w)/n, h*4*v*(1-v)
CRM=sm('crm',(.90,.84,.72),.42,.25); BODY=sm('rvb',(.040,.046,.056),.40,.3); INS=mat('ins',(.16,.17,.18),.42,.6); FT_=bpy.data.fonts.load(f'{HERE}/../../cover/InterDisplay-Bold.otf'); INK=mat('ink',(.03,.04,.05),.6); GLS=mat('jar',(.97,.99,1.),.02,trans=1.,ior=1.32); SAND=nbump(mat('sand',(.92,.60,.22),.9),40,.6,.03); RUG=mat('rug',(.86,.78,.64),.95,sheen=.5); WOOD_=mat('wd',(.62,.32,.13),.42,coat=.3)
R_=np.random.default_rng(3)
def word(t,size,m,loc,rx=math.pi/2):
    q=bpy.data.curves.new('wd','FONT'); q.body=t; q.font=FT_; q.size=size; q.align_x='CENTER'; q.align_y='CENTER'; q.extrude=.008; q.materials.append(m); o=link(bpy.data.objects.new('wd',q)); o.location=loc; o.rotation_euler=(rx,0,0); return o
def fine(m,lo,hi,sc=3.):
    "a moulded product surface: a grain too small to count and a shine that is not the same everywhere"
    k=N(m); co=k.n('ShaderNodeTexCoord').outputs['Object']; k.l(k.ramp(k.n('ShaderNodeTexNoise',{'Vector':co,'Scale':sc,'Detail':5.}).outputs[0],[(.3,(lo,)*3),(.7,(hi,)*3)]),k.b.inputs['Roughness']); return nbump(m,210,.10,.0016)
RVD=fine(mat('rvd',(.020,.023,.029),.30,.0,coat=.35,coat_r=.12),.30,.44); RVL=fine(mat('rvl',(.82,.79,.73),.28,0,coat=.35,coat_r=.12),.28,.40); ALU=mat('alu',(.62,.63,.65),.26,1.,aniso=.7); GAP=mat('gap',(.004,.004,.005),.9)
area('soft',(-4.5,9,10),(0,0,0),7,260,(1,.93,.84),sy=1.6)
SLT=mat('slt',(.01,.012,.016),.08,coat=1.)
def ring(r,z,a0,a1,w,m,n='rg'): return tube(n,[(r*math.cos(a),r*math.sin(a),z) for a in np.linspace(a0,a1,90)],w,m,seg=10)
def robot(n,m,m2,ms):
    d_=group(n); lathe('rb',[(0,.80),(1.74,.80),(1.79,.785),(1.80,.75),(1.80,.20),(1.74,.14),(0,.14)],m=m,seg=200)
    a=math.radians(8); P=[(1.80+.0,.17),(1.90,.17),(1.93,.21),(1.93,.66),(1.90,.70),(1.80,.70)]; N_=120; th=np.linspace(math.pi+a,2*math.pi-a,N_); v=[(q*math.cos(b),q*math.sin(b),z) for b in th for q,z in P]; k=len(P); f=[(x*k+y,x*k+(y+1)%k,(x+1)*k+(y+1)%k,(x+1)*k+y) for x in range(N_-1) for y in range(k)]+[tuple(range(k))[::-1],tuple((N_-1)*k+y for y in range(k))]; o=mesh('bump',v,f,[m]); [setattr(p,'use_smooth',True) for p in o.data.polygons]; bpy.context.view_layer.objects.active=o; md=o.modifiers.new('e','EDGE_SPLIT'); md.split_angle=math.radians(35)
    lathe('rt',[(0,1.02),(.50,1.02),(.56,1.005),(.575,.97),(.575,.945),(0,.945)],m=m,seg=120).location=(0,.62,0); lathe('rs',[(0,.95),(.535,.95),(.535,.80),(0,.80)],m=SLT,seg=120).location=(0,.62,0); o=lathe('ro',[(.0,1.021),(.10,1.021),(.10,1.027),(.0,1.027)],m=OR,seg=60); o.location=(0,.62,0)
    lathe('sm1',[(1.805,.725),(1.808,.725),(1.808,.742),(1.805,.742)],m=GAP,seg=200); c=-.18; w=math.sqrt(1.66**2-c*c); A0=math.asin(c/1.66)
    tube('ln',[(1.66*math.cos(a),1.66*math.sin(a),.800) for a in np.linspace(A0,math.pi-A0,90)]+[(1.66*math.cos(math.pi-A0),c,.80),(1.66*math.cos(A0),c,.80)],.010,GAP,seg=8); lathe('rm',[(.578,.968),(.590,.975),(.590,.998),(.578,1.006)],m=ALU,seg=140).location=(0,.62,0); tube('bgp',[(1.915*math.cos(b),1.915*math.sin(b),.705) for b in np.linspace(math.pi+a,2*math.pi-a,90)],.007,GAP,seg=6); o=lib.rbox('pl',.86,.24,.03,.115,ms,.008); o.location=(0,-1.02,.79); [setattr(lathe('dt',[(0,.828),(.045,.828),(.045,.82),(0,.82)],seg=30,m=OR if x<0 else m),'location',(x,-1.02,0)) for x in(-.2,.2)]
    o=lib.rbox('sn',.62,.03,.17,.08,SLT,.01); o.location=(0,-1.925,.36)
    [setattr(lib.rbox('rw',.22,.7,.5,.1,DARK,.05),'location',(x,0,0)) for x in(-1.2,1.2)]; return d_()
def tag(n,t):
    d_=group(n); o=lib.rbox('tg',2.75,.10,1.30,.08,CRM,.04); o.location=(0,0,.03); word(t,.66,INK,(0,-.062,.86)); word('pascals',.40,OR,(0,-.062,.36)); return d_()
A,B=robot('ra',RVL,BODY,INS),robot('rb',RVD,CRM,INS); TA,TB=tag('ta','20,000'),tag('tb','8,000')
d_=group('rug')
RW,RD=9.,8.; PM=[]
for q in range(4):
    v=[]; f=[]
    for x in np.arange(-.5,.5,.075):
        for y in np.arange(-.5,.5,.075):
            for _ in range(5):
                px,py=x+R_.uniform(0,.075),y+R_.uniform(0,.075); a=R_.uniform(0,6.28); ln=R_.uniform(.03,.11); h=R_.uniform(.15,.21); b=len(v); w=.020
                for z,k in((0,0),(.6,.35),(1.,1.)):
                    for c in range(4): g=2*math.pi*c/4+a; ww=w*(1 if z<1 else .55); v.append((px+ln*k*math.cos(a)+ww*math.cos(g),py+ln*k*math.sin(a)+ww*math.sin(g),h*z))
                f+=[(b+4*l+c,b+4*l+(c+1)%4,b+4*l+4+(c+1)%4,b+4*l+4+c) for l in(0,1) for c in range(4)]+[(b+8,b+9,b+10,b+11)]
    o=mesh('tf',v,f,[RUG]); o.hide_render=True; PM.append(o.data); bpy.data.objects.remove(o)
for x in np.arange(-RW/2+.5,RW/2,1.):
    for y in np.arange(-RD/2+.5,RD/2,1.): o=link(bpy.data.objects.new('tf',PM[R_.integers(4)])); o.location=(x,y,.06); o.rotation_euler=(0,0,math.pi/2*R_.integers(4))
o=lib.rbox('rgb',RW,RD,.09,.06,RUG,.03)
RG=d_()
# ---- a jar each: what came back out of the carpet
def jar(n):
    d_=group(n); lathe('jg',[(.96,.15),(.96,2.5),(.93,2.54),(.90,2.5),(.90,.15)],m=GLS).visible_shadow=False; lathe('jb',[(0,.04),(.90,.04),(.96,.09),(.96,.14),(0,.14)],m=CRM); lathe('jr',[(.89,2.50),(.97,2.50),(.97,2.60),(.89,2.60)],m=OR); E=d_(); o=lathe('js',[(0,1.),(.5,.985),(.86,.93),(.875,0),(0,0)],m=SAND); o.location=(0,0,.12); o.parent=E; return E,o
(JA,SA),(JB,SB)=jar('ja'),jar('jb')
# ---- close up: a brush roller over deep carpet
d_=group('brush'); o=sculpt('hood',sub(.05,rbox((0,.6,2.6),(3.4,2.3,1.35),.35),rbox((0,-.2,1.4),(2.75,1.9,1.45),.2)),(-3.6,-1.9,1.),(3.6,3.,4.1),.06,BODY); o=lathe('rol',[(0,-2.5),(.62,-2.5),(.62,2.5),(0,2.5)],m=INS); o.rotation_euler=(0,math.pi/2,0); o.location=(0,-.3,1.42); BRH=d_()
d_=group('roller')
for j in range(4):
    for x in np.linspace(-2.45,2.45,64): a=2*math.pi*j/4+.55*x; o=tube('br',[(x,.60*math.cos(a),.60*math.sin(a)),(x,1.08*math.cos(a+.05),1.08*math.sin(a+.05))],.035,OR if j%2==0 else CRM,seg=6)
ROL=d_(); ROL.parent=BRH; ROL.location=(0,-.3,1.42)
GR=[]; g_v=[(.075*math.sin(a)*math.cos(b),.06*math.sin(a)*math.sin(b),.06*math.cos(a)) for a in np.linspace(.2,2.9,4) for b in np.linspace(0,2*math.pi,7)[:-1]]
gm=mesh('gr',g_v,[(i*6+j,i*6+(j+1)%6,(i+1)*6+(j+1)%6,(i+1)*6+j) for i in range(3) for j in range(6)],[SAND])
for i in range(90): o=link(bpy.data.objects.new('gr',gm.data)); GR.append((o,R_.uniform(-2.5,2.5),R_.uniform(-2.2,.4),R_.uniform(0,1)))
gm.hide_render=True; GRS=[o for o,*_ in GR]
# ---- a wooden floor beside the rug
d_=group('wood'); 
for i in range(7):
    for j in range(4): c=R_.uniform(.8,1.15); m=mat(f'wd{i}{j}',(.62*c,.32*c,.13*c),.42,coat=.3); nbump(m,14,.12,.006); ys=[-15.0,-6.6+(i%2)*1.6,-2.2+(i%2)*1.6,2.4+(i%2)*1.6,4.3]; o=lib.rbox('bd',1.18,ys[j+1]-ys[j]-.02,.14,.02,m,.01); o.location=(-7.8+1.2*i,(ys[j]+ys[j+1])/2,0)
WD=d_()
# ---- the sock
d_=group('sock'); o=sculpt('sock',U(.28,cap((-1.55,.55,.30),(-.35,.10,.30),.40,.42),cap((-.35,.10,.30),(.10,-.55,.30),.44,.40),cap((.10,-.55,.30),(.95,-1.05,.28),.40,.36)),(-2.2,-1.7,-.2),(1.6,1.2,1.0),.02,woven('skc',(.90,.84,.72),(.70,.62,.50),20.)); o.data.materials.append(woven('sko',(.90,.24,.04),(.62,.13,.02),20.))
for pl in o.data.polygons:
    c=pl.center; u=(c[0]*.86-c[1]*.5); pl.material_index=1 if (u<-1.42 or -1.20<u<-.98 or -.76<u<-.54 or u>1.10) else 0
SK=d_()
CR=[]; cg=np.random.default_rng(8)                 # two short lines of crumbs for the opening
for ln,(x0,x1,yy) in enumerate(((.95,3.05,2.80),(-3.05,-.95,-2.60))):
    for j in range(34): o=link(bpy.data.objects.new('cr',gm.data)); k=cg.uniform(.8,1.7); o.scale=(k,k*cg.uniform(.7,1.1),k*.8); o.rotation_euler=(0,0,cg.uniform(0,6)); o.location=(cg.uniform(x0,x1),yy+cg.normal(0,.20),.05*k); CR.append((o,ln))
ALL=(A,B,TA,TB,RG,JA,JB,BRH,WD,SK)
SHOTS=(0,5.4,10.9,15.4,18.5,23.7,28.1)
def frame(t):
    i=min(sum(t>=x-1e-6 for x in SHOTS)-1,len(SHOTS)-2); tl=t-SHOTS[i]; L=SHOTS[i+1]-SHOTS[i]; q=e(tl,-.3,L); [show(o,False) for o in ALL]; [setattr(o,'hide_render',True) for o in GRS]; RG.location=(0,0,0); [setattr(o,'hide_render',True) for o,_ in CR]; A.rotation_euler=B.rotation_euler=(0,0,0); A.scale=B.scale=(1,1,1)
    TA.scale=TB.scale=(1,1,1)
    if i==0:
        show(A,True); show(B,True); show(TA,True); show(TB,True); k=e(tl,.15,2.75); X=(-1.45+2.75*k,1.45-2.75*k); A.location=(X[0],2.80,0); B.location=(X[1],-2.60,0); A.rotation_euler=(0,0,math.pi/2); B.rotation_euler=(0,0,-math.pi/2)
        for o,ln in CR: o.hide_render=bool((o.location.x-X[0]<1.5) if ln==0 else (X[1]-o.location.x<1.5))
        TA.location=(-1.12,.32,0); TB.location=(1.12,-5.20,.42*math.sin(math.pi*min(max((tl-3.72)/.46,0),1))); far(mix((0,-.55,.75),(0,-.75,.75),q),mix(-7,-3,q),mix(46,43,q),mix(6.8,6.5,q),fs=1.2)
    elif i==1:
        [show(o,True) for o in(RG,A,B,JA,JB,TA,TB)]; A.location=(-2.0,2.3,.12); B.location=(2.0,2.3,.12); JA.location=(-1.18,-1.2,.20); JB.location=(1.18,-1.2,.20); TA.scale=TB.scale=(.72,)*3; TA.location=(-1.18,-4.15,.2); TB.location=(1.18,-4.15,.2); TA.rotation_euler=TB.rotation_euler=(-.10,0,0)
        k=e(tl,1.4,3.8); z=e(tl,1.7,3.5); [setattr(o,'scale',(1,1,max(.02,h*2.3*k))) for o,h in((SA,.206),(SB,.456))]; far(mix((0,-1.0,1.75),(0,-1.75,1.55),z),mix(-5,-1,q),mix(24,19,z),mix(6.6,5.0,z),fs=1.2)
    elif i==2:
        show(BRH,True); show(RG,True); k=e(tl,1.9,2.6); BRH.location=(0,0,.35*(1-k)); ROL.rotation_euler=(-9*max(tl-1.8,0),0,0)
        for n,(o,x,y,s_) in enumerate(GR): o.hide_render=False; u=e(tl,2.4+1.6*s_,3.0+1.6*s_); o.location=(x,y*(1-u)+.3*u,.20+.06*s_+1.0*u); o.hide_render=bool(u>.97)
        far(mix((0,-.8,2.35),(0,-.8,2.3),q),mix(-16,-10,q),mix(16,14,q),mix(6.6,6.0,q),fs=1.)
    elif i in(3,4):
        tl=t-SHOTS[3]; L=SHOTS[5]-SHOTS[3]; q=e(tl,-.3,L); show(WD,True); show(RG,True); show(B,True); RG.location=(4.75,-2.,0); k=e(tl,5.0,6.6); y=-1.9+.9*(e(tl,.4,1.9)-e(tl,2.6,4.6)); B.location=(mix((-3.0,),(3.2,),k)[0],y,.12+.10*k); far(mix((-2.2,-1.1,.95),(2.5,-1.1,.95),e(tl,4.8,6.7)),mix(-5,-2,q),mix(44,41,q),mix(6.2,5.9,q),fs=1.2)
    else:
        show(B,True); show(SK,True); k=e(tl,.4,1.5); SK.location=(.35,-1.55,.10); SK.rotation_euler=(0,0,math.radians(14)); w_=max(0,tl-1.6); B.location=(0,2.6-1.9*k,0); B.rotation_euler=(0,0,.16*math.sin(14*w_)*math.exp(-.7*w_)); far(mix((0,.2,.9),(0,.0,.85),q),mix(-6,-3,q),mix(38,35,q),mix(5.1,4.8,q),fs=1.2)
if __name__=='__main__':
    a=ARGV; pct=int(os.environ.get('BL_PCT','100')); out=os.environ.get('BL_OUT','/tmp/bl')
    if a[1]=='still': D=out+'/zstill'; shutil.rmtree(D,ignore_errors=True); F=[float(x) for x in a[2].split(',')]; pct=int(a[3]); spp=int(a[4]) if len(a)>4 else 8; jobs=[(x,f'{D}/t{x:06.2f}.png') for x in F]
    else: D=out+'/fr_rv'; spp=int(a[4]); jobs=[(f/FPS,f'{D}/f{f:04d}.png') for f in range(int(a[2])+int(a[5]),min(int(a[3]),N_),int(a[6]))]
    os.makedirs(D,exist_ok=True); s.render.resolution_x,s.render.resolution_y=1080,1920; s.render.resolution_percentage=pct; s.cycles.samples=spp
    for t,p in jobs:
        if os.path.exists(p): continue
        t0=time.time(); s.frame_set(round(t*FPS)); frame(t); s.render.filepath=p; bpy.ops.render.render(write_still=True); print('FR',p[-9:-4],round(time.time()-t0,2),flush=True)
