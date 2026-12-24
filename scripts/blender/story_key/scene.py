"The spare key. 1 unit = 1 cm. Wall = plane y=0, camera on the -y side. Everything is driven by t (seconds)."
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from keygeo import *
TX=os.environ['TX']; S=reset(1080,1920); S.render.threads_mode='FIXED'; S.render.threads=int(os.environ.get('TH') or os.cpu_count())
S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'
S.cycles.use_adaptive_sampling=bool(int(os.environ.get('ADAPT','1'))); S.cycles.adaptive_threshold=.03; S.cycles.adaptive_min_samples=8; S.cycles.max_bounces=5; S.cycles.glossy_bounces=3; S.cycles.diffuse_bounces=2; S.cycles.transmission_bounces=5
su,ss=F.su,F.ss
def img(k,n,vec=None,lin=False,ext='REPEAT',proj='FLAT'):
    x=k.n('ShaderNodeTexImage',{'Vector':vec} if vec else {},extension=ext,projection=proj); x.image=bpy.data.images.load(f'{TX}/{n}.png',check_existing=True)
    if lin: x.image.colorspace_settings.name='Non-Color'
    if proj=='BOX': x.projection_blend=.25
    return x
def mapping(k,src,scale,loc=(0,0,0),rot=(0,0,0)): return k.n('ShaderNodeMapping',{'Vector':src,'Scale':scale,'Location':loc,'Rotation':rot}).outputs[0]
def objc(k): return k.n('ShaderNodeTexCoord').outputs['Object']
def mixc(k,f,a,b,mode='MIX'):
    x=k.n('ShaderNodeMix',data_type='RGBA',blend_type=mode); 
    for i,v in((0,f),(6,a),(7,b)):
        if isinstance(v,bpy.types.NodeSocket): k.l(v,x.inputs[i])
        else: x.inputs[i].default_value=v if i==0 else (*v,1)
    return x.outputs[2]
def attr(k,n='curv'): return k.n('ShaderNodeSeparateColor',{'Color':k.n('ShaderNodeVertexColor',layer_name=n).outputs[0]}).outputs
WET=[]   # value nodes that go 0 -> 1 on the rain night
def wet(k): v=k.n('ShaderNodeValue'); v.outputs[0].default_value=0; WET.append(v); return v.outputs[0]
# ------------------------------------------------------------------ materials
def metal(name,hi,mid,lo,r0=.24,r1=.52,sc=.16,rec=1.,bumpd=.004):
    "worn metal: bright rubbed edges, dull brown recesses, scratches, tarnish"
    m=mat(name,mid,.35,1.); k=N(m); o=objc(k); im=img(k,'scr',mapping(k,o,(sc,)*3),True,proj='BOX'); sp=k.n('ShaderNodeSeparateColor',{'Color':im.outputs[0]}).outputs; a=attr(k)
    big=k.n('ShaderNodeTexNoise',{'Vector':o,'Scale':1.1,'Detail':4.,'Roughness':.62}).outputs[0]; tar=k.n('ShaderNodeMapRange',{'Value':big,'From Min':.40,'From Max':.66}).outputs[0]
    c=mixc(k,tar,mid,tuple(.55*p+.45*q for p,q in zip(mid,lo))); c=mixc(k,k.math('MULTIPLY',a[0],.95),c,hi); d=k.n('ShaderNodeMath',{0:k.math('ADD',k.math('MULTIPLY',a[1],1.5*rec),k.math('MULTIPLY',a[2],.9*rec)),1:k.math('MULTIPLY',sp[1],1.)},operation='MULTIPLY_ADD').outputs[0]
    d=k.n('ShaderNodeMapRange',{'Value':k.math('ADD',k.math('MULTIPLY',a[1],1.7*rec),k.math('MULTIPLY',a[2],.8*rec)),'From Min':.08,'From Max':.9}).outputs[0]
    c=mixc(k,d,c,lo); c=mixc(k,k.math('MULTIPLY',sp[2],.7),c,lo); k.l(c,k.b.inputs['Base Color'])
    r=k.math('ADD',k.math('MULTIPLY',sp[1],r1-r0),r0); r=k.math('ADD',r,k.math('MULTIPLY',d,.32)); r=k.math('ADD',r,k.math('MULTIPLY',sp[0],.10)); r=k.math('SUBTRACT',r,k.math('MULTIPLY',a[0],.06)); k.l(r,k.b.inputs['Roughness'])
    k.l(k.math('SUBTRACT',1.,k.math('MULTIPLY',d,.55)),k.b.inputs['Metallic'])
    h=k.math('ADD',k.math('MULTIPLY',sp[0],-1.),k.math('ADD',k.math('MULTIPLY',sp[2],-1.6),k.math('MULTIPLY',sp[1],.5))); k.bump(h,.55,bumpd); return m
