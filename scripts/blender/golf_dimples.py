"""Why golf balls have dimples (Turns Out). Moves are timed in state(), the camera in CK, the voice in snd_golf_dimples.py. 1 unit = 1 cm
    python golf_dimples.py still 0,2.6,20.4 30 6      python golf_dimples.py anim 0 734 16 0 8"""
from workbench import *
import json
SAGE=mat('sage',(.27,.40,.27),.78,sheen=.2); bpy.data.objects['table'].data.materials[0]=SAGE; CREAM=mat('cream',(.88,.80,.64),.36,coat=.4); FOREST=mat('forest',(.012,.060,.040),.42,coat=.3); TANG=mat('tang',(1.,.20,.012),.35,coat=.4); BRASS=mat('brass',(.86,.58,.26),.28,1.)
BALLM=mat('ball',(.60,.585,.54),.30,coat=.8,coat_r=.12); FELT=mat('felt',(.035,.13,.07),.95,sheen=.6); k=N(FELT); nn=k.n('ShaderNodeTexNoise',{'Scale':9.,'Detail':6.}).outputs[0]; k.bump(nn,.5,.06)
R=2.13
def fib(n):
    i=np.arange(n)+.5; ph=np.arccos(1-2*i/n); th=math.pi*(1+5**.5)*i; return np.c_[np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)]
def relaxed(n):
    p=fib(n)
    for _ in range(60):
        d=p[:,None]-p[None]; q=(d**2).sum(-1)+np.eye(n); f=(d/q[...,None]**2.5).sum(1); f-=p*(f*p).sum(1,keepdims=True); p+=f/np.abs(f).max()*.012; p/=np.linalg.norm(p,axis=1,keepdims=True)
    return p
DP=relaxed(332)
def ball(name,dimpled=True,sub=7,m=None):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub if dimpled else 6,radius=1); o=bpy.context.object; o.name=name; n=len(o.data.vertices); c=np.empty(n*3); o.data.vertices.foreach_get('co',c); c=c.reshape(-1,3); c/=np.linalg.norm(c,axis=1,keepdims=True); r=np.full(n,R)
    if dimpled:
        a=.094
        for i in range(0,n,20000):
            d=np.arccos(np.clip((c[i:i+20000]@DP.T).max(1),-1,1)); u=np.clip(d/a,0,1.35); r[i:i+20000]-=.075*np.clip(1-u**2,0,1)**.85; r[i:i+20000]+=.006*np.exp(-((u-1.08)/.12)**2)
    o.data.vertices.foreach_set('co',(c*r[:,None]).ravel()); o.data.materials.append(m or BALLM); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); o.data.update(); return o
def tee(x,y,m=TANG):
    o=lathe('tee',[(0,0),(.05,.1),(.17,.9),(.22,3.2),(.34,3.75),(.62,4.15),(.62,4.25),(.52,4.24),(.30,4.05),(0,3.98)],m=m,seg=64); o.location=(x,y,-1.2); return o

STEELD=mat('steeld',(.55,.57,.60),.3,1.); MARI=mat('mari',(1.,.56,.10),.42,coat=.25); LINEM=mat('line',(.86,.84,.76),.8)
FPS_=24; END=30.6; CUTS=[0,6.35,8.75,18.95,24.6,END]; e=lambda x,a,b: smooth(x,a,b)
def ico(name,sub,m): 
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub,radius=1); o=bpy.context.object; o.name=name; o.data.materials.append(m); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); return o
# ---- the range: two lanes going away from the camera (towards -y), one smooth ball, one dimpled
RNG=empty('range'); X=(-3.3,3.3); H0=4.17-1.2+R-.12; D1,D2=-24.,-48.
FAIR=mat('fair',(.055,.19,.09),.95,sheen=.5); k=N(FAIR); nn=k.n('ShaderNodeTexNoise',{'Vector':k.n('ShaderNodeTexCoord').outputs['Object'],'Scale':3.,'Detail':8.}).outputs[0]; k.l(k.ramp(nn,[(.3,(.042,.155,.072)),(.7,(.075,.24,.115))]),k.b.inputs['Base Color']); k.bump(nn,.6,.05)
fw=rbox('fair',15.6,80,.12,1.2,FAIR,.04); fw.location=(0,-26,0); fw.parent=RNG
for y in(D1,D2): o=rbox('line',15.4,.35,.02,.02,LINEM,.005); o.location=(0,y,.13); o.parent=RNG
def flag(x,y,txt,m):
    g=empty('flag',RNG); g.location=(x,y,0); o=lathe('pole',[(0,0),(.09,0),(.09,8.6),(0,8.7)],m=CREAM,seg=24); o.parent=g
    nx=24; v=[];f=[]
    for i in range(nx+1):
        for z in(6.1,8.5): v.append((i/nx*4.2,.22*math.sin(i/nx*5),z))
    f=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(nx)]; o=mesh('cloth',v,f,[m]); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.05; o.parent=g
    c=bpy.data.curves.new('txt','FONT'); c.body=txt; c.size=1.7; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=.03; c.font=bpy.data.fonts.load(str(HERE.parent/'cover'/'InterDisplay-Bold.otf')); c.materials.append(FOREST); o=link(bpy.data.objects.new('txt',c)); o.location=(2.1,.42,7.3); o.rotation_euler=(math.pi/2,0,math.pi); o.parent=g; return g
