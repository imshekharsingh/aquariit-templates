"""What a truck driver can't see: a red light from above, the dark spreads and four people fade out of it (Turns Out). 1 unit = 10 cm; the truck faces -y, India: driver on its right (-x), kerb on its left (+x).
Moves in state(), camera in CK. The hidden places follow this truck's own sight lines (eye 24, window sill 20); no distance is ever said.
    python truck_blind.py still 0,5.3 30 12      python truck_blind.py anim 0 438 16 0 8"""
from workbench import *
import sdf; from scipy.ndimage import gaussian_filter
FPS_=24; e=lambda x,a,b: smooth(x,a,b)
bpy.data.objects['table'].hide_render=True
def rough(name,c,var,sc,big,r=.85,bump=.25,d=.03,**kw):
    m=mat(name,c,r,**kw); k=N(m); tc=k.n('ShaderNodeTexCoord').outputs['Object']; f=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':sc,'Detail':7.,'Roughness':.7}).outputs[0]; g=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':big,'Detail':4.}).outputs[0]
    q=k.math('ADD',k.math('MULTIPLY',f,.6),k.math('MULTIPLY',g,.4)); k.l(k.ramp(q,[(.34,tuple(x*(1-var) for x in c)),(.5,c),(.66,tuple(min(1,x*(1+var)) for x in c))]),k.b.inputs['Base Color']); k.bump(f,bump,d); return m
ASPH=rough('asphalt',(.215,.228,.212),.34,7.,.012,.9,.8,.06); PAVE=rough('pave',(.40,.39,.33),.14,1.4,.05); KERB=rough('kerb',(.52,.50,.43),.12,1.2,.05)
def paint():
    m=mat('paint',(.80,.77,.67),.6); k=N(m); tc=k.n('ShaderNodeTexCoord').outputs['Object']; a=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':1.3,'Detail':9.,'Roughness':.78}).outputs[0]
    k.l(k.ramp(a,[(.36,(0,)*3),(.43,(1,)*3)]),k.b.inputs['Alpha']); k.bump(a,.2,.03); return m
PNT=paint()
plane('road',-300,300,-300,400,0,ASPH)
def strip(x0,x1,y0,y1): plane('ln',x0,x1,y0,y1,.04,PNT)
for i in range(14): strip(-86+i*9.2,-86+i*9.2+4.8,-88,-60)          # the crossing
strip(-20.5,37,-52.5,-49)                                           # the stop line
for y in range(-46,74,30): strip(-21.2,-19.8,y,y+16)
KX=39.
o=rbox('kerbs',3,700,1.6,.2,KERB,.35,3); o.location=(KX+1.5,0,0)
for i in range(-14,30): slab=rbox('gap',3.2,.18,1.75,.02,mat('gap',(.12,.12,.11),.9) if i==-14 else bpy.data.materials['gap'],0,2); slab.location=(KX+1.5,i*14,0)
for i in range(-20,40):
    for j in range(5):
        t=rbox('tile',9.7,9.7,1.5,.15,PAVE,.12,2); t.location=(KX+8+j*9.9,i*9.9,0)
# ---------- the truck ----------
G=mat('green',(.010,.105,.066),.28,coat=.9,coat_r=.06); CR=rough('box',(.84,.79,.67),.05,.5,.04,.45,.05,.02); GL=mat('glass',(.012,.022,.024),.04,coat=1.); BK=mat('black',(.018,.020,.021),.5); CH=mat('chrome',(.75,.76,.76),.2,1.); LAMP=mat('lamp',(.9,.88,.8),.1,coat=1.,emit=.6,ecol=(1,.95,.8)); AMB=mat('amber',(1.,.30,.02),.2,coat=1.); GREY=mat('grey',(.10,.11,.11),.6); FR=mat('frame',(.60,.58,.52),.35,.6)
def box(n,w,d,h,r,m,b,x,y,z): o=rbox(n,w,d,h,r,m,b,6); o.location=(x,y,z); return o
YF=-44.                                                             # the front of the cab
def cab():
    f=sdf.rbox((0,YF+9.5,16.9),(12.2,9.5,12.9),2.4)
    lean=sdf.plane((0,-1.,.30),(-YF+.30*18+.15)/1.0440)                       # the windscreen leans back a little
    g=sdf.inter(1.2,f,lean); arch=[sdf.cap((x,YF+9.5,5.2),(x*1.3,YF+9.5,5.2),5.6) for x in(-11,11)]
    sdf.sculpt('cab',sdf.sub(.5,g,*arch,sdf.rbox((0,YF+4.5,23.1),(10.4,8.5,4.),.6),*[sdf.rbox((s*12,YF+8.4,23.3),(3.2,5.5,3.3),.5) for s in(-1,1)]),(-13,YF-1,3),(13,YF+20,31),.22,G)
cab()
def quad(n,P,m,th=.25):
    o=mesh(n,P,[tuple(range(len(P)))],[m],smooth=False); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=th; s.offset=0; bev(o,.1,2); return o
