"""Spit. Don't rinse. (Turns Out): a green coat on a tooth, a glass of water takes it off; brush again, spit, no water, it stays.
The movements come from tooth_moves.mjs (the layout draft the client said yes to). 1 unit = 100 of its pixels. Honest: the coat stands for the fluoride, which nobody can see; the tooth is never dirty."""
import os,sys,json,subprocess; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from lib import *
import sdf
from scipy import ndimage as nd
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
S=reset(1080,1920); S.view_settings.view_transform='Khronos PBR Neutral'; S.view_settings.look='None'
MV=json.loads(subprocess.run(['node',HERE+'/tooth_moves.mjs'],capture_output=True,check=True).stdout); U,C,E=sdf.U,sdf.cap,sdf.ell
# ---------- the tooth: the draft's outline, blown up into a body (a soap film over the outline gives an even, round swelling)
BEZ=[(-190,-120),(-195,-215),(-130,-236),(-78,-212),(-40,-192),(40,-192),(78,-212),(130,-236),(195,-215),(190,-120),(186,-20),(166,40),(155,110),(142,200),(122,262),(86,262),(48,262),(52,158),(0,158),(-52,158),(-48,262),(-86,262),(-122,262),(-142,200),(-155,110),(-166,40),(-186,-20),(-190,-120)]
P=[]
for i in range(0,len(BEZ)-1,3):
    a,b,c,d=[np.array(q,float) for q in BEZ[i:i+4]]
    for s in np.linspace(0,1,40,endpoint=False): P.append(a*(1-s)**3+3*b*s*(1-s)**2+3*c*s*s*(1-s)+d*s**3)
P=np.array(P)/100*(1,-1)
H_=.03; X=np.arange(-2.9,2.9+1e-6,H_); Z=np.arange(-3.6,3.2+1e-6,H_)
from skimage.measure import points_in_poly
def inside(): g=np.stack(np.meshgrid(X,Z,indexing='ij'),-1).reshape(-1,2); return points_in_poly(g,P).reshape(len(X),len(Z))
IN=inside(); idx=-np.ones(IN.shape,int); idx[IN]=np.arange(IN.sum()); I,J=np.nonzero(IN); n=len(I); r_,c_,v_=[np.arange(n)],[np.arange(n)],[np.full(n,4.)]
for di,dj in((1,0),(-1,0),(0,1),(0,-1)): k=idx[I+di,J+dj]; q=k>=0; r_.append(np.nonzero(q)[0]); c_.append(k[q]); v_.append(np.full(q.sum(),-1.))
phi=np.zeros(IN.shape); phi[IN]=spsolve(coo_matrix((np.concatenate(v_),(np.concatenate(r_),np.concatenate(c_)))).tocsr(),np.full(n,H_*H_))
G4=4*phi; gr=np.hypot(*np.gradient(G4,H_)); near=nd.distance_transform_edt(~nd.binary_erosion(IN,iterations=2),return_indices=True); k=nd.gaussian_filter(gr,1.5)[tuple(near[1])]
D_out=nd.distance_transform_edt(~IN)*H_; G4=np.where(IN,G4,-np.maximum(k,.6)*D_out); G4=nd.gaussian_filter(G4,2.2)
DEP=.80; GX,GZ=np.gradient(G4,H_)
def smp(A,x,z): return nd.map_coordinates(A,[(x+2.9)/H_,(z+3.6)/H_],order=1,mode='nearest')
def body(o=0.):
    def f(p):
        y=p[:,1]/DEP; F=y*y-smp(G4,p[:,0],p[:,2]); g=np.sqrt((2*y/DEP)**2+smp(GX,p[:,0],p[:,2])**2+smp(GZ,p[:,0],p[:,2])**2); return F/np.maximum(g,.5)-o
    return f
def depth(x,z): return DEP*np.sqrt(np.maximum(0,smp(G4,np.atleast_1d(x),np.atleast_1d(z))))
ZS=np.linspace(2.6,-1,181)
def top(x,y):
    "height of the crown at x, y"
    d=depth(np.full(181,x),ZS); k=np.nonzero(d>=abs(y)+1e-3)[0]; return ZS[k[0]] if len(k) else 1.2