FL=(flag(-7.4,D1,'HALF',CREAM),flag(-7.4,D2,'FULL',MARI))
SM=ball('SM',False); DM=ball('DM',True,7); SM.parent=RNG; DM.parent=RNG
for x in X: t_=tee(x,0,CREAM); t_.parent=RNG
def club(x):
    g=empty('club',RNG); o=rbox('head',2.3,.8,1.5,.25,STEELD,.12); o.location=(0,.45,-.75); o.parent=g; o=lathe('shaft',[(0,0),(.16,0),(.2,22),(0,22)],m=FOREST,seg=32); o.location=(.9,.45,.4); o.rotation_euler=(.0,.10,0); o.parent=g; return g
CL=[club(x) for x in X]
def fly(t,D,T,h,h0=.35,bounce=.22):
    "distance along the lane and height"
    u=(t-h0)/T
    if u<=0: return 0,H0
    if u<1: a=1-(1-u)**1.35; return D*.86*a,H0+(R+.12-H0)*u+4*h*u*(1-u)
    k=min(1,(u-1)/.75); return D*(.86+.14*(1-(1-k)**2.2)),R+.12+4*bounce*h*max(0,(u-1)/.30)*max(0,1-(u-1)/.30)
# ---- the wind table
WT=empty('wind'); ROD=empty('rod',WT); o=lathe('rodm',[(0,0),(.10,0),(.10,5.3),(0,5.3)],m=BRASS,seg=32); o.parent=ROD; o=lathe('foot',[(0,0),(1.9,0),(1.9,.35),(1.7,.5),(.3,.55),(.18,.9),(0,.9)],m=FOREST,seg=96,bevel=.05); o.parent=WT
HB=6.6; MB=ball('MB',True,7); MB.parent=ROD; MB.location=(0,0,HB); n_=len(MB.data.vertices); VD=np.empty(n_*3); MB.data.vertices.foreach_get('co',VD); VD=VD.reshape(-1,3); VN=VD/np.linalg.norm(VD,axis=1,keepdims=True); VS=VN*R
VA=np.arccos(np.clip(VN[:,0],-1,1))      # angle from the front, which faces the fan at +x
def morph(q):
    w=np.clip((q*1.35*math.pi-VA)/.55,0,1); w=w*w*(3-2*w)*(1+.0*w); MB.data.vertices.foreach_set('co',(VS+(VD-VS)*w[:,None]).astype('f').ravel()); MB.data.update()
