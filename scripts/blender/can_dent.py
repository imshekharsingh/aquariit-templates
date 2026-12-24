"""Why a drink can's bottom is pushed in (Turns Out). Moves are timed in state(), the camera in CK, the voice in snd_can_dent.py. 1 unit = 1 cm
    python can_dent.py still 0,5.3,13.5 30 6      python can_dent.py anim 0 638 16 0 8"""
from workbench import *
SAGE=mat('sage',(.27,.40,.27),.78,sheen=.2); bpy.data.objects['table'].data.materials[0]=SAGE; CREAM=mat('cream',(.88,.80,.64),.36,coat=.4); FOREST=mat('forest',(.012,.060,.040),.42,coat=.3); TANG=mat('tang',(1.,.20,.012),.35,coat=.4); MARI=mat('mari',(1.,.56,.10),.30,coat=.5)
def brushed(name,col,r0,r1,**k):
    "thin rolled metal: fine lines run around the can and spread its highlights"
    m=mat(name,col,(r0+r1)/2,1.,aniso=.5,**k); q=N(m); tc=q.n('ShaderNodeTexCoord').outputs['Object']; n=q.n('ShaderNodeTexNoise',{'Vector':q.n('ShaderNodeMapping',{'Vector':tc,'Scale':(.35,.35,42.)}).outputs[0],'Scale':1.,'Detail':3.}).outputs[0]
    q.l(q.ramp(n,[(.3,(r0,)*3),(.7,(r1,)*3)]),q.b.inputs['Roughness']); q.bump(n,.05,.01); return m