def fy(z): return YF+.30*(z-18)-.15 if z>18 else YF-.12
WG=clear(mat('wind',(.75,.9,.88),.0,trans=1.,ior=1.02,coat=1.)); quad('screen',[(-10.4,fy(19.2)-.05,19.2),(10.4,fy(19.2)-.05,19.2),(9.8,fy(27.)-.05,27.),(-9.8,fy(27.)-.05,27.)],WG,.12)
quad('visor',[(-11,fy(27.2)-1.,28.),(11,fy(27.2)-1.,28.),(11,fy(27.4)+1.,29.2),(-11,fy(27.4)+1.,29.2)],G,.5)
for x in(-6,3.5): tube('wiper',[(x,YF-.7,18.),(x+3.,fy(21.)-.55,21.),(x+6.2,fy(23.4)-.5,23.4)],.16,BK,8)
box('grille',13,1,6.4,.4,BK,.2,0,YF-.1,9.6)
for i in range(5): box('bar',12.2,.5,.5,.2,CH,.12,0,YF-.75,10.2+i*1.15)
box('bumper',25,3.4,4.,1.2,GREY,.5,0,YF+.3,3.4); box('plate',6.5,.3,1.5,.2,CR,.08,0,YF-1.55,4.6)
for x in(-9.2,9.2): box('lampb',4.2,1,3.,.6,BK,.3,x,YF+.1,8.9); box('lampf',3.4,.9,2.2,.6,LAMP,.3,x,YF-.35,9.3); box('ind',1.,1,2.2,.3,AMB,.2,x*1.24,YF+.35,9.3)
for s in(-1,1):
    for z in(18.2,25.6): tube('arm',[(s*12.2,YF+2.4,z),(s*15.,YF+2.6,z)],.24,BK,8)
    box('step',1.6,7,.7,.2,GREY,.15,s*11.8,YF+4,4.2)
box('hatch',9,7.5,.7,1.2,G,.3,0,YF+11.5,29.7); box('deflect',14,2.,1.2,.5,GREY,.3,0,YF+17,29.6)
tube('horn',[(-7.6,YF+4.6,30.8),(-7.6,YF+9.6,30.8)],.55,CH,16); tube('horn',[(-5.8,YF+5.4,30.8),(-5.8,YF+9.6,30.8)],.5,CH,16)
Y0,Y1=YF+21.5,YF+69
box('chassis',9,65,3,.4,BK,.2,0,YF+35.5,6.)
box('cargo',25,Y1-Y0,23.,.5,CR,.35,0,(Y0+Y1)/2,9.6)
for s in(-1,1):
    box('railt',.9,Y1-Y0+.3,1.,.2,FR,.2,s*12.3,(Y0+Y1)/2,32.); box('railb',.9,Y1-Y0+.3,1.2,.2,FR,.2,s*12.4,(Y0+Y1)/2,9.4)
    for i in range(10): box('rib',.35,.9,21.4,.1,CR,.1,s*12.65,Y0+3+i*4.88,10.6)
    box('stripe',.12,Y1-Y0-3,3.2,.02,G,0,s*12.9,(Y0+Y1)/2,13.)
    box('guard',.8,20,3.4,.2,GREY,.2,s*11.8,YF+36,4.)
for y in(Y0,Y1): box('railc',25.4,.9,1.,.2,FR,.2,0,y,32.)
for i in range(1,8): box('seam',24,.28,.22,.05,FR,.05,0,Y0+i*5.93,32.55)
for i in range(1,8):
    for x in range(-11,12,2): 
        if i%2: r=box('rv',.32,.32,.16,.12,FR,.05,x,Y0+i*5.93+.7,32.55)
def wheel(x,y,r=5.,w=3.4):
    t=lathe('tyre',[(2.8,-w/2),(r-.5,-w/2),(r,-w/2+.6),(r,w/2-.6),(r-.5,w/2),(2.8,w/2)],m=BK,seg=64); t.rotation_euler=(0,math.pi/2,0); t.location=(x,y,r); h=lathe('rim',[(0,-.6),(2.9,-.6),(2.9,.9),(2.2,.2),(0,.4)],m=FR,seg=40); h.rotation_euler=(0,math.pi/2*(1 if x>0 else -1),0); h.location=(x*1.02,y,r)
for x in(-10.6,10.6): wheel(x,YF+9.5); wheel(x,YF+53); 
EYE=Vector((-5.2,YF+8.2,24.1)); MIR=mat('mirrorg',(.93,.95,.95),.0,1.)
def mirror(M,see):
    "a flat mirror at M that shows the driver's face to somebody standing at `see`"
    M,n=Vector(M),None; n=((Vector(see)-M).normalized()+(EYE-M).normalized()).normalized(); r=empty('MI'); r.rotation_mode='QUATERNION'; r.location=M; x=Vector((0,0,1)).cross(n).normalized(); z=n.cross(x); r.rotation_quaternion=Matrix((x,z,n)).transposed().to_quaternion()
    h=rbox('mh',3.7,8.6,1.,.9,BK,.4,8,-1.); h.parent=r; g=rbox('mg',3.1,8.,.06,.7,MIR,.0,8,0.); g.parent=r; return r
