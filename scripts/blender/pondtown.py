"""The town of web reel 143-pondpin: one still map (a cafe, its duck pond, the sea), plus the pin and a duck as pictures with a clear ground.
python scripts/blender/pondtown.py town|pin|duck <samples> <percent> [out folder]"""
import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
WHAT,SPP,PCT=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);OUT=(sys.argv[4] if len(sys.argv)>4 else '.').rstrip('/')+'/';os.makedirs(OUT,exist_ok=True)
TILT=math.radians(38);U=Vector((0,math.sin(TILT),-math.cos(TILT)))   # looking down and a little north; 1 unit = 10 px of the reel at zoom 1
RZ=7.2   # the cafe's roof: the point the map stores
def cam(w,h,cx,cy):   # cx, cy: the roof centre's place in the picture, in units from the left and the top
    c=camera(50);c.data.type='ORTHO';c.data.sensor_fit='HORIZONTAL';c.data.ortho_scale=w
    r=Vector((1,0,0));up=r.cross(U)*1.;p=Vector((0,0,RZ))+r*(w/2-cx)-up*(h/2-cy);aim(c,p-U*200,p,up=(0,1,0))
def sun(e=4.2):
    l=bpy.data.lights.new('sun','SUN');l.energy=e;l.angle=.05;l.color=(1,.90,.74);o=link(bpy.data.objects.new('sun',l));o.rotation_mode='QUATERNION';o.rotation_quaternion=Vector((.62,-.42,-.75)).to_track_quat('-Z','Y')
def box(n,x,y,w,d,h,m,z=0,b=.18,rot=0):
    o=rbox(n,w,d,h,min(w,d)*.06+.05,m,b,seg=4);o.location=(x,y,z);o.rotation_euler=(0,0,rot);return o