ALU=brushed('alu',(.86,.87,.88),.16,.34); PAINT=brushed('paint',(.020,.20,.125),.18,.32,coat=.6,coat_r=.06); PAINTG=mat('paintg',(1.,.50,.06),.26,coat=.8,coat_r=.06); INNER=mat('inner',(.80,.80,.78),.42,.7)
def see(name,tint,edge,rough=.03,rim=1.6,gloss=(1,1,1),ior=1.38,glow=.75,spark=0.):
    "clear stuff drawn without bending light, so it stays free of noise: a tint you look through, a brighter edge, a sharp shine"
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); n=lambda k: t.nodes.new(k); o=n('ShaderNodeOutputMaterial'); tr=n('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(*tint,1); gl=n('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=rough; gl.inputs[0].default_value=(*gloss,1); em=n('ShaderNodeEmission'); em.inputs[0].default_value=(*edge,1); em.inputs[1].default_value=glow
    lw=n('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; pw=n('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=rim*2; t.links.new(lw.outputs['Facing'],pw.inputs[0]); a=n('ShaderNodeMixShader'); t.links.new(pw.outputs[0],a.inputs[0]); t.links.new(tr.outputs[0],a.inputs[1]); t.links.new(em.outputs[0],a.inputs[2])
    fr=n('ShaderNodeFresnel'); fr.inputs[0].default_value=ior; b=n('ShaderNodeMixShader'); t.links.new(fr.outputs[0],b.inputs[0]); t.links.new(a.outputs[0],b.inputs[1]); t.links.new(gl.outputs[0],b.inputs[2])
    if spark:      # a small soft glint where the window light sits
        ge=n('ShaderNodeNewGeometry'); vt=n('ShaderNodeVectorTransform'); vt.vector_type='NORMAL'; vt.convert_from='WORLD'; vt.convert_to='CAMERA'; t.links.new(ge.outputs['Normal'],vt.inputs[0]); d=n('ShaderNodeVectorMath'); d.operation='DOT_PRODUCT'; d.inputs[1].default_value=(-.42,.46,-.78); t.links.new(vt.outputs[0],d.inputs[0])
        mr=n('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; mr.inputs[1].default_value=.955; mr.inputs[2].default_value=.992; t.links.new(d.outputs['Value'],mr.inputs[0]); e2=n('ShaderNodeEmission'); e2.inputs[1].default_value=spark; g2=n('ShaderNodeMixShader'); t.links.new(mr.outputs[0],g2.inputs[0]); t.links.new(b.outputs[0],g2.inputs[1]); t.links.new(e2.outputs[0],g2.inputs[2]); b=g2
    lp=n('ShaderNodeLightPath'); c=n('ShaderNodeMixShader'); t2=n('ShaderNodeBsdfTransparent'); t2.inputs[0].default_value=(*[x*.9 for x in tint],1); t.links.new(lp.outputs['Is Shadow Ray'],c.inputs[0]); t.links.new(b.outputs[0],c.inputs[1]); t.links.new(t2.outputs[0],c.inputs[2]); t.links.new(c.outputs[0],o.inputs[0]); return m,t,o
AMBER,_t,_o=see('amber',(1.,.90,.62),(1.,.74,.28),.04,3.5,ior=1.06); _v=_t.nodes.new('ShaderNodeVolumeAbsorption'); _v.inputs[0].default_value=(1.,.74,.16,1); _v.inputs[1].default_value=.15; _t.links.new(_v.outputs[0],_o.inputs['Volume'])
FIZZ=see('fizz',(1.,1.,.97),(1.,.95,.78),.12,1.0,ior=1.04,glow=.95,spark=2.2)[0]; WATER=see('water',(.95,.98,.97),(.80,.95,.93),.02,2.6)[0]
S.cycles.transparent_max_bounces=40; S.cycles.max_bounces=10
FPS_=24; END=26.6; e=lambda x,a,b: smooth(x,a,b)
RC,RB,HC=3.3,2.35,12.0
SEG=192
def shell(name,prof,mats,a0=0.,a1=360.,th=.07,idx=None,parent=None):
    "a thin turned wall. prof = (r,z,material) from bottom to top"
    full=a1-a0>=359.9; n=SEG if full else int(SEG*(a1-a0)/360)+1; an=np.radians(np.linspace(a0,a1,n,endpoint=not full)); v=[(r*math.cos(a),r*math.sin(a),z) for r,z,_ in prof for a in an]
    f=[];fi=[]
    for i in range(len(prof)-1):
        for j in range(n if full else n-1): k_=(j+1)%n; f.append((i*n+j,i*n+k_,(i+1)*n+k_,(i+1)*n+j)); fi.append(prof[i][2])
    o=mesh(name,v,f,mats,idx=fi,sharp=50); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=th; q.offset=-1; q.material_offset=0; o.parent=parent; return o
def arc(r0,z0,r1,z1,n,m,bow):
    "a rounded shoulder"
    return [(r0+(r1-r0)*(math.sin(t*math.pi/2) if bow else t),z0+(z1-z0)*(1-math.cos(t*math.pi/2) if bow else t),m) for t in np.linspace(0,1,n)]
def drops(parent,name,rg_,n=230):
    "a few cold water drops stand on the wall, most of them tiny"
    q=np.random.default_rng(sum(map(ord,name))); v=[];f=[]; put=[]
    k=0
    while len(put)<n and k<6000:
        k+=1; r=.030+.13*q.random()**4.0; a=math.radians(rg_[0]+(rg_[1]-rg_[0])*q.random()); z=1.3+8.7*q.random()
        if all((RC*(a-b))**2+(z-y)**2>(1.25*(r+w))**2 for b,y,w in put): put.append((a,z,r))
    U,W=14,6
    for a,z,r in put:
        c,s_=math.cos(a),math.sin(a); b0=len(v); st=1+.5*(r>.10)*q.random()
        for i in range(W):
            t=i/(W-1)*1.50; rr=r*math.cos(t); h=.55*r*math.sin(t)
            for j in range(U): p=2*math.pi*j/U; dx=rr*math.cos(p); dz=rr*math.sin(p)*(st if math.sin(p)<0 else 1); aa=a+dx/RC; R_=RC+.004+h; v.append((R_*math.cos(aa),R_*math.sin(aa),z+dz))
        for i in range(W-1):
            for j in range(U): f.append((b0+i*U+j,b0+i*U+(j+1)%U,b0+(i+1)*U+(j+1)%U,b0+(i+1)*U+j))
    o=mesh(name+'drops',v,f,[WATER],sharp=180); o.parent=parent
def body(parent,cut=False,name='can'):
    p=[(RB+.02,0,0)]+arc(RB+.08,.02,RC,1.35,14,0,True)+[(RC,1.75,0),(RC,1.76,2),(RC,1.98,2),(RC,1.99,0),(RC,2.10,0),(RC,2.11,1),(RC,10.05,1)]
    p+=[(RC-.78*(1-math.cos(t)),10.05+1.30*math.sin(t)*.9,1 if t<.75 else 0) for t in np.linspace(.10,math.pi/2,14)]+[(2.52,11.28,0),(2.52,11.36,0),(2.64,11.40,0),(2.70,11.50,0),(2.70,11.72,0),(2.64,11.82,0),(2.54,11.82,0),(2.48,11.74,0),(2.44,11.10,0)]
    a=(0,360) if not cut else (200,340+0)      # the open half faces +y
    if cut: a=(170,370)
    o=shell(name,p,[ALU,PAINT,PAINTG,INNER,INNER,INNER],a[0],a[1],parent=parent); o.modifiers['s'].material_offset=3
    # lid
    if not cut:
        l=lathe(name+'lid',[(0,11.10),(2.46,11.10),(2.46,11.18),(2.36,11.06),(2.22,11.06),(2.14,11.26),(1.96,11.30),(0,11.30)],m=ALU,seg=160); l.parent=parent
        ring=[(.44*math.sin(a),.46*math.cos(a)-.95) for a in np.linspace(0,2*math.pi,40,endpoint=False)]; t=plate(name+'tab',[rrect(-.66,.66,-1.65,.75,.58,12),ring],.10,ALU,.03); t.location=(0,-.10,11.40); t.rotation_euler=(.035,0,0); t.parent=parent; rv=lathe(name+'rv',[(0,11.3),(.24,11.3),(.24,11.52),(.18,11.57),(0,11.58)],m=ALU,seg=40); rv.parent=parent; rv.location=(0,.18,0); sc=tube(name+'score',[(.86*math.sin(a),.80*math.cos(a)+1.02,11.31) for a in np.linspace(0,2*math.pi,60)],.025,INNER,6,True); sc.parent=parent
    drops(parent,name,(0,360) if not cut else (182,358))
    return o
NR,NA=26,144
class Bottom:
    def __init__(s,parent,m):
        f=[(i*NA+j,i*NA+(j+1)%NA,(i+1)*NA+(j+1)%NA,(i+1)*NA+j) for i in range(NR-1) for j in range(NA)]+[tuple(reversed(range(NA)))]; s.o=mesh('bottom',[(0,0,0)]*(NR*NA),f,[m],sharp=180); q=s.o.modifiers.new('s','SOLIDIFY'); q.thickness=.09; q.offset=0; s.o.parent=parent
        s.r=np.linspace(.10,RB+.03,NR); s.a=np.linspace(0,2*math.pi,NA,endpoint=False)
    def set(s,A,wob=0.):
        z=.05+A*np.clip(1-(s.r/RB)**2,0,1)**(.80 if A>0 else 1.)+wob*np.sin(s.r/RB*math.pi)**2; V=np.stack([s.r[:,None]*np.cos(s.a),s.r[:,None]*np.sin(s.a),np.repeat(z[:,None],NA,1)],-1); s.o.data.vertices.foreach_set('co',V.astype('f').ravel()); s.o.data.update()
def rock(g,A,th,az):
    "a can on a bulged bottom rolls on it; A<0 = how far it bulges"
    d=max(0,-A); RR=(RB*RB+d*d)/(2*d) if d>.02 else 1e6
    if d<=.02: g.location=(g['x'],g['y'],0); g.rotation_mode='QUATERNION'; g.rotation_quaternion=(1,0,0,0); return
    ax=Vector((math.cos(az),math.sin(az),0)); from mathutils import Quaternion as Q; q=Q(ax,th); c=Vector((0,0,RR-d+.05)); g.rotation_mode='QUATERNION'; g.rotation_quaternion=q; p=q@(-c); g.location=Vector((g['x'],g['y'],RR+.05))+p
# the drink: a half round of clear amber behind the cut, and see-through bubbles that rise in it and press outward
ZT=9.9; LA=np.radians(np.linspace(180,360,81)); LS=20
def lprof(A,top):
    b=np.linspace(.0002,RB-.02,24); P=[(r,(.05+A*max(0,1-(r/RB)**2)**(.80 if A>0 else 1.))+.07) for r in b]; P+=[(RB+.0+(RC-.11-RB)*math.sin(t),.12+1.28*(1-math.cos(t))) for t in np.linspace(.12,math.pi/2,14)]; zs=np.linspace(1.5,top,LS); P+=[(RC-.11,max(z,1.42)) for z in zs]; P+=[(RC-.16,top+.02)]+[(r,top+.10*(r/RC)**8) for r in np.linspace(RC-.3,.0002,16)]; return np.array(P)
_p=lprof(1.25,3.); NP=len(_p); NL=len(LA)
LQ=mesh('drink',[(0,0,0)]*(NP*NL),[(i*NP+q,i*NP+(q+1)%NP,(i+1)*NP+(q+1)%NP,(i+1)*NP+q) for i in range(NL-1) for q in range(NP-1)]+[tuple(range(NP-1,-1,-1)),tuple((NL-1)*NP+q for q in range(NP))],[AMBER],sharp=40)
rg=np.random.default_rng(4); NB=900; BR=.026+.215*rg.random(NB)**6.5; bpy.ops.mesh.primitive_uv_sphere_add(segments=22,ring_count=12,radius=1.); _o=bpy.context.object; SV=np.array([v.co[:] for v in _o.data.vertices]); SF=[tuple(p.vertices) for p in _o.data.polygons]; bpy.data.objects.remove(_o,do_unlink=True)
FZ=mesh('fizz',[(0,0,0)]*(NB*len(SV)),[tuple(i+n*len(SV) for i in f) for n in range(NB) for f in SF],[FIZZ],sharp=180)
BA=math.pi*(1+rg.random(NB)); BQ=np.sqrt(rg.random(NB)); BZ=rg.random(NB); BV=(.7+3.2*BR/.27)*(.8+.4*rg.random(NB)); PHI=rg.random((NB,2))*2*math.pi; FRONT=rg.random(NB)<.45; FOAM=np.arange(NB)>=NB-220; KEY=rg.random(NB)
def fizz(t,A,fill,push,up=(0,0,1),slosh=0.):
    "up = which way is up inside a tilted can, so the drink's surface stays level"
    top=1.7+(ZT-1.7)*fill; pr=lprof(A,top); V=np.stack([pr[None,:,0]*np.cos(LA)[:,None],pr[None,:,0]*np.sin(LA)[:,None],np.repeat(pr[None,:,1],NL,0)],-1); lev=lambda x,y,z: z+(-(up[0]/up[2]-slosh)*x-up[1]/up[2]*(y+1.4))*np.clip((z-2.6)/max(.1,top-2.6),0,1); V[...,2]=lev(V[...,0],V[...,1],V[...,2]); LQ.data.vertices.foreach_set('co',V.astype('f').ravel()); LQ.data.update()
    # push swells every bubble (every second one is hidden: calmer) and presses it toward the wall
    B=BR*(1+.35*push); rmax=RC-.13-B; q=np.clip(BQ*(.80+.34*push),0,1); x=rmax*q*np.cos(BA); y=np.where(FRONT,-B*.9-.02,np.minimum(-B-.02,rmax*q*np.sin(BA))); x=np.where(FRONT,rmax*(2*BQ**2-1)*(.88+.12*push),x); x=x+.06*np.sin(PHI[:,0]+t*3.1); r=np.hypot(x,y)
    lo=np.where(r<RB,.12+A*np.clip(1-(r/RB)**2,0,1)**(.80 if A>0 else 1.),.12+1.1*np.clip((r-RB)/(RC-RB),0,1)**2.2)+B+.03; hi=top-B*.4; u=(BZ+BV*t/9.)%1.; z=lo+(hi-lo)*u; z=np.where(FOAM,top+.02+B*.35*np.abs(np.sin(PHI[:,1]))+.03*np.sin(PHI[:,0]+5*t),z); x=np.where(FOAM,rmax*np.cos(BA)*BQ,x); y=np.where(FOAM,np.minimum(-B*.6,rmax*np.sin(BA)*BQ),y)
    sc=B*np.clip(u/.10,.25,1)*np.clip((1-u)/.03,0,1)*np.clip((fill*1.6+.25-KEY)/.12,0,1); sc=sc*(np.arange(NB)%2); sc=np.maximum(np.where(FOAM,B*.8,sc),2e-3); z=lev(x,y,z); P=np.stack([x,y,z],-1)
    FZ.data.vertices.foreach_set('co',(P[:,None]+SV[None]*sc[:,None,None]).astype('f').ravel()); FZ.data.update()
# ---- set 1: a can on its lid, a bead in the dent; it flips and stands
G1=empty('G1'); body(G1,name='c1'); B1=Bottom(G1,ALU); B1.set(1.25)
BEAD=lathe('bead',[(0,-.8)]+[(.8*math.sin(t),-.8*math.cos(t)) for t in np.linspace(.05,math.pi,48)],m=TANG,seg=80)
G1B=empty('G1B'); body(G1B,name='c1b'); Bottom(G1B,ALU).set(1.25); G1B.rotation_euler=(math.pi/2,0,.75); G1B.location=(-8.5,-9.5,RC)
# ---- set 2: the can cut open
G2=empty('G2'); G2['x']=0.; G2['y']=0.; body(G2,True,'c2'); B2=Bottom(G2,TANG); FZ.parent=G2; LQ.parent=G2
# ---- set 3: two closed cans
G3=empty('G3'); G3['x']=4.5; G3['y']=0.; body(G3,name='c3'); B3=Bottom(G3,TANG); G4=empty('G4'); body(G4,name='c4'); Bottom(G4,ALU).set(1.25)
def haze():
    "beyond the table the camera sees the table's own colour, not a grey sky; the light in the room stays the same"
    w=S.world.node_tree; out=next(n for n in w.nodes if n.type=='OUTPUT_WORLD'); old=out.inputs[0].links[0].from_socket; b=w.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value=(.335,.47,.335,1); b.inputs[1].default_value=1.; lp=w.nodes.new('ShaderNodeLightPath'); mx=w.nodes.new('ShaderNodeMixShader'); w.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]); w.links.new(old,mx.inputs[1]); w.links.new(b.outputs[0],mx.inputs[2]); w.links.new(mx.outputs[0],out.inputs[0])
CUTS=[0,6.85,17.65,20.65,END]
def dome(r): return .05+1.25*max(0,1-(r/RB)**2)**.80
def state(t):
    n=max(i for i in range(4) if t>=CUTS[i]); vis=lambda o,k:[setattr(x,'hide_render',not k) for x in[o]+list(o.children_recursive)]
    vis(G1,n==0); vis(G1B,False)      # calmer without the second can behind (24 Dec)
    BEAD.hide_render=n!=0; vis(G2,n in(1,2)); vis(G3,n==3); vis(G4,n==3)
    if n==0:
        u=max(0,t-.22); H=11.85-.03; r=1.5*math.exp(-u/5.); a=.6+34*(1-math.exp(-u/5.))
        # the dent's floor, seen upside down; the bead's centre sits off the slope
        d=1e-3; sl=(dome(r+d)-dome(max(0,r-d)))/(2*d); nz=1/math.sqrt(1+sl*sl); nr=-sl*nz; zc=H-dome(r)+.8*nz+.05; rc=max(0,r-.8*abs(nr)*.9)
        drop=9*max(0,.22-t)**1*1.6; hop=.55*abs(math.sin(u*11))*math.exp(-6*u) if u>0 else 0
        BEAD.location=(rc*math.cos(a),rc*math.sin(a),zc+drop+hop); BEAD.rotation_euler=(3*a,2*a,0)
        f=e(t,3.5,4.6); up=t-3.5; w_=min(1,max(0,up/1.10)); G1.rotation_euler=(math.pi*(1-f),0,.4); hgt=4.2*4*w_*(1-w_)
        c=5.925; G1.location=(0,-c*math.sin(math.pi*(1-f))*-1,c+hgt-c*math.cos(math.pi*(1-f)))
        if up>0: v=min(up,1.4); BEAD.location=(rc*math.cos(a)+3.2*v,rc*math.sin(a)+4.2*v,max(.8,zc+4.5*v-19*v*v)); 
        if t>4.6: q=t-4.6; G1.rotation_euler=(.05*math.exp(-6*q)*math.sin(26*q),0,.4)
    if n in(1,2):
        A=1.25*(1-e(t,11.25,12.2))-.95*e(t,12.55,13.25)+2.20*e(t,16.72,17.02); A+=.10*math.exp(-7*max(0,t-17.02))*math.sin(34*max(0,t-17.02)) if t>17.02 else 0
        push=e(t,8.2,9.0)*(.55+.45*math.sin(t*6.5)**2); fill=.18+.82*e(t,7.0,9.2)
        if n==2: A-=.10*max(0,math.sin((t-17.9)*5.6))**3; push=1.
        B2.set(A); amp=.30*e(t,13.2,14.0)*(1-e(t,16.72,17.05)); G2['x']=0.; rock(G2,min(0,A),amp*math.sin((t-13.2)*5.2),.25+.25*math.sin((t-13)*1.3)); u_=G2.rotation_quaternion.inverted()@Vector((0,0,1)); fizz(t,A,fill,push,u_,.22*amp*math.cos((t-13.2)*5.2+.6))
    if n==3:
        tt=t-20.65; B3.set(-.95); env=1-e(t,21.9,22.35)+e(t,24.15,24.6); rock(G3,-.95,.30*env*math.cos(tt*4.6)*math.exp(-tt*.10),1.35+.5*math.sin(tt*1.7)); G3.location.x+=0
        s_=e(t,22.35,22.6)*(1-e(t,23.75,24.0)); G4.location=(-4.3,0,1.6*s_+.7*s_*math.sin(t*32)); G4.rotation_euler=(0,.10*s_*math.sin(t*32+1),2.6)
    return n
from mathutils import Matrix
CK={0:[(0,(4.4,12.6,22.0),(0,0,12.4),52,(0,1.0,12.),.36,-9),(2.3,(3.0,12.2,21.6),(0,0,12.5),56,(0,1.0,12.),.36,-5),(3.25,(3.2,17.5,22.),(0,0,11.9),48,(0,1.0,11.),.45,-4),(4.15,(3.6,27,18.),(0,0,11.9),42,(0,2.5,7.),.6,-3),(5.4,(3.6,27.6,16.6),(0,0,9.2),44,(0,2.5,7.),.6,-3)],
 1:[(6.85,(7.5,30.,13.),(0,0,4.9),49,(0,.4,6),.5,-6),(10.2,(4.6,29.,11.),(0,0,4.8),49,(0,.4,4),.5,-4),(12.4,(2.6,16.6,4.4),(0,0,2.1),47,(0,.6,1.4),.36,-2),(13.5,(2.2,17.,4.4),(0,0,2.1),47,(0,.6,1.4),.36,-2),(15.2,(0.,29.,9.4),(0,0,5.2),43.5,(0,.6,2.6),.5,0),(17.65,(-1.,28.5,9.),(0,0,4.9),43.5,(0,.6,2.6),.5,1)],
 2:[(17.65,(3.4,14.5,6.4),(0,0,.95),53,(0,.6,1.6),.36,-6),(20.65,(1.6,13.4,5.6),(0,0,1.0),55,(0,.6,1.6),.36,-2)],
 3:[(20.65,(3.5,35.,16.),(0,0,6.9),34.5,(0,2.5,5),.7,-4),(END,(1.0,34.,14.),(0,0,6.6),34.5,(0,2.5,5),.7,-1)]}
KS={n:[spline([k[0] for k in K],[np.ravel(k[i]) for k in K]) for i in range(1,7)] for n,K in CK.items()}
def camera_(t,n): p,g,l,f,a,r=[k(t) for k in KS[n]]; view(p,g,float(l[0]),f,float(a[0]),float(r[0]))
MOV=[BEAD,G1,G2,G3,G4,CAM]
FILM=[(0, 0), (5.3, 6.85)]      # (second of the film, second of the scene's own clock): the film leaves out what the story doesn't need; 601 frames, 25.05 s
def clock(f): u=f/FPS_; a,b=[x for x in FILM if u>=x[0]-1e-6][-1]; return b+u-a
def frame(f,pct,spp,path_):
    for o in MOV+[cd]: o.animation_data_clear()
    S.frame_set(f); T=clock(f); n=max(i for i in range(4) if T>=CUTS[i]-1e-6)
    for d in(-1,1):
        g=f+d*.25; t=max(CUTS[n],min(CUTS[n+1]-1e-3,T+d*.25/FPS_)); state(t); camera_(t,n)
        for o in MOV: key(o,g,'location'); key(o,g,'rotation_quaternion' if o.rotation_mode=='QUATERNION' else 'rotation_euler')
        cd.dof.keyframe_insert('focus_distance',frame=g); cd.dof.keyframe_insert('aperture_fstop',frame=g); cd.keyframe_insert('lens',frame=g)
    S.frame_set(f); S.render.resolution_percentage=pct; S.cycles.samples=spp; S.render.filepath=path_; q=time.time(); bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-q,1),flush=True)
if __name__=='__main__':
    light(); bg.inputs[0].default_value=(.86,.92,.90,1); haze(); bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'; S.render.use_motion_blur=True; S.render.motion_blur_shutter=.3
    a=sys.argv[1:]; base=os.environ.get('BL_OUT','/tmp/w')
    if a[0]=='still': fr=[round(float(x)*FPS_) for x in a[1].split(',')]; pct,spp,o=int(a[2]),int(a[3]),f'{base}/still'
    else: p,m=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); fr=range(int(a[1])+p,int(a[2]),m); pct,spp,o=int(os.environ.get('BL_PCT','100')),int(a[3]),f'{base}/fr_can_dent'
    os.makedirs(o,exist_ok=True)
    for f in fr:
        path_=f'{o}/f{f:04d}.png'
        if not os.path.exists(path_): frame(f,pct,spp,path_)
