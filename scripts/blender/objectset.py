"""Twelve real objects for web reels. Each is one lit picture with a flat screen (or sheet of paper) where the reel puts its live page.
    python3.13 scripts/blender/objectset.py <name|all> <samples> <percent> <out folder> [base|light]
Per object: <name>.png (the picture, 1080x1920), <name>-glow.png (only the light its screen throws, white: tint it in the page),
<name>-lamp.png (only its signal lamps, if it has any) and <name>.json (corners of the screen in 540x960 css px, clockwise from top left).
How to use them in a film: scripts/blender/OBJECTS.md. 1 unit = 98 css px, the picture is 5.5 wide, (0,0) is its middle."""
import sys,os,math,json,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lib,bpy
from lib import *
from bpy_extras.object_utils import world_to_camera_view as wcv
SPP=int(sys.argv[2]);PCT=int(sys.argv[3]);OUT=sys.argv[4].rstrip('/')+'/';PASSES=sys.argv[5] if len(sys.argv)>5 else 'all'
G={}
FONT=os.environ.get('OBJ_FONT','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
# ---------- shapes ----------
def slab(name,w,h,d,r,m,b=.05,x=0,y=0,z=0,rot=None):      # a rounded box facing the camera; z is its middle
    o=lib.rbox(name,w,h,d,min(r,w/2-.001,h/2-.001),m,b,14,-d/2);o.location=(x,y,z)
    if rot:o.rotation_euler=[math.radians(a) for a in rot]
    return o
def cyl(name,p,q,r,m,b=.03,n=96):
    p,q=Vector(p),Vector(q);bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=(q-p).length,location=(p+q)/2,vertices=n);o=bpy.context.object;o.name=name
    o.rotation_mode='QUATERNION';o.rotation_quaternion=(q-p).to_track_quat('Z','Y');o.data.materials.append(m)
    if b:bev(o,b)
    smooth_(o,40);return o
def turned(name,prof,m,x=0,y=0,z=0): o=lathe(name,prof,seg=160,m=m);o.location=(x,y,z);return o
def table(m,y,front=11,back=-6): 
    o=lib.rbox('table',30,front-back,.6,.05,m,.05);o.rotation_euler=(math.radians(-90),0,0);o.location=(0,y-.6,(front+back)/2);return o
def grid(name,w,h,nx,ny,fn,m):
    v=[(x,y,fn(x,y)) for y in np.linspace(-h/2,h/2,ny) for x in np.linspace(-w/2,w/2,nx)]
    f=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]
    return mesh(name,v,f,[m],sharp=180)
# ---------- surfaces ----------
def grain(m,sc,st,d,det=2.):
    n=N(m);t=n.n('ShaderNodeTexNoise',{'Scale':sc,'Detail':det});n.bump(t.outputs[0],st,d);return m
def paint(name,c,rough=.34,coat=.35): return grain(mat(name,c,rough,0,coat=coat,coat_r=.18),190,.05,.004)
def soft(name,c,rough=.5): return grain(mat(name,c,rough,0),240,.07,.004)
def brushed(name,c,rough=.3,vert=False):
    m=mat(name,c,rough,1.);n=N(m);tc=n.n('ShaderNodeTexCoord').outputs['Object'];mp=n.n('ShaderNodeMapping',{'Vector':tc,'Scale':(90,1.5,90) if vert else (1.5,90,90)}).outputs[0]
    t=n.n('ShaderNodeTexNoise',{'Vector':mp,'Scale':2.,'Detail':4.});n.bump(t.outputs[0],.07,.006)
    n.l(n.math('ADD',n.math('MULTIPLY',t.outputs[0],.16),rough-.08),n.b.inputs['Roughness']);return m
def plaster(name,c,k=.20):
    m=mat(name,c,.85);n=N(m);tc=n.n('ShaderNodeTexCoord').outputs['Object']
    a=n.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':1.1,'Detail':8.,'Roughness':.6});b=n.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':20.,'Detail':4.})
    n.l(n.ramp(a.outputs[0],[(.3,tuple(v*(1-k) for v in c)),(.7,tuple(v*(1+k) for v in c))]),n.b.inputs['Base Color'])
    n.bump(n.math('ADD',a.outputs[0],n.math('MULTIPLY',b.outputs[0],.14)),.5,.09);return m
def wood(name,dark,light,rough=.38,scale=(.17,1.,1.1)):
    m=mat(name,light,rough,coat=.2,coat_r=.25);n=N(m);tc=n.n('ShaderNodeTexCoord').outputs['Object'];mp=n.n('ShaderNodeMapping',{'Vector':tc,'Scale':scale}).outputs[0]
    a=n.n('ShaderNodeTexNoise',{'Vector':mp,'Scale':3.2,'Detail':9.,'Roughness':.62,'Distortion':1.1});mid=tuple((p+q)/2 for p,q in zip(dark,light))
    n.l(n.ramp(a.outputs[0],[(.34,dark),(.47,mid),(.54,tuple(v*.8 for v in mid)),(.66,light)]),n.b.inputs['Base Color']);n.bump(a.outputs[0],.16,.03);return m
def marble(name,base,vein):
    m=mat(name,base,.34,coat=.2,coat_r=.3);n=N(m);tc=n.n('ShaderNodeTexCoord').outputs['Object']
    w=n.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':.55,'Detail':7.,'Roughness':.62,'Distortion':1.6});v=n.math('ABSOLUTE',n.math('SUBTRACT',w.outputs[0],.5))
    c=n.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':1.6,'Detail':8.});q=n.math('ADD',v,n.math('MULTIPLY',c.outputs[0],.05))
    n.l(n.ramp(q,[(.022,vein),(.040,tuple(b*1.5 for b in base)),(.11,base),(.2,tuple(b*.72 for b in base))]),n.b.inputs['Base Color']);return m
