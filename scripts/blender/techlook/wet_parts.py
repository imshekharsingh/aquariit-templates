"""A phone and water: tank, seal cross-section, raincoat, toy submarine."""
import sys; ARGW=sys.argv; sys.argv=['wp']
from pad_parts import *
WAT=mat('wat',(.62,.90,.99),.0,trans=1.,ior=1.30,emit=.05,ecol=(.10,.52,.90)); TNK=mat('tnk',(.97,.995,1.),.0,trans=1.,ior=1.008); RIMG=mat('rimg',(.86,.97,1.),.06,coat=1.,emit=.22,ecol=(.80,.95,1.))
def clear(m,tint):
    k=N(m); out=m.node_tree.nodes['Material Output']; lp=k.n('ShaderNodeLightPath'); k.l(k.n('ShaderNodeMixShader',{0:k.math('MAXIMUM',lp.outputs['Is Shadow Ray'],lp.outputs['Is Diffuse Ray']),1:k.b.outputs[0],2:k.n('ShaderNodeBsdfTransparent',{'Color':(*tint,1)}).outputs[0]}).outputs[0],out.inputs[0])
clear(WAT,(.80,.93,.99)); clear(TNK,(.97,.99,1.)); s.cycles.transmission_bounces=18; s.cycles.max_bounces=20; s.cycles.glossy_bounces=8
_src=open(f'{HERE}/tank.py').read()
for n_ in('water','tank','duck'): exec(re.search(rf'^def {n_}\(.*?(?=^\S)',_src,re.S|re.M)[0])
def rimwater(n,col=(.45,.82,1.)):
    "water that catches light round its edge, so a small drop still reads"
    m=mat(n,(.75,.93,1.),.0,trans=1.,ior=1.33); clear(m,(.80,.93,.99)); k=N(m); lw=k.n('ShaderNodeLayerWeight',{'Blend':.40}); f=k.ramp(lw.outputs['Facing'],[(0,(.03,)*3),(.5,(.06,)*3),(.85,(.30,)*3),(1,(.75,)*3)]); k.b.inputs['Emission Color'].default_value=(*col,1); k.l(f,k.b.inputs['Emission Strength']); return m
WRIM=rimwater('wrim'); WDROP=mat('wdrop',(.30,.78,.98),.0,trans=1.,ior=1.33,emit=.30,ecol=(.10,.62,.90),coat=.6); clear(WDROP,(.60,.90,.97)); WOUT=mat('wout',(.45,.86,.98),.0,trans=1.,ior=1.33,emit=.10,ecol=(.10,.62,.80)); clear(WOUT,(.60,.90,.97))
DY=sheen('duck',(1.,.52,.010),.28,.6); RUB_=sm('rubr',(1.,.20,.015),.55,.15); YR=nbump(mat('coat_y',(1.,.55,.012),.35,coat=.55,coat_r=.2),26,.18,.02)
def lockscreen():
    W_,H_=1080,2300; y=np.linspace(0,1,H_)[:,None]; a=np.array((255,120,44.)); b=np.array((250,196,120.)); g=np.repeat((a*(1-y)+b*y)[:,None,:],W_,1).astype(np.uint8); im=Image.fromarray(g); d=ImageDraw.Draw(im,'RGBA')
    for i,(r_,al) in enumerate(((980,26),(760,30),(540,36),(330,44))): d.ellipse((540-r_,1500-r_,540+r_,1500+r_),fill=(255,255,255,al))
    d.text((540,430),'7:42',font=FN('InterDisplay-Bold',330),fill=(255,)*3,anchor='mm'); d.text((540,640),'Thursday',font=FN('InterDisplay-Bold',84),fill=(255,)*3,anchor='mm'); d.rounded_rectangle((400,2230,680,2244),7,fill=(255,)*3); im.save(f'{HERE}/ui_lock.png')
def wphone(k=.6):
    lockscreen(); P=phone2(0,'lock'); P.scale=(k,)*3; return P
TX0,TX1,TY0,TY1,TH=-2.45,2.45,-1.35,1.35,6.3
def aquarium(level=5.2,fn=lambda X,Y:0*X):
    o=lib.rbox('tbase',TX1-TX0+.35,TY1-TY0+.35,.16,.10,DARK,.03); tank(TX0,TX1,TY0,TY1,.16,TH); o=lib.rbox('sand0',TX1-TX0-.01,TY1-TY0-.01,.02,.01,WM,.004); o.location.z=.165
    return water(fn,TX0+.006,TX1-.006,TY0+.006,TY1-.006,.20,level,200,90)
