"""Crying baby reel, told with a tank of water: waves come in, the earbud presses them flat, a rubber duck shows what gets through.
python3 cry.py still <t,..> <pct> [spp]     python3 cry.py anim 0 N spp part parts   -> $BL_OUT/fr_cry"""
import sys,os,time; ARGV=sys.argv; sys.argv=[ARGV[0]]; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'techlook'))
from tank import *
HERE=os.path.dirname(os.path.abspath(__file__))
FPS=24; DUR=764/24;
# reel seconds -> the seconds each scene was first drawn in; None = a new scene
TNEW=(0,4.0,6.625,12.25,13.75,16.625,18.5,22.5,26.958,29.333,31.834); TOLD=((0,4.01),(4.01,7.26),(7.26,13.46),(13.46,15.22),(15.22,19.10),(19.10,20.75),'buy','tip',(21.6,23.45),(23.45,26.0))
N_=round(DUR*FPS); e=lambda t,a,b: float(smooth_np((t-a)/(b-a))); mix=lambda a,b,k: np.array(a,float)*(1-k)+np.array(b,float)*k
CUT=(4.01,7.26,13.46,15.22,19.10); V_=1.05; VC=2.3; F_=V_/LAM          # waves run toward the duck at V_ units a second
# ---- the set
B=cabin('cry'); z0=TZ+.01; ZW=z0+HW
tank(X0,X1,Y0,Y1,z0,.74); fl_=lib.rbox('tf',X1-X0,Y1-Y0,.012,.01,FLOOR,.003); fl_.location=((X0+X1)/2,(Y0+Y1)/2,z0+.002); bk_=lib.rbox('tbk',X1-X0-.02,.012,HW-.05,.004,FLOOR,.002); bk_.location=((X0+X1)/2,Y1-.012,z0+.01)
NX,NY=420,48; XG,YG=np.meshgrid(np.linspace(X0+.004,X1-.004,NX),np.linspace(Y0+.004,Y1-.004,NY),indexing='ij'); W=water(lambda X,Y:0*X,X0+.004,X1-.004,Y0+.004,Y1-.004,z0+.02,ZW,NX,NY); CO=np.array([v.co for v in W.data.vertices],np.float32)
BUD=bud2(); BUD.scale=(.40,)*3; BUD.rotation_euler=(0,0,0); MIC=principled(bpy.data.materials['bmic'])
DK=empty('dk'); D_=duck((0,0,0),.25,0); D_.parent=DK; [setattr(o,'visible_glossy',False) for o in D_.children]; DX,DY_=-1.90,-.05
DROP=[ell_ for ell_ in []]; rgd=np.random.default_rng(4)
for i in range(16): o=lathe('dr',[(0,-1)]+[(math.sin(a),-math.cos(a)) for a in np.linspace(.12,math.pi-.12,14)]+[(0,1)],seg=24,m=WAT,sharp=80); r_=rgd.uniform(.018,.045); o.scale=(r_,)*3; o['v']=[float(rgd.uniform(-1.4,.5)),float(rgd.uniform(-1.1,1.1)),float(rgd.uniform(1.5,3.2)),float(rgd.uniform(0,.35))]; DROP.append(o)
# ---- the baby's faces, made once
FACE={}
def face(name,*a,**k):
    n=set(bpy.data.objects.keys()); 
    for q in('bface','bmin','btong','bgum'):
        o=bpy.data.objects.get(q)
        if o: o.name='x_'+q
    B['mk'](*a,**k); L=[]
    for q in('bface','bmin','btong'):
        o=bpy.data.objects.get(q)
        if o: o.name=f'{name}_{q}'; L.append(o)
    FACE[name]=L
B['mk'](.02,.16); [bpy.data.objects.remove(bpy.data.objects[q]) for q in('bface','bmin','btong') if q in bpy.data.objects]
face('sleep',.02,.16); face('c1',.95); face('c2',.70); face('c3',.45); face('laugh',.95,.42,laugh=True); face('laugh2',.65,.42,laugh=True)
def baby_(t,mood):
    k='sleep' if mood=='sleep' else ('laugh','laugh2')[int(t*7)%2] if mood=='laugh' else ('c1','c1','c2','c1','c3','c2')[int(t*8)%6]
    for q,L in FACE.items():
        for o in L: o.hide_render=q!=k
    h=B['head']; h.rotation_euler={'sleep':(.30,.10+.02*math.sin(t*1.5),.30),'cry':(.14+.03*math.sin(t*9),-.06+.04*math.sin(t*13),.30+.05*math.sin(t*5)),'laugh':(.10+.03*math.sin(t*8),-.02+.07*abs(math.sin(t*11)),.34)}[mood]; h.location=(0,0,{'sleep':-.05,'cry':.02*math.sin(t*11),'laugh':.05*abs(math.sin(t*11))}[mood])
    for q in(-1,1): B[f'tear{q}'].hide_render=mood!='cry'; B[f'shut{q}'].rotation_euler=(math.pi if mood=='sleep' else 0,0,0)
