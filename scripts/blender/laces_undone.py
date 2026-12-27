"""Why laces come undone (Turns Out). Moves are timed in ctl(), the camera in CK, the voice in snd_laces_undone.py. 1 unit = 1 cm; the toe points to -y.
The two halves of the lace are ropes of fixed length: each is pulled softly towards a pose (bow, loosened bow, wrap) and otherwise falls, swings and lies on the
shoe by itself, so the ends whip because the shoe really moves. The whole film is worked out first (a few seconds), so every part of a split render agrees.
    python laces_undone.py still 0,5.3,13.5 30 6      python laces_undone.py anim 0 654 16 0 8"""
from workbench import *
from scipy.interpolate import CubicSpline
FPS_=24; END=27.25; CUTS=[0,3.6,9.8,14.2,17.0,21.45,END]; e=lambda x,a,b: smooth(x,a,b)
SAGE=mat('sage',(.27,.40,.27),.78,sheen=.2); bpy.data.objects['table'].data.materials[0]=SAGE
def cloth(name,dark,mid,lit,pitch,st=.55):
    "plain weave laid on in centimetres: each thread goes over one and under the next, dark in the gaps between them"
    m=mat(name,mid,.88,sheen=.3); k=N(m); vec=k.n('ShaderNodeUVMap',uv_map='uv').outputs[0]; s=k.n('ShaderNodeSeparateXYZ',{'Vector':vec}).outputs; f=3.14159/pitch
    a,b=k.math('MULTIPLY',s[0],f),k.math('MULTIPLY',s[1],f); A,B=k.math('SINE',a),k.math('SINE',b); C,D=k.math('ABSOLUTE',A),k.math('ABSOLUTE',B); over=k.math('MULTIPLY',k.math('COSINE',a),k.math('COSINE',b))
    lo=k.math('MULTIPLY',C,D); n=k.n('ShaderNodeTexNoise',{'Vector':k.n('ShaderNodeMapping',{'Vector':vec,'Scale':(6.,1.2,1.)}).outputs[0],'Scale':1.,'Detail':3.}).outputs[0]
    h=k.math('ADD',k.math('MULTIPLY',k.math('POWER',lo,.45),.72),k.math('MULTIPLY',n,.34)); k.l(k.ramp(h,[(.12,dark),(.55,mid),(1.,lit)]),k.b.inputs['Base Color']); k.bump(h,st,.05); return m
CAN=cloth('canvas',(.36,.29,.19),(.80,.71,.54),(.93,.86,.70),.17); TON=cloth('tongue',(.004,.022,.014),(.014,.080,.052),(.05,.17,.115),.15); RUB=mat('rubber',(.88,.85,.77),.34,coat=.25,coat_r=.25); STRIPE=mat('stripe',(.012,.085,.054),.4,coat=.2); THR=mat('thread',(.02,.115,.075),.7,sheen=.3); BRS=mat('brass',(.95,.66,.28),.24,1.); HOLE=mat('hole',(.004,.012,.009),.9); TIP=mat('tip',(.95,.93,.88),.18,coat=.6); INSOLE=mat('insole',(.012,.05,.034),.9)
LACE=mat('lace',(1.,.20,.02),.72,sheen=.35); k=N(LACE); at=k.n('ShaderNodeAttribute',attribute_name='braid').outputs['Fac']; k.l(k.ramp(at,[(0.,(.55,.065,.005)),(.5,(.95,.18,.015)),(1.,(1.,.30,.05))]),k.b.inputs['Base Color'])
SHOE=empty('shoe'); SHOE.rotation_mode='XYZ'
def on(o): o.parent=SHOE; return o
# ---------- the shoe: a height field, low at the toe, high at the instep, closed round the heel ----------
toe=lambda y: math.sqrt(max(0.,1-((min(y,-6)+6)/5.2)**2)); heel=lambda y: max(0.,1-(max(0.,y-10)/5.5)**2.6)**.42
WW=lambda y: 4.6-.5*float(smooth(y,-2,9)); W=lambda y: WW(y)*toe(y)*heel(y)
def H(x,y): t=max(.02,toe(y)*heel(y)); return (4.2+5.2*float(smooth(y,-7.5,8.)))*toe(y)*max(0.,1-(max(0.,y-10)/5.55)**4)**.5*max(0,1-min(1,abs(x)/(WW(y)*t))**2.6)**.5
def gp(y):
    "half the width of the opening: a narrow slot for the tongue, then the collar, closed at the heel"
    a=.80+.55*float(smooth(y,-4.,8.)); a+=(2.95-a)*float(smooth(y,7.,11.)); return a*math.sqrt(max(0.,1-(max(0.,y-10.6)/3.6)**2))