def card(loc,rz=0,k=1.):
    "the warranty card"
    E=empty('wcard'); n0=set(s.collection.objects); o=lib.rbox('wc',3.2,.07,2.15,.03,nbump(mat('wcm',(.86,.82,.74),.65),60,.10,.004),.015); FB=bpy.data.fonts.load(f'{HERE}/../../cover/InterDisplay-Bold.otf')
    for b,x,z,sz,m in(('Warranty',-1.36,1.66,.50,KM),('Water damage',-1.36,1.02,.34,KM),('not covered',-1.36,.56,.40,RM)): q=bpy.data.curves.new('tx','FONT'); q.body=b; q.font=FB; q.size=sz; q.align_y='CENTER'; q.extrude=.004; q.materials.append(m); o=link(bpy.data.objects.new('tx',q)); o.location=(x,-.042,z); o.rotation_euler=(math.pi/2,0,0)
    for x in(-1.05,1.05): o=lib.rbox('wf',.10,.9,.16,.03,OR,.02); o.location=(x,.1,-.02)
    for o in set(s.collection.objects)-n0-{E}: o.parent=E
    E.location=loc; E.rotation_euler=(math.radians(-7),0,math.radians(rz)); E.scale=(k,)*3; return E
# ---- the edge of the phone, cut through: glass on top, metal below, a rubber seal squeezed between.  outside is on the left (-x)
def edgecut():
    D=2.6; GLS=mat('gls_',(.30,.42,.46),.05,coat=1.); O={}
    def slab(n,x0,x1,z0,z1,m,b=.10,y=0,d=D): o=lib.rbox(n,x1-x0,2*d,z1-z0,.12,m,b); o.location=((x0+x1)/2,y,z0); return o
    O['glass']=slab('eg',-1.55,6.5,1.02,1.72,GLS,.10); slab('disp',-.75,6.4,.80,1.00,DARK,.03).parent=None; O['disp']=bpy.data.objects['disp']
    f=lambda p: np.minimum(rbox((-.95,0,-1.35),(.62,D,1.85),.22)(p),rbox((2.7,0,-2.85),(4.2,D,.36),.10)(p)); O['frame']=sculpt('ef',f,(-1.8,-D-.2,-3.4),(7.2,D+.2,.7),.045,mat('efm',(.62,.61,.60),.28,1.))
    bd=lib.rbox('ebd',4.6,2*D-.1,.22,.06,PCB,.02); bd.location=(2.40,0,-1.9); 
    for x,w_,h_ in((1.35,.9,.36),(2.75,1.3,.46),(4.1,.8,.30)): o=lib.rbox('ech',w_,1.1,h_,.05,CHIP,.02); o.location=(x,-1.5,-1.68)
    for i in range(8): o=lib.rbox('ecp',.20,.34,.24,.03,(TINM,BRASS)[i%2],.015); o.location=(1.0+.52*i,-2.35,-1.68)
    L=lathe('eled',[(0,.16),(.10,.14),(.14,.05),(.14,0),(0,0)],seg=40,m=emis('eledm',(1.,.42,.10),9.)); L.location=(.37,-2.30,-1.68); L.scale=(1.35,)*3; O['led']=principled(bpy.data.materials['eledm'])
    # the seal: a fat orange bead with two ribs, whole and worn
    whole=lambda p: _s(rbox((-.95,0,.76),(.36,D-.02,.25),.13)(p),-_s(-(np.minimum(np.hypot(p[:,0]+1.12,p[:,2]-.99),np.hypot(p[:,0]+.78,p[:,2]-.99))-.075),D-.05-np.abs(p[:,1]),.05),.06)     # the ribs end with the seal, closed
    def worn(p):
        n=.05*np.sin(7*p[:,1]+2)*np.sin(5*p[:,0]+1)+.03*np.sin(17*p[:,1]+p[:,0]*9); d=rbox((-.95,0,.66),(.33,D-.02,.19),.09)(p)+n*.7; c=_s(np.hypot(p[:,1]+2.40+.05*np.sin(9*p[:,0]),(p[:,2]-.92)*.9)-.25,np.hypot((p[:,1]-.3+.15*np.sin(7*p[:,0]))*3,(p[:,2]-.92)*.8)-.20,.05); return -_s(-d,c,.10)     # two soft hollows where the rubber has worn away
    O['seal']=sculpt('seal',whole,(-1.5,-D-.1,.4),(-.4,D+.1,1.15),.018,RUB_); O['worn']=sculpt('worn',worn,(-1.5,-D-.1,.4),(-.4,D+.1,1.1),.018,RUB_); return O