glassm=lambda:mat('glass',(.004,.004,.006),.07,0,coat=1.,coat_r=.03)
def lampm(name,c,off=.25):
    m=mat(name,tuple(v*off for v in c),.35,0,coat=.6,coat_r=.1);G.setdefault('lamps',[]).append((m,c));return m
# ---------- light, camera ----------
def sky(c,k): b=s.world.node_tree.nodes['Background'];b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=k
def L(name,loc,to,sx,sy,e,col,mirror=True): o=area(name,loc,to,sx,e,col,sy);o.visible_glossy=mirror;o.visible_camera=False;return o
def cam(tilt,pan=0,D=17.,blur=.12,focus=0):
    c=bpy.data.cameras.new('c');o=link(bpy.data.objects.new('c',c));s.camera=o;a,p=math.radians(tilt),math.radians(pan)
    pos=D*Vector((math.sin(p)*math.cos(a),math.sin(a),math.cos(p)*math.cos(a)));o.rotation_mode='QUATERNION';aim(o,pos,Vector((0,0,0)),0,(0,1,0))
    c.sensor_fit='HORIZONTAL';c.sensor_width=36;c.lens=36*D/5.5;c.dof.use_dof=True;c.dof.focus_distance=D-focus;c.dof.aperture_fstop=c.lens/1000/(2*blur)
NIGHT=(.05,.07,.12)                                                     # the faint blue of the bike film's ground
def ground(T=None,z=-4.6,k=1.):                                         # near black behind and below, so the lit part is the brightest thing
    slab('wall',40,40,1,.1,plaster('ink',(.0105*k,.0120*k,.0170*k),.30),0,z=z)
    if T is not None:
        m=mat('slate',(.012,.013,.017),.34,coat=.25,coat_r=.3);n=N(m);t=n.n('ShaderNodeTexNoise',{'Scale':3.,'Detail':6.});n.bump(t.outputs[0],.10,.02);table(m,T)
def night(k=1.,z=-5.):                                                  # the shared light: a soft warm key top left, a dim top, a cool edge right
    sky(NIGHT,.42);L('key',(-7,8,6),(0,0,0),2.2,2.2,2300*k,(1,.88,.74));L('top',(0,8,3),(0,1.4,-.5),7,1.2,620*k,(.80,.88,1));L('edge',(7,1,-1.5),(2.2,-.4,-.4),1.2,8,1100*k,(.50,.68,1))
    L('card',(2.6,5.4,11),(.5,.3,0),1.0,3.2,30,(.70,.82,1));L('wall',(5,8,z+4),(1.5,1.5,z),5,4,230,(.60,.76,1),False)
def shade(o): o.visible_camera=False;o.visible_glossy=False;return o     # only its shadow is seen
def window(sun,at,w=2.6,h=4.4,nx=2,ny=3,f=.42,turn=0):                 # the shadow of a window's bars, falling on `at`
    k=mat('bars',(0,0,0),1.);sun,at=Vector(sun),Vector(at);c=at+(sun-at)*f;q=(sun-at).to_track_quat('Z','Y')
    def bar(x,y,a,b):
        o=shade(slab('bar',a,b,.02,.001,k,0));o.rotation_mode='QUATERNION';o.rotation_quaternion=q;o.location=c+q@Vector((x,y,0))
    for i in range(1,nx): bar(-w/2+w*i/nx,0,.09,h)
    for j in range(1,ny): bar(0,-h/2+h*j/ny,w,.09)
    for x in(-1,1): bar(x*(w/2+3),0,6,h+12)
    for y in(-1,1): bar(0,y*(h/2+3),w,6)
def leaves(sun,at,stems,f=.2,seed=5,size=(.75,1.1)):
    leaf=mat('leaf',(.02,.03,.02),.9);R=random.Random(seed);off=(Vector(sun)-Vector(at))*f
    for (x0,y0,x1,y1,n_) in stems:
        shade(cyl('stem',Vector((x0,y0,0))+off,Vector((x1,y1,0))+off,.022,leaf,0,8))
        for i in range(n_):
            t=i/(n_-1);p=Vector((x0+(x1-x0)*t,y0+(y1-y0)*t,0))+off;k=R.uniform(*size);K=14
            v=[(x/K*k,.21*k*math.sin(math.pi*(x/K)**.8),0) for x in range(K+1)]+[(x/K*k,-.21*k*math.sin(math.pi*(x/K)**.8),0) for x in range(K-1,0,-1)]
            o=shade(mesh('leaf',v,[tuple(range(len(v)))],[leaf],smooth=False));o.location=p;o.rotation_euler=(R.uniform(-.5,.5),R.uniform(-.5,.5),math.atan2(y1-y0,x1-x0)+(1 if i%2 else -1)*.85)
def face(o,w,h,z):                                                       # the flat area for the live page, on the front of o
    bpy.context.view_layer.update();G['screen']=o;G['quad']=[o.matrix_world@Vector(p) for p in((-w/2,h/2,z),(w/2,h/2,z),(w/2,-h/2,z),(-w/2,-h/2,z))]
def parts(o,*kids):                                                      # hang kids on o so they tilt together
    for k in kids:k.parent=o
    return o