# threads of air: potential flow round a ball up to where the air lets go, then a free line round the pocket
NS,NX=4,150; XS=np.linspace(9.5,-15.,NX)
DASH=mat('dash',(1,1,1),.45,coat=.2); k=N(DASH); at=k.n('ShaderNodeAttribute',attribute_name='u').outputs['Fac']; PH=k.n('ShaderNodeValue'); fr=k.math('FRACT',k.math('ADD',at,PH.outputs[0])); k.l(k.ramp(fr,[(.0,(1.,.50,.07)),(.40,(1.,.50,.07)),(.44,(.80,.78,.68)),(.96,(.80,.78,.68)),(1.,(1.,.50,.07))]),k.b.inputs['Base Color'])
def path(b,q,grow):
    "q: 0 smooth ball, 1 dimpled. Returns the thread's distance from the axis at every XS"
    ts=math.radians(84+34*q); xs=R*math.cos(ts); rw=R*(1.12-.72*q)
    r=np.empty(NX)
    for i,x in enumerate(XS):
        lo,hi=(math.sqrt(max(0,R*R-x*x)) if abs(x)<R else 0)+1e-4,12.
        for _ in range(34):
            md=(lo+hi)/2; d3=(md*md+x*x)**1.5
            if md*md*(1-R**3/d3)<b*b: lo=md
            else: hi=md
        r[i]=(lo+hi)/2
    r=np.maximum(r,b)
    i0=int(np.argmin(np.abs(XS-xs))); s=(r[i0]-r[i0-2])/(XS[i0-2]-XS[i0]); dl=XS[i0]-XS[i0:]; L=R*.95; tgt=rw+b*.45; f=tgt+((r[i0]-tgt)+(s+(r[i0]-tgt)/L)*dl)*np.exp(-dl/L); r2=r.copy(); r2[i0:]=f; return r+(r2-r)*grow