def _s(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*h*k/6
def outside_water(D=2.6):
    "water pressing against the edge, bulging into the gap as far as the seal"
    f=lambda p: np.maximum.reduce([_s(rbox((-4.4,0,-.6),(2.72,D,3.0),.34)(p)+.05*np.sin(2.1*p[:,1]+p[:,2]*1.3),rbox((-1.55,0,.76),(.33,D-.03,.20),.10)(p),.35)])
    return sculpt('ow',f,(-7.4,-D-.3,-3.8),(-1.0,D+.3,2.6),.05,WOUT)
def leakfilm(): return sculpt('lf',lambda p:_s(rbox((-.85,-2.42,.88),(.75,.15,.11),.07)(p),ell((-.10,-2.42,.78),(.17,.17,.24))(p),.12),(-1.8,-2.8,.4),(.3,-2.0,1.1),.02,WDROP)
def bead(r=.17): o=sculpt('bd_w',U(.10,ell((0,0,0),(r,r,r*1.05)),ell((0,0,r*.9),(r*.45,r*.45,r*.8))),(-.4,)*3,(.4,)*3,.016,WDROP); return o
# ---- props for "not the sea, not your shower"
def starfish(loc,k=.6,rz=20):
    o=sculpt('sf',lambda p:(lambda d:_s(np.maximum(d,np.abs(p[:,2])-.10-.26*np.clip(-d,0,1)),d+9,.1))(star5(p)),(-1.6,-1.6,-.5),(1.6,1.6,.5),.03,nbump(mat('sfm',(1.,.24,.05),.7),14,.5,.03)); o.location=loc; o.scale=(k,)*3; o.rotation_euler=(math.radians(78),0,math.radians(rz)); return o
def star5(p): a=np.arctan2(p[:,0],p[:,1]); r=np.hypot(p[:,0],p[:,1]); return r-(.86+.52*np.cos(5*a))*.95
def shell(loc,k=.5):
    q=[]; 
    f=lambda p:(lambda r,a:np.maximum(np.abs(p[:,2]-.42*np.sqrt(np.clip(1-(r/1.3)**2,0,1))*(1+.10*np.cos(a*18)))-.05,r-1.22-.05*np.cos(a*18)))(np.hypot(p[:,0],p[:,1]+.9*0),np.arctan2(p[:,0],p[:,1]+1.0)); o=sculpt('shl',f,(-1.4,-1.4,-.2),(1.4,1.4,.7),.03,sm('shm',(.95,.70,.58),.35,.5)); o.location=loc; o.scale=(k,)*3; o.rotation_euler=(math.radians(62),0,math.radians(-24)); return o
def showerhead(loc):
    E=empty('shh'); lathe('sh1',[(0,.55),(.20,.55),(.24,.40),(.60,.22),(1.05,.10),(1.10,.0),(1.04,-.06),(0,-.06)],seg=160,m=STEEL,sharp=60).parent=E; lathe('sh2',[(0,-.065),(.95,-.065),(.95,-.10),(0,-.10)],seg=128,m=DARK).parent=E
    for r_,n in((.25,6),(.52,12),(.80,18)):
        for i in range(n): o=lathe('noz',[(0,-.14),(.03,-.13),(.04,-.09)],seg=12,m=WM); o.location=(r_*math.cos(i*2*math.pi/n),r_*math.sin(i*2*math.pi/n),0); o.parent=E
    P_=[(0,0,.5),(0,.05,.95),(0,.35,1.30),(0,.9,1.42),(0,4,1.42)]; t=tube('shp',[tuple(v) for v in catmull(P_)],.17,STEEL,seg=20); t.parent=E; E.location=loc; return E
def catmull(P,n=12):
    P=np.array([P[0]]+list(P)+[P[-1]],float); o=[]
    for i in range(1,len(P)-2):
        for u in np.linspace(0,1,n,endpoint=False): a,b,c,d=P[i-1:i+3]; o.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
    return o+[P[-2]]
FOAM=mat('foam_',(.96,.97,.98),.12,trans=.55,ior=1.15,sss=.2,coat=1.)
def foam(cx,cy,z,rx,ry,n,seed=2,k=1.):
    g=np.random.default_rng(seed); base=None; L=[]
    for i in range(n):
        a=g.uniform(0,2*math.pi); q=math.sqrt(g.uniform(0,1)); r_=g.uniform(.07,.24)*(1.2-.6*q)*k
        if base is None: o=lib.ball('fo',1.,FOAM) if hasattr(lib,'ball') else sculpt('fo',ell((0,0,0),(1,1,1)),(-1.1,)*3,(1.1,)*3,.08,FOAM); base=o
        else: o=link(bpy.data.objects.new('fo',base.data))
        o.scale=(r_,)*3; o.location=(cx+rx*q*math.cos(a),cy+ry*q*math.sin(a),z+r_*.55+.25*(1-q)*g.uniform(0,1)*k); L.append(o)
    return L
def submarine(loc,k=.5,yaw=0):
    R=empty('sub'); R.location=loc; R.scale=(k,)*3; R.rotation_euler=(0,0,math.radians(yaw)); Y=sheen('sy',(.012,.09,.66),.28,.7)
    sculpt('sb',U(.18,ell((0,0,0),(1.9,.72,.72)),rbox((-.05,0,.80),(.50,.27,.42),.18)),(-2.1,-.9,-.9),(2.1,.9,1.5),.03,Y,R)
    for x in(-.75,0,.75): o=lathe('pw',[(0,.03),(.17,.02),(.19,.05),(.25,.05),(.27,0)],seg=64,m=WM); o.parent=R; o.location=(x,-.70+.06*abs(x),.02); o.rotation_euler=(math.pi/2,0,0); o=lathe('pg',[(0,.045),(.17,.035)],seg=40,m=mat('pgm',(1.,.62,.22),.1,emit=1.2,ecol=(1.,.62,.2))); o.parent=R; o.location=(x,-.71+.06*abs(x),.02); o.rotation_euler=(math.pi/2,0,0)
    t=tube('per',catmull([(-.05,0,1.1),(-.05,0,1.75),(.10,0,1.95),(.42,0,1.97)]),.075,OR,seg=16); t.parent=R; pr=empty('prop'); pr.parent=R; pr.location=(-1.98,0,0)
    lathe('ph',[(0,.14),(.10,.10),(.12,0),(.12,-.2),(0,-.2)],seg=40,m=BRASS).parent=pr; bpy.context.view_layer.update()
    for i in range(3): b=sculpt('bl',ell((0,0,.32),(.05,.17,.30)),(-.1,-.25,0),(.1,.25,.7),.02,BRASS,pr); b.rotation_euler=(i*2*math.pi/3,0,0)
    for q in(-1,1): o=sculpt('fin_',rbox((-1.45,q*.62,0),(.30,.36,.06),.05),(-1.9,q*.62-.5,-.1),(-1.,q*.62+.5,.1),.02,OR,R)
    sculpt('fin_v',rbox((-1.5,0,.55),(.28,.06,.42),.05),(-1.9,-.12,.05),(-1.1,.12,1.05),.02,OR,R); return R,pr
def raincoat(P,k):
    "a tiny yellow raincoat: a loose shell over the phone with a hood round the top, open at the front, two buttons"
    C=empty('coat'); hw,hh=PW/2,PH/2; 
    outer=lambda p: _s(rbox((0,-1.35,-.18),(hw+.62+.0,hh-.95,.72),.50)(p),rbox((0,hh-.75,-.30),(hw+.48,1.35,.85),.62)(p),.9)+.05*np.sin(p[:,0]*3.4+p[:,1]*.6)*np.clip((-p[:,1]+1)/4,0,1)
    def f(p):
        d=outer(p); q=np.maximum(d,-(d+.13)); face=rbox((0,hh-1.55,.9),(hw-.02,1.75,1.4),.7)(p); neck=np.maximum(np.abs(p[:,0])-(.10+.0*p[:,1]),-p[:,2]); hem=-p[:,1]-(hh+.95); return np.maximum.reduce([q,-face,-np.maximum(neck,p[:,1]-(hh-2.6)),hem])
    o=sculpt('ct',f,(-hw-1.1,-hh-1.6,-1.4),(hw+1.1,hh+1.0,1.1),.055,YR,C)
    for y in(.55,-1.1,-2.75):
        b=lathe('cb_',[(0,.05),(.14,.05),(.18,.09),(.24,.08),(.25,0)],seg=48,m=OR); b.parent=C; b.location=(.42,y-.5,.56)
    for q in(-1,1): sculpt('slv',U(.2,cap((q*(hw+.55),.4,-.15),(q*(hw+1.15),-1.5,.05),.50,.42)),(min(q*(hw-.2),q*(hw+1.8)),-2.2,-.9),(max(q*(hw-.2),q*(hw+1.8)),1.1,.8),.055,YR,C)
    C.parent=P; return C