def patch(name,x0,x1,ys,off,mats,nx=90,pick=None,th=.2,collar=False):
    edge0=None; px=0.
    v=[];uv=[];f=[];ix=[]; ny=len(ys); cum=0
    for j,y in enumerate(ys):
        a,b=x0(y),x1(y); u=np.linspace(-1,1,nx+1) if a<-.5 and b>.5 else np.linspace(0,1,nx+1)
        if a<-.5 and b>.5: xs=np.sin(u*math.pi/2)*b      # closer together where the side falls away
        else: xs=a+(b-a)*(np.sin(u*math.pi/2) if abs(b)>abs(a) else 1-np.cos(u*math.pi/2))
        zs=np.array([H(x,y)+(off(x,y) if callable(off) else off) for x in xs]); arc=np.concatenate([[0],np.cumsum(np.hypot(np.diff(xs),np.diff(zs)))]); mid=int(np.argmin(np.abs(xs))); arc-=arc[mid]-xs[mid]; far=-1 if abs(b)>abs(a) else 0
        if collar and y>6: edge0=arc[far] if edge0 is None else edge0; arc+=edge0-arc[far]      # round the collar the weave follows the sole, or it bends into rings
        if j: cum+=math.hypot(y-ys[j-1],xs[far]-px) if collar and y>6 else math.hypot(y-ys[j-1],H(xs[mid],y)-H(xs[mid],ys[j-1]))
        px=xs[far]
        for x,z,s in zip(xs,zs,arc): v.append((x,y,z)); uv.append((s,cum))
    for j in range(ny-1):
        for i in range(nx): p=j*(nx+1)+i; f.append((p,p+1,p+nx+2,p+nx+1)); ix.append(pick(*v[p][:2]) if pick else 0)
    o=on(mesh(name,v,f,mats,idx=ix,sharp=180)); me=o.data; l=np.empty(len(me.loops),int); me.loops.foreach_get('vertex_index',l); me.uv_layers.new(name='uv').data.foreach_set('uv',np.array(uv)[l].astype('f').ravel()); md=o.modifiers.new('s','SOLIDIFY'); md.thickness=th; md.offset=1; return o
front=[-6-5.2*math.sin(t) for t in np.linspace(1.545,0,110)]
edge=lambda x: -6.7-.055*x*x      # the back edge of the rubber cap
patch('toe',lambda y:-W(y),lambda y:W(y),front+list(np.linspace(-5.95,-3.2,60)),lambda x,y:.20*float(smooth(edge(x)-y,-.10,.10)),[CAN,RUB],240,lambda x,y:int(y<edge(x)))
patch('ton',lambda y:-1.75,lambda y:1.75,np.linspace(-4.4,10.6,120),lambda x,y:-.10+1.5*float(smooth(y,7.4,10.8)),[TON],60)
back=lambda a,b,n: a+(b-a)*np.sin(np.linspace(0,math.pi/2,n)); qy=np.concatenate([np.linspace(-4.,10.6,150),back(10.6,14.195,60)[1:],back(14.2,15.49,50)]); qf=lambda y: gp(y)+2.2*max(0.,(-2.9-y)/1.1)**2.2       # the two sides are cut round at the front
for s in(-1,1): patch('q%d'%s,(lambda y:qf(y)) if s>0 else (lambda y:-W(y)),(lambda y:W(y)) if s>0 else (lambda y:-qf(y)),qy,.22,[CAN],110,collar=True)
# rubber side wall with one stripe, all the way round
def outline(g):
    a=[((4.6+g)*math.cos(t),-6-(5.2+g)*math.sin(t)) for t in np.linspace(0,math.pi,120)]; b=[(-(WW(y)+g),y) for y in np.linspace(-6,10,60)[1:]]; w=WW(10.)+g; c=[(-w*np.sign(math.cos(t))*abs(math.cos(t))**.84,10+(5.5+g)*math.sin(t)**.77) for t in np.linspace(0,math.pi,120)[1:-1]]; return a+b+c+[(WW(y)+g,y) for y in np.linspace(10,-6,60)[:-1]]