# ---------- the objects ----------
def ticket():      # station ticket machine: choosing one of several cards, plans, sizes, seats

    ground(z=-2.9)
    y=paint('yellow',(.075,.046,.012),.34,.4);ink=soft('ink',(.014,.016,.020),.45);st=brushed('steel',(.13,.135,.145),.3);g=glassm();cream=paint('cream',(.34,.29,.21),.5,.1)
    slab('body',4.95,12,2.2,.42,y,.13,0,-3.82,-1.1);slab('panel',4.5,3.62,.10,.26,ink,.03,0,.24,.02)
    G0=slab('scr',4.22,3.34,.08,.16,g,.012,0,.24,.06);face(G0,4.18,3.30,.041)
    slab('shelf',4.5,2.0,.10,.2,ink,.03,0,-2.86,.02)
    slab('plate1',1.7,1.36,.10,.12,st,.03,-1.2,-2.84,.07);slab('slot',1.16,.10,.08,.04,ink,.01,-1.2,-2.62,.13);cyl('ring',(-1.2,-3.08,.1),(-1.2,-3.08,.18),.2,ink,.02);green=lampm('ok',(.25,1.,.45));slab('l1',.9,.055,.05,.02,green,.01,-1.2,-2.36,.13)
    slab('tray',2.2,1.36,.10,.12,st,.03,1.0,-2.84,.07);slab('hole',1.9,.86,.08,.1,mat('dark',(.01,.012,.014),.6),.02,1.0,-2.86,.10)
    slab('tk',1.35,.62,.02,.05,cream,.004,1.0,-2.95,.22,(-24,0,3));slab('tkl',1.35,.13,.021,.01,y,.002,1.0,-2.80,.292,(-24,0,3))
    night()
    cam(5,-5,blur=.13,focus=0)

def kitchen():     # a small kitchen display: glass cards over photos, players, recipes, loading pictures
    T=-1.62
    ground(T,-3.2)
    case=soft('case',(.052,.050,.050),.42);bez=mat('bez',(.012,.012,.013),.3,coat=.4);g=glassm()
    fab=mat('fabric',(.055,.050,.048),.9,sheen=.3);n=N(fab);v=n.n('ShaderNodeTexVoronoi',{'Scale':26.});n.bump(v.outputs[0],.7,.02)
    slab('foot',3.0,1.0,1.5,.42,fab,.16,0,T+.42,-.95)
    h=slab('case',4.95,3.22,.26,.34,case,.09,0,.34,-.08,(-5,0,0));b=slab('bez',4.72,2.99,.06,.24,bez,.02,0,0,.13);scr=slab('scr',4.50,2.77,.05,.14,g,.01,0,0,.145);parts(h,b,scr);face(scr,4.46,2.73,.026)
    cup=paint('cup',(.018,.050,.058),.28,.5);turned('cup',[(.0,.05),(.40,.05),(.44,0),(.50,.05),(.60,.95),(.56,.97),(.52,.92),(.44,.12),(0,.10)],cup).matrix_world=Matrix.Translation((2.35,T,3.1))@Matrix.Rotation(math.radians(-90),4,'X');bpy.data.objects['cup'].visible_glossy=False
    night()
    cam(8,4,blur=.13)

def phone():       # a phone on a stand: anything that only happens on a phone (browser bar, keyboard, thumb)
    T=-4.0
    ground(T,-2.4)
    al=brushed('alu',(.20,.205,.22),.28,True);bk=mat('bk',(.010,.010,.012),.3,coat=.5);g=glassm();w=wood('oak',(.028,.014,.008),(.085,.045,.022))
    f=slab('frame',3.24,6.05,.32,.50,al,.07,0,-.84,0,(-7,0,0));b=slab('bz',3.13,5.94,.05,.455,bk,.015,0,0,.155);scr=slab('scr',2.95,5.62,.04,.37,g,.008,0,.05,.166);parts(f,b,scr);face(scr,2.93,5.60,.021)
    parts(f,slab('k1',.07,.7,.12,.03,al,.02,1.64,1.2,0),slab('k2',.07,.4,.12,.03,al,.02,1.64,.4,0))
    slab('stand',4.0,.30,2.2,.13,w,.06,0,T+.15,-.05);slab('back',1.7,3.4,.2,.2,w,.06,0,-1.8,-.62,(-7,0,0))
    night()
    cam(6,5,blur=.12)