ML=(16.2,YF+3.6,21.9); SEE=(24.5,14.,17.2); mirror(ML,SEE); mirror((-16.2,YF+3.6,21.9),(-30,40,18))
# ---------- small people ----------
SK=[(.30,.135,.070),(.42,.21,.12),(.20,.085,.045)]; HAIR=mat('hair',(.012,.009,.008),.55,sheen=.3)
COL={'forest':(.012,.13,.085),'cream':(.82,.73,.55),'marigold':(1.,.50,.03),'sage':(.27,.43,.32),'denim':(.022,.055,.14),'brick':(.50,.075,.035),'dark':(.03,.035,.04),'white':(.86,.85,.80),'tang':(1.,.17,.015)}
def person(c,skin,ride=False,walk=None,hair=0,bag=None,legs='denim',cyc=False):
    "origin on the ground, facing -y"
    r=empty('P'); sk=mat('skin',SK[skin],.5,sss=.05); sh=rough('shirt',COL[c],.10,3.5,.8,.85,.5,.05,sheen=.3); tr=rough('trs',COL[legs],.18,3.5,.8,.9,.5,.05,sheen=.2); so=mat('sole',(.75,.73,.66),.5); C=sdf.cap; E=sdf.ell; U=sdf.U
    def S_(n,f,lo,hi,m,res=.13): return sdf.sculpt(n,f,lo,hi,res,m,r)
    if ride:
        hz=8.9 if cyc else 7.8; ly=-1.6 if cyc else 0.; ty=2.6
        T=U(.8,C((0,ty,hz+.4),(0,ty-1.4+ly*.6,hz+4.3),1.55,1.75),E((0,ty-1.5+ly*.7,hz+5.),(2.25,1.35,1.1)),*[C((s*2.05,ty-1.6+ly*.7,hz+5.),(s*2.75,ty-4.+ly,hz+3.2),.82,.68) for s in(-1,1)])
        S_('top',T,(-4,-4,hz-2),(4,5,hz+7),sh); hd=(0,ty-2.3+ly*.9,hz+7.9)
        hx,hy,hzz=(2.1,-3.9,11.) if cyc else (2.6,-3.9,10.1)
        S_('arm',U(.3,*[C((s*2.75,ty-4.+ly,hz+3.2),(s*hx,hy,hzz),.55,.42) for s in(-1,1)],*[E((s*hx,hy,hzz),(.55,.6,.5)) for s in(-1,1)]),(-4,-6,7),(4,3,hz+5),sk)
        kn=[((1.,ty,hz),(1.3,-1.6,hz-1.),(1.1,.2,1.9)),((-1.,ty,hz),(-1.3,-2.3,hz+.6),(-1.1,-1.2,4.4))] if cyc else [((s*1.,ty,hz),(s*1.55,-2.4,hz-.5),(s*1.5,-2.0,2.7)) for s in(-1,1)]
        S_('legs',U(.5,*[U(.3,C(a,b,1.15,.88),C(b,d,.85,.55)) for a,b,d in kn]),(-4,-5,1),(4,5,hz+2),tr)
        for a,b,d in kn: S_('shoe',U(.3,E((d[0],d[1]-.7,d[2]-.65),(.62,1.35,.5)),E((d[0],d[1]+.2,d[2]-.4),(.58,.7,.6))),(d[0]-1,d[1]-3,d[2]-2),(d[0]+1,d[1]+2,d[2]+1),so,.1)
    else:
        hd=(0,-.35,15.6); W=2*math.pi*(walk or 0.); A=2.9 if walk is not None else 0.; L={}
        for s in(-1,1):
            p=W+(0 if s>0 else math.pi); fy_=-A*math.sin(p)+.1; fz=1.2+(1.5*max(0,math.cos(p)) if A else 0); L[s]=((s*.85,0,8.6),(s*.95,fy_*.5-.35-(.9*max(0,math.cos(p)) if A else 0),4.95+(.5*max(0,math.cos(p)) if A else 0)),(s*.95,fy_,fz),.42*A*math.sin(p))
        S_('top',U(.7,C((0,0,8.8),(0,-.05,12.4),1.5,1.7),E((0,0,12.9),(2.2,1.2,.95)),*[C((s*2.05,0,12.8),(s*2.55,L[s][3]+.3,10.1),.75,.62) for s in(-1,1)]),(-4,-4,6),(4,4,15),sh)
        S_('arm',U(.3,*[C((s*2.55,L[s][3]+.3,10.1),(s*2.5,L[s][3]*2-.7,7.7),.52,.4) for s in(-1,1)],*[E((s*2.5,L[s][3]*2-.8,7.3),(.42,.55,.65)) for s in(-1,1)]),(-4,-5,5),(4,5,12),sk)
        S_('legs',U(.4,*[U(.3,C(L[s][0],L[s][1],1.1,.82),C(L[s][1],L[s][2],.8,.55)) for s in(-1,1)]),(-3,-6,.3),(3,6,10),tr)
        for s in(-1,1): x_,y_,z_=L[s][2]; S_('shoe',U(.3,E((x_,y_-.7,z_-.65),(.62,1.4,.5)),E((x_,y_+.1,z_-.4),(.58,.7,.6))),(x_-1,y_-3,z_-2),(x_+1,y_+2,z_+1),so,.12)
        if bag: 
            bm=rough('bag',COL[bag],.1,3.,.8,.8,.4,.04); S_('bag',sdf.rbox((0,1.75,11.),(1.45,.95,2.),.7),(-2,0,8),(2,3.4,14),bm); S_('straps',U(.1,*[C((s*1.2,1.2,12.8),(s*1.25,-1.3,12.6),.24) for s in(-1,1)]),(-2,-2,12),(2,2,14),bm,.08)
    x,y,z=hd; S_('head',U(.35,E((x,y,z),(1.02,1.2,1.32)),E((x,y-1.2,z-.15),(.24,.28,.28)),C((x,y+.3,z-2.2),(x,y+.1,z-.6),.62),*[E((x+s*1.02,y+.05,z-.1),(.2,.34,.4)) for s in(-1,1)]),(x-2,y-2,z-3),(x+2,y+2,z+2),sk,.08)
    if ride and hair is not None and hair in COL:
        hm=mat('helmet',COL[hair],.22,coat=1.); S_('helm',sdf.sub(.12,E((x,y+.1,z+.25),(1.55,1.72,1.62)),sdf.rbox((x,y-1.7,z-.75),(1.25,1.2,.95),.35),sdf.plane((0,0,-1),-(z-1.15)) if 0 else E((x,y,z-2.2),(1.25,1.4,1.4))),(x-2,y-2.2,z-2),(x+2,y+2.2,z+2.2),hm,.08); 
        if not cyc: S_('visor',sdf.inter(.05,E((x,y+.02,z+.15),(1.6,1.80,1.6)),sdf.rbox((x,y-1.7,z-.2),(1.2,1.,.62),.3)),(x-2,y-2.4,z-1.6),(x+2,y+1,z+1.6),mat('vis',(.03,.045,.05),.06,coat=1.),.08)
    else:
        lg=hair==2; S_('hairs',U(.3,sdf.sub(.1,E((x,y+.18,z+.28),(1.18,1.32,1.32)),sdf.rbox((x,y-1.5,z-.5),(1.6,1.0,1.05),.3)),*([E((x,y+1.15,z-1.2),(.95,.6,1.7))] if lg else [])),(x-2,y-2,z-4),(x+2,y+2.4,z+2),HAIR,.08)
    return r