def woodm(name,tx,w,h,off=(0,0),rot=False,rough=(.34,.62),tint=(1,1,1),bd=.018,coat=.18,mark=None,wk=False):
    m=mat(name,(.1,.05,.03),.5,0,coat=coat,coat_r=.32,spec=.42); k=N(m); o=objc(k); s=k.n('ShaderNodeSeparateXYZ',{'Vector':o}).outputs
    a,b=(s[2],s[0]) if rot else (s[0],s[2]); d=k.math('MULTIPLY',s[1],.35)
    v=k.n('ShaderNodeCombineXYZ',{0:k.math('ADD',k.math('DIVIDE',k.math('ADD',a,d),w),.5+off[0]),1:k.math('ADD',k.math('DIVIDE',b,h),.5+off[1])}).outputs[0]
    c=mixc(k,1.,img(k,tx,v,ext='MIRROR').outputs[0],tint,'MULTIPLY'); hh=img(k,tx+'_h',v,True,'MIRROR').outputs[0]
    gr=k.n('ShaderNodeTexNoise',{'Vector':o,'Scale':.55,'Detail':5.,'Roughness':.6}).outputs[0]
    if mark:
        mk=img(k,mark,k.n('ShaderNodeCombineXYZ',{0:k.math('ADD',k.math('DIVIDE',s[0],8.),.5),1:k.math('ADD',k.math('DIVIDE',s[2],16.),.8)}).outputs[0],True,'EXTEND'); q=k.n('ShaderNodeSeparateColor',{'Color':mk.outputs[0]}).outputs
        c=mixc(k,k.math('MULTIPLY',q[0],.95),c,mixc(k,.42,mixc(k,1.,c,(2.55,2.45,2.3),'MULTIPLY'),(.34,.19,.095)))
        c=mixc(k,k.math('MULTIPLY',q[1],.55),c,(.02,.010,.006))
    k.l(c,k.b.inputs['Base Color']); r=k.n('ShaderNodeMapRange',{'Value':k.math('ADD',k.math('MULTIPLY',gr,.7),k.math('MULTIPLY',hh,.35)),'From Min':.3,'From Max':.75,'To Min':rough[1],'To Max':rough[0]}).outputs[0]; k.l(r,k.b.inputs['Roughness'])
    im=k.n('ShaderNodeSeparateColor',{'Color':img(k,'scr',mapping(k,o,(.09,.09,.09)),True,proj='BOX').outputs[0]}).outputs; k.bump(k.math('SUBTRACT',hh,k.math('MULTIPLY',im[0],.10)),.7,bd); return m
def yarnm(name,c1,c2,rough=.85,sh=.35,scale=14,wk=False):
    m=mat(name,c1,rough,0,sheen=sh); k=N(m); o=objc(k); n=k.n('ShaderNodeTexNoise',{'Vector':o,'Scale':scale,'Detail':3.}).outputs[0]; rnd=k.n('ShaderNodeObjectInfo').outputs['Random']
    f=k.n('ShaderNodeMapRange',{'Value':n,'From Min':.32,'From Max':.68}).outputs[0]; c=mixc(k,f,c1,c2)
    if wk: w=wet(k); c=mixc(k,k.math('MULTIPLY',w,.35),c,tuple(x*.25 for x in c1)); k.l(k.math('SUBTRACT',rough,k.math('MULTIPLY',w,.42)),k.b.inputs['Roughness'])
    k.l(c,k.b.inputs['Base Color']); k.bump(k.n('ShaderNodeTexNoise',{'Vector':o,'Scale':scale*5,'Detail':2.}).outputs[0],.5,.012); return m