def typewriter():  # a sheet of paper in a typewriter: typing effects, text, cursors, line breaks
    T=-4.3
    ground(T)
    mint=paint('mint',(.020,.056,.046),.32,.45);dk=soft('dk',(.020,.022,.022),.45);rub=soft('rub',(.024,.024,.026),.6);chrome=mat('chrome',(.26,.26,.27),.2,1.);cream=mat('key',(.17,.15,.115),.35,coat=.5,coat_r=.1)
    pap=mat('paper',(.33,.285,.205),.8);n=N(pap);t=n.n('ShaderNodeTexNoise',{'Scale':34.,'Detail':5.});n.bump(t.outputs[0],.12,.02)
    # paper: flat where the page goes, bending back over the roller
    sh=grid('paper',4.30,3.5,40,60,lambda x,y:-.0-.10*max(0,(y-1.35))**2,pap);sh.location=(0,.45,-.35);sh.data.shade_smooth();q=slab('flat',.01,.01,.001,.001,pap,0,0,.62,-.35);face(q,4.06,2.9,.012);G['screen']=sh
    cyl('platen',(-2.62,-1.22,-.62),(2.62,-1.22,-.62),.36,rub,.03)
    for x in(-1,1):
        cyl('kn%d'%x,(x*2.62,-1.22,-.62),(x*2.90,-1.22,-.62),.34,dk,.05);cyl('cap%d'%x,(x*2.60,-1.22,-.62),(x*2.64,-1.22,-.62),.38,chrome,.01)
    cyl('bail',(-2.3,-.88,-.20),(2.3,-.88,-.20),.045,chrome,.01)
    for x in(-1.25,1.25): cyl('rl%f'%x,(x-.16,-.88,-.20),(x+.16,-.88,-.20),.10,rub,.03)
    slab('guide',.62,.5,.06,.08,chrome,.02,0,-1.32,-.18)
    slab('deck',5.2,1.25,2.2,.40,mint,.16,0,-2.02,-.55);slab('ribbon',2.6,.42,.3,.18,dk,.05,0,-1.52,.48);slab('trim',4.4,.05,.05,.02,chrome,.01,0,-2.30,.56)
    slab('base',5.25,2.3,3.2,.5,mint,.2,0,-3.62,.1);slab('well',4.75,2.1,.2,.34,dk,.06,0,-3.62,1.70)
    for r in range(4):
        n_=(10,10,9,8)[r]
        for i in range(n_):
            x=(i-(n_-1)/2)*.44+(.06 if r%2 else -.06);yy=-2.86-r*.44;z=1.92+r*.16
            cyl('st',(x,yy-.05,1.7),(x,yy,z),.05,chrome,0,16);turned('kr',[(.135,0),(.175,0),(.175,.06),(.160,.075),(.135,.075)],chrome,x,yy,z);cyl('kc',(x,yy,z),(x,yy,z+.055),.138,cream,.012,48)
    night(.8)
    cam(9,0,blur=.13,focus=.1)

def cardreader():  # a card reader on a cafe counter: waiting, progress, "paid", errors

    ground(z=-.5)
    body=soft('ivory',(.046,.047,.052),.40);dk=mat('dk',(.018,.020,.022),.35,coat=.35,coat_r=.2);key=soft('key',(.105,.100,.095),.42);g=glassm();cd=paint('card',(.16,.035,.020),.3,.5);chip=brushed('chip',(.75,.52,.22),.3)
    o=slab('body',4.42,8.1,.95,.62,body,.20,0,-1.92,.47)
    slab('head',4.04,3.86,.10,.42,dk,.035,0,.12,.94);scr=slab('scr',3.76,2.96,.05,.16,g,.01,0,-.16,.985);face(scr,3.72,2.92,.026)
    la=lampm('leds',(.25,1.,.45),.16)
    for i in range(4): slab('led%d'%i,.42,.085,.04,.04,la,.012,(i-1.5)*.62,1.72,.99)
    cols={(0,3):(.20,.024,.018),(1,3):(.26,.125,.015),(2,3):(.016,.105,.048)}
    for r in range(4):
        for c in range(3):
            m=soft('k%d%d'%(r,c),cols[(c,r)],.4) if (c,r) in cols else key
            slab('key',1.06,.56,.24,.17,m,.07,(c-1)*1.24,-2.36-r*.74,.99)
    slab('cardb',2.9,2.6,.04,.16,cd,.01,0,-6.0,.5)
    # its long soft shadow and one ring left by a cup
    night()
    cam(-6,-7,blur=.10,focus=.9)

def till():        # a shop till: lists, sorting, totals, prices
    T=-4.0
    ground(T,-3.6)
    red=paint('coral',(.105,.018,.011),.30,.5);dk=mat('dk',(.016,.016,.018),.35,coat=.3);chrome=mat('chrome',(.26,.255,.25),.2,1.);g=glassm();cream=paint('cream',(.16,.14,.105),.35,.4);ochre=paint('ochre',(.30,.145,.022),.35,.4)
    slab('neck',2.0,1.4,.9,.2,red,.1,0,-1.4,-.9)
    h=slab('head',5.02,3.36,.85,.55,red,.17,0,.36,-.42,(-5,0,0));r_=slab('rim',4.60,2.94,.10,.32,chrome,.035,0,0,.42);scr=slab('scr',4.42,2.76,.08,.24,g,.012,0,0,.46);parts(h,r_,scr);face(scr,4.38,2.72,.041)
    slab('desk',5.1,1.7,2.6,.42,red,.17,0,-2.52,-.1,(-22,0,0));k=slab('pad',4.5,1.40,.10,.2,dk,.03,0,-2.47,1.24,(-22,0,0))
    ks=[]
    for r in range(3):
        for c in range(7):
            m=ochre if c==6 else cream;ks.append(slab('key',.50,.33,.22,.09,m,.05,(c-3)*.62,(1-r)*.43,.13))
    parts(k,*ks);slab('drawer',5.15,1.15,3.0,.16,red,.08,0,-3.72,-.1);slab('pull',1.5,.16,.14,.07,chrome,.04,0,-3.6,1.46);cyl('lock',(1.9,-3.6,1.35),(1.9,-3.6,1.46),.13,chrome,.02)
    night()
    cam(8,-6,blur=.13)