prof=[(-.5,0),(.42,0),(.60,.10),(.62,.55),(.655,.60),(.655,.95),(.62,1.0),(.60,1.52),(.52,1.66),(.38,1.71),(.10,1.70),(-.35,1.62),(-1.1,1.40)]; v=[];f=[];ix=[]; L=[outline(g) for g,_ in prof]; n=len(L[0])
for i in range(n):
    for q,(g,z) in enumerate(prof): v.append((*L[q][i],z))
for i in range(n):
    for q in range(len(prof)-1): a,b=i*len(prof)+q,(i+1)%n*len(prof)+q; f.append((a,a+1,b+1,b)); ix.append(int(q==4))
on(mesh('wall',v,f,[RUB,STRIPE],idx=ix,sharp=28)); v=[(x,y,1.5) for x,y in outline(-.1)]; on(mesh('insole',v+[(x,y,.03) for x,y in outline(.3)],[tuple(range(n)),tuple(range(n,2*n))],[INSOLE],smooth=False))
Z=lambda x,y,o=.5: float(H(x,y))+o
def seam(P,step=.46,ln=.32,r=.07):
    "separate lengths of thread that dip into the cloth at both ends"
    P=np.array(P,float); d=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]); c=bpy.data.curves.new('seam','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=3; c.use_fill_caps=True; c.materials.append(THR)
    for a in np.arange(.1,d[-1]-ln,step):
        s=c.splines.new('POLY'); s.points.add(6); q=[[np.interp(a+ln*t,d,P[:,j]) for j in range(3)] for t in np.linspace(0,1,7)]; s.points.foreach_set('co',[w for p,t in zip(q,np.linspace(0,1,7)) for w in (p[0],p[1],p[2]+.06*math.sin(math.pi*t)-.03,1.)]); s.use_smooth=True
    on(link(bpy.data.objects.new('seam',c)))
for s in(-1,1):
    for off in(.20,1.30,1.52): seam([(s*(qf(y)+off),y,Z(qf(y)+off,y,.44)) for y in np.linspace(-3.4 if off<1 else -3.05,7.4 if off<1 else 9,160) if qf(y)+off<W(y)*.93])
    seam([(s*x,y,Z(x,y,.44)) for y in np.linspace(-3.74,-3.45,90) for x in [qf(y)+.10] if x<W(y)*.93])
seam([(x,-3.42,Z(x,-3.42,.22)) for x in np.linspace(-1.5,1.5,40)])
# eyelets
ys=[-2.6,-.4,1.8,4.1,6.3]; ex=lambda y: gp(y)+.74
for y in ys:
    for s in(-1,1):
        x=s*ex(y); nx=-(H(abs(x)+.05,y)-H(abs(x)-.05,y))/.1*s; ny=-(H(x,y+.05)-H(x,y-.05))/.1; q=Vector((nx,ny,1)).to_track_quat('Z','Y')
        for o in(lathe('e',[(.30,0),(.52,0),(.55,.05),(.50,.13),(.40,.16),(.32,.11)],m=BRS,seg=64),lathe('h',[(0,0),(.32,0),(.32,.05),(0,.05)],m=HOLE,seg=32)): on(o); o.location=(x,y,Z(x,y,.40)); o.rotation_mode='QUATERNION'; o.rotation_quaternion=q
seam([(s*(gp(y)+.22),y,Z(gp(y)+.22,y,.44)) for s,Y in((1,np.linspace(8.4,13.9,120)),(-1,np.linspace(13.9,8.4,120))) for y in Y])
# ---------- the braid: strands that really go over and under, on a flat lace; only the line it follows changes ----------
class Braid:
    M=30
    def __init__(s,length,w=.80,t=.20,taper=(0,0),pitch=.215,tip=False,keys=False):
        n=int(length*24); s.s=np.linspace(0,length,n); a=np.linspace(0,2*math.pi,s.M,endpoint=False); ca,sa=np.cos(a),np.sin(a); g=np.ones(n)
        if taper[0]: g*=[.52+.48*float(smooth(x,0,taper[0])) for x in s.s]
        if taper[1]: g*=[.52+.48*float(smooth(length-x,0,taper[1])) for x in s.s]
        x=(np.sign(ca)*abs(ca)**.8)[None]*w/2; z=(np.sign(sa)*abs(sa)**.75)[None]*t/2; p,q=(s.s[:,None]+x)/pitch,(s.s[:,None]-x)/pitch; o=(np.floor(p)+np.floor(q))%2>0; r=np.where(o,q%1,p%1); u=np.where(o,p%1,q%1); h=np.sqrt(np.maximum(0,1-(2*r-1)**2))*(.55+.45*np.sin(math.pi*u))
        s.B=x*g[:,None]+ca*.035*h; s.N=z+sa*.075*h; M=s.M; i=np.arange(n-1)[:,None]*M; j=np.arange(M)[None]; f=np.stack([i+j,i+(j+1)%M,i+M+(j+1)%M,i+M+j],-1).reshape(-1,4).tolist()+[list(range(M))[::-1],list(range((n-1)*M,n*M))]
        me=bpy.data.meshes.new('braid'); me.from_pydata(np.zeros((n*M,3)).tolist(),[],f); me.materials.append(LACE); me.shade_smooth(); s.o=on(link(bpy.data.objects.new('braid',me))); me.attributes.new('braid','FLOAT','POINT').data.foreach_set('value',h.astype('f').ravel()); s.tip=None
        if keys: s.o.shape_key_add(name='Basis'); s.k=s.o.shape_key_add(name='end')
        if tip: s.tip=on(lathe('tip',[(0,-.12),(.21,-.12),(.21,-.05),(.19,.05),(.18,1.1),(.11,1.25),(0,1.27)],m=TIP,seg=32)); s.tip.rotation_mode='QUATERNION'
    def line(s,C,up=(0,-.2,1)):
        "vertices for a lace along the points C (evenly spaced), laid flat as well as it can"
        c=CubicSpline(np.linspace(0,s.s[-1],len(C)),C); P=c(s.s); T=c(s.s,1); T/=np.linalg.norm(T,axis=1)[:,None]; nn=np.array(up,float); Q=np.empty_like(P)
        for i,t in enumerate(T): nn=nn-t*(nn@t); nn/=np.linalg.norm(nn); Q[i]=nn
        B=np.cross(T,Q); return P[:,None]+B[:,None]*s.B[...,None]+Q[:,None]*s.N[...,None],P[-1],T[-1]
    def put(s,V): s.o.data.vertices.foreach_set('co',V.astype('f').ravel()); s.o.data.update()
def across(xa,ya,xb,yb,lift):
    U=np.linspace(0,1,60); P=np.array([(xa+(xb-xa)*u,ya+(yb-ya)*u,Z(xa+(xb-xa)*u,ya+(yb-ya)*u,.40+.36*min(1,math.sin(math.pi*u)*2.6)+lift*math.sin(math.pi*u)**2)) for u in U]); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; q=np.linspace(0,d[-1],40); b=Braid(d[-1],taper=(.5,.5)); b.put(b.line(np.stack([np.interp(q,d,P[:,j]) for j in range(3)],1),(0,0,1))[0])
across(-ex(ys[0]),ys[0],ex(ys[0]),ys[0],0)
for a,b in zip(ys,ys[1:]): across(-ex(a),a,ex(b),b,.0); across(ex(a),a,-ex(b),b,.30)
# ---------- the two halves of the lace, as ropes ----------
LEN,NP=26.,131; SEG=LEN/(NP-1); K=np.array((0,7.1,Z(0,7.1,1.05)))
gy=np.linspace(-12,16,225); gx=np.linspace(-5.4,5.4,109); HG=np.array([[H(x,y)+.52 if abs(x)<W(y) or H(x,y)>0 else 0. for x in gx] for y in gy])
WY=np.linspace(-11.1,15.4,300); WX=np.array([W(y) for y in WY]); WH=np.array([H(0,y) for y in WY])
def ground(P):
    "height of the shoe under each point, in the shoe's own space"
    i=np.clip((P[...,1]-gy[0])/(gy[1]-gy[0]),0,len(gy)-1.001); j=np.clip((P[...,0]-gx[0])/(gx[1]-gx[0]),0,len(gx)-1.001); a,b=i.astype(int),j.astype(int); u,v=i-a,j-b; h=HG[a,b]*(1-u)*(1-v)+HG[a+1,b]*u*(1-v)+HG[a,b+1]*(1-u)*v+HG[a+1,b+1]*u*v; return np.where((abs(P[...,0])>5.3)|(P[...,1]<-11.9)|(P[...,1]>15.9),0,h)
def even(P,L=LEN):
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; s_=np.linspace(0,L,NP); Q=np.stack([np.interp(s_,d,P[:,j]) for j in range(3)],1); over=np.maximum(0,s_-d[-1])[:,None]; t=P[-1]-P[-2]; return Q+over*t/np.linalg.norm(t)
def pose(s,q,phi,wrap=1.,stand=0.,grow=1.):
    """one half (s = side) of a bow. q: how far it has slipped, 0 tight to 1 undone; phi: 0 the bow lies across the shoe, 90 along it; wrap: how much of the turn round
    the middle is made; grow: how much of the loop has been pulled through; stand: the loop held upright, as while tying"""
    c,d=math.cos(math.radians(phi)),math.sin(math.radians(phi)); R=lambda x,y,z=0.: np.array((x*c-y*d,x*d+y*c,z)); P=[np.array((s*ex(6.3),6.3,Z(ex(6.3),6.3,.35)))-K,np.array((s*1.15,-.45,-.15)),np.array((s*.3,-.1,.15))]
    A=(5.0-.2*(s>0))*(1-q)**.8*grow; w=1.25*((1-q)*grow)**.5+.05
    if A>.25:
        for u in np.linspace(0,1,40)[1:]: r=math.sin(math.pi*u)**.85; b=-math.sin(2*math.pi*u)*w*(.4+.6*r); lay=R(s*r*A,b-.28*r*A,.35+1.5*math.sin(math.pi*min(1,r*.9))-.42*r*r*A*.6); up=np.array((s*(.25+.55*b),-.1-.12*r*A,.35+r*A)); P.append(lay*(1-stand)+up*stand)
    if s>0 and wrap>0:
        k_=1+.55*q
        for a in np.linspace(.15,.15+wrap*1.0,20): th=2*math.pi*a; P.append(R(.62*k_*math.cos(th),.10-.75*k_*math.sin(th)*.9,.42+.55*k_*abs(math.sin(th))))
    r=np.linspace(.3,26,120); h=.8+.5*q; dx,dy=s*math.sin(h),-math.cos(h)
    for x in r: b=R(dx*x+s*.05*math.sin(x),dy*x,0); g=float(ground(np.array(b+K)[None])[0])-K[2]; P.append(np.array((b[0],b[1],max(.45-.05*x*x if x<6 else -99,g+.05,-K[2]+.3))))
    return even(np.array(P))+K
def fallen(s):
    "undone: over the side of the shoe, down to the table, and out along the floor in a lazy curve"
    P=[np.array((s*ex(6.3),6.3,Z(ex(6.3),6.3,.35)))]+[np.array((s*x,6.3-.55*(x-2),float(ground(np.array((s*x,6.3-.55*(x-2),0.))[None])[0])+.05)) for x in np.linspace(2.4,4.1,10)]; a=P[-1]; P+=[np.array((s*(4.3+1.1*u**.6),5.1-1.4*u,a[2]*(1-u)**1.3+.25)) for u in np.linspace(.15,1,12)]
    P+=[np.array((s*(5.2+1.4*u+.8*math.sin(4.2*u+.3)),3.6-(12.5 if s<0 else 9.)*u,.25)) for u in np.linspace(.04,1.2,60)]; from scipy.ndimage import gaussian_filter1d; return even(gaussian_filter1d(even(np.array(P)),2.5,axis=0,mode='nearest'))
def ctl(t,n):
    "what the shoe does and what the hand (or the knot) wants; hold = how firmly the bow keeps its shape"
    o=dict(loc=(0,0,0),rx=0.,ry=0.,q=0.,phi=0.,hold=1.,wrap=1.,stand=0.)
    if n==0: o.update(q=.04+.96*e(t,-.45,1.55),hold=1-e(t,1.25,1.7),lie=e(t,1.55,2.6))
    if n==1:
        for a,b in((3.75,4.95),(6.35,7.50),(8.0,9.0)):
            if a<t<b: u=(t-a)/(b-a); up=math.sin(math.pi*min(1,u**.8))**1.0 if u<.99 else 0; o.update(loc=(0,3.*math.sin(2*math.pi*u)*.5,4.6*up),rx=math.radians(-15*math.sin(2*math.pi*u)*(1-u*.3)))
        o['q']=.20*e(t,4.93,5.15)+.17*e(t,7.48,7.7)+.15*e(t,8.98,9.2)
    if n==2: th=math.radians(13)*math.sin((t-9.8)*2*math.pi/2.1-.9); o.update(loc=(0,-42*math.sin(th),5.+42*(1-math.cos(th))),rx=-th*1.0,q=.50+.50*e(t,11.3,13.0),hold=1-e(t,12.7,13.1))
    if n==3:
        o.update(phi=80.)
        if 15.5<t<16.4: u=(t-15.5)/.9; o.update(loc=(0,0,1.6*math.sin(math.pi*u**.8)),rx=math.radians(-6*math.sin(2*math.pi*u)))
    if n==4: o.update(stand=1-e(t,19.9,20.7),wrap=.05+.95*e(t,17.1,19.2),tie=1-e(t,19.8,20.15),grow=e(t,19.85,20.8))      # round the loop, a still half second, then pulled tight
    if n==5:
        for a,b in((21.75,22.7),(23.1,24.05),(25.25,26.2)):
            if a<t<b: u=(t-a)/(b-a); o.update(loc=(0,1.2*math.sin(2*math.pi*u),2.5*math.sin(math.pi*u**.8)),rx=math.radians(-9*math.sin(2*math.pi*u)))
    return o
def target(o):
    A=pose(-1,o['q'],o['phi'],0,o['stand']); B=pose(1,o['q'],o['phi'],o['wrap'],0.,o.get('grow',1.))
    if o.get('tie',0)>0:      # the second lace goes round the standing loop and hangs from it
        P=[np.array((ex(6.3),6.3,Z(ex(6.3),6.3,.35)))-K,np.array((1.15,-.45,.0)),np.array((.8,-.3,.5))]; a1=2*math.pi*(o['wrap'])
        for a in np.linspace(0,a1,50): P.append(np.array((.85*math.cos(a)-.15,-.95*math.sin(a)-.1,.75+.45*a/6.28)))
        T=np.array((-math.sin(a1),-math.cos(a1),.1)); q0=P[-1]
        for x in np.linspace(.2,24,100): b=q0+T*x; b[2]=max(q0[2]+.55*x-.10*x*x,float(ground((b+K)[None])[0])-K[2]+.05,-K[2]+.3); P.append(b)
        T_=even(np.array(P))+K; B=even(T_*o['tie']+B*(1-o['tie']))      # halfway between two laces is a shorter one: give it its length back, or it crumples
    return np.stack([fallen(-1),fallen(1)]) if o.get('lie',0)>0 else np.stack([A,B])
mt=lambda o: (np.array(Euler((o['rx'],o['ry'],0)).to_matrix()),np.array(o['loc'],float))
IDX=np.arange(NP)*SEG
def simulate(n,sub=8,g=420.):
    "one shot: ropes in the world, drawn to their pose in the shoe; returns their points in the shoe's space, sub times a frame"
    t0,t1=CUTS[n],CUTS[n+1]; dt=1/(FPS_*sub); o=ctl(t0,n); M,L=mt(o); X=target(o)@M.T+L; V=np.zeros_like(X); out=[]; pre=int(.8/dt); steps=int(round((t1-t0)/dt))+sub
    for i in range(-pre,steps):
        t=t0+max(0,i)*dt; o=ctl(t,n); M,L=mt(o); G=target(o); Y=X+V*dt*(.9925 if n in(1,2) else .984)+np.array((0,0,-g))*dt*dt
        loop=2.2+2*5.*(1-o['q'])**.8*(np.array((1,o.get('grow',1.)))[:,None])+2.; k=np.where(IDX<1.6,1.,np.where(IDX<loop,.10*o['hold']+.0,.006*o['hold']))      # firm at the knot, soft in the loops, almost free at the ends
        if o.get('tie',0)>0: k=np.where(IDX<9,1.,.02)*np.array((0,1))[:,None]*1.+np.where(IDX<loop,.25,.006)*np.array((1,0))[:,None]
        else: k=np.broadcast_to(k,(2,NP)); near=np.linalg.norm(G-K,axis=-1)<1.1; k=np.where(near&(IDX<loop+3.2),np.maximum(k,.8*o['hold']+.0),k)
        k=np.maximum(k,.035*o.get('lie',0)); W_=G@M.T+L; Y+=(W_-Y)*k[...,None]; fix=k>.95
        for _ in range(14):
            for h_ in(0,1):
                a,b=Y[:,h_:-1:2],Y[:,h_+1::2]; m=min(a.shape[1],b.shape[1]); a,b=a[:,:m],b[:,:m]; d=b-a; l=np.linalg.norm(d,axis=-1,keepdims=True)+1e-9; c=d*(1-SEG/l)*.5; Y[:,h_:-1:2][:,:m]+=c; Y[:,h_+1::2][:,:m]-=c
            Y[:,0]=W_[:,0]; Y[:,1]=W_[:,1]
        for gap,least in((2,1.95),(4,3.7),(8,6.4)): d=Y[:,gap:]-Y[:,:-gap]; l=np.linalg.norm(d,axis=-1,keepdims=True)+1e-9; c=np.minimum(0,l-least*SEG)/l*d*.3; Y[:,:-gap]+=c; Y[:,gap:]-=c      # a lace does not kink
        P=(Y-L)@M; h=ground(P); wy,tp=np.interp(P[...,1],WY,WX),np.interp(P[...,1],WY,WH); under=(P[...,2]<h)&~(k>.5); side=under&(abs(P[...,0])>.8*wy)      # over the top it lies on the shoe, at the sides it hangs beside it
        xs=wy*np.maximum(0,1-np.clip((P[...,2]-.5)/np.maximum(.1,tp),0,1)**2)**.385+np.where(P[...,2]<2.1,.85,.45); low=under&~side&(P[...,2]>h-2.5); P[...,0]=np.where(side,P[...,0]+np.maximum(0,xs-abs(P[...,0]))*np.sign(P[...,0])*.5,P[...,0]); P[...,2]=np.where(low,P[...,2]+(h-P[...,2])*.6,P[...,2])
        Y2=P@M.T+L; Y2[...,2]=np.maximum(Y2[...,2],.2); touch=(low|side|(Y2[...,2]<=.2))[...,None]; V=(Y2-X)/dt; V=np.where(touch,V*.80,V); sp=np.linalg.norm(V,axis=-1,keepdims=True); V*=np.minimum(1,260/(sp+1e-6))*np.where(sp<5,.8,1.); X=Y2      # what hardly moves comes to rest
        if i>=0: out.append(((X-L)@M).astype('f'))
    from scipy.ndimage import gaussian_filter1d; return gaussian_filter1d(np.array(out),sub*1.3,axis=0,mode='nearest')      # takes the tremble out, about one frame wide
SIM={}
def ropes(t,n):
    if n not in SIM: SIM[n]=simulate(n)
    u=(t-CUTS[n])*FPS_*8; i=int(min(max(u,0),len(SIM[n])-2)); w=min(1,max(0,u-i)); return SIM[n][i]*(1-w)+SIM[n][i+1]*w
HALF=[Braid(LEN,taper=(0,.7),tip=True,keys=True) for _ in range(2)]
def haze():
    w=S.world.node_tree; o=next(n for n in w.nodes if n.type=='OUTPUT_WORLD'); old=o.inputs[0].links[0].from_socket; b=w.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value=(.335,.47,.335,1); lp=w.nodes.new('ShaderNodeLightPath'); mx=w.nodes.new('ShaderNodeMixShader'); w.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]); w.links.new(old,mx.inputs[1]); w.links.new(b.outputs[0],mx.inputs[2]); w.links.new(mx.outputs[0],o.inputs[0])