brass=metal('brass',(.95,.70,.36),(.68,.43,.17),(.075,.036,.016)); brassh=metal('brassh',(.82,.55,.24),(.46,.27,.095),(.045,.022,.010),.28,.6,.14,1.2); steel=metal('steel',(.86,.85,.82),(.60,.59,.57),(.10,.085,.07),.18,.4,.2,.8)
red=yarnm('red',(.37,.040,.030),(.150,.013,.012),.92,.05,7,True); redf=mat('redf',(.40,.085,.060),.9)
# ------------------------------------------------------------------ the key  (origin = where the cord carries it)
ZK=-2.62; HY=-1.15
def f_key(x,y,z):
    # bow: a slightly flattened oval ring
    ex,ez=1.16,.90; X,Z=x,z+.66; a=np.arctan2(Z/ez,X/ex); px,pz=ex*np.cos(a),ez*np.sin(a); 
    for _ in range(2):    # nearest point on the ellipse, two refinement steps
        tx,tz=-ex*np.sin(a),ez*np.cos(a); a=a+((X-px)*tx+(Z-pz)*tz)/(tx*tx+tz*tz); px,pz=ex*np.cos(a),ez*np.sin(a)
    q=np.hypot(X-px,Z-pz); d=np.hypot(q/1.0,y/.80)*.88-.235*.88
    rad=np.hypot(x,y); sh=F.cyl(rad,z+4.45,.215+.03*np.clip((z+7.3)/5.5,0,1),2.80,.05); d=su(d,sh,.14)
    for zc,r,h in((-1.86,.40,.115),(-2.13,.315,.085),(-2.34,.36,.07)): d=su(d,F.cyl(rad,z-zc,r,h,.055),.05)
    d=su(d,F.cyl(rad,z+4.72,.275,.06,.04),.05)
    bit=F.box(x,y,z,(.80,0,-6.12),(.78,.125,.80),.035)
    cut=[((1.58,-5.80),(.52,.075)),((1.58,-6.42),(.40,.075)),((.75,-6.95),(.085,.36)),((1.55,-6.98),(.26,.22)),((1.60,-5.30),(.22,.10))]
    for (cx,cz),(hx,hz) in cut: bit=ss(bit,F.box(x,y,z,(cx,0,cz),(hx,1,hz),.02),.03)
    bit=su(bit,F.box(x,y,z,(.78,0,-6.12),(.10,.165,.78),.05),.05); bit=ss(bit,F.box(x,y,z,(.75,0,-6.95),(.075,1,.33),.02),.02)
    d=su(d,bit,.07); d=ss(d,F.cyl(rad,z+7.30,.095,.45,.01),.02); return d
RV=float(os.environ.get('VOX','.016'))
SW=empty('swing'); ZP=-.03; SW.location=(0,HY,ZP); K=empty('keyE',SW); K.location=(0,0,ZK-ZP)
keyo=solid('key',f_key,(-1.55,-.5,-7.4),(1.75,.5,.6),RV,brass,.05,.0035); keyo.parent=K
# ------------------------------------------------------------------ the hook: oval plate, two slotted screws, curled arm
def f_hook(x,y,z):   # local: plate on y=0, arm carries the cord at y=HY
    Z=z-.25; e=np.sqrt((x/.86)**2+(Z/1.42)**2)+1e-6; g=np.sqrt((x/.86**2)**2+(Z/1.42**2)**2)+1e-6; pl=e*(e-1)/g; q0=pl+.07; q1=np.abs(y+.05)-.11+.07
    d=np.sqrt(np.maximum(q0,0)**2+np.maximum(q1,0)**2)+np.minimum(np.maximum(q0,q1),0)-.07
    P=np.array([(0,.0,-.02),(0,-.35,-.05),(0,-.75,-.06),(0,HY-.05,-.03),(0,HY-.42,.10),(0,HY-.62,.40),(0,HY-.64,.78)]); P,s=resample(P,.05); best=np.full(x.shape,9.,'f4')
    for i,p in enumerate(P): r=.17+.10*math.exp(-s[i]/.22)-.02*(i/len(P)); best=np.minimum(best,np.sqrt((x-p[0])**2+(y-p[1])**2+(z-p[2])**2)-r)
    d=su(d,best,.12); d=su(d,np.sqrt(x**2+(y-HY+.64)**2+(z-.90)**2)-.255,.05)
    for sz,ang in((1.12,.5),(-.66,-.9)):
        rr=np.hypot(x,z-sz); d=ss(d,F.cyl(rr,y+.16,.225,.03,.01),.02); hd=np.sqrt(rr**2+(y-.12)**2)-.35; hd=np.maximum(hd,rr-.20); c,s_=math.cos(ang),math.sin(ang); d=su(d,hd,.015); d=ss(d,F.box(x*c+(z-sz)*s_,y,-x*s_+(z-sz)*c,(0,-.24,0),(.5,.07,.028),.01),.01)
    return d