SID=6; UP=np.array([0,-.62,.785]); DEEP=np.array([0,.785,.62])      # across the wind as the camera sees it, and towards the camera
def soft(name,col,glow):
    "a thread of smoke: its colour, faded by the 'a' attribute"
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); n=t.nodes.new; l=t.links.new; o=n('ShaderNodeOutputMaterial'); tr=n('ShaderNodeBsdfTransparent'); d=n('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=(*col,1); em=n('ShaderNodeEmission'); em.inputs[0].default_value=(*col,1); em.inputs[1].default_value=glow; ad=n('ShaderNodeAddShader'); l(d.outputs[0],ad.inputs[0]); l(em.outputs[0],ad.inputs[1])
    at=n('ShaderNodeAttribute'); at.attribute_name='a'; lp=n('ShaderNodeLightPath'); k=n('ShaderNodeMath'); k.operation='MULTIPLY_ADD'; k.inputs[1].default_value=-.75; k.inputs[2].default_value=1.; l(lp.outputs['Is Shadow Ray'],k.inputs[0]); q=n('ShaderNodeMath'); q.operation='MULTIPLY'; l(at.outputs['Fac'],q.inputs[0]); l(k.outputs[0],q.inputs[1]); mx=n('ShaderNodeMixShader'); l(q.outputs[0],mx.inputs[0]); l(tr.outputs[0],mx.inputs[1]); l(ad.outputs[0],mx.inputs[2]); l(mx.outputs[0],o.inputs[0]); return m
SMOKE=soft('smoke',(1.,.17,.008),.42); VEIL=soft('veil',(1.,.26,.04),.38); S.cycles.transparent_max_bounces=48
# the pocket: threads let go from the back of the ball, carried by the wind and rolled up by eddies that break off above and below in turn
DT,NA,LIFE=.02,130,2.6; SY=np.sin(np.linspace(-1,1,20)*math.pi/2)*.985; SHEETS=np.array([-.78,-.40,0.,.40,.78]); NL=len(SY); TS=1.4
def swirl(t):
    "2D threads in radii of the ball: (sheet, thread, age step) positions, and each point's age"
    K=math.floor(t/DT); frac=t-K*DT; rel=np.arange(NA); P=np.empty((len(SHEETS),NL,NA,2)); src=np.stack([np.sqrt(1-SY**2)*.98,SY],-1); P[:]=src[None,:,None]; lag=(SHEETS*.13)[:,None,None]
    for i in range(NA):      # step i takes everything already let go one step on
        live=NA-1-i; tt=(K-NA+1+i)*DT; X,Y=P[:,:,live:,0],P[:,:,live:,1]; tl=tt-lag
        u=1.05+.30*np.clip((np.abs(Y)-.55)/.6,0,1); v=-2.*np.sign(Y)*np.clip(np.abs(Y)-.8,0,1)
        k0=np.floor((tl-4.2)/(TS/2)); 
        for q in range(8):
            k=k0+q; age=tl-k*TS/2; sg=np.where(np.mod(k,2)<.5,1.,-1.); on=(age>0); g=np.where(on,.85*np.clip(age/.6,0,1)*np.clip((4.2-age)/1.,0,1),0.); xk=.9+1.15*age; yk=sg*.18; dx,dy=X-xk,Y-yk; r2=dx*dx+dy*dy+.14; u=u+sg*g*dy/r2; v=v-sg*g*dx/r2
        P[:,:,live:,0]=X+u*DT; P[:,:,live:,1]=Y+v*DT
    return P,(rel+frac/DT)*DT
class Air:
    def __init__(s,name):
        s.TH=mesh(name+'th',[(0,0,0)]*(NS*NX*SID),[(a*NX*SID+i*SID+j,a*NX*SID+i*SID+(j+1)%SID,a*NX*SID+(i+1)*SID+(j+1)%SID,a*NX*SID+(i+1)*SID+j) for a in range(NS) for i in range(NX-1) for j in range(SID)],[DASH],sharp=180); s.UA=s.TH.data.attributes.new('u','FLOAT','POINT')
        n=len(SHEETS)*NL; s.WK=mesh(name+'wk',[(0,0,0)]*(n*NA*4),[(a*NA*4+i*4+j,a*NA*4+i*4+(j+1)%4,a*NA*4+(i+1)*4+(j+1)%4,a*NA*4+(i+1)*4+j) for a in range(n) for i in range(NA-1) for j in range(4)],[SMOKE],sharp=180); s.WA=s.WK.data.attributes.new('a','FLOAT','POINT')
        s.VL=mesh(name+'vl',[(0,0,0)]*(n*NA),[((h*NL+a)*NA+i,(h*NL+a)*NA+i+1,(h*NL+a+1)*NA+i+1,(h*NL+a+1)*NA+i) for h in range(len(SHEETS)) for a in range(NL-1) for i in range(NA-1)],[VEIL],sharp=180); s.VA=s.VL.data.attributes.new('a','FLOAT','POINT')
    def show(s,k):
        for o in(s.TH,s.WK,s.VL): o.hide_render=not k
    def set(s,t,q,size,c,lag=0.):
        c=np.asarray(c,float); v=[];u=[]
        for a in range(NS):      # the wind itself: a few thin threads over and under the ball, none across its face
            up=a<NS//2; k=a%(NS//2); ph=(.46 if k%2 else -.30)*(1 if up else -1)+(0 if up else math.pi); b=(.34+.26*k)*R; rr=path(b,q,1.); xx=XS+c[0]*np.exp(-(XS/7.)**2); w=np.clip((-XS-R)/9.,0,1)*(.30-.2*q); rr=rr*(1+w*.30*np.sin(1.5*XS+9.*t+a*2.3)); D=math.cos(ph)*UP+math.sin(ph)*-DEEP*.55; P=np.c_[xx,rr*D[1]+c[1],rr*D[2]+c[2]]
            tn=np.gradient(P,axis=0); ln=np.linalg.norm(tn,axis=1); tn/=ln[:,None]; n1=np.cross(tn,np.array([.13,.6,.79])); n1/=np.linalg.norm(n1,axis=1,keepdims=True); n2=np.cross(tn,n1); l_=np.cumsum(ln); rad=.036*np.clip((XS+15)/5.,0,1)**.5*np.clip((9.5-XS)/2,0,1)**.5+.001; an=np.arange(SID)*2*math.pi/SID
            v.append((P[:,None]+rad[:,None,None]*(np.cos(an)[None,:,None]*n1[:,None]+np.sin(an)[None,:,None]*n2[:,None])).reshape(-1,3)); u.append(np.repeat(-l_/2.1+a*.37,SID))
        s.TH.data.vertices.foreach_set('co',np.concatenate(v).astype('f').ravel()); s.UA.data.foreach_set('value',np.concatenate(u).astype('f')); s.TH.data.update()
        # the pocket, wide and long behind a smooth ball, small behind a dimpled one
        P,age=swirl(t+lag); sc=np.sqrt(1-SHEETS**2)[:,None,None]; L=(1.-.66*q)*(.30+.70*size); H=1.-.56*q; X=(P[...,0]*L+(1-L)*.80); X=X*sc+(1-sc)*.25; Y=P[...,1]*H*sc; Q=c+R*(X[...,None]*np.array([-1.,0,0])+Y[...,None]*UP+(SHEETS[:,None,None]*(1-.5*q)*(1+.10*P[...,0]))[...,None]*DEEP)
        fade=np.clip(age/.10,0,1)*np.clip(1-age/LIFE,0,1)**1.25*min(1,size*2.5); edge=.45+.55*np.abs(SY)[:,None]**2; Q=Q.reshape(-1,NA,3); tn=np.gradient(Q,axis=1); tn/=np.linalg.norm(tn,axis=2,keepdims=True)+1e-9; n1=np.cross(tn,DEEP); n1/=np.linalg.norm(n1,axis=2,keepdims=True)+1e-9; n2=np.cross(tn,n1); rad=(.017+.012*fade)[None,:,None]
        s.WK.data.vertices.foreach_set('co',np.stack([Q+rad*n1,Q+rad*n2,Q-rad*n1,Q-rad*n2],2).astype('f').ravel()); f=np.broadcast_to(edge*fade*.85,(len(SHEETS),NL,NA)).reshape(-1,NA); s.WA.data.foreach_set('value',np.repeat(f[...,None],4,2).astype('f').ravel()); s.WK.data.update()
        s.VL.data.vertices.foreach_set('co',Q.astype('f').ravel()); s.VA.data.foreach_set('value',np.broadcast_to(fade*.17,(len(SHEETS),NL,NA)).astype('f').ravel()); s.VL.data.update()
AIR1,AIR2=Air('a1'),Air('a2')
# the smooth ball again, on its own stand further back, for the comparison
Y2=-9.6; WT2=empty('wind2'); WT2.location=(0,Y2,0); ROD2=empty('rod2',WT2); o=lathe('rodm2',[(0,0),(.10,0),(.10,5.3),(0,5.3)],m=BRASS,seg=32); o.parent=ROD2; o=lathe('foot2',[(0,0),(1.9,0),(1.9,.35),(1.7,.5),(.3,.55),(.18,.9),(0,.9)],m=FOREST,seg=96,bevel=.05); o.parent=WT2; SB=ball('SB',False); SB.parent=ROD2; SB.location=(0,0,HB)
# a small desk fan, soft in the foreground
FAN=empty('fan',WT); FAN.location=(13.4,0,HB); BLD=empty('blades',FAN)
for r_ in(4.3,3.2,2.1): o=tube('g',[(0,r_*math.cos(a),r_*math.sin(a)) for a in np.linspace(0,2*math.pi,96,endpoint=False)],.13 if r_>4 else .05,m=CREAM,cyc=True); o.parent=FAN; o.location=(-.8,0,0)
for i in range(16): a=i*math.pi/8; o=tube('sp',[(-.8,.9*math.cos(a),.9*math.sin(a)),(-.8,4.3*math.cos(a),4.3*math.sin(a))],.045,m=CREAM); o.parent=FAN
for i in range(4):
    v=[];n=10
    for j in range(n+1):
        r_=.6+3.1*j/n; wd=.32+.34*math.sin(math.pi*min(1,j/n*1.05)); 
        for s_ in(-1,1): a=i*math.pi/2+s_*wd; v.append((.35*s_,r_*math.cos(a),r_*math.sin(a)))
    o=mesh('bl',v,[(2*j,2*j+1,2*j+3,2*j+2) for j in range(n)],[FOREST]); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.08; o.parent=BLD
o=lathe('hub',[(0,-.9),(.75,-.9),(.9,-.6),(.9,.9),(.7,1.6),(0,1.7)],m=CREAM,seg=64); o.rotation_euler=(0,math.pi/2,0); o.parent=FAN
o=lathe('leg',[(0,0),(2.6,0),(2.6,.4),(.4,.7),(.35,HB-.6),(0,HB-.5)],m=CREAM,seg=64); o.parent=FAN; o.location=(.6,0,-HB)
def haze():
    "beyond the table the camera sees the table's own colour, not a grey sky; the light in the room stays the same"
    w=S.world.node_tree; out=next(n for n in w.nodes if n.type=='OUTPUT_WORLD'); old=out.inputs[0].links[0].from_socket; b=w.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value=(.335,.47,.335,1); b.inputs[1].default_value=1.; lp=w.nodes.new('ShaderNodeLightPath'); mx=w.nodes.new('ShaderNodeMixShader'); w.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]); w.links.new(old,mx.inputs[1]); w.links.new(b.outputs[0],mx.inputs[2]); w.links.new(mx.outputs[0],out.inputs[0])