# ---- what to look for, and what to try: everything stands on the same tray table
def names_(): return set(s.collection.objects)
MAIN=[o for o in s.collection.objects if o.name.split('.')[0] in('tw','trim','trimb','tve','tf','tbk')]+[W]
n0=names_(); FB_=bpy.data.fonts.load(HERE+'/../cover/InterDisplay-Bold.otf'); PAP=nbump(mat('papc',(.88,.84,.76),.62),70,.12,.004); BRS=mat('brsc',(.92,.62,.24),.24,1.)
def word(b,sz,m,loc,rot_,par=None,al='CENTER'): q=bpy.data.curves.new('tx','FONT'); q.body=b; q.font=FB_; q.size=sz; q.align_x=al; q.align_y='CENTER'; q.extrude=.002; q.offset=.0015; q.materials.append(m); o=link(bpy.data.objects.new('tx',q)); o.location=loc; o.rotation_euler=rot_; o.parent=par; return o
TB_=[]; TR,TH_=.46,1.75; INKM=mat('inkc',(.02,.03,.05),.6)
def tentcard(b,x,y,m=None,w=1.16):
    E=empty('tent'); o=lib.rbox('tc',.03,w,.34,.02,PAP,.008); o.parent=E; o.location=(0,0,0); word(b,.175,m or INKM,(-.019,0,.17),(math.pi/2,0,-math.pi/2),E); E.location=(x,y,TZ+.012); E.rotation_euler=(0,math.radians(12),0); return E
for i,(y,b) in enumerate(((.68,'Engine noise'),(-.68,'Voices'))):
    x=-1.35; o=lathe('cyl',[(TR,.03),(TR,TH_),(TR+.02,TH_+.012),(TR+.04,TH_),(TR+.04,.03)],seg=128,m=TNK,sharp=40); o.location=(x,y,TZ+.01)
    for z in(.03,TH_): q=tube('cylr',[(x+(TR+.02)*math.cos(a),y+(TR+.02)*math.sin(a),TZ+.01+z) for a in np.linspace(0,2*math.pi,97)[:-1]],.017,RIMG,seg=12,cyc=True)
    o=lathe('cylb',[(0,.03),(TR+.10,.03),(TR+.12,.015),(TR+.12,0),(0,0)],seg=128,m=BRS,sharp=40); o.location=(x,y,TZ+.01)
    w_=lathe('cylw',[(0,0),(TR-.006,0),(TR-.006,.97),(TR-.03,1.),(0,1.)],seg=128,m=WAT,sharp=40); w_.location=(x,y,TZ+.045); TB_.append(w_); tentcard(b,x-.80,y,RM if i else INKM)
TUBES=[o for o in s.collection.objects if o not in n0]
n0=names_(); SIL=mat('silt',(.86,.88,.89),.36,sss=.3,coat=.3,coat_r=.25); TIPS=[]
for y,k_,b in((.95,.70,'S'),(0,.86,'M'),(-.95,1.04,'L')):
    E=empty('tipE'); q0=names_(); lathe('tipm',[(.34,.12),(.52,.14),(.66,.10),(.725,.0),(.715,-.12),(.64,-.34),(.53,-.54),(.45,-.635),(.40,-.66),(.355,-.65),(.325,-.60),(.31,-.30),(.34,.12)],seg=160,m=SIL,sharp=70); lathe('tipi',[(.335,.10),(.335,-.55),(.30,-.55),(.30,.10)],seg=96,m=mat('tipin',(1.,.20,.02),.45) if b=='M' else SIL,sharp=40)
    for o in names_()-q0: o.parent=E
    E.rotation_euler=(math.pi,0,0); E.scale=(.56*k_,)*3; E['y']=y; E['k']=k_; E.location=(-1.35,y,TZ+.02+.14*.56*k_); TIPS.append(E); tentcard(b,-2.05,y,RM if b=='M' else INKM,.42)
