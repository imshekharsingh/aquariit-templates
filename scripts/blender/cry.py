"""Crying baby reel, told with a tank of water: waves come in, the earbud presses them flat, a rubber duck shows what gets through.
python3 cry.py still <t,..> <pct> [spp]     python3 cry.py anim 0 N spp part parts   -> $BL_OUT/fr_cry"""
import sys,os,time; ARGV=sys.argv; sys.argv=[ARGV[0]]; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'techlook'))
from tank import *
FPS=24; DUR=26.0; N_=round(DUR*FPS); e=lambda t,a,b: float(smooth_np((t-a)/(b-a))); mix=lambda a,b,k: np.array(a,float)*(1-k)+np.array(b,float)*k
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
 (CUT[4],99,[(CUT[4],*WIDE(.2),(DX,-.1,ZW),.20),(23.2,*WIDE(.8),(DX,-.1,ZW),.20),(24.6,(-6.3,-2.5,2.2),(1.1,.04,-.56),37,(2.0,-.1,1.0),.22),(26,(-6.2,-2.45,2.2),(1.1,.04,-.55),37,(2.0,-.1,1.0),.22)])]
def camera_(t):
    for a,b,K in SEG:
        if a<=t<b:
            for p,q in zip(K,K[1:]):
                if t<=q[0] or q is K[-1]: k=e(t,p[0],q[0]); return shoot(mix(p[1],q[1],k),mix(p[2],q[2],k),p[3]*(1-k)+q[3]*k,mix(p[4],q[4],k),p[5]*(1-k)+q[5]*k)
def frame(t):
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