PROP=empty('prop')
for x,y,rz,m in((3.4,9.6,.7,CREAM),(4.6,8.3,2.0,MARI)):
    o=tee(0,0,m); g_=empty('tg',PROP); o.parent=g_; o.location=(0,0,0); g_.rotation_euler=(math.pi/2-.13,0,rz); g_.location=(x,y,.6)
o=ball('PB',True,6); o.parent=PROP; o.location=(9.5,-17,R)
SLIDE=[WT2,AIR2.TH,AIR2.WK,AIR2.VL]
def slide(t):      # the smooth ball's stand glides in beside the dimpled one
    x=17.*(1-e(t,21.2,22.35))
    for o in SLIDE: o.location.x=x
def state(t):
    n=max(i for i in range(5) if t>=CUTS[i]); vis=lambda o,k:[setattr(x,'hide_render',not k) for x in[o]+list(o.children_recursive)]
    vis(RNG,n in(0,4)); vis(WT,n in(1,2,3)); AIR1.show(n in(2,3)); two=n==3 and t>21.2; AIR2.show(two); vis(WT2,two); FAN.hide_render=False; vis(FAN,False); vis(PROP,False)      # no spare tees or balls on the wind table: calmer (24 Dec)
    if n in(0,4):
        tt=t if n==0 else t-CUTS[4]-.35
        for o,x,D,T,h in((SM,X[1],D1,1.35,3.2),(DM,X[0],D2,2.35,5.5)):
            y,z=fly(tt,D,T,h); o.location=(x,y,z); o.rotation_euler=(1.1*-y/R*.35,.3,0)
        for c in CL:
            a=.42*(1-e(tt,-.12,.38)**1.4)-1.25*e(tt,.34,.95); c.location=(X[CL.index(c)],0,0); L=22.; c.rotation_euler=(a,0,0); c.location=(X[CL.index(c)],R*.55+L*-math.sin(a)*-1+.0,H0+.15+L*(1-math.cos(a)))
        for c in CL: vis(c,-1<tt<.62)
        for g,T in zip(FL,(1.35,2.35)): q=max(0,tt-T+.12); k=max(.001,min(1,q/.16)+.22*math.exp(-9*max(0,q-.16))*math.sin(26*max(0,q-.16))); g.scale=(1,1,k); vis(g,q>0)      # each flag springs up as its ball lands
    else:
        q=0. if n==2 else e(t,19.45,20.45) if n==3 else 1.; morph(q)
        ms=0 if n==1 else 1
        size=0 if n==1 else e(t,9.0,10.9) if n==2 else 1.; q2=0 if n==2 else e(t,19.95,22.5)
        th=0 if n==1 else -.05*e(t,9.4,10.8)-.23*e(t,11.6,12.8) if n==2 else -.28+.26*e(t,20.6,22.5); th+=0 if n==1 else .008*math.sin(9*t)
        ROD.rotation_euler=(0,th,0); c=(HB*math.sin(th),0,HB*math.cos(th))
        MB.rotation_euler=(0,-th,0) if n!=1 else (0.15,.2,.5+.16*(t-5.95))
        if n!=1: AIR1.set(t,q2,size,c); PH.outputs[0].default_value=(t*3.4)%1000
        if n==3: th=-.28+.008*math.sin(9*t+1); ROD2.rotation_euler=(0,th,0); SB.rotation_euler=(0,-th,0); AIR2.set(t,0.,1.,(HB*math.sin(th),Y2,HB*math.cos(th)),.31) if t>21.2 else None
        BLD.rotation_euler=(t*17,0,0)
    return n