TIPSET=[o for o in s.collection.objects if o not in n0]; BUDO=[o for o in s.collection.objects if o.parent and (o.parent.name.startswith(('bud2','btip')))]; BTIP=[o for o in BUDO if o.name.startswith('bT')]
# ---- what the water does.  s = distance from the far end, everything travels toward the duck
SB=X1-XB; Kq=np.cumsum(np.random.default_rng(5).uniform(.22,.62,170))-62.; g5=np.random.default_rng(6); Hq=g5.uniform(.35,1.,170)*g5.choice([1,1,-.8],170); Wq=g5.uniform(.075,.14,170)
def onoff(t,L):
    "smooth 0..1 from a list of (time, value, how long)"
    v=L[0][1]
    for a,x,d in L[1:]: v=v+(x-v)*np.clip((t-a)/d,0,1)**2*(3-2*np.clip((t-a)/d,0,1))
    return v
# each half of the story has its own water, so a cut never shows a wave that has not arrived yet
ROAR=([(-9,1,1),(1.9,0,.9)],[(-9,1,1),(12.3,0,.5),(20.55,1,.4),(21.6,0,.6)]); QUIET=([(-9,0,1),(.95,1,.35)],[(-9,0,1),(8.95,1,.7)]); CRY=([(-9,0,1),(2.45,1,.3)],[(-9,0,1),(13.5,1,.35),(20.2,0,.5),(22.4,.8,.4),(23.6,0,.5)])
def surf(X,Y,t,k=None):
    k=int(t>=CUT[0]) if k is None else k
    s_=(X1-X)+.12*(Y+.05)**2; ed=np.clip(s_/.3,0,1); ed=ed*ed*(3-2*ed); past=1/(1+np.exp((X-XB+.02)/.10)); tt=t-np.maximum(s_,0)/V_; tc=t-np.maximum(s_,0)/VC; tq=t-np.maximum(s_-SB,0)/V_
    r=.062*np.sin(2*np.pi*(s_/LAM-t*F_))*onoff(tt,ROAR[k])*(1-.97*past*onoff(tq,QUIET[k])); q=s_-VC*t
    a=0
    for j in np.nonzero((Kq>q.min()-1)&(Kq<q.max()+1))[0]: a=a+Hq[j]*np.exp(-((q+.10*np.sin(4*Y+j)-Kq[j])/Wq[j])**2)
    c=(a*.23+.012*np.sin(13*q+6*Y)+.010*np.sin(9*Y-8*q+1)-.02)*onoff(tc,CRY[k])*(1-.22*past)
    return ed*(r+c)+.0025*np.sin(5*X+3*Y+2.2*t)+.002*np.sin(7*Y-4*X-1.7*t)
WIDE=lambda k:((-7.9+.5*k,-3.3+.2*k,3.4-.2*k),(-.24+.02*k,-.06,-1.44+.03*k),36)
SEG=[(0,CUT[0],[(0,*WIDE(0),(-1.5,-.1,TZ+.7),.20),(4.1,*WIDE(.6),(-1.4,-.1,TZ+.8),.20)]),
 (CUT[0],CUT[1],[(CUT[0],(-5.9,-2.5,.55),(-1.45,-.02,-1.94),45,(DX-.4,-.3,ZW+.1),.30),(CUT[1],(-5.6,-2.8,.40),(-1.40,-.02,-1.92),45,(DX-.4,-.3,ZW+.1),.30)]),
 (CUT[1],CUT[2],[(CUT[1],(-5.0,-3.5,.35),(-1.12,-.05,-1.74),47,(XB,-.3,ZW+.2),.30),(8.6,(-5.0,-3.3,.38),(-1.15,-.05,-1.76),48,(XB,-.3,ZW+.2),.30),(11.2,(-5.1,-3.0,.42),(-1.22,-.05,-1.76),47,(XB,-.3,ZW+.2),.30),(CUT[2],(-5.5,-2.6,.50),(-1.42,-.05,-1.76),45,(DX,-.1,ZW+.2),.28)]),
 (CUT[2],CUT[3],[(CUT[2],*WIDE(.9),(1.8,-.1,.4),.30),(CUT[3],*WIDE(1.3),(1.2,-.1,.2),.30)]),
 (CUT[3],CUT[4],[(CUT[3],(-5.3,-3.1,.45),(-1.25,-.05,-1.78),46,(XB,-.3,ZW+.2),.30),(CUT[4],(-5.5,-2.8,.55),(-1.42,-.05,-1.76),45,(-1.5,-.1,ZW+.2),.30)]),
 (CUT[4],99,[(CUT[4],*WIDE(.2),(DX,-.1,ZW),.20),(23.2,*WIDE(.8),(DX,-.1,ZW),.20),(24.6,(-7.15,-3.25,3.0),(-.16,-.10,-1.44),34.5,(2.0,-.1,1.0),.22),(26,(-7.05,-3.25,2.95),(-.14,-.10,-1.44),34,(2.0,-.1,1.0),.22)])]