def scooter(c):
    r=empty('SC'); P=mat('scp',COL[c],.22,coat=1.,coat_r=.05); C,E,U=sdf.cap,sdf.ell,sdf.U
    S_=lambda n,f,lo,hi,m,res=.14: sdf.sculpt(n,f,lo,hi,res,m,r)
    S_('body',U(.7,E((0,4.4,5.),(1.75,4.,1.9)),C((0,1.2,3.6),(0,5.,5.),1.3),sdf.rbox((0,-1.2,2.7),(1.7,3.2,.5),.4),sdf.rbox((0,-4.6,5.6),(1.9,.5,3.1),.45,sdf.rot('x',-14)),C((0,-4.7,8.4),(0,-4.5,9.6),.8)),(-3,-7,1),(3,9.5,11),P)
    S_('fender',sdf.sub(.1,E((0,-6.4,2.5),(1.05,2.5,2.2)),sdf.plane((0,0,1),2.3)),(-2,-10,1),(2,-3,6),P)
    S_('seat',U(.6,E((0,1.6,6.9),(1.35,2.,.75)),E((0,4.9,7.1),(1.3,2.4,.75))),(-2,-2,5),(2,8,9),BK)
    S_('hood',U(.4,E((0,-4.6,9.9),(1.5,.95,.8))),(-2,-7,8),(2,-3,12),P); q=mesh('x',[(0,0,0)],[],[]); bpy.data.objects.remove(q)
    S_('hl',E((0,-5.35,9.8),(.75,.35,.5)),(-1,-6,9),(1,-4.8,10.6),LAMP,.07); S_('tl',E((0,8.2,5.6),(.8,.35,.4)),(-1.2,7.4,5),(1.2,9,6.4),mat('tl',(.6,.01,.005),.2,coat=1.,emit=.8,ecol=(1,.02,.01)),.07)
    for s in(-1,1):
        t=tube('hb',[(0,-4.5,10.),(s*1.6,-4.3,10.2),(s*3.2,-3.8,10.)],.24,BK,8); t.parent=r
        t=tube('ms',[(s*1.9,-4.4,10.2),(s*2.5,-4.8,12.)],.11,BK,6); t.parent=r; S_('mi',E((s*2.7,-4.8,12.4),(.75,.2,.55)),(s*2.7-1,-5.3,11.6),(s*2.7+1,-4.3,13.2),BK,.08)
    for y in(-6.4,5.8):
        t=lathe('tw',[(1.2,-.55),(1.85,-.55),(2.15,-.2),(2.15,.2),(1.85,.55),(1.2,.55)],m=BK,seg=48); t.parent=r; t.rotation_euler=(0,math.pi/2,0); t.location=(0,y,2.15); t=lathe('rw',[(0,-.35),(1.25,-.35),(1.25,.35),(0,.35)],m=FR,seg=32); t.parent=r; t.rotation_euler=(0,math.pi/2,0); t.location=(0,y,2.15)
    return r