# ---------- surfaces (the bare tooth is clean but dull; all the shine belongs to the coat)
ENA=mat('enamel',(.93,.925,.90),.62,coat=.0,sss=.25); k=N(ENA); lw=k.n('ShaderNodeLayerWeight',{'Blend':.5}).outputs[1]; k.l(k.ramp(lw,[(.15,(.95,.955,.95)),(.55,(.74,.80,.85)),(.95,(.36,.47,.56))]),k.b.inputs['Base Color']); ENA.node_tree.nodes['Principled BSDF'].inputs['Subsurface Radius'].default_value=(.5,.4,.3)
COAT=mat('coat',(.0,.52,.43),.05,coat=1.,coat_r=.02); k=N(COAT); lw=k.n('ShaderNodeLayerWeight',{'Blend':.5}).outputs[1]; k.l(k.math('ADD',k.math('MULTIPLY',k.math('POWER',lw,1.7),.90),.13),k.b.inputs['Alpha'])
def clear(m,c=(.95,.98,1.)):
    "light goes through to what stands behind it"
    t=m.node_tree; b=t.nodes['Principled BSDF']; o=next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL'); lp=t.nodes.new('ShaderNodeLightPath'); tr=t.nodes.new('ShaderNodeBsdfTransparent'); mx=t.nodes.new('ShaderNodeMixShader'); tr.inputs[0].default_value=(*c,1)
    mm=t.nodes.new('ShaderNodeMath'); mm.operation='MAXIMUM'; t.links.new(lp.outputs['Is Shadow Ray'],mm.inputs[0]); t.links.new(lp.outputs['Is Diffuse Ray'],mm.inputs[1]); t.links.new(mm.outputs[0],mx.inputs[0]); t.links.new(b.outputs[0],mx.inputs[1]); t.links.new(tr.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],o.inputs[0])
def thin(n,col,lo,hi,pw,sh=(1,1,1),blend=.5,tr=0.):
    "see-through, with a clear bright rim: reads as glass or water on a plain ground, never black"
    m=mat(n,col,.03,coat=1.,coat_r=.0); k=N(m); lw=k.n('ShaderNodeLayerWeight',{'Blend':blend}).outputs[1]; k.l(k.math('ADD',k.math('MULTIPLY',k.math('POWER',lw,pw),hi-lo),lo),k.b.inputs['Alpha']); k.b.inputs['Transmission Weight'].default_value=tr; k.b.inputs['IOR'].default_value=1.33; clear(m,sh); return m
WAT=thin('water',(.28,.68,.97),.38,1.,1.1,(.86,.95,1.),tr=.62); DROP=mat('drop',(.50,.83,1.),.0,trans=.90,ior=1.33,coat=1.,coat_r=.0); clear(DROP,(.86,.95,1.)); STR=mat('stream',(.50,.83,1.),.0,trans=.80,ior=1.33,coat=1.,coat_r=.0); clear(STR,(.86,.95,1.))
WIN=thin('wglass',(.24,.64,.95),.72,1.,1.5,(.84,.94,1.),tr=.45); SHT=thin('sheet',(.50,.82,1.),.16,.95,1.2,tr=.35); GLA=thin('glass',(.42,.62,.72),.07,.95,1.7,blend=.42); RIM=mat('rim',(.50,.70,.80),.05,coat=1.); clear(COAT,(.80,1.,.96))
TEAL=mat('tdrop',(.02,.50,.43),.05,coat=1.); FO=mat('foam',(.95,.955,.96),.30,coat=.6,coat_r=.1,sss=.5); FO.node_tree.nodes['Principled BSDF'].inputs['Subsurface Radius'].default_value=(.25,.25,.25)
BLU=mat('brush',(.025,.10,.40),.22,coat=1.,coat_r=.03); BW=mat('bw',(.90,.92,.96),.45,sss=.2); BL=mat('bl',(.42,.52,.88),.45,sss=.2)
WALL=mat('wall',(.93,.70,.575),.9)
mesh('sweep',[(x,y,z) for y,z in [(-60,-2.62),(6,-2.62)]+[(6+34*math.sin(a),31.38-34*math.cos(a)) for a in np.linspace(.03,math.pi/2,40)]+[(40,120)] for x in(-160,160)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(42)],[WALL],sharp=60)
# ---------- the tooth and what sits on it turn around its foot
TT=empty('TT'); TT.location=(0,0,-2.62)
def on(o,keep=True): o.parent=TT; o.location=(0,0,2.62); return o
GRV=[C((-.34,-2.,1.78),(-.07,-2.2,.98),.07,.03),C((.36,-2.,1.78),(.02,-2.2,1.30),.07,.03)]
def grooves(p):        # two shallow lines in the front of the crown, cut along the view
    q=p.copy(); m=lambda a,b: (lambda h:np.hypot(p[:,0]-a[0]-h*(b[0]-a[0]),p[:,2]-a[1]-h*(b[1]-a[1])))(np.clip(((p[:,0]-a[0])*(b[0]-a[0])+(p[:,2]-a[1])*(b[1]-a[1]))/((b[0]-a[0])**2+(b[1]-a[1])**2),0,1))
    d=np.minimum(m((-.36,1.85),(-.06,.98)),m((.38,1.85),(.0,1.30))); return np.where(p[:,1]<0,.06*np.exp(-(d/.055)**2),0)