CK={0:[(0,(6,-35,28),(.3,-.2,7.6),43.5,(0,4,9.),.4,-2),(3.6,(5,-35.6,27.6),(.3,0,7.6),44,(0,4,9.),.4,-1)],
 1:[(3.6,(-31,-35,35),(-.6,1.8,8.6),41,(-1,4,8.),.5,0),(9.8,(-28,-38,35.5),(-.6,1.8,8.6),42,(-1,4,8.),.5,0)],
 2:[(9.8,(-52,-22,38),(0,1.,11.5),41,(-2,2,12.),.6,0),(14.2,(-50,-26,38.5),(0,1.,11.5),42,(-2,2,12.),.6,0)],
 3:[(14.2,(3,-14,46),(.2,6.6,9.6),50,(0,6,10.),.4,0),(17.,(2,-14.4,45),(.2,6.6,9.6),51,(0,6,10.),.4,0)],
 4:[(17.,(5,-22,27),(0,5.0,13.3),53,(0,6.5,11.),.35,0),(21.45,(3.,-23,28),(0,4.6,13.3),52,(0,6.5,11.),.35,0)],
 5:[(21.45,(5,-35.6,29.),(.3,-.2,10.5),42,(0,4,9.),.4,-1),(END,(3.5,-36,29.),(.3,-.2,10.5),42.5,(0,4,9.),.4,0)]}