def laptop():      # a laptop on a desk: anything that needs a wide page, a mouse or a scrollbar
    T=-1.46
    ground(T)
    al=grain(mat('alu',(.13,.135,.15),.34,1.),300,.04,.003);dk=mat('dk',(.012,.012,.013),.35,coat=.3);keym=soft('keys',(.030,.031,.034),.5);g=glassm();pad=grain(mat('pad',(.10,.105,.118),.28,1.),300,.03,.003)
    h=slab('lid',5.14,3.42,.10,.20,al,.035,0,.36,-1.70,(-9,0,0));b=slab('bz',5.06,3.34,.03,.17,dk,.008,0,0,.05);scr=slab('scr',4.86,3.05,.03,.07,g,.006,0,.05,.056);parts(h,b,scr);face(scr,4.84,3.03,.016)
    # the deck, seen flat from above: x across, y towards the viewer
    d=lib.rbox('deck',5.14,3.5,.16,.22,al,.04,14);d.rotation_euler=(math.radians(-90),0,0);d.location=(0,T,.18)
    K=lambda w,h,r,m,x,z,y0,t:(lambda o:(setattr(o,'rotation_euler',(math.radians(-90),0,0)),setattr(o,'location',(x,T+y0,z))))(lib.rbox('k',w,h,t,r,m,.012,6))
    K(4.62,1.62,.08,dk,0,-.60,.155,.01)
    for r in range(5):
        n_=(14,14,13,12,9)[r];w=4.5/n_
        for i in range(n_): K(w-.055,.262,.045,keym,(i-(n_-1)/2)*w,-1.24+r*.315,.165,.03)
    K(1.75,1.12,.08,pad,0,1.12,.157,.006);cyl('hinge',(-2.1,T+.16,-1.56),(2.1,T+.16,-1.56),.075,dk,.01)
    mug=paint('mug',(.030,.105,.125),.25,.6)
    night()
    cam(13,-4,blur=.13,focus=-1.6)