CK={0:[(0,(4.6,17.5,12.2),(.1,-1.5,3.7),42,(0,0,4.6),.50,-6),(1.3,(3.6,14.5,15.5),(-.1,-14,6.3),41,(0,-9,3),.7,-3),(3.2,(2.2,1.,25.),(-.6,-41,3.4),37,(0,-28,2),1.0,1),(6.35,(1.3,-3.,28.5),(-.8,-44,1.),37,(0,-34,2),1.2,2)],
 1:[(5.95,(3.6,8.8,12.8),(-.1,.2,8.05),48,(.5,1.6,7.6),.30,-10),(8.75,(1.8,7.0,11.8),(0,.2,8.0),50,(.4,1.6,7.6),.30,-4)],
 2:[(8.75,(8.5,20.5,18.5),(-1.6,0,6.4),48,(0,1.5,7),.42,-7),(10.9,(1.8,20.4,17.8),(-3.0,0,6.5),47,(-2,1.5,7),.45,-5),(12.6,(-.6,21.6,18.6),(-3.4,0,6.4),47,(-2,1.5,7),.45,-3),(14.6,(-.5,22.,18.8),(-3.8,0,6.3),47,(-2,1.5,7),.45,-2)],
 3:[(18.95,(3.4,19.6,17.4),(-3.5,0,6.5),46,(-.6,1.6,7.2),.36,-6),(21.3,(2.4,19.2,17.4),(-3.2,0,6.4),47,(-.8,1.6,7.2),.36,-4),(23.0,(.2,22.,25.),(-3.2,-4.6,5.0),45,(-1.5,-3,7.),.8,-2),(24.6,(-.4,21.5,25.),(-3.2,-4.7,5.0),46,(-1.5,-3,7.),.8,-1)],
 4:[(24.6,(4.6,17.5,12.2),(.1,-1.5,4.3),43,(0,0,4.6),.50,-6),(26.1,(3.4,9.,16.),(-.2,-19,7.),41,(0,-12,3),.7,-3),(28.4,(1.6,-24.,17.),(-2.6,-48,5.1),44,(-3,-47,2.5),.6,2),(END,(1.0,-26.,16.),(-2.8,-48.3,5.15),44,(-3,-47,2.5),.6,2)]}