KS={n:[spline([k[0] for k in Q],[np.ravel(k[i]) for k in Q]) for i in range(1,7)] for n,Q in CK.items()}
def camera_(t,n): p,g,l,f,a,r=[k(t) for k in KS[n]]; m=np.array((0,.7*ctl(t,n)['loc'][1] if n==2 else 0,0)); view(p+m,g+m,float(l[0]),f,float(a[0]),float(r[0]))
def shoe(t,n): o=ctl(t,n); SHOE.location=o['loc']; SHOE.rotation_euler=(o['rx'],o['ry'],0)
def frame(f,pct,spp,path_):
    for o in [CAM,SHOE,cd]+[b.tip for b in HALF]+[b.o.data.shape_keys for b in HALF]: o.animation_data_clear()
    S.frame_set(f); T=f/FPS_; n=max(i for i in range(6) if T>=CUTS[i]-1e-6)
    for d in(-1,1):
        g=f+d*.25; t=max(CUTS[n],min(CUTS[n+1]-1e-3,T+d*.25/FPS_)); shoe(t,n); camera_(t,n); key(SHOE,g,'location','rotation_euler'); key(CAM,g,'location','rotation_quaternion'); R=ropes(t,n)
        cd.dof.keyframe_insert('focus_distance',frame=g); cd.dof.keyframe_insert('aperture_fstop',frame=g); cd.keyframe_insert('lens',frame=g)
        for b,C in zip(HALF,R):
            V,P,D=b.line(C); kb=b.o.data.shape_keys.key_blocks[0 if d<0 else 1]; kb.data.foreach_set('co',V.astype('f').ravel()); b.k.value=(d+1)/2; b.k.keyframe_insert('value',frame=g); b.tip.location=P; b.tip.rotation_quaternion=Vector(D).to_track_quat('Z','Y'); key(b.tip,g,'location','rotation_quaternion'); b.o.data.update()
    S.frame_set(f); S.render.resolution_percentage=pct; S.cycles.samples=spp; S.render.filepath=path_; q=time.time(); bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-q,1),flush=True)
def lights(): light(); bg.inputs[0].default_value=(.86,.92,.90,1); haze(); bg.inputs[1].default_value=.47; sun.energy=3.3; sun.angle=.06; bpy.data.lights['key'].energy*=.8
if __name__=='__main__':
    lights(); bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'; S.render.use_motion_blur=True; S.render.motion_blur_shutter=.3
    a=sys.argv[1:]; base=os.environ.get('BL_OUT','/tmp/w')
    if a[0]=='still': fr=[round(float(x)*FPS_) for x in a[1].split(',')]; pct,spp,o=int(a[2]),int(a[3]),f'{base}/still'
    else: p,m=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); fr=range(int(a[1])+p,int(a[2]),m); pct,spp,o=int(os.environ.get('BL_PCT','100')),int(a[3]),f'{base}/fr_laces_undone'
    os.makedirs(o,exist_ok=True)
    for f in fr:
        path_=f'{o}/f{f:04d}.png'
        if not os.path.exists(path_): frame(f,pct,spp,path_)