def look(t,K):
    for p,q in zip(K,K[1:]):
        if t<=q[0] or q is K[-1]: k=e(t,p[0],q[0]); return shoot(mix(p[1],q[1],k),mix(p[2],q[2],k),p[3]*(1-k)+q[3]*k,mix(p[4],q[4],k),p[5]*(1-k)+q[5]*k)
def buyscene(tl,L):
    "two tubes of noise: the earbud's test pushes engine noise nearly flat, voices only part of the way"
    show(TUBES); a=e(tl,1.25,2.1); b=e(tl,2.3,3.2); wob=lambda q:.012*math.sin(tl*9+q)
    TB_[0].scale=(1,1,1.42*(1-.88*b)+wob(0)*(1-b)); TB_[1].scale=(1,1,1.42*(1-.36*a)+wob(2)*1.6); look(tl,[(0,(-7.2,-.8,.60),(-1.2,-.02,-1.0),41,(-1.6,0,-1.1),.22),(L,(-6.9,-.5,.45),(-1.2,-.02,-1.02),41,(-1.6,0,-1.1),.22)])
def tipscene(tl,L):
    "small, medium, large: the earbud lifts one, then the snug one"
    show(TIPSET+[o for o in BUDO if o not in BTIP]); y=.95*(1-e(tl,1.45,1.95)); h=1.05*(1-e(tl,.15,.75)) if tl<1.1 else 0
    dn=e(tl,.25,.85)*(1-e(tl,1.15,1.5))+e(tl,1.95,2.45); BUD.rotation_euler=(0,0,math.radians(20)); q=Vector((-.60,-.10,-.79)).normalized(); BUD.rotation_mode='QUATERNION'; BUD.rotation_quaternion=q.rotation_difference(Vector((0,0,-1))); up=e(tl,2.6,3.2)
    tip=np.array(BUD.rotation_quaternion@(Vector((-.30,-.02,-.42))+q*.66))*BUD.scale[0]; P_=np.array((-1.35,y,TZ+.62-.30*dn+.62*up)); BUD.location=P_-tip
    for E in TIPS:
        g=up if E['k']==.86 else 0; E.location=(-1.35,E['y'],TZ+.02+.14*.56*E['k']+(.62+.0)*g)
    look(tl,[(0,(-7.3,-.9,.75),(-1.3,-.06,-1.05),44,(-1.6,0,-1.6),.22),(2.4,(-7.0,-.7,.60),(-1.3,-.06,-1.05),44,(-1.5,0,-1.5),.22),(L,(-7.0,-.62,.60),(-1.3,-.06,-1.0),44.5,(-1.5,0,-1.3),.22)])
def show(L):
    for o in EXTRA: o.hide_render=o not in L
    for o in MAIN+list(D_.children)+DROP+BUDO: o.hide_render=o not in L
EXTRA=TUBES+TIPSET
def camera_(t):
    for a,b,K in SEG:
        if a<=t<b:
            for p,q in zip(K,K[1:]):
                if t<=q[0] or q is K[-1]: k=e(t,p[0],q[0]); return shoot(mix(p[1],q[1],k),mix(p[2],q[2],k),p[3]*(1-k)+q[3]*k,mix(p[4],q[4],k),p[5]*(1-k)+q[5]*k)