def bicycle(c):
    r=empty('BI'); P=mat('bip',COL[c],.25,coat=1.)
    def T(p,w,m=P): t=tube('bt',p,w,m,10); t.parent=r
    for y in(-5.4,5.2):
        t=sdf.sculpt('bw',sdf.torus((0,0,0),3.2,.26),(-3.6,-3.6,-.4),(3.6,3.6,.4),.1,BK,r); t.rotation_euler=(0,math.pi/2,0); t.location=(0,y,3.45)
        for a in range(0,180,20): T([(0,y+3.1*math.cos(math.radians(a)),3.45+3.1*math.sin(math.radians(a))),(0,y-3.1*math.cos(math.radians(a)),3.45-3.1*math.sin(math.radians(a)))],.035,CH)
        T([(-.5,y,3.45),(.5,y,3.45)],.35,CH)
    bb,st,hd=(0,.3,3.),(0,2.2,8.6),(0,-3.7,9.4)
    for p in([bb,st],[st,hd],[bb,(0,-3.9,8.2)],[bb,(0,5.2,3.45)],[(0,2.1,8.),(0,5.2,3.45)],[(0,-3.6,10.4),(0,-4.1,7.6),(0,-5.4,3.45)]): T(p,.27)
    T([st,(0,2.5,9.3)],.2,CH); T([(-2.5,-3.4,11.),(-1.2,-4.,10.8),(1.2,-4.,10.8),(2.5,-3.4,11.)],.2,BK); T([(0,-3.6,10.2),(0,-4.,10.8)],.2,BK); sdf.sculpt('sa',sdf.ell((0,2.7,9.5),(.75,1.4,.35)),(-1,1,9),(1,4.4,10.1),.08,BK,r)
    T([(-1.5,-.9,4.),(0,.3,3.),(1.5,1.2,1.8)],.16,CH); return r
def ghosts(roots):
    "one person and what they ride get their own materials with two dials: g = dark and cold, v = gone"
    D=[]; M={}
    for r in roots:
        for o in r.children_recursive:
            for sl in getattr(o,'material_slots',[]):
                m=sl.material
                if m.name not in M:
                    c=m.copy(); M[m.name]=c; t=c.node_tree; o_=next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL'); old=o_.inputs[0].links[0].from_socket
                    d=t.nodes.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=(.045,.085,.088,1); a=t.nodes.new('ShaderNodeMixShader'); t.links.new(old,a.inputs[1]); t.links.new(d.outputs[0],a.inputs[2])
                    tr=t.nodes.new('ShaderNodeBsdfTransparent'); b=t.nodes.new('ShaderNodeMixShader'); t.links.new(a.outputs[0],b.inputs[1]); t.links.new(tr.outputs[0],b.inputs[2]); t.links.new(b.outputs[0],o_.inputs[0]); D.append((a.inputs[0],b.inputs[0]))
                sl.material=M[m.name]
    def dial(g,v):
        for a,b in D: a.default_value=.80*g; b.default_value=min(.95,.30*g+.68*v*g)
    dial(0,0); return dial
class Who:
    def __init__(s,parts,x,y,rot=0,poses=None):
        s.g=empty('G'); s.g.location=(x,y,0); s.g.rotation_euler=(0,0,math.radians(rot)); s.poses=poses
        for p in parts+(poses or []): p.parent=s.g
        s.dial=ghosts(parts+(poses or []))
    def pose(s,dist):
        "the walking pose for a distance walked"
        n=len(s.poses); i=int(dist/11.6*n)%n
        for j,p in enumerate(s.poses):
            for o in p.children_recursive: o.hide_render=j!=i
NP=10
def walker(*a,**k): return [person(*a,walk=i/NP,**k) for i in range(NP)]
CYC=Who([bicycle('marigold'),person('white',0,True,hair='marigold',cyc=True)],18.4,-33,2)
HERO=Who([scooter('tang'),person('cream',2,True,hair='tang',legs='dark')],22.5,-13,-3)
REAR=Who([scooter('sage'),person('marigold',1,True,hair='white')],0,49,3)
CROSS=Who([],0,-49.8,-90,walker('forest',1,hair=2,legs='dark',bag='cream')); CROSS.g.scale=(.96,)*3
FAR=Who([scooter('marigold'),person('sage',0,True,hair='marigold',legs='dark')],-31,8,2)
WALK=Who([],0,-74,90,walker('marigold',2,legs='dark',hair=0,bag='forest'))
KERB_=Who([person('brick',0,legs='cream',hair=0)],52,-44,-60)
HID=[CYC,HERO,REAR,CROSS]
# ---------- the driver ----------
DR=empty('DR'); DR.location=(EYE.x,EYE.y-.55,8.6); body=person('white',1,True,hair=0,legs='dark'); body.parent=DR
for o in list(body.children):
    if o.name.split('.')[0] in('head','hairs'): bpy.data.objects.remove(o)