def flat(n,pts,z,m): return mesh(n,[(x,y,z) for x,y in pts],[tuple(range(len(pts)))],[m],smooth=False)
rng=np.random.default_rng(11)
if WHAT=='town':
    s=reset(2464,2520,SPP);s.render.resolution_percentage=PCT;s.view_settings.look='AgX - Punchy'
    bg=s.world.node_tree.nodes['Background'];bg.inputs[0].default_value=(.60,.76,1,1);bg.inputs[1].default_value=.75;sun()
    grass=mat('grass',(.22,.42,.13),.9);k=N(grass);tc=k.n('ShaderNodeTexCoord').outputs['Object'];nz=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':.09,'Detail':5.}).outputs[0];k.l(k.ramp(nz,[(.35,(.19,.38,.11)),(.65,(.30,.50,.17))]),k.b.inputs['Base Color'])
    road=mat('road',(.80,.77,.70),.85);line=mat('line',(1,.98,.92),.8);sand=mat('sand',(.86,.70,.44),.95);stone=mat('stone',(.72,.68,.60),.8)
    def water(n,c1,c2,sc):
        m=mat(n,c1,.12,0,coat=.6,coat_r=.05);k=N(m);tc=k.n('ShaderNodeTexCoord').outputs['Object'];z=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':sc,'Detail':3.,'Distortion':.8}).outputs[0];k.l(k.ramp(z,[(.35,c1),(.68,c2)]),k.b.inputs['Base Color']);k.bump(z,.35,.25);return m
    pw=water('pond',(.03,.30,.44),(.07,.44,.56),.35);sw=water('sea',(.015,.20,.42),(.04,.34,.56),.12)
    flat('g',[(-120,-32),(140,-32),(140,120),(-120,120)],0,grass)
    X=np.linspace(-120,140,90);co=[-25.6+1.6*math.sin(x*.09)+.9*math.sin(x*.23+1) for x in X];c2=[c-4.2-1.0*math.sin(x*.13+2) for x,c in zip(X,co)]
    flat('sand',[(x,c) for x,c in zip(X,co)]+[(x,-60) for x in X[::-1]],.06,sand);foam=mat('foam',(.92,.97,1),.6)
    flat('foam',[(x,c) for x,c in zip(X,c2)]+[(x,-150) for x in X[::-1]],.10,foam);flat('sea',[(x,c-.9-.35*math.sin(x*.5)) for x,c in zip(X,c2)]+[(x,-150) for x in X[::-1]],.14,sw)
    # roads
    RX=[-34,-14,28,54];RY=[14,34]
    for x in RX: flat('r',[(x-2.1,-22),(x+2.1,-22),(x+2.1,120),(x-2.1,120)],.05,road)
    for y in RY+[-22]: flat('r',[(-120,y-2.1),(140,y-2.1),(140,y+2.1),(-120,y+2.1)],.055,road)
    for y in RY+[-22]:
        for x in np.arange(-118,138,4): flat('l',[(x,y-.13),(x+1.8,y-.13),(x+1.8,y+.13),(x,y+.13)],.08,line)
    # the pond
    def blob(cx,cy,a,b,k=0): return [(cx+(a+k)*math.cos(t)*(1+.07*math.sin(3*t+.6)),cy+(b+k)*math.sin(t)*(1+.09*math.sin(2*t))) for t in np.linspace(0,2*math.pi,72)[:-1]]
    flat('ps',blob(5.5,-13.2,12.5,5.6,.8),.10,stone);flat('p',blob(5.5,-13.2,12.5,5.6),.14,pw)
    for i in range(11):
        t=rng.uniform(0,6.28);x,y=5.5+13.4*math.cos(t),-13.2+6.6*math.sin(t);bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=rng.uniform(.4,.8),location=(x,y,.15));o=bpy.context.object;o.scale=(1.2,1,.6);o.data.materials.append(stone);o.data.shade_smooth()
    # the cafe
    cream=mat('cream',(.94,.84,.66),.7);roofc=mat('roofc',(.30,.17,.11),.7);red=mat('red',(.80,.06,.035),.5);white=mat('white',(.95,.93,.88),.55);glass=mat('glass',(1,.62,.22),.2,emit=1.1,ecol=(1,.55,.2));wood=mat('wood',(.42,.20,.08),.6);china=mat('china',(.97,.95,.90),.2,coat=1.);cof=mat('cof',(.20,.07,.02),.25,coat=.6)
    flat('yard',[(-9.6,-7.6),(9.6,-7.6),(9.6,7.2),(-9.6,7.2)],.09,road);box('cafe',0,.6,16,11,6.6,cream);box('roof',0,.6,16.8,11.8,.6,roofc,6.6);
    for i in range(14):
        x=-7.6+i*15.2/13;a=mesh('aw',[(x-.6,-5,5.6),(x+.6,-5,5.6),(x+.6,-7.6,4.2),(x-.6,-7.6,4.2),(x-.6,-7.6,3.7),(x+.6,-7.6,3.7)],[(0,1,2,3),(3,2,5,4)],[red if i%2 else white],smooth=False)
    for x in(-5,5): box('win',x,-4.95,4,.2,2.6,glass,.9,.05)
    box('door',0,-4.95,2.2,.2,3.4,wood,0,.05)
    e=empty('cup');e.location=(-4.4,1.4,7.2);e.scale=(1.5,)*3
    for o in(lathe('sa',[(0,0),(1.5,0),(2.2,.3),(2.2,.4),(1.2,.25),(0,.25)],m=china),lathe('cu',[(0,.25),(.9,.25),(1.45,1.1),(1.55,1.9),(1.42,1.9),(1.3,1.1),(0,.5)],m=china),lathe('cf',[(0,1.6),(1.42,1.6),(1.42,1.66),(0,1.68)],m=cof),tube('ha',[(-1.45-.55*math.sin(a),0,1.1+.45*math.cos(a)) for a in np.linspace(.1,3.04,20)],.15,china)): o.parent=e
    # neighbours
    walls=[mat('w%d'%i,c,.75) for i,c in enumerate([(.90,.82,.70),(.86,.72,.58),(.80,.80,.76),(.93,.88,.80)])];roofs=[mat('r%d'%i,c,.75) for i,c in enumerate([(.62,.24,.13),(.50,.30,.20),(.28,.36,.42),(.70,.42,.20),(.34,.30,.30)])]
    leaf=[mat('t%d'%i,c,.8) for i,c in enumerate([(.10,.30,.08),(.16,.38,.10),(.24,.42,.10)])];trunk=mat('trunk',(.28,.16,.08),.9)
    def house(x,y,w,d,h):
        box('h',x,y,w,d,h,walls[rng.integers(4)]);q=rng.uniform(1.8,3);a,b=w/2+.5,d/2+.5
        v=[(x-a,y-b,h),(x+a,y-b,h),(x+a,y+b,h),(x-a,y+b,h),(x-a,y,h+q),(x+a,y,h+q)];mesh('hr',v,[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4),(3,2,1,0)],[roofs[rng.integers(5)]],smooth=False)
        if rng.random()<.6: box('ch',x+w*.25,y+d*.15,.9,.9,q+1.2,walls[2],h,.05)
    def tree(x,y,s):
        o=lathe('tk',[(0,0),(.28*s,0),(.2*s,1.4*s),(0,1.4*s)],m=trunk,seg=8);o.location=(x,y,0);m=leaf[rng.integers(3)]
        for dx,dy,z,r in((0,0,2.3,1.35),(.7,.2,1.9,.95),(-.6,-.3,1.8,.9)):
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=r*s,location=(x+dx*s,y+dy*s,z*s));o=bpy.context.object;o.data.materials.append(m);o.data.shade_smooth()
    ok=lambda x,y,p:all(abs(x-r)>2.6+p for r in RX) and all(abs(y-r)>2.6+p for r in RY+[-22]) and y>-19 and not(-12-p<x<21+p and -21-p<y<9.5+p)
    H=[]
    for y in(-16.5,-6.5,4,22,28.5,42,50,58,66,74):
        x=-60
        while x<90:
            w,d,h=rng.uniform(6.5,10),rng.uniform(5,6.4),rng.uniform(3.6,6.4)
            if ok(x,y,max(w,d)/2-.2) and rng.random()<.86: house(x,y,w,d,h);H.append((x,y,max(w,d)/2))
            x+=w+rng.uniform(1.2,3.6)
    n=0
    while n<230:
        x,y=rng.uniform(-60,90),rng.uniform(-19,76)
        if ok(x,y,.4) and all(math.hypot(x-a,y-b)>r+1.5 for a,b,r in H): tree(x,y,rng.uniform(.9,1.5));n+=1
    for x,y in((-8,-15),(-9.8,-11.5),(18.8,-9),(20,-13.5),(17,-18.6),(-11,6.5),(12,4),(13.2,-1)): tree(x,y,1.25)
    # two umbrellas on the terrace, a boat, a jetty
    for x,y in((-7.4,-9.3),): 
        o=lathe('um',[(0,3.4),(2.3,2.5),(2.3,2.35),(0,3.2)],m=red,seg=8);o.location=(x,y,0);o=lathe('up',[(0,0),(.1,0),(.1,3.3),(0,3.3)],m=white,seg=8);o.location=(x,y,0)
    box('jetty',-20,-37,2.4,18,.5,wood,.6)
    def boat(x,y,r,sc,c):
        e=empty('b');e.location=(x,y,.2);e.rotation_euler=(0,0,r);e.scale=(sc,)*3;L=[(math.cos(t)*(3 if math.cos(t)>0 else 2.2),math.sin(t)*1.15) for t in np.linspace(0,2*math.pi,33)[:-1]];n=len(L)
        o=mesh('hull',[(a*.8,b*.7,0) for a,b in L]+[(a,b,1) for a,b in L]+[(a*.88,b*.8,.95) for a,b in L]+[(a*.7,b*.6,.4) for a,b in L],[(i+q*n,(i+1)%n+q*n,(i+1)%n+(q+1)*n,i+(q+1)*n) for i in range(n) for q in range(3)]+[tuple(range(3*n,4*n))],[c]);o.parent=e
        o=mesh('sail',[(.3,0,1.2),(2.4,.3,1.4),(.3,0,6.2),(0,0,1.2),(-1.9,.3,1.4),(0,0,5.4)],[(0,1,2),(3,4,5)],[white],smooth=False);o.parent=e
    boat(-27,-52,.5,1.5,red);boat(50,-47,-.4,1.3,white);boat(34,-66,2.6,1.2,walls[2])
    cam(123.2,126,48.7,50);f='town.png'