KS={n:[spline([k[0] for k in K],[np.ravel(k[i]) for k in K]) for i in range(1,7)] for n,K in CK.items()}
def camera_(t,n): p,g,l,f,a,r=[k(t) for k in KS[n]]; view(p,g,float(l[0]),f,float(a[0]),float(r[0]))
MOV=[SM,DM,ROD,ROD2,MB,BLD,CAM]+CL
FILM=[(0, 0), (6.35, 8.75), (11.15, 18.95), (16.1, 24.6)]      # (second of the film, second of the scene's own clock): the film leaves out what the story doesn't need; 530 frames, 22.1 s
def clock(f): u=f/FPS_; a,b=[x for x in FILM if u>=x[0]-1e-6][-1]; return b+u-a
def frame(f,pct,spp,path_):
    for o in MOV+SLIDE+[cd]: o.animation_data_clear()
    S.frame_set(f); T=clock(f); n=state(T)
    for d in(-1,1):
        g=f+d*.25; t=max(CUTS[n],min(CUTS[n+1]-1e-3,T+d*.25/FPS_))
        if n in(0,4): state(t)
        elif n>1: BLD.rotation_euler=(t*17,0,0)
        slide(t); camera_(t,n)
        for o in SLIDE: key(o,g,'location')
        for o in(SM,DM,CAM,*CL): key(o,g,'location')
        for o in(SM,DM,BLD,*CL): key(o,g,'rotation_euler')
        key(CAM,g,'rotation_quaternion'); cd.dof.keyframe_insert('focus_distance',frame=g); cd.dof.keyframe_insert('aperture_fstop',frame=g); cd.keyframe_insert('lens',frame=g)
    S.frame_set(f); S.render.resolution_percentage=pct; S.cycles.samples=spp; S.render.filepath=path_; q=time.time(); bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-q,1),flush=True)
if __name__=='__main__':
    light(); bg.inputs[0].default_value=(.86,.92,.90,1); haze(); bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'; S.render.use_motion_blur=True; S.render.motion_blur_shutter=.3
    a=sys.argv[1:]; base=os.environ.get('BL_OUT','/tmp/w')
    if a[0]=='still': fr=[round(float(x)*FPS_) for x in a[1].split(',')]; pct,spp,o=int(a[2]),int(a[3]),f'{base}/still'
    else: p,m=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); fr=range(int(a[1])+p,int(a[2]),m); pct,spp,o=int(os.environ.get('BL_PCT','100')),int(a[3]),f'{base}/fr_golf'
    os.makedirs(o,exist_ok=True)
    for f in fr:
        path_=f'{o}/f{f:04d}.png'
        if not os.path.exists(path_): frame(f,pct,spp,path_)