b0=body(); tooth=on(sdf.sculpt('tooth',lambda p:b0(p)+grooves(p),(-2.3,-1.9,-2.9),(2.3,1.9,2.6),.035,ENA))
SH=lambda p:np.maximum(body(.17)(p),-body(.02)(p)); whole=on(sdf.sculpt('coat',sdf.sub(.02,body(.17),body(.02)),(-2.5,-2.1,-3.1),(2.5,2.1,2.8),.04,COAT))
LIVE=[]
def live(n,f,lo,hi,res,m,stick=True):
    try: o=sdf.sculpt(n,f,lo,hi,res,m,lim=.5)      # lim: no corner may jump out as a spike
    except ValueError: return None
    LIVE.append(o); return on(o) if stick else o
fing=lambda x,s:.34*np.sin(x*3.1+s)+.22*np.sin(x*7.3+s*2.1)+.12*np.sin(x*13+s*.7)
def coat(q):
    bp,wp=q['bp'],q['wp']; whole.hide_render=not(bp>=1 and wp<=0)
    if bp<=0 or wp>=1 or not whole.hide_render: return
    if bp<1: ed=lambda p: (2.5-bp*6.4-fing(p[:,0],3 if q['two'] else 1)*1.3*math.sin(math.pi*bp))-p[:,2]        # kept above the line
    else: ed=lambda p: p[:,2]-(2.5-wp*6.2-fing(p[:,0],5)*2.1*math.sin(math.pi*min(1,wp*1.1)))
    live('coat_',sdf.inter(.14,sdf.sub(.02,body(.17),body(.02)),lambda p:ed(p)*.55),(-2.5,-2.1,-3.1),(2.5,2.1,2.8),.045,COAT)
def film(q,t):
    "the water running down over the tooth"
    k,e=q['sheet']
    if k<=0 or e>=1: return
    o_=.235-.19*max(0,e)**.6; am=1-.6*max(0,e)
    def f(p):
        r=am*.030*np.sin(p[:,0]*9+2.2*np.sin(p[:,2]*2.3+t*13))+am*.022*np.sin(p[:,2]*7+t*24+p[:,0]*4); a=body(o_)(p)-r; z=p[:,2]
        hi=2.6-e*6.4-fing(p[:,0],2)*1.0*math.sin(math.pi*e); lo=2.15-k*5.6-fing(p[:,0],7)*1.2*math.sin(math.pi*k); return np.maximum(a,np.maximum((z-hi)*.6,(lo-z)*.6))
    live('sheet',f,(-2.6,-2.2,-2.7),(2.6,2.2,2.9),.05,SHT)