def frame(t):
    i=min(max(sum(t>=x-1e-6 for x in TNEW)-1,0),len(TOLD)-1); L=TNEW[i+1]-TNEW[i]; tl=t-TNEW[i]; q=TOLD[i]
    BUD.rotation_mode='XYZ'
    if q in('buy','tip'): baby_(t,'cry'); return (buyscene if q=='buy' else tipscene)(tl,L)
    show(MAIN+BUDO+list(D_.children)+DROP); t=q[0]+tl*(q[1]-q[0])/L+1e-6
    Z=surf(XG,YG,t); co=CO.copy(); co[:NX*NY,2]=(ZW+Z).ravel(); rim=co[NX*NY:]; W.data.vertices.foreach_set('co',co.ravel()); W.data.update()
    baby_(t,'cry' if 2.45<=t<CUT[0] or CUT[2]+.15<=t<23.95 else 'laugh' if t>=23.95 else 'sleep')
    # the earbud: up out of the way, down to work, then a small push against every wave
    up=onoff(t,[(0,1,1),(.15,0,.85),(CUT[0]-.01,1.6,.001),(CUT[1]-.005,1.,.001),(7.5,0,1.2),(23.3,0,.1)]); at=lambda tt: float(surf(np.array([[XB]]),np.array([[-.05]]),tt,int(t>=CUT[0]))[0,0])
    late=.0 if t<2.4 or CUT[0]<=t<CUT[2] or 20.8<t<22.6 else .33; act=1-up if up<1 else 0; push=-1.15*at(t-late)*act; BUD.location=(XB,-.05,ZW+.53+.90*up+push); BUD.rotation_euler=(math.radians(25),math.radians(11+4*math.sin(t*1.3)*up),math.radians(24)); MIC.inputs['Emission Strength'].default_value=1.+7.*onoff(t,[(0,0,1),(.9,1,.2),(2.3,0,.4),(8.15,1,.25),(CUT[2],0,.3),(15.8,1,.2),(19.,0,.4)])
    # the duck rides whatever is left
    h=lambda x,y: float(surf(np.array([[x]]),np.array([[y]]),t)[0,0]); z=(h(DX,DY_)+h(DX-.12,DY_)+h(DX+.12,DY_))/3; sx=(h(DX+.14,DY_)-h(DX-.14,DY_))/.28; sy=(h(DX,DY_+.14)-h(DX,DY_-.14))/.28; j=e(t,23.45,24.35); roll=math.radians(115)*math.sin(math.pi*np.clip((t-19.35)/1.35,0,1))**1.5
    p=np.array((DX,DY_,ZW+.03+z*1.1)); q=np.array((1.62,.52,.33)); P_=mix(p,q,j)+np.array((0,0,1.5*math.sin(math.pi*j)*(1-.35*j)))
    hop=.10*abs(math.sin((t-24.4)*7))*math.exp(-(t-24.4)*1.5) if t>24.4 else 0; P_[2]+=hop
    DK.location=P_; DK.rotation_euler=((math.atan(sy)*1.1+roll)*(1-j),-math.atan(sx)*1.25*(1-j)-2*math.pi*j,0); D_.rotation_euler=(0,0,math.radians(205+14*math.sin(t*.9)*(1-j)-25*j)); D_.scale=(.25+.03*j,)*3
    for o in DROP: v=o['v']; q=t-19.42-v[3]; o.hide_render=not 0<q<1.2; zz=ZW+v[2]*q-4.4*q*q; o.location=(DX+.1+v[0]*q,DY_+v[1]*q,zz); o.hide_render=o.hide_render or zz<ZW-.05
    camera_(t)
if __name__=='__main__':
    a=ARGV; pct=int(os.environ.get('BL_PCT','100')); out=os.environ.get('BL_OUT','/tmp/bl')
    if a[1]=='still': D=out+'/zstill'; shutil.rmtree(D,ignore_errors=True); F=[float(x) for x in a[2].split(',')]; pct=int(a[3]); spp=int(a[4]) if len(a)>4 else 8; jobs=[(x,f'{D}/t{x:06.2f}.png') for x in F]
    else: D=out+'/fr_cry'; spp=int(a[4]); jobs=[(f/FPS,f'{D}/f{f:04d}.png') for f in range(int(a[2])+int(a[5]),min(int(a[3]),N_),int(a[6]))]
    os.makedirs(D,exist_ok=True); s.render.resolution_x,s.render.resolution_y=1080,1920; s.render.resolution_percentage=pct; s.cycles.samples=spp
    for t,p in jobs:
        if os.path.exists(p): continue
        t0=time.time(); s.frame_set(round(t*FPS)); frame(t); s.render.filepath=p; bpy.ops.render.render(write_still=True); print('FR',p[-9:-4],round(time.time()-t0,2),flush=True)