hook=solid('hook',f_hook,(-1.05,-2.15,-1.35),(1.05,.08,1.85),RV*1.05,brassh,.05,.004,5)
# ------------------------------------------------------------------ red cord
R=.135
def cordpath():
    a=np.radians(np.linspace(205,-25,16)); r=.155+R; top=[(r*math.cos(t),0,r*math.sin(t)-.0) for t in a]; zb=ZK-ZP-R*1.0
    w=-1.40; q=.235+R+.02
    L=[(-.27,0,-.35),(-.20,0,-.85),(-.15,-.01,w),(-.13,-.06,w-.32),(-.05,-.22,zb+.62),(-.01,-q,zb+.25)]; bot=[(0,q*math.cos(t),zb+.05+(.22)*math.sin(t)) for t in np.radians(np.linspace(180+20,360-20,9))]
    Rr=[(-x,-y,z) for x,y,z in L[::-1]]; return L[::-1][:0]+[*top[::-1]][::-1][:0]+[*reversed(top)][:0]+[(x,y,z) for x,y,z in top[::-1]]+L+bot+Rr+[top[-1],top[-3]]
rope('cord',cordpath(),R,red,redf,SW,3,5,.62,.03,fuzz=34,flen=.11)
th=np.linspace(0,2*math.pi*4.6,150); rope('wrap',[( .30*math.cos(t),.215*math.sin(t),-1.27-t/(2*math.pi)*.155) for t in th],.082,red,redf,SW,3,4,.42,.025,14,7,.08)
for i,(dx,l) in enumerate(((.12,.85),(-.05,.62))): rope(f'tail{i}',[(.26,-.06+.05*i,-1.30),(.36+dx*.6,-.10,-1.52),(.40+dx,-.14+.1*i,-1.55-l*.6),(.36+dx,-.12+.1*i,-1.55-l)],.082,red,redf,SW,3,4,.42,.025,80,8+i,.12)
# ------------------------------------------------------------------ board, wall, door
def keymask():
    w,h,p=8.,16.,60; x,z=np.meshgrid((np.arange(int(w*p))/p-w/2),(h*.2-np.arange(int(h*p))/p),indexing='xy'); d=f_key(x,0*x,z-ZK); d=np.minimum(d,np.abs(np.hypot(x*1.6,(z+1.2)*.55)-.55)+.02); 
    G=gaussian_filter; g=np.random.default_rng(2); n=G(g.standard_normal(d.shape),9); n/=n.std(); a=np.clip(.5-(d-.05+.015*n)/.10,0,1); a=G(a,2.0)*np.clip(.86+.12*n,0,1); halo=np.clip(np.exp(-np.maximum(d-.06,0)/.35),0,1)*(1-a)
    from PIL import Image; Image.fromarray((np.stack([a,halo,a*0],-1)*255).astype('u1')).save(f'{TX}/mark.png')
keymask()
wal=woodm('walnut','walnut',9,22,tint=(.74,.68,.64),mark='mark'); oak=woodm('oak','oak',12,60,rough=(.30,.5),coat=.35,tint=(.66,.69,.74))
board=empty('bd')
def f_board(x,y,z):   # plank with a big worn chamfer
    d=F.box(x,y,z,(0,.75,-3.6),(3.7,.75,8.6),.05); ch=np.maximum(np.abs(x)-3.7,np.abs(z+3.6)-8.6)-(y-.42); return ss(np.maximum(d,ch*.707),np.full(x.shape,9.),.01)