# ---------- foam: every ball of the draft is a clump of bubbles
rr=np.random.default_rng(5); sph=lathe('ball',[(math.sin(u),-math.cos(u)) for u in np.linspace(0,math.pi,15)],m=FO,seg=22,sharp=180); SPH=sph.data; sph.hide_render=True; DRP=SPH.copy(); DRP.materials.clear(); DRP.materials.append(DROP); DRT=SPH.copy(); DRT.materials.clear(); DRT.materials.append(TEAL); POOL={}; USED={}
def ball(kind,me,loc,sc,rot=None,stick=False):
    L=POOL.setdefault(kind,[]); i=USED.get(kind,0); USED[kind]=i+1
    if i>=len(L): o=link(bpy.data.objects.new(kind,me)); o.parent=TT if stick else None; o.rotation_mode='QUATERNION'; L.append(o)
    o=L[i]; o.hide_render=False; o.location=loc; o.scale=sc; o.rotation_quaternion=rot or (1,0,0,0)
TOP={(i,j):top(-1.95+i*.05,-1.0+j*.1) for i in range(79) for j in range(21)}
def edge3(u,y):
    a=abs(u); s=1 if u>=0 else -1
    if a<.62: x=u/.62*1.78; return np.array((x,y,TOP[(int(round((x+1.95)/.05)),int(round((y+1.)/.1)))])),np.array((0,0,1.))
    k=(a-.62)/.38; z=1.3-k*2.2; x=s*(1.9-k*k*.3); y*=.45; return np.array((x-s*y*y*.6,y,z)),np.array((s,0,.1))
NB=64
def jig(i):
    g=np.random.default_rng(i+100); v=g.normal(size=(NB,3)); v/=np.linalg.norm(v,axis=1,keepdims=True); return g.uniform(-.95,.45),v,.06+.20*g.uniform(size=NB)**2,g.uniform(.84,.95,NB)