HEAD=empty('HEAD'); HEAD.location=(EYE.x,EYE.y+.35,EYE.z-.1)
def head():
    "looks along -y; a warm, plain face: brows, moustache, a small smile"
    C,E,U=sdf.cap,sdf.ell,sdf.U; sk=mat('dskin',(.36,.175,.095),.48,sss=.06); S_=lambda n,f,lo,hi,m,res=.045: sdf.sculpt(n,f,lo,hi,res,m,HEAD)
    f=U(.35,E((0,0,.25),(1.04,1.2,1.18)),E((0,-.28,-.62),(.80,.86,.86)),C((0,.35,-2.2),(0,.15,-.6),.62)); f=U(.16,f,C((0,-1.12,.12),(0,-1.36,-.26),.10,.17),E((-.17,-1.2,-.30),(.12,.13,.11)),E((.17,-1.2,-.30),(.12,.13,.11)))
    f=U(.22,f,*[E((s*.55,-.88,-.42),(.32,.26,.28)) for s in(-1,1)],C((-.6,-.98,.34),(.6,-.98,.34),.15)); f=sdf.sub(.10,f,*[E((s*.40,-1.10,.07),(.26,.20,.14)) for s in(-1,1)]); f=U(.10,f,*[E((s*1.04,.1,.0),(.14,.32,.40)) for s in(-1,1)])
    f=sdf.sub(.05,f,C((-.02,-1.16,-.90),(.42,-1.00,-.72),.05),C((.02,-1.16,-.90),(-.42,-1.00,-.72),.05)); S_('dface',f,(-1.4,-1.7,-2.9),(1.4,1.5,1.7),sk)
    W=mat('ew',(.86,.84,.80),.2,coat=1.); I=mat('iris',(.035,.014,.006),.15,coat=1.)
    for s in(-1,1): S_('eye',E((s*.40,-.86,.08),(.225,.22,.15)),(s*.4-.3,-1.2,-.2),(s*.4+.3,-.6,.4),W,.03); S_('ir',E((s*.40,-1.055,.08),(.115,.05,.118)),(s*.4-.2,-1.2,-.1),(s*.4+.2,-.95,.3),I,.02); S_('brow',U(.06,C((s*.17,-1.12,.40),(s*.42,-1.10,.52),.055,.05),C((s*.42,-1.10,.52),(s*.68,-.98,.40),.05,.035)),(s*.4-.4,-1.4,.2),(s*.4+.4,-.8,.7),HAIR,.03)
    S_('mous',U(.08,C((-.04,-1.27,-.52),(-.44,-1.09,-.52),.085,.045),C((.04,-1.27,-.52),(.44,-1.09,-.52),.085,.045)),(-.7,-1.6,-.9),(.7,-.8,-.3),HAIR,.03)
    S_('dhair',sdf.sub(.08,E((0,.14,.42),(1.14,1.26,1.18)),sdf.rbox((0,-1.25,-.35),(1.5,1.05,.98),.35),sdf.rbox((0,.2,-1.2),(1.6,1.6,.9),.3)),(-1.5,-1.5,-.9),(1.5,1.7,1.9),HAIR,.05)
head()
w_=sdf.sculpt('wheel',sdf.torus((0,0,0),2.3,.22),(-2.7,-2.7,-.4),(2.7,2.7,.4),.09,BK); w_.location=(EYE.x,YF+4.2,18.9); w_.rotation_euler=(math.radians(35),0,0)
box('seat',5.,1.6,8,.8,GREY,.6,EYE.x,YF+11.6,17.); box('dash',20,2.4,1.2,.4,GREY,.3,0,YF+2.6,18.3); cabl=area('cabin',(2,YF+1.5,26.6),(-5,YF+8,22),5,700,(1,.95,.88)); cabl.visible_camera=False; cabl.visible_glossy=False
facel=area('face',(9,YF+3,27),EYE,4,520,(1,.95,.88)); facel.visible_camera=False; facel.visible_glossy=False
# ---------- what the driver can't see ----------
X0_,X1_,YA,YB=-60.,KX,-80.,130.; q=2; w,h=int((X1_-X0_)*q),int((YB-YA)*q); X,Y=np.meshgrid(X0_+(np.arange(w)+.5)/q,YA+(np.arange(h)+.5)/q)
def poly(P):
    a=np.ones_like(X,bool); n=len(P)
    for i in range(n): (x0,y0),(x1,y1)=P[i],P[(i+1)%n]; a&=(x1-x0)*(Y-y0)-(y1-y0)*(X-x0)>=0
    return a
Z=poly([(-10,-55.5),(12,-56),(16,-44),(-12.5,-42)])|poly([(11,-45),(24,-42),(30.5,-6),(24,5),(11,5)])|poly([(-12.5,23),(12.5,23),(13,65),(-12.5,65)])|poly([(-27.5,-30),(-11,-37),(-11,-7),(-25,-9)])
MASK=gaussian_filter(Z.astype(float),5.2)
DIST_=np.minimum(np.maximum(np.maximum(np.abs(X)-11,0),0)+np.maximum(np.maximum(-43-Y,Y-25),0),60)/60.          # how far from the truck: the dark spreads outward
im=bpy.data.images.new('hid',w,h,alpha=False,float_buffer=True); im.colorspace_settings.name='Non-Color'; im.pixels.foreach_set(np.stack([MASK,DIST_,DIST_*0,np.ones_like(MASK)],-1).astype(np.float32).ravel()); im.pack()
hm=mat('hidden',(.004,.020,.022),1.,spec=0.); k=N(hm); t=k.n('ShaderNodeTexImage',{'Vector':k.n('ShaderNodeTexCoord').outputs['Generated']}); t.image=im; t.extension='CLIP'; sp=k.n('ShaderNodeSeparateXYZ',{'Vector':t.outputs[0]}).outputs; FRONT=k.n('ShaderNodeValue')
edge=k.math('MINIMUM',k.math('MAXIMUM',k.math('MULTIPLY',k.math('SUBTRACT',FRONT.outputs[0],sp[1]),7.),0.),1.); k.l(k.math('MULTIPLY',k.math('MULTIPLY',sp[0],edge),.86),k.b.inputs['Alpha']); plane('hidden',X0_,X1_,YA,YB,.12,hm)
def dark_at(x,y,fr):
    i,j=int((x-X0_)*q),int((y-YA)*q)
    return 0. if not(0<=i<w and 0<=j<h) else float(min(1,MASK[j,i]*1.25)*min(1,max(0,(fr-DIST_[j,i])*7)))