def cham(name,x0,x1,z0,z1,yb,yf,c,m,r=.05):
    v=[(x0,yb,z0),(x1,yb,z0),(x1,yb,z1),(x0,yb,z1),(x0,yf+c*.8,z0),(x1,yf+c*.8,z0),(x1,yf+c*.8,z1),(x0,yf+c*.8,z1),(x0+c,yf,z0+c),(x1-c,yf,z0+c),(x1-c,yf,z1-c),(x0+c,yf,z1-c)]
    f=[(3,2,1,0),(11,10,9,8)][::-1]+[(i,(i+1)%4,4+(i+1)%4,4+i) for i in range(4)]+[(4+i,4+(i+1)%4,8+(i+1)%4,8+i) for i in range(4)]
    o=mesh(name,v,[(8,9,10,11),(3,2,1,0)]+f[2:],[m],sharp=20); import bmesh; b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free(); bev(o,r,3,15); return o
cham('board',-3.7,3.7,-12.6,4.6,1.4,.0,.42,wal,.06)
pl=mat('plaster',(.5,.33,.19),.86); k=N(pl); v=mapping(k,objc(k),(.045,.045,.045),rot=(math.pi/2,0,0)); k.l(mixc(k,1.,img(k,'plaster',v).outputs[0],(.60,.60,.62),'MULTIPLY'),k.b.inputs['Base Color']); k.bump(img(k,'plaster_h',v,True).outputs[0],.6,.05)
def quad(name,x0,x1,z0,z1,y,m): return mesh(name,[(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)],[(0,1,2,3)],[m],smooth=False)
quad('wall',-4.6,60,-60,60,1.35,pl)
# architrave: stepped moulding, then the door's stile, glass and glazing bars
for n,x0,x1,yb,yf,c in(('a1',-5.55,-4.5,1.6,-.10,.16),('a2',-7.0,-5.45,1.6,.25,.22),('a3',-8.0,-6.9,3.,.75,.2),('st',-10.2,-7.9,4.4,2.3,.25)): cham(n,x0,x1,-60,60,yb,yf,c,oak,.05)
for z in(-13.5,7.5): cham('bar',-60,-10.0,z-.6,z+.6,4.2,2.5,.25,oak,.05)
GL=[]
bd=mat('back',(0,0,0),1.); k=N(bd); uv=k.n('ShaderNodeTexCoord').outputs['Generated']; sp=k.n('ShaderNodeSeparateXYZ',{'Vector':uv}).outputs; v=k.n('ShaderNodeCombineXYZ',{0:sp[0],1:sp[2]}).outputs[0]; NIGHT=k.n('ShaderNodeValue'); NIGHT.outputs[0].default_value=0; k.l(mixc(k,NIGHT.outputs[0],img(k,'day',v).outputs[0],img(k,'night',v).outputs[0]),k.b.inputs['Emission Color']); BACKE=k.b.inputs['Emission Strength']; BACKE.default_value=1.
bk=quad('backdrop',-46,-6,-70,40,22,bd)
gm=mat('glass',(1,1,1),.05); k=N(gm); tr=k.n('ShaderNodeBsdfTransparent',{'Color':(.93,.96,.95,1)}); gl=k.n('ShaderNodeBsdfGlossy',{'Roughness':.06}); fr=k.n('ShaderNodeFresnel',{'IOR':1.5}); mx=k.n('ShaderNodeMixShader',{0:fr.outputs[0],1:tr.outputs[0],2:gl.outputs[0]}); k.l(mx.outputs[0],k.t.nodes['Material Output'].inputs['Surface']); quad('pane',-60,-10,-60,60,3.3,gm)
# ------------------------------------------------------------------ light
key=area('lamp',(20,-17,12),(0,0,-4),3.6,11500,(1.,.80,.57)); fill=area('fill',(-22,-34,16),(0,0,-4),22,1500,(.92,.95,1.)); win=area('win',(-19,-9,4),(1,0,-4),9,2300,(1.,.95,.88),24); strip=area('strip',(12,-13,-24),(0,-1,-5),4,300,(1.,.78,.55),12)
bg=S.world.node_tree.nodes['Background']; bg.inputs[0].default_value=(.95,.88,.82,1); bg.inputs[1].default_value=.13
exec(open(f'{HERE}/items.py').read())
exec(open(f'{HERE}/night.py').read())
exec(open(f'{HERE}/story.py').read())