JG={}; import bmesh; from scipy.spatial import cKDTree as KD
def ico(n): bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=n,radius=1); bm.verts.ensure_lookup_table(); V=np.array([v.co for v in bm.verts]); F=np.array([[l.index for l in f.verts] for f in bm.faces]); bm.free(); return V,F
IC={3:ico(3),2:ico(2)}
def balls(name,C_,R_,sub_,m):
    "many bubbles in one mesh"
    V,F=IC[sub_]; n=len(C_)
    if not n: return
    v=(V[None]*R_[:,None,None]+C_[:,None]).reshape(-1,3); f=(F[None]+np.arange(n)[:,None,None]*len(V)).ravel(); me=bpy.data.meshes.new(name); me.vertices.add(len(v)); me.vertices.foreach_set('co',v.astype(np.float32).ravel()); me.loops.add(len(f)); me.loops.foreach_set('vertex_index',f.astype(np.int32)); me.polygons.add(len(f)//3); me.polygons.foreach_set('loop_start',np.arange(0,len(f),3,dtype=np.int32)); me.update(calc_edges=True); me.shade_smooth(); me.materials.append(m); LIVE.append(on(link(bpy.data.objects.new(name,me))))
def foam(q):
    A=[];AR=[];B=[];BR_=[]
    for i,fall,a,b,r,_ in q['foam']:
        y,v,s,d=JG.setdefault(i,jig(i)); r=max(.005,r/100)*1.12
        if fall: c=np.array((a/100,y*.8,-b/100))
        else: p,n_=edge3(a,y); c=p+n_*(b/100*.9+.04)
        A.append(c); AR.append(r*.97); B.append(c+v*(r*d)[:,None]); BR_.append(r*s)
    if not A: return
    A=np.array(A); AR=np.array(AR); T_=KD(A); K_=min(24,len(A))
    def f(p):
        d,i=T_.query(p,k=K_); d=(d-AR[i]).reshape(len(p),K_); m=d.min(1,keepdims=True); return .6*(m[:,0]-.055*np.log(np.exp(-(d-m)/.055).sum(1)))
    live('foam',f,np.floor((A.min(0)-.45)/.045)*.045,A.max(0)+.45,.045,FO); dn=np.clip(T_.query(A,k=min(4,len(A)))[0][:,-1]/AR-1.8,0,1) if len(A)>3 else np.ones(len(A))      # a ball on its own stays smooth
    B=[a+(b-a)*(1-.07*x) for a,b,x in zip(A,B,dn)]; balls('foam2',np.concatenate(B),np.concatenate(BR_),2,FO)
def drops(q):
    for i,x,y,r,k,vx,vy in q['drops']:
        h=np.random.default_rng(i+40).uniform(size=2)
        if k!='f' and h[0]>.5: continue      # fewer, rounder, of very different sizes
        if k!='f': r*=.45+1.35*h[1]**2
        g=JG.setdefault(('d',i),(np.random.default_rng(i+9000).uniform(-1.1,.7),)); r/=100; V=Vector((vx,0,-vy)); l=1+min(.16,V.length/4000); ro=V.to_track_quat('Z','Y') if V.length>1 else None
        m={'w':DRP,'c':DRT,'f':SPH}[k]; ball('d'+k,m,(x/100,g[0]-.3,-y/100),(r/math.sqrt(l),r/math.sqrt(l),r*l),ro)
def stream(q,t):
    a,e=q['stream']; G=q['glass']
    if a<=0 or e>=1: return
    x0,z0=(G['x']/100+.04,-G['y']/100-.02) if G else (1.5,3.52); A=lambda k:np.array((x0+(.10-x0)*(1-(1-k)**1.35),-1.75+1.55*k,z0+(2.02-z0)*(k*k*.85+k*.15))); w=lambda k:(.20-.07*k+.028*math.sin(k*19-t*34)+.018*math.sin(k*41-t*50))*(1-e*.5)
    K=np.linspace(e,a,20); p=[C(A(u),A(v),w(u),w(v)) for u,v in zip(K[:-1],K[1:])]
    if a>=1 and e<.5:
        p.append(E((.1,-.15,1.98),(.75,.7,.14)))
        for i in range(13): th=i*2.4; u=(t*3.1+i*.37)%1; L=.45+1.25*u; p.append(C((.1+.3*math.cos(th),-.15+.3*math.sin(th),2.0),(.1+L*math.cos(th),-.15+L*.8*math.sin(th),2.05+(.35+.5*((i*.61)%1))*math.sin(math.pi*min(1,u*1.1))),.11,.05*(1-.5*u)))
    live('stream',U(.10,*p),(-1.9,-2.2,1.5),(2.4,1.4,4.0),.035,STR,False)
PUD=lathe('pud',[(0,-.03),(1,-.03),(1.0,-.005),(.985,.012),(.95,.022),(0,.03)],m=STR,seg=128,sharp=180)
# ---------- the glass hangs from its left lip, like in the draft; its water stays level
GS=empty('GS'); gl=lathe('tumbler',[(0,-2.32),(.60,-2.32),(.665,-2.25),(.78,-.02),(.765,0),(.745,-.02),(.63,-2.10),(0,-2.10)],m=GLA,seg=128,sharp=50); gl.parent=GS; gl.location=(.78,0,0)
for z_,R_,w_ in((-.012,.764,.016),(-2.30,.615,.020)): o=lathe('rim',[(R_+w_*math.cos(a),z_+w_*math.sin(a)) for a in np.linspace(0,2*math.pi,13)[:-1]],m=RIM,seg=128,sharp=180); o.parent=GS; o.location=(.78,0,0)
_g=np.random.default_rng(2).uniform(size=(60000,3))*(1.6,1.6,2.1)+(-.02,-.8,-2.095); INS=_g[np.hypot(_g[:,0]-.78,_g[:,1])<.63+.115*(_g[:,2]+2.10)/2.08]      # points inside the glass: the water keeps its volume at any tilt
def glass(q):
    G=q['glass']; GS.location=(G['x']/100,-1.75,-G['y']/100) if G else (40,0,0)
    if not G: return
    GS.rotation_euler=(0,G['a'],0); a=G['a']; fr=min(.74*G['lev'],.74-.30*max(0,min(1,(-a-.65)/.7))); sl=G['sl']; n=np.array((math.sin(sl-a)*1.,0,math.cos(sl-a))); lv=float(np.quantile(INS@n,max(.004,fr)))      # straight up, seen from the turned glass
    def f(p):
        z=p[:,2]; R=.63+.115*(z+2.10)/2.08-.004; c=np.hypot(p[:,0]-.78,p[:,1]); wall=np.maximum((c-R)*.99,-2.095-z); return np.maximum(wall,p@n-lv)
    o=live('gw',f,(-.05,-.85,-2.2),(1.65,.85,.1),.03,WIN,False)
    if o: o.parent=GS
# ---------- the brush: every bristle is fixed in the head and held back at its tip
BR=empty('BR'); BR.parent=TT
hd=sdf.sculpt('head',U(.25,sdf.rbox((-.05,0,.02),(.98,.36,.19),.17),C((.9,0,.05),(1.9,0,.06),.15,.13),C((1.9,0,.06),(7.6,0,.34),.13,.30)),(-1.3,-.6,-.5),(7.9,.6,.9),.04,BLU,BR)
def bristles(q):
    B=q['brush']
    if not B: BR.location=(40,0,0); return
    BR.location=(B['x']/100,0,-B['y']/100+2.62); BR.rotation_euler=(0,B['tilt'],0); V=[];F=[[],[]]; lag=-B['lag']/100; g=np.random.default_rng(1); s=np.linspace(0,1,7)
    for i in range(13):
        for j in range(5):
            bx=-.88+i*.145; by=(j-2)*.145
            if (bx/.98)**4+(by/.40)**4>1.02: continue
            hit=-B['y']/100-top(max(-1.85,min(1.85,B['x']/100+bx)),max(-.95,min(.95,by))) if B['press']>.95 else .84; L0=max(.50,min(.98,hit+.02))
            for _ in range(16):
                a=g.uniform(0,6.28); r=.062*math.sqrt(g.uniform()); ox,oy=r*math.cos(a),r*math.sin(a); L=L0*g.uniform(.95,1.02); sp=1+B['press']*.9; l=lag*(L/.8)*g.uniform(.85,1.15)+(ox*sp-ox); z=-.12-(L-.12)*s; x=bx+ox+l*s**2; y=by+oy+(oy*sp-oy)*s**2+by*.25*B['press']*s**2; z=z+abs(l)*.25*s**2; w=.0165
                b=len(V)
                for X_,Y_,Z_ in zip(x,y,z): V+=[(X_+w*math.cos(h),Y_+w*math.sin(h),Z_) for h in(0,1.571,3.142,4.712)]
                F[1 if j in(1,3) else 0]+=[(b+4*m+h,b+4*m+(h+1)%4,b+4*m+4+(h+1)%4,b+4*m+4+h) for m in range(6) for h in range(4)]
    o=mesh('bris',V,F[0]+F[1],[BW,BL],[0]*len(F[0])+[1]*len(F[1]),sharp=180); o.parent=BR; LIVE.append(o)
# ---------- light and camera
bg=S.world.node_tree.nodes['Background']; bg.inputs[0].default_value=(1.,.95,.92,1); bg.inputs[1].default_value=.62
area('key',(-9,-9,13),(0,0,0),7,1700,(1,.97,.94)); area('side',(10,-4,5),(0,0,0),5,420,(.95,.97,1)); area('rim',(3,9,10),(0,0,1),6,900,(1,.98,.96)); area('strip',(-6.5,-12,3),(0,0,0),1.1,260,(1,1,1),sy=9); wl=area('wallight',(0,-6,26),(0,20,8),22,5200,(1,.97,.94))
GL=area('glint',(0,-13,4),(0,0,0),1.4,0,(1,1,1),sy=10)
CAM=camera(112); cd=CAM.data; cd.dof.use_dof=True; cd.clip_end=400; aim(CAM,Vector((0,-39.7,6.4)),Vector((0,0,2.1)),0); cd.dof.focus_distance=39.; cd.dof.aperture_fstop=112/1000/.55
def state(f):
    q=MV[f]; t=q['t']
    for o in LIVE: d=o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(d)
    LIVE.clear()
    for L in POOL.values():
        for o in L: o.hide_render=True
    USED.clear(); TT.rotation_euler=(0,q['sw'],0); TT.scale=(1+q['sq']*.8,1+q['sq']*.8,1-q['sq'])
    coat(q); film(q,t); foam(q); drops(q); stream(q,t); glass(q); bristles(q); p=q['pud']; PUD.hide_render=p<.02; PUD.location=(0,0,-2.60); PUD.scale=(3.*min(1,p+.15),1.9*min(1,p+.15),1)
    g=[(t-a)/(b-a) for a,b in((1.95,2.6),(11.2,12.1)) if a<t<b]; GL.data.energy=900*math.sin(math.pi*g[0]) if g else 0; GL.location.x=-9+18*g[0] if g else 0; GL.rotation_euler=(Vector((0,0,0))-GL.location).to_track_quat('-Z','Y').to_euler() if GL.rotation_mode!='QUATERNION' else GL.rotation_euler
from PIL import Image,ImageDraw,ImageFont
FONT=HERE+'/../cover/Inter-ExtraBold.otf'
SAY=[(0,2.3,[('Rinse after',0),('brushing?',0)],98),(3.1,5.5,[('Water washes',3.1),('the fluoride away.',3.1)],98),(9.6,99,[('Spit.',9.6),("Don't rinse.",10.15)],130)]
STAR=[(-120,-120,2.05,34),(120,-40,2.3,24),(-128,-110,11.5,46),(118,-150,11.85,30),(95,70,12.2,24),(-128,-110,12.7,40)]
def words(path,t,q=4):
    "the words and the small sparkles, drawn four times too big and brought down so that they stay sharp"
    im=Image.open(path).convert('RGB'); W,H=im.size; k=W/1080
    for lay in('star','word'):
        m=Image.new('L',(W*2,H*2),0); d=ImageDraw.Draw(m)
        if lay=='star':
            for x,y,a,z in STAR:
                u=(t-a)/.6
                if 0<u<1: R=z*3*math.sin(math.pi*u)*k; cx,cy=(540+x*1.5)*2*k,(1275+y*1.5)*2*k; d.polygon([(cx+(R if i%2==0 else R*.16)*math.cos(i*math.pi/4+u*.9),cy+(R if i%2==0 else R*.16)*math.sin(i*math.pi/4+u*.9)) for i in range(8)],fill=255)
        else:
            for a,b,L,sz in SAY:
                if not a<=t<b+.2: continue
                for i,(tx,t0) in enumerate(L):
                    u=1 if t0==0 else smooth(t,t0,t0+.18); o=(1-smooth(t,b,b+.2))*u
                    if o>0: d.text((W,(318+i*sz*1.14+(1-u)*22)*2*k),tx,font=ImageFont.truetype(FONT,round(sz*2*k)),fill=round(255*o),anchor='mm')
        m=m.resize((W,H),Image.LANCZOS); im.paste((255,255,255) if lay=='star' else (18,61,58),(0,0),m)
    im.save(path)
def frame(f,pct,spp,path):
    a=time.time(); state(f); S.frame_set(f); S.render.resolution_percentage=pct; S.cycles.samples=spp; S.render.filepath=path; b=time.time(); bpy.ops.render.render(write_still=True); words(path,f/24); print('FR',f,round(time.time()-a,1),'set',round(b-a,1),flush=True)
if __name__=='__main__':
    S.cycles.transparent_max_bounces=16; S.cycles.max_bounces=12; S.cycles.transmission_bounces=12; a=sys.argv[1:]; base=os.environ.get('BL_OUT','/tmp/w')
    if a[0]=='still': fr=[round(float(x)*24) for x in a[1].split(',')]; pct,spp,o=int(a[2]),int(a[3]),f'{base}/still_tooth'
    else: p,m=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); fr=range(int(a[1])+p,int(a[2]),m); pct,spp,o=int(os.environ.get('BL_PCT','100')),int(a[3]),f'{base}/fr_tooth'
    os.makedirs(o,exist_ok=True)
    for f in fr:
        path=f'{o}/f{f:04d}.png'
        if a[0]=='still' or not os.path.exists(path): frame(f,pct,spp,path)