elif WHAT=='duck':
    s=reset(360,300,SPP);s.render.resolution_percentage=PCT;s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
    bg=s.world.node_tree.nodes['Background'];bg.inputs[0].default_value=(.75,.85,1,1);bg.inputs[1].default_value=.7;sun()
    y=mat('y',(1,.60,.04),.45);o_=mat('o',(1,.22,.02),.4);b=mat('b',(.01,.01,.01),.2)
    def sp(r,l,sc,m): bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=r,location=l);o=bpy.context.object;o.scale=sc;o.data.materials.append(m);o.data.shade_smooth()
    sp(1,(0,0,RZ),(1.35,.9,.75),y);sp(.62,(.85,0,RZ+.95),(1,1,1),y);sp(.3,(1.5,-.03,RZ+.85),(1.2,.8,.42),o_);sp(.09,(1.18,-.46,RZ+1.12),(1,1,1),b);sp(.5,(-1.2,0,RZ+.35),(1,.6,.7),y);sp(.6,(-.15,-.72,RZ+.15),(1.25,.35,.62),y)
    cam(4.8,4,2.2,2.6);f='duck.png'
else:
    s=reset(600,800,SPP);s.view_settings.look='AgX - Punchy';s.render.resolution_percentage=PCT;s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
    bg=s.world.node_tree.nodes['Background'];bg.inputs[0].default_value=(.8,.88,1,1);bg.inputs[1].default_value=.55
    red=mat('red',(.90,.03,.02),.22,coat=1.,coat_r=.05);wh=mat('wh',(.96,.94,.90),.35,coat=.5)
    # tip at z=0, head centre z=5.35, radius 3.15: a turned drop
    zc,r=5.35,3.15;th=math.asin(r/zc);p=[(0,0)]+[(q*r*math.cos(th),q*(zc-r*math.sin(th))) for q in np.linspace(0,1,24)[1:]]+[(r*math.cos(a),zc+r*math.sin(a)) for a in np.linspace(-th,math.pi/2,60)[1:]];p[-1]=(0,zc+r)
    lathe('pin',p,seg=200,m=red,sharp=80);lathe('eye',[(0,0),(1.32,0),(1.32,.5),(1.15,.62),(0,.66)],m=wh,seg=96).matrix_world=Matrix.Translation((0,-2.72,zc))@Matrix.Rotation(math.pi/2,4,'X')
    area('k',(-7,-9,14),(0,0,5),5,1500,(1,.95,.88));area('e',(8,1,7),(0,0,5),3,700,(.8,.9,1),8);area('f',(2,-14,2),(0,0,4),8,260)
    c=camera(50);c.data.type='ORTHO';c.data.sensor_fit='HORIZONTAL';c.data.ortho_scale=6.5;aim(c,(0,-60,4.25),(0,0,4.25));f='pin.png'
s.render.filepath=OUT+f;bpy.ops.render.render(write_still=True)