def lift():        # a lift panel: counting numbers, pressed buttons, states that light up

    ground(z=-.5)
    br=brushed('brass',(.125,.080,.034),.32,True);dk=mat('dk',(.014,.012,.012),.35,coat=.3);g=glassm();ch=mat('polish',(.38,.25,.11),.2,1.);cap=soft('cap',(.13,.112,.088),.4)
    st=brushed('door',(.07,.068,.070),.34,True);slab('door',3.2,40,.3,.03,st,.03,4.22,0,.02);slab('jamb',.14,40,.5,.03,ch,.03,2.52,0,.05)
    slab('plate',4.45,9.2,.20,.30,br,.05,0,-2.42,.10);slab('rim',3.98,2.94,.10,.26,ch,.035,0,.42,.20);scr=slab('scr',3.80,2.76,.08,.18,g,.012,0,.42,.235);face(scr,3.76,2.72,.041)
    for x in(-1.95,1.95): turned('screw',[(0,0),(.10,0),(.10,.02),(.07,.05),(0,.055)],ch,x,1.95,.2)
    amber=lampm('halo',(1.,.55,.16),.30);F=bpy.data.fonts.load(FONT);ink=mat('ink',(.62,.54,.42),.5)
    for i,q in enumerate(('5','4','3','2','1','G')):
        x=(-.86,.86)[i%2];y=-2.0-(i//2)*1.30;on=i==1
        turned('r',[(.50,0),(.60,0),(.60,.10),(.57,.13),(.52,.13),(.50,.10)],ch,x,y,.2);turned('h',[(.44,0),(.50,0),(.50,.10),(.44,.10)],amber if on else dk,x,y,.2);turned('b',[(0,0),(.44,0),(.44,.13),(.40,.165),(0,.175)],cap,x,y,.2)
        c=bpy.data.curves.new('n','FONT');c.body=q;c.font=F;c.size=.46;c.align_x='CENTER';c.align_y='CENTER';c.extrude=.004;c.materials.append(ink);link(bpy.data.objects.new('n',c)).location=(x,y,.378)
    night()
    cam(-4,7,blur=.10,focus=.2)

def meter():       # a parking meter in the street: clocks that count down, warnings, time limits
    sky(NIGHT,.42);ground(z=-9,k=1.2)
    grey=paint('enamel',(.034,.040,.054),.36,.35);steel=brushed('steel',(.17,.18,.20),.28,True);dk=mat('dk',(.016,.018,.02),.4);g=glassm();org=paint('org',(.42,.15,.022),.32,.5)
    # head: a wide body with a domed top
    p=[(-2.42,-1.95),(2.42,-1.95),(2.50,-1.6),(2.50,.75)]+[(2.5*math.cos(a),.75+1.42*math.sin(a)) for a in np.linspace(.0,math.pi,60)[1:-1]]+[(-2.50,.75),(-2.50,-1.6)]
    def plate(name,k,ky,d,z,m,b,dy=0):
        v=[(x*k,y*ky+dy,-d/2) for x,y in p]+[(x*k,y*ky+dy,d/2) for x,y in p];q=len(p);o=mesh(name,v,[tuple(reversed(range(q))),tuple(range(q,2*q))]+[(i,(i+1)%q,q+(i+1)%q,q+i) for i in range(q)],[m],sharp=30);bev(o,b,6,50);o.location=(0,0,z);return o
    plate('head',1,1,1.7,-.75,grey,.18);plate('bezel',.90,.90,.10,.12,steel,.04,.0)
    scr=slab('scr',4.10,2.42,.08,.22,g,.012,0,-.02,.17);face(scr,4.06,2.38,.041)
    la=lampm('dome',(1.,.30,.16),.35);slab('lamp',1.5,.20,.10,.10,la,.04,0,1.52,.17)
    slab('low',4.1,.42,.10,.12,dk,.03,0,-1.48,.15);slab('slot',.9,.09,.06,.04,steel,.01,-1.1,-1.48,.21);cyl('b1',(.6,-1.48,.18),(.6,-1.48,.30),.14,org,.03);cyl('b2',(1.2,-1.48,.18),(1.2,-1.48,.30),.14,steel,.03)
    slab('collar',1.9,.5,1.3,.2,steel,.06,0,-2.12,-.75);cyl('post',(0,-2.2,-.75),(0,-14,-.75),.62,grey,.02)
    L('key',(-7,8,6),(0,0,0),2.2,2.2,3000,(1,.88,.74));L('top',(0,8,3),(0,1.4,-.5),7,1.2,760,(.80,.88,1));L('edge',(7,1,-2.5),(2.2,-.4,-.6),1.2,8,1500,(.50,.68,1));L('card',(2.6,5.4,11),(.5,.3,0),1.0,3.2,34,(.70,.82,1));L('wall',(5,8,-2),(1.5,1,-9),5,5,900,(.60,.76,1),False)
    cam(3,5,blur=.3,focus=-.1)

def ereader():     # a reading tablet on a bed: long text, fonts that load late, pages that jump while reading

    m=mat('linen',(.0125,.0130,.0190),.9,sheen=.12);n=N(m);tc=n.n('ShaderNodeTexCoord').outputs['Object']
    a=n.n('ShaderNodeTexWave',{'Vector':tc,'Scale':16.,'Distortion':.6,'Detail':1.});b=n.n('ShaderNodeTexWave',{'Vector':tc,'Scale':16.,'Distortion':.6,'Detail':1.});b.bands_direction='Y';n.bump(n.math('ADD',a.outputs[0],b.outputs[0]),.30,.02)
    def fold(x,y):
        q=x*.72+y*.55;e=math.hypot(max(0,abs(x)-1.9),max(0,abs(y+.6)-3.0));k=min(1,e/1.1);k=k*k*(3-2*k)
        return -.02+k*(.30*math.sin(q*1.55+.7*math.sin(y*.62+1))+.13*math.sin(q*3.3+x*.9)+.10*math.sin(y*1.9-x*.7))-(.05*(1-k))
    grid('cloth',14,18,240,300,fold,m)
    case=soft('case',(.030,.034,.044),.45);pg=mat('page',(.29,.258,.197),.62);n=N(pg);t=n.n('ShaderNodeTexNoise',{'Scale':300.,'Detail':2.});n.bump(t.outputs[0],.03,.003)
    h=slab('case',4.26,6.05,.26,.34,case,.09,0,-.80,.16,(0,0,-2.5));e=slab('in',3.80,5.0,.03,.09,mat('gap',(.01,.01,.012),.6),.004,0,.30,.122);scr=slab('scr',3.76,4.96,.02,.08,pg,.004,0,.30,.134);parts(h,e,scr);face(scr,3.72,4.92,.011)
    night(.75,-.5)
    cam(-3,0,blur=.10,focus=.3)


def glass():       # a sheet of glass in a stand; the page draws what is behind it, the glass itself and its words (see OBJECTS.md)
    sky(NIGHT,.40);T=-1.75;ground(T)
    br=brushed('brass',(.42,.27,.12),.30,True);slab('foot',3.5,.34,1.0,.12,br,.05,0,T+.17,.02)
    for x in(-1.25,1.25): slab('grip',.42,.36,.42,.08,br,.04,x,T+.46,.02);cyl('nut',(x,T+.47,.22),(x,T+.47,.33),.11,br,.02)
    q=slab('sheet',4.72,3.02,.16,.30,mat('clear',(1,1,1),.05,0,trans=1.,ior=1.45),.035,0,.06,0);face(q,4.72,3.02,.08);q.hide_render=True
    L('key',(-7,8,6),(0,-1,0),2,2,1500,(1,.86,.68));L('edge',(7,4,-1),(0,-1.6,0),1,6,700,(.55,.70,1));L('wall',(4,8,2),(1.6,2.4,-4.6),5,3,700,(.62,.76,1),False)
    cam(7,-4,blur=.12)
def glass_extra():
    q=bpy.data.objects['sheet'];keep=[q]
    # 1: only the shine on the glass: its lit edges and one soft reflection, on black, to add with mix-blend-mode: screen
    for o in bpy.data.objects:
        if o.type=='MESH':o.hide_render=o not in keep
        if o.type=='LIGHT':o.hide_render=True
    q.hide_render=False;m=mat('shine',(0,0,0),.10,0,coat=1.,coat_r=.02);n=N(m);nr=n.n('ShaderNodeNewGeometry').outputs['Normal'];xyz=n.n('ShaderNodeSeparateXYZ',{0:nr})
    lit=n.math('ADD',.16,n.math('MAXIMUM',n.math('ADD',n.math('MULTIPLY',xyz.outputs[0],-.45),n.math('MULTIPLY',xyz.outputs[1],.75)),0.));n.l(n.math('MULTIPLY',n.math('MINIMUM',n.math('MAXIMUM',n.math('MULTIPLY',n.math('SUBTRACT',.985,xyz.outputs[2]),2.2),0.),1.),lit),n.b.inputs['Emission Strength']);n.b.inputs['Emission Color'].default_value=(1,.93,.86,1)
    q.data.materials[0]=m;q.modifiers[0].width=.07;q.modifiers[0].segments=8;sky((0,0,0),0)
    L('a',(-3.6,6.2,9),(-.3,.3,0),3.4,.7,60,(1,.93,.84));L('b',(-6,8,2),(0,0,0),3,3,900,(1,.86,.70));L('c',(7,1,1.5),(0,0,0),1,6,500,(.70,.76,1));L('d',(0,-6,3),(0,-1,0),6,1,240,(1,.80,.62))
    s.view_settings.view_transform='Standard';s.view_settings.look='None';shot('glass-shine.png')
    # 2: a bright balloon on its own, clear background, to drift behind the glass
    q.hide_render=True;sky((.62,.50,.80),.5);s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
    y=mat('latex',(.95,.62,.12),.22,0,coat=.8,coat_r=.06,sss=.35);y.node_tree.nodes['Principled BSDF'].inputs['Subsurface Radius'].default_value=(1.,.55,.15)
    pr=[(0,-1.62)]+[(1.36*math.sin(a)*(1-.10*math.cos(a)),-1.52*math.cos(a)+.05) for a in np.linspace(.10,math.pi,70)[:-1]]+[(0,1.57)]
    b=lathe('balloon',[(r_,z) for r_,z in pr],seg=200,m=y,sharp=180);k=lathe('knot',[(0,-1.50),(.07,-1.50),(.16,-1.70),(.13,-1.72),(0,-1.66)],seg=48,m=y)
    for o in(b,k):o.rotation_euler=(math.radians(-90),0,math.radians(6))
    st=mat('string',(.72,.66,.56),.7);tube('string',[(.20+.10*math.sin(i*.35),-1.68-i*.16,0) for i in range(5)],.014,st)
    L('e',(-6,7,8),(0,0,0),2,2,1500,(1,.86,.66));L('f',(6,2,7),(0,0,0),5,6,320,(.8,.76,1));L('g',(3,4,-6),(0,0,0),4,4,500,(1,.70,.40));shot('glass-balloon.png');s.render.film_transparent=False;s.render.image_settings.color_mode='RGB'

def popped(R,m):   # five kinds of popped corn, joined from soft lumps
    K=[]
    for k in range(5):
        import bmesh;bm=bmesh.new()
        for i in range(7):
            a=i*2.4+R.random();rr=.0 if i==0 else .52;c=Vector((rr*math.cos(a),rr*math.sin(a),R.uniform(-.25,.45)));u=R.uniform(.42,.62)
            g=bmesh.ops.create_icosphere(bm,subdivisions=3,radius=u);
            for v in g['verts']:
                d=v.co.normalized();v.co=v.co*(1+.16*math.sin(d.x*5+i)*math.sin(d.y*6+k)*math.sin(d.z*5))+c
        me=bpy.data.meshes.new('pop%d'%k);bm.to_mesh(me);bm.free();me.materials.append(m);me.shade_smooth();K.append(me)
    return K
def tub(R,K,x,y,z,h,r0,r1,m,n,k):   # a striped paper tub, heaped
    o=lathe('tub',[(0,0),(r0,0),(r1,h),(r1+.045,h+.01),(r1+.045,h+.06),(r1-.03,h+.05),(r0-.03,.05),(0,.05)],seg=192,m=m,sharp=40);o.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(-90),4,'X')
    O=[o]
    for i in range(n):
        f=(i+.5)/n;q=math.sqrt(f)*(r1+.02);a=i*2.39996+R.random()*.4;up=(1-(q/(r1+.05))**2)*r1*.62+R.uniform(-.05,.05)
        for lay in range(2):
            c=link(bpy.data.objects.new('c',K[R.randrange(5)]));c.location=(x+q*math.cos(a+lay),y+h-.02+up-lay*.16,z+q*math.sin(a+lay));e=k*R.uniform(.82,1.15);c.scale=(e,e,e);c.rotation_euler=[R.uniform(0,6.28) for _ in range(3)];O.append(c)
    return O