# the line of sight in shot 2: light above it, dark below it
SX=12.3; SZ=20.0
def fan(name,P,col,em,far):
    m=mat(name,(0,0,0),1.,emit=em,ecol=col,alpha=0.,spec=0.); o=mesh(name,P,[tuple(range(len(P)))],[m],smooth=False); o.visible_shadow=False; o.visible_diffuse=False; o.visible_glossy=False
    k=N(m); x=k.n('ShaderNodeSeparateXYZ',{'Vector':k.n('ShaderNodeTexCoord').outputs['Object']}).outputs[0]; d=k.n('ShaderNodeValue'); d.name='dial'; k.l(k.math('MULTIPLY',d.outputs[0],k.math('MAXIMUM',0.,k.math('MINIMUM',1.,k.math('DIVIDE',k.math('SUBTRACT',far,x),far-14.)))),k.b.inputs['Alpha']); return m
slope=(EYE.z-SZ)/(SX-EYE.x); FY=EYE.y+.6; xe=SX+SZ/slope
FL=fan('see',[(SX,FY,SZ),(72,FY,SZ-slope*(72-SX)),(72,FY,34),(SX,FY,26.4)],(1,.82,.45),.9,40.); FD=fan('dont',[(SX,FY,SZ),(SX,FY,.2),(72,FY,.2),(72,FY,SZ-slope*(72-SX))],(.004,.020,.022),1.,46.)
# houses across the street, only for the mirror shot: soft, far behind it
def house(x,w,h,c):
    m=bpy.data.materials.get(c) or mat(c,{'hc':(.62,.55,.42),'hs':(.23,.36,.27),'hb':(.42,.17,.09)}[c],.8); o=rbox('hs',w,30,h,.4,m,.2,2); o.location=(x,-215,0)
    for i in range(int(w/15)):
        for j in range(int(h/27)): g=rbox('hw',7.,1.,13.,.3,GL,.1,2); g.location=(x-w/2+9+i*15,-200,13+j*27)
for hx_,hw_,hh_,hc_ in((-190,70,95,'hs'),(-118,68,125,'hc'),(-52,60,88,'hb'),(12,64,140,'hc'),(80,68,104,'hs'),(150,70,130,'hc')): house(hx_,hw_,hh_,hc_)
# ---------- shots ----------
CUTS=[0,5.85,10.15,16.0,18.25]; NS=len(CUTS)-1
def top(d,dy,az=9.,el=61.):
    el,az=math.radians(el),math.radians(az); T=Vector((7,-3+dy,6)); return tuple(T+d*Vector((math.cos(el)*math.sin(az),-math.cos(el)*math.cos(az),math.sin(el)))),tuple(T)
def K(t,p,g,lens,foc,ap,roll=0): return (t,p,g,lens,foc,ap,roll)
CK={0:[K(0,*top(392,19,11),70,(4,-40,10),2.2),K(5.85,*top(378,19,8),70,(4,-40,10),2.2)],
 1:[K(5.85,(37,-150,79),(9.5,-24,27.),53,(10,-36,16),.9),K(10.15,(30,-148,74),(10,-24,27.),56,(10,-36,16),.9)],
 2:[K(10.15,(24.5,14.6,17.2),(16.6,YF+3.6,22.8),104,(15.2,-52,23),.5),K(11.75,(24.5,14.,17.2),(16.6,YF+3.6,22.8),106,(15.2,-52,23),.5),K(13.1,(24.5,-12.6,17.2),(16.8,YF+3.6,23.),58,ML,.62),K(14.2,(24.5,-13.6,17.2),(16.8,YF+3.6,23.),58,ML,.62),K(15.35,(24.5,14,17.2),(16.6,YF+3.6,22.8),108,(15.2,-52,23),.5),K(16.0,(24.5,14.6,17.2),(16.6,YF+3.6,22.8),109,(15.2,-52,23),.5)],
 3:[K(16.0,*top(378,19,8),70,(4,-40,10),2.2),K(18.25,*top(384,19,9),70,(4,-40,10),2.2)]}