def popcorn():     # a cinema snack counter: sizes, plans, add to order. Its three tubs also come as single pictures for the cards
    sky(NIGHT,.40);T=-3.45;R=random.Random(2);ground(T,-3.9)
    cr=paint('case',(.050,.020,.022),.34,.45);dk=mat('dk',(.018,.012,.012),.35,coat=.3);g=glassm();br=brushed('brass',(.32,.20,.085),.28);bulb=lampm('bulbs',(1.,.72,.34),.62)
    slab('leg',1.6,2.4,.8,.2,cr,.08,0,-2.2,-1.35);h=slab('case',5.12,3.94,.62,.50,cr,.13,0,.33,-.62);rim=slab('rim',4.56,3.40,.08,.24,br,.03,0,.33,-.29);scr=slab('scr',4.42,3.26,.06,.18,g,.012,0,.33,-.262);face(scr,4.38,3.22,.031)
    X,Y=4.84,3.67;P=[]
    nx,ny=13,10
    P+=[(-X/2+.22+(X-.44)*i/(nx-1),j*Y/2) for i in range(nx) for j in(-1,1)]+[(j*X/2,-Y/2+.28+(Y-.56)*i/(ny-1)) for i in range(ny) for j in(-1,1)]
    for x,y in P:
        turned('sock',[(0,0),(.085,0),(.085,.03),(0,.03)],br,x,y+.33,-.31);turned('bulb',[(0,.0),(.055,.0),(.062,.05),(.045,.095),(0,.11)],bulb,x,y+.33,-.29)
    st=mat('stripes',(.5,.1,.05),.55,coat=.15);n=N(st);tc=n.n('ShaderNodeTexCoord').outputs['Object'];sp=n.n('ShaderNodeSeparateXYZ',{0:tc});an=n.math('MULTIPLY',n.math('ARCTAN2',sp.outputs[1],sp.outputs[0]),18/math.tau);fr=n.math('FRACT',n.math('ADD',an,40.))
    q=n.ramp(fr,[(.49,(.30,.020,.018)),(.50,(.34,.30,.24))]);n.l(q,n.b.inputs['Base Color'])
    pc=mat('corn',(.66,.52,.27),.62,sss=.25);n=N(pc);ns=n.n('ShaderNodeTexNoise',{'Vector':n.n('ShaderNodeTexCoord').outputs['Object'],'Scale':1.6,'Detail':3.});n.l(n.ramp(ns.outputs[0],[(.36,(.40,.20,.040)),(.50,(.48,.35,.15)),(.62,(.50,.41,.25))]),n.b.inputs['Base Color']);K=popped(R,pc)
    G['tubs']=[]
    for i,(x,h_,r0,r1) in enumerate(((-1.72,.92,.42,.56),(-.22,1.14,.49,.67),(1.50,1.38,.57,.78))): G['tubs'].append((x,h_,r1,tub(R,K,x,T,1.1,h_,r0,r1,st,int(46*r1/.6),.155)))
    for x,z in((-2.45,2.9),(.72,2.6),(-.9,3.2),(2.4,3.3),(-1.0,2.3)): c=link(bpy.data.objects.new('c',K[R.randrange(5)]));c.location=(x,T+.11,z);c.scale=(.155,)*3;c.rotation_euler=(R.random()*6,R.random()*6,0)
    L('key',(-7,8,6),(0,-1,0),2,2,900,(1,.84,.66));L('top',(0,8,3),(0,1.6,-.6),6,1.2,420,(.80,.86,1));L('edge',(7,3,-1.2),(1.2,-2,.6),1.2,6,620,(.52,.68,1));L('wall',(4,8,1),(1.2,2.4,-3.9),5,3,420,(.62,.76,1),False);L('card',(2.4,6.6,11),(.4,.6,0),1.8,1.,20,(.80,.88,1))
    cam(8,0,blur=.12,focus=.3)
def popcorn_extra():   # each tub alone, clear background, same light: 3 pictures cut to their edges
    keep=[t_[3] for t_ in G['tubs']];s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA';c=s.camera;c.data.dof.use_dof=False
    for o in bpy.data.objects:
        if o.type=='MESH':o.hide_render=True
    old=(s.render.resolution_x,s.render.resolution_y,c.data.lens,c.location.copy());s.render.resolution_x=s.render.resolution_y=640
    L('near',(-3,6,12),(0,-3,1),3,3,420,(1,.90,.76))   # small in the cards, so a little brighter
    for q,(x,h_,r1,O) in zip('SML',G['tubs']):
        for o in O:o.hide_render=False
        a=Vector((x,-3.45+(h_+r1*.5)/2,1.1));aim(c,a+Vector((0,2.4,16)),a,0,(0,1,0));c.data.lens=36*16.2/3.1;shot('popcorn-%s.png'%q)
        for o in O:o.hide_render=True
    for o in list(bpy.data.objects):
        if o.name.startswith('near'):bpy.data.objects.remove(o)
        else:o.hide_render=False
    s.render.film_transparent=False;s.render.image_settings.color_mode='RGB';s.render.resolution_x,s.render.resolution_y=old[:2]
EXTRA={'glass':glass_extra,'popcorn':popcorn_extra}

PAPER=('typewriter','ereader','glass')        # nothing in these gives light
ALL={f.__name__:f for f in(ticket,kitchen,phone,typewriter,cardreader,till,laptop,lift,meter,ereader,glass,popcorn)}
def shot(f): s.render.filepath=OUT+f;bpy.ops.render.render(write_still=True)
def make_view(name):   # back to the picture's own camera after the extras
    for o in list(bpy.data.objects):
        if o.type=='CAMERA':bpy.data.objects.remove(o)
    cam(8,0,blur=.12,focus=.3)
def make(name):
    global s
    G.clear();s=reset(1080,1920,SPP);s.render.resolution_percentage=PCT;ALL[name]();bpy.context.view_layer.update()
    json.dump([[round(v,2) for v in(lambda c:(c.x*540,(1-c.y)*960))(wcv(s,s.camera,p))] for p in G['quad']],open(OUT+name+'.json','w'))
    if PASSES!='light':shot(name+'.png')
    if PASSES=='base':return
    if name=='glass':EXTRA[name]();return
    if name=='popcorn':EXTRA[name]();make_view(name)
    # light only: the screen, then the lamps. White light, no contrast curve, so the page can tint it and add it with mix-blend-mode: screen
    for o in bpy.data.objects:
        if o.type=='LIGHT':o.hide_render=True
    for o in G.get('bokeh',[]):o.hide_render=True
    if 'far' in G:G['far'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=0
    s.cycles.samples=max(8,SPP//3)      # soft light needs fewer samples
    sky((0,0,0),0);s.view_settings.view_transform='Standard';s.view_settings.look='None'
    b=G['screen'].data.materials[0].node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(1,1,1,1);b.inputs['Emission Strength'].default_value=4.
    if name not in PAPER:G['screen'].visible_camera=False;shot(name+'-glow.png');G['screen'].visible_camera=True
    if G.get('lamps'):
        b.inputs['Emission Strength'].default_value=0
        for m,c in G['lamps']:q=m.node_tree.nodes['Principled BSDF'];q.inputs['Emission Color'].default_value=(1,1,1,1);q.inputs['Emission Strength'].default_value=4.
        shot(name+'-lamp.png')
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True)
    for q in(ALL if sys.argv[1]=='all' else sys.argv[1].split(',')):make(q);print('OBJ',q,flush=True)