KS={n:[spline([k[0] for k in K_],[np.ravel(k[i]) for k in K_]) for i in range(1,7)] for n,K_ in CK.items()}
def state(t):
    n=max(i for i in range(NS) if t>=CUTS[i]); u=t-CUTS[n]; roll=lambda t,a,d: a*(1-e(t,-.9,d))
    HERO.g.location=(22.5+.6*roll(t,1,1.9),-13+44*roll(t,1,1.9),0); REAR.g.location=(0,49+16*roll(t,1,1.4),0); fr=1.15*e(t,-.3,2.5); van=e(t,4.2,5.0)
    HERO.g.rotation_euler=(0,math.radians(3.5)*(e(t,1.2,1.9)-0) if n==0 else math.radians(3.5),math.radians(-3))
    if n==1: fr=0; van=0
    if n==2: fr=0; van=0
    if n==3: HERO.g.location=(22.5+4.*e(u,.0,1.4),-13+46*e(u,.0,1.5),0); fr=1.15; van=0.
    CROSS.g.location=(29-7.2*t if n<3 else 6-7.2*u,-49.8,0); WALK.g.location=((-46+9*t) if n<3 else -38+9*u,-74,0); FAR.g.location=(-35,23+20*roll(t,1,1.1),0)
    FRONT.outputs[0].default_value=fr
    for p in HID: x,y,_=p.g.location; p.dial(dark_at(x,y,fr),van)
    s=e(u,.5,1.5) if n==1 else 0.; s2=e(u,1.7,2.7) if n==1 else 0.
    FL.node_tree.nodes['dial'].outputs[0].default_value=.34*s; FD.node_tree.nodes['dial'].outputs[0].default_value=.62*s2
    CYC.g.rotation_euler=(0,math.radians(1.6*math.sin(t*2.1)),math.radians(2+1.2*math.sin(t*1.3)))
    if n==1: CYC.dial(.75*s2,.25*s2)
    for p in(HERO,REAR,CROSS,WALK): p.g.hide_render=False
    HZ=S.world.node_tree.nodes.get('hazeb')
    if HZ: HZ.inputs[0].default_value=(.215,.315,.245,1) if n==2 else (.26,.275,.255,1)
    facel.data.energy=520 if n==2 else 0; CROSS.pose(7.2*t/.96); WALK.pose(9*t)
    lk=0. if n!=2 else 1.; HEAD.rotation_euler=(math.radians(-4),0,math.radians(8*math.sin(t*1.1)+ (18*e(u,.3,1.) if n==1 else 0)+lk*66)); 
    HERO.g.location.z=WALK.g.location.z=FAR.g.location.z=-500 if n in(1,2) else 0; CYC.g.location.z=-500 if n==2 else 0      # we are the rider now
    return n
def camera_(t,n): p,g,l,f,a,r=[k(t) for k in KS[n]]; view(p,g,float(l[0]),f,float(a[0]),float(r[0]))
MOV=[p.g for p in(HERO,REAR,CROSS,WALK,FAR,CYC)]+[HEAD,CAM]
def frame(f,pct,spp,path_):
    for o in MOV+[cd]: o.animation_data_clear()
    S.frame_set(f); T=f/FPS_; n=max(i for i in range(NS) if T>=CUTS[i]-1e-6)
    for d in(-1,1):
        t=max(CUTS[n],min(CUTS[n+1]-1e-3,T+d*.25/FPS_)); state(t); camera_(t,n)
        for o in MOV: key(o,f+d*.25,'location'); key(o,f+d*.25,'rotation_quaternion' if o.rotation_mode=='QUATERNION' else 'rotation_euler')
    S.frame_set(f); S.render.resolution_percentage=pct; S.cycles.samples=spp; S.render.filepath=path_; q=time.time(); bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-q,1),flush=True)
def haze(c=(.215,.315,.245)):
    "behind the street: quiet sage, for the camera and the mirror's edge only"
    w=S.world.node_tree; o=next(n for n in w.nodes if n.type=='OUTPUT_WORLD'); old=o.inputs[0].links[0].from_socket; b=w.nodes.new('ShaderNodeBackground'); b.name='hazeb'; b.inputs[0].default_value=(*c,1); lp=w.nodes.new('ShaderNodeLightPath'); mx=w.nodes.new('ShaderNodeMixShader'); w.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]); w.links.new(old,mx.inputs[1]); w.links.new(b.outputs[0],mx.inputs[2]); w.links.new(mx.outputs[0],o.inputs[0])
if __name__=='__main__':
    haze()
    for n in('key','kick'):
        if n in bpy.data.objects: bpy.data.objects.remove(bpy.data.objects[n])
    sun.energy=3.6; sun.angle=.05; sun.color=(1,.93,.82); so.rotation_mode='QUATERNION'; so.rotation_quaternion=Vector((-.34,.30,-1.)).to_track_quat('-Z','Y'); bg.inputs[0].default_value=(.80,.90,.95,1); bg.inputs[1].default_value=.62; CAM.data.clip_end=3000
    bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'; S.render.use_motion_blur=True; S.render.motion_blur_shutter=.35; S.cycles.transparent_max_bounces=16
    a=sys.argv[1:]; base=os.environ.get('BL_OUT','/tmp/w')
    if a[0]=='still': fr=[round(float(x)*FPS_) for x in a[1].split(',')]; pct,spp,o=int(a[2]),int(a[3]),f'{base}/still_truck'
    else: p,m=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); fr=range(int(a[1])+p,int(a[2]),m); pct,spp,o=int(os.environ.get('BL_PCT','100')),int(a[3]),f'{base}/fr_truck_blind'
    os.makedirs(o,exist_ok=True)
    for f in fr:
        path_=f'{o}/f{f:04d}.png'
        if a[0]=='still' or not os.path.exists(path_): frame(f,pct,spp,path_)
