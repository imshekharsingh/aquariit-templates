"""Three real objects for the web reels "Why do good apps feel ...": each is one still picture with a clear background (the wall one is solid);
the reel lays its live screen, light and world around it, the way 130-biketen does with bikecomputer.py.
python scripts/blender/webobjects.py thermostat|camera|car 48 100 [out folder]  ->  <name>.png (1080x1920) and <name>.json (the screen's corners in 540x960 css px)"""
import sys,os,math,json,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
import lib,bpy
from bpy_extras.object_utils import world_to_camera_view as wcv
WHAT=sys.argv[1];SPP=int(sys.argv[2]);PCT=int(sys.argv[3]);OUT=(sys.argv[4] if len(sys.argv)>4 else '.').rstrip('/')+'/'
os.makedirs(OUT,exist_ok=True)
s=reset(1080,1920,SPP);s.render.resolution_percentage=PCT;s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
bg=s.world.node_tree.nodes['Background']
def sky(c,k): bg.inputs[0].default_value=(*c,1);bg.inputs[1].default_value=k
def slab(name,w,h,d,r,m,b=.05,x=0,y=0,z=0):   # a rounded box facing the camera; z is its middle
    o=lib.rbox(name,w,h,d,r,m,b,14,-d/2);o.location=(x,y,z);return o
def cyl(name,p,q,r,m,b=.03,n=96):
    p,q=Vector(p),Vector(q);bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=(q-p).length,location=(p+q)/2,vertices=n);o=bpy.context.object;o.name=name
    o.rotation_mode='QUATERNION';o.rotation_quaternion=(q-p).to_track_quat('Z','Y');o.data.materials.append(m);bev(o,b);smooth_(o,40);return o
def L(name,loc,to,sx,sy,e,col): return area(name,loc,to,sx,e,col,sy)
def cam(tilt,pan=0,aimy=0,D=17.,blur=.2,focus=0):   # tilt > 0 looks down on it; 5.5 units are the width of the picture
    c=bpy.data.cameras.new('c');o=link(bpy.data.objects.new('c',c));s.camera=o;a,p=math.radians(tilt),math.radians(pan);t=Vector((0,aimy,0))
    pos=t+D*Vector((math.sin(p)*math.cos(a),math.sin(a),math.cos(p)*math.cos(a)));o.rotation_mode='QUATERNION';aim(o,pos,t,0,(0,1,0))
    c.sensor_fit='HORIZONTAL';c.sensor_width=36;c.lens=36*D/5.5;c.dof.use_dof=True;c.dof.focus_distance=D-focus;c.dof.aperture_fstop=c.lens/1000/(2*blur);return o
def noise(m,sc,st,d,det=2.):
    n=N(m);t=n.n('ShaderNodeTexNoise',{'Scale':sc,'Detail':det});n.bump(t.outputs[0],st,d);return m
def go(q):
    bpy.context.view_layer.update();o=s.camera
    json.dump([[ (lambda c:[c.x*540,(1-c.y)*960])(wcv(s,o,Vector(p))) ][0] for p in q],open(OUT+WHAT+'.json','w'))
    s.render.filepath=OUT+WHAT+'.png';bpy.ops.render.render(write_still=True)
glass=mat('glass',(.004,.004,.006),.07,0,coat=1.,coat_r=.03)

def thermostat():
    sky((.10,.13,.20),.30);Y=.31
    w=mat('wall',(.022,.026,.036),.82)   # web is dark (client, 29 Dec)
    n=N(w);tc=n.n('ShaderNodeTexCoord').outputs['Object']
    a=n.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':1.6,'Detail':8.,'Roughness':.62});b=n.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':22.,'Detail':4.})
    n.l(n.ramp(a.outputs[0],[(.3,(.017,.020,.029)),(.7,(.029,.034,.047))]),n.b.inputs['Base Color'])
    n.bump(n.math('ADD',a.outputs[0],n.math('MULTIPLY',b.outputs[0],.16)),.55,.10)
    slab('wall',60,60,1,.1,w,0,z=-.5)
    ring=mat('ring',(.34,.30,.27),.26,1.,aniso=.6);base=mat('base',(.02,.022,.025),.5)
    lathe('ring',[(1.70,.10),(1.96,.10),(1.96,.50),(1.93,.565),(1.87,.60),(1.76,.60),(1.71,.57),(1.70,.52)],seg=256,m=ring).location=(0,Y,0)
    lathe('base',[(0,0),(1.86,0),(1.86,.14),(0,.14)],seg=256,m=base).location=(0,Y,0)
    lathe('glass',[(0,.2),(1.695,.2),(1.695,.50),(1.66,.535),(1.55,.55),(0,.55)],seg=256,m=glass).location=(0,Y,0)
    # late sun through a window, with a branch in the way
    leaf=mat('leaf',(.02,.03,.02),.9);random.seed(5);SUN=Vector((-9,10.5,11));tgt=Vector((0,0,0))
    def lf(p,ang,k):
        v=[];K=14
        for i in range(K+1): x=i/K;v.append((x*k,.21*k*math.sin(math.pi*x**.8),0))
        for i in range(K-1,0,-1): x=i/K;v.append((x*k,-.21*k*math.sin(math.pi*x**.8),0))
        o=mesh('leaf',v,[tuple(range(len(v)))],[leaf],smooth=False);o.location=p;o.visible_camera=False;o.visible_glossy=False;o.rotation_euler=(random.uniform(-.5,.5),random.uniform(-.5,.5),ang)
    for (x0,y0,x1,y1,n_) in((-3.6,1.2,-.2,-3.9,15),(-3.4,-1.0,-1.2,-4.6,11),(3.7,3.8,1.7,1.9,8)):
        cyl('stem',Vector((x0,y0,0))+(SUN-tgt)*.20,Vector((x1,y1,0))+(SUN-tgt)*.20,.022,leaf,0,8).visible_camera=False
        for i in range(n_):
            f=i/(n_-1);p=Vector((x0+(x1-x0)*f,y0+(y1-y0)*f,0))+(SUN-tgt)*.20;lf(p,math.atan2(y1-y0,x1-x0)+(1 if i%2 else -1)*.85,random.uniform(.75,1.1))
    L('sun',SUN,tgt,.5,.5,4200,(.80,.86,1));L('win',(-6,3,9),(0,0,0),4,6,120,(.60,.78,1));L('rim',(6,-3,5),(0,.4,.3),1,6,110,(.5,.72,1));L('card',(3.6,7.5,9),(0,.4,.5),3,1.2,60,(.9,.95,1))
    cam(-5,-9,0,blur=.10,focus=.5);z=.552;r=1.62
    go([(-r,Y+r,z),(r,Y+r,z),(r,Y-r,z),(-r,Y-r,z)])

def camera():
    sky((.30,.22,.18),.45);T=-1.72;X=0;S=-.42;cy=.12
    wood=mat('wood',(.30,.15,.075),.34,coat=.25,coat_r=.22);n=N(wood);tc=n.n('ShaderNodeTexCoord').outputs['Object'];mp=n.n('ShaderNodeMapping',{'Vector':tc,'Scale':(.17,1.,1.1)}).outputs[0]
    a=n.n('ShaderNodeTexNoise',{'Vector':mp,'Scale':3.2,'Detail':9.,'Roughness':.62,'Distortion':1.1});n.l(n.ramp(a.outputs[0],[(.34,(.040,.017,.009)),(.46,(.150,.070,.034)),(.54,(.115,.052,.026)),(.66,(.33,.175,.092))]),n.b.inputs['Base Color']);n.bump(a.outputs[0],.18,.03)
    o=lib.rbox('table',26,16,.6,.2,wood,.08);o.rotation_euler=(math.radians(-90),0,0);o.location=(0,T-.6,2.2)
    silver=noise(mat('silver',(.40,.395,.38),.32,1.),300,.05,.004);dark=noise(mat('dark',(.022,.022,.024),.42,coat=.15),260,.06,.004);black=mat('black',(.012,.012,.013),.35,coat=.3)
    lea=mat('lea',(.028,.026,.026),.55);n=N(lea);v=n.n('ShaderNodeTexVoronoi',{'Scale':17.},feature='SMOOTH_F1');n.bump(v.outputs[0],.55,.03)
    slab('body',6.9,3.1,1.5,.42,lea,.10,X,T+1.55,-.75);slab('plate',6.92,.62,1.52,.30,silver,.09,X,T+3.02,-.75)
    slab('foot',6.94,.40,1.53,.12,silver,.05,X,T+.20,-.75)
    slab('hump',1.75,.62,1.3,.2,silver,.1,S,T+3.42,-.85);slab('eye',1.25,.42,.4,.15,black,.08,S,T+3.40,-.12);slab('eyeg',.86,.24,.05,.08,glass,.01,S,T+3.40,.09)
    for x,r in((2.08,.44),(-2.12,.40)): cyl('dial',(X+x,T+3.32,-.8),(X+x,T+3.66,-.8),r,silver,.04,64)
    slab('bez',4.12,2.62,.16,.16,black,.05,S,cy,.03);slab('scr',3.84,2.36,.08,.10,glass,.015,S,cy,.10)
    for i,y in enumerate((.95,-.72)): cyl('b%d'%i,(2.10,cy+y,0),(2.10,cy+y,.10),.15,dark,.03)
    lathe('wheel',[(.20,0),(.36,0),(.36,.10),(.33,.14),(.24,.14),(.20,.10)],m=silver).location=(2.10,cy+.1,0);cyl('ok',(2.10,cy+.1,0),(2.10,cy+.1,.10),.17,dark,.03)
    # the last sun of the day from the left, the blue of the window behind
    L('sun',(-7.5,5.2,5.5),(0,-.2,0),1.3,1.3,900,(1,.66,.36));L('back',(3,5,-9),(0,-1.4,0),8,3,520,(1,.72,.46));L('fill',(5,3,9),(0,0,0),6,5,520,(.62,.74,1));L('strip',(-2.2,7.5,12),(0,.6,0),3.5,.8,70,(1,.93,.86))
    cam(9,-5,0,blur=.17,focus=.1);z=.142;w,h=1.87,1.13;x=S
    go([(x-w,cy+h,z),(x+w,cy+h,z),(x+w,cy-h,z),(x-w,cy-h,z)])

def car():
    sky((.10,.14,.26),.55);Y=.66
    pad=mat('pad',(.022,.024,.030),.62,sheen=.15);n=N(pad);v=n.n('ShaderNodeTexVoronoi',{'Scale':24.},feature='SMOOTH_F1');n.bump(v.outputs[0],.35,.02)
    soft=mat('soft',(.20,.125,.082),.55,sheen=.2);n=N(soft);v=n.n('ShaderNodeTexVoronoi',{'Scale':24.},feature='SMOOTH_F1');n.bump(v.outputs[0],.35,.02)
    alu=noise(mat('alu',(.34,.35,.38),.26,1.),120,.04,.003);black=mat('black',(.010,.010,.012),.3,coat=.4);glow=mat('glow',(0,0,0),.5,emit=5.,ecol=(1.,.42,.12));stitch=mat('st',(.55,.36,.22),.6)
    slab('top',16,2.2,3.2,.55,pad,.32,0,-1.02,-2.35);slab('band',16,2.75,2.6,.4,soft,.22,0,-2.50,-1.75);slab('low',16,4.2,2.4,.3,pad,.2,0,-6.0,-1.75)
    slab('line',16,.035,.05,.015,glow,.004,0,-1.12,-.46)
    for i in range(70): x=-3.5+i*.1;slab('t%d'%i,.062,.016,.016,.006,stitch,.004,x,-1.36,-.44)
    # the vents under the screen
    for x in(-1.32,1.32):
        slab('vf',2.42,.70,.2,.16,alu,.04,x,-3.18,-.44);slab('vi',2.28,.56,.14,.11,black,.02,x,-3.18,-.385)
        for k in(-.15,0.,.15): slab('sl',2.16,.045,.30,.02,pad,.012,x,-3.18+k,-.34)
        slab('tab',.16,.30,.2,.05,alu,.03,x+.3,-3.18,-.24)
    cyl('knob',(0,-3.18,-.45),(0,-3.18,-.05),.17,alu,.05)
    # the screen stands on the dashboard
    slab('neck',1.5,1.0,.4,.2,black,.08,0,-.75,-.75);slab('case',4.86,2.96,.26,.30,alu,.07,0,Y,-.10);slab('scr',4.78,2.88,.10,.27,glass,.02,0,Y,.04)
    # the steering wheel, close and soft
    rim=mat('rim',(.020,.020,.022),.45,coat=.1);bpy.ops.mesh.primitive_torus_add(major_radius=3.5,minor_radius=.30,major_segments=160,minor_segments=32,location=(-5.15,-3.9,2.6),rotation=(math.radians(-18),math.radians(8),0));o=bpy.context.object;o.data.materials.append(rim);smooth_(o,60)
    L('sky',(0,9,-7),(0,-.6,-1.5),13,3,2600,(.58,.68,1));L('sun',(-9,4.5,3),(0,-.5,-.5),2,2,1100,(1,.62,.36));L('fill',(4,4,12),(0,-1.5,0),6,3,520,(.86,.88,1));L('low',(-3,-1.5,9),(0,-3.4,-.6),4,2,260,(1,.74,.50)).visible_glossy=False;L('ref',(3.4,6.2,9),(0,Y,0),2.6,2.,22,(.7,.8,1))
    cam(4,0,0,blur=.16,focus=.1);z=.092;w,h=2.30,1.35
    go([(-w,Y+h,z),(w,Y+h,z),(w,Y-h,z),(-w,Y-h,z)])
def nightwall(k=1.):
    w=mat('wall',(.016,.019,.028),.8);n=N(w);tc=n.n('ShaderNodeTexCoord').outputs['Object'];a=n.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':1.5,'Detail':8.,'Roughness':.62})
    n.l(n.ramp(a.outputs[0],[(.3,(.012*k,.014*k,.021*k)),(.7,(.022*k,.026*k,.037*k))]),n.b.inputs['Base Color']);n.bump(a.outputs[0],.35,.08);return w

def tv():
    # a television in a dark living room, over a low cabinet; the room only gets the light the picture throws
    sky((.05,.07,.12),.30);Y=.74;T=-1.62
    slab('wall',60,60,1,.1,nightwall(),0,z=-2.6)
    wood=mat('wood',(.05,.028,.016),.42,coat=.2,coat_r=.3);n=N(wood);tc=n.n('ShaderNodeTexCoord').outputs['Object'];mp=n.n('ShaderNodeMapping',{'Vector':tc,'Scale':(.2,1.3,1.3)}).outputs[0]
    a=n.n('ShaderNodeTexNoise',{'Vector':mp,'Scale':3.4,'Detail':9.,'Roughness':.6,'Distortion':1.});n.l(n.ramp(a.outputs[0],[(.34,(.020,.011,.007)),(.54,(.056,.031,.018)),(.66,(.095,.054,.031))]),n.b.inputs['Base Color']);n.bump(a.outputs[0],.12,.02)
    alu=noise(mat('alu',(.20,.21,.23),.28,1.),160,.04,.003);black=mat('black',(.010,.010,.012),.35,coat=.3)
    slab('case',5.10,2.98,.16,.07,alu,.03,0,Y,-.10);o=slab('scr',5.03,2.91,.06,.05,glass,.01,0,Y,.0)
    slab('foot',1.9,.05,.9,.02,alu,.015,0,T+.03,-.3);slab('neck',.34,.9,.10,.03,alu,.02,0,T+.4,-.35)
    # the cabinet: a top, two doors of slats
    slab('top',9,.13,2.6,.03,wood,.02,0,T-.07,-.55);slab('box',8.6,1.7,2.1,.03,black,.02,0,T-1.0,-.75)
    for i in range(61): slab('s%d'%i,.095,1.62,.12,.02,wood,.012,-4.2+i*.14,T-1.0,.32)
    slab('low',9,.10,2.4,.02,wood,.02,0,T-1.88,-.6);floor=mat('floor',(.020,.017,.016),.32,coat=.2,coat_r=.3);o2=lib.rbox('fl',30,20,.4,.1,floor,0);o2.rotation_euler=(math.radians(-90),0,0);o2.location=(0,T-1.96-.2,0)
    # on the cabinet: a clay vase with two dry branches, and three books
    clay=mat('clay',(.10,.055,.038),.6);v=lathe('vase',[(0,0),(.17,0),(.27,.16),(.29,.32),(.20,.50),(.11,.60),(.12,.66),(.09,.66),(.08,.58),(0,.5)],seg=96,m=clay);v.rotation_euler=(math.radians(-90),0,0);v.location=(-2.12,T,.35)
    for k,(w,h,c) in enumerate(((.95,.11,(.05,.012,.012)),(.86,.09,(.05,.043,.032)),(.76,.10,(.012,.022,.04)))): slab('bk%d'%k,w,h,.62,.02,mat('bk%d'%k,c,.6),.01,1.95+.03*k,T+(.055,.155,.25)[k],.25)
    L('key',(-6,7,8),(0,T-.6,0),2.4,2.4,1150,(.72,.82,1));L('rim',(6.5,4,5),(1,-1,0),1,5,620,(.55,.70,1));L('strip',(-3,8,10),(0,Y,0),3,.7,60,(.8,.9,1));L('low',(2,-1.5,10),(0,T-1.2,0),6,1.4,170,(.75,.84,1)).visible_glossy=False;L('floor',(0,3,6),(0,T-2.6,2.4),5,1,170,(.6,.72,1))
    G['scr']=(0,Y,.05,4.98,2.86);cam(5,0,0,blur=.10,focus=0);z=.031;w,h=2.49,1.43
    go([(-w,Y+h,z),(w,Y+h,z),(w,Y-h,z),(-w,Y-h,z)])
    spill()

def radio(shoot=True):
    # a table music player beside the bed at night: a square screen, one big knob, headphones in front of it
    sky((.05,.07,.12),.34);T=-1.66;Y=.33;X=-.62
    slab('wall',60,60,1,.1,nightwall(),0,z=-4.4)
    wood=mat('wood',(.05,.028,.016),.36,coat=.25,coat_r=.25);n=N(wood);tc=n.n('ShaderNodeTexCoord').outputs['Object'];mp=n.n('ShaderNodeMapping',{'Vector':tc,'Scale':(.17,1.,1.1)}).outputs[0]
    a=n.n('ShaderNodeTexNoise',{'Vector':mp,'Scale':3.2,'Detail':9.,'Roughness':.62,'Distortion':1.1});n.l(n.ramp(a.outputs[0],[(.34,(.014,.008,.006)),(.46,(.042,.023,.014)),(.54,(.034,.019,.012)),(.66,(.085,.049,.029))]),n.b.inputs['Base Color']);n.bump(a.outputs[0],.15,.03)
    o=lib.rbox('table',26,16,.6,.2,wood,.08);o.rotation_euler=(math.radians(-90),0,0);o.location=(0,T-.6,2.2)
    shell=noise(mat('shell',(.030,.032,.038),.42,coat=.2),240,.06,.004);alu=noise(mat('alu',(.30,.30,.31),.27,1.),160,.05,.003);black=mat('black',(.010,.010,.012),.35,coat=.3);amber=mat('amber',(0,0,0),.5,emit=3.,ecol=(1.,.50,.14))
    slab('body',5.08,3.94,1.7,.36,shell,.13,0,Y,-.85);slab('trim',3.70,3.60,.06,.20,alu,.025,X,Y,.01);slab('scr',3.62,3.52,.08,.17,glass,.012,X,Y,.03)
    kx=1.90;cyl('kb',(kx,Y+1.08,0),(kx,Y+1.08,.06),.50,black,.02);lathe('knob',[(0,.0),(.42,.0),(.42,.34),(.39,.38),(.10,.36),(0,.355)],seg=128,m=alu).location=(kx,Y+1.08,.05);slab('mark',.035,.17,.02,.012,amber,.004,kx+.14,Y+1.32,.425).rotation_euler=(0,0,-.52)
    for i in range(48):
        q=2*math.pi*i/48;b=slab('kn%d'%i,.014,.03,.30,.004,alu,.003,0,0,0);b.location=(kx+.425*math.cos(q),Y+1.08+.425*math.sin(q),.22);b.rotation_euler=(0,0,q)
    for r in range(9):
        for c_ in range(5): cyl('h%d%d'%(r,c_),(kx-.36+c_*.18,Y+.18-r*.21,-.05),(kx-.36+c_*.18,Y+.18-r*.21,.012),.045,black,.004,20)
    for x in(-1.9,1.9): cyl('f%d'%x,(x,T-.02,-.8),(x,T+.12,-.8),.2,black,.02,48)
    # headphones on the table, folded flat
    pad=mat('pad',(.020,.019,.020),.65,sheen=.2);hp=[]
    for x in(-1.02,1.12):
        cyl('cup%d'%x,(x,T+.0,2.0),(x,T+.26,2.0),.66,shell,.10,96);cyl('cap%d'%x,(x,T+.24,2.0),(x,T+.30,2.0),.46,alu,.02,96)
    bpy.ops.mesh.primitive_torus_add(major_radius=1.72,minor_radius=.12,major_segments=160,minor_segments=24,location=(.05,T+.13,2.95),rotation=(math.radians(-90),0,0));o=bpy.context.object;o.data.materials.append(pad);smooth_(o,60)
    L('key',(-6,6.5,6.5),(0,0,0),1.6,1.6,520,(.80,.87,1));L('rim',(6.5,4,2),(1.5,0,0),1,5,330,(.55,.70,1));L('front',(3,3,11),(1,-1,1),4,3,120,(.75,.84,1));L('strip',(-2,8,11),(0,.6,0),3.5,.8,40,(.9,.95,1))
    G['scr']=(X,Y,.09,3.56,3.46);cam(9,0,0,blur=.14,focus=0);z=.071;w,h=1.78,1.73
    G['quad']=[(X-w,Y+h,z),(X+w,Y+h,z),(X+w,Y-h,z),(X-w,Y-h,z)]
    if shoot: go(G['quad']);spill()

def dawn():
    # the same music player at first light: a dim blue room, a table of pale ash, and the window's light in passes of its own (the leaves sway from pass to pass)
    radio(False);T=-1.66
    for o in bpy.data.objects:   # the headphones lie to the right, half out of the picture: the player is the hero
        if o.name.startswith(('cup','cap','Torus')): o.location=o.location+Vector((1.35,0,.55))
    for o in list(bpy.data.objects):
        if o.type=='LIGHT' and o.name.split('.')[0] in('key','rim','front','strip'): bpy.data.objects.remove(o)
    for name,ramp in(('wood',[(.34,(.115,.098,.088)),(.46,(.180,.158,.142)),(.54,(.160,.140,.126)),(.66,(.235,.208,.186))]),('wall',[(.3,(.040,.050,.072)),(.7,(.062,.076,.106))])):
        for n in bpy.data.materials[name].node_tree.nodes:
            if n.type=='VALTORGB':
                for e,(q,c) in zip(n.color_ramp.elements,ramp): e.position=q;e.color=(*c,1)
    sky((.30,.42,.66),.30);L('win',(-7,6,7),(0,0,0),4,5,330,(.62,.76,1));L('rim',(6.5,4,2),(1.5,0,0),1,5,200,(.55,.70,1));L('strip',(-2,8,11),(0,.6,0),3.5,.8,30,(.9,.95,1))
    go(G['quad']);amb=[o for o in bpy.data.objects if o.type=='LIGHT']
    # the window: a frame with a cross in it, a branch in front, a low sun behind
    SUN=Vector((-11,6.4,10));tgt=Vector((.2,.6,.6));d=(SUN-tgt).normalized();q=d.to_track_quat('Z','Y');mid=tgt+d*7;dark=mat('gobo',(0,0,0),1.)
    piv=bpy.data.objects.new('piv',None);link(piv);piv.rotation_mode='QUATERNION';piv.rotation_quaternion=q;piv.location=mid
    def pane(w,h,x,y,z=0):
        o=slab('gb',w,h,.03,.01,dark,0,x,y,z);o.parent=piv;o.visible_camera=False;o.visible_glossy=False;return o
    W,H=4.6,6.6
    pane(20,20,-10-W/2,0);pane(20,20,10+W/2,0);pane(20,20,0,10+H/2);pane(20,20,0,-10-H/2);pane(.10,H,0,0);pane(W,.10,0,1.1);pane(W,.10,0,-1.3)
    random.seed(11);lv=[]
    for (x0,y0,x1,y1,n_) in((-2.8,3.2,1.2,.6,17),(2.6,-2.9,-.6,-1.2,13),(-2.6,-1.0,-.6,-3.2,9)):
        for i in range(n_):
            f=i/(n_-1);k=random.uniform(.8,1.25);K=12;v=[(j/K*k,.20*k*math.sin(math.pi*(j/K)**.8),0) for j in range(K+1)]+[(j/K*k,-.20*k*math.sin(math.pi*(j/K)**.8),0) for j in range(K-1,0,-1)]
            o=mesh('leaf',v,[tuple(range(len(v)))],[dark],smooth=False);o.parent=piv;o.location=(x0+(x1-x0)*f,y0+(y1-y0)*f,-.9);a=math.atan2(y1-y0,x1-x0)+(1 if i%2 else -1)*.8;o.rotation_euler=(random.uniform(-.4,.4),random.uniform(-.4,.4),a);o.visible_camera=False;o.visible_glossy=False;lv.append((o,a,o.location.copy(),random.uniform(0,6)))
    for o in amb: o.hide_render=True
    sky((0,0,0),0);am=[m for m in bpy.data.materials if m.name.startswith('amber')]
    for m in am: m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=0
    sun=L('sun',SUN+d*6,tgt,.6,.6,16000,(1,1,1));s.render.film_transparent=False;s.render.image_settings.color_mode='RGB'
    for k in range(4):
        for o,a,l,ph in lv: o.rotation_euler[2]=a+.07*math.sin(ph+k*math.pi/2);o.location=l+Vector((.03*math.sin(k*math.pi/2+l.x),.02*math.cos(k*math.pi/2+l.y),0))
        s.render.filepath=OUT+WHAT+'-sun%d.png'%k;bpy.ops.render.render(write_still=True)
    spill()

def hotel():
    # a small art deco hotel at night, and a phone standing in front of it: hotel.png (clear background, no lamps), hotel-sign.png and hotel-row0..8.png (only that light, on black),
    # hotel-phone.png with hotel.json = the phone's screen. The page slides the hotel up and down behind the phone and switches its lights row by row.
    HZ=-2.2;random.seed(4)
    stone=noise(mat('stone',(.115,.125,.160),.78),9,.35,.02,6.);trim=noise(mat('trim',(.20,.205,.235),.6),30,.2,.01);iron=mat('iron',(.02,.021,.026),.4,.6);pane=mat('pane',(.012,.015,.024),.12,0,coat=1.,coat_r=.05)
    rows=[1.42-.6*i for i in range(9)]
    def blk(n,w,top,x,z,d=1.4): slab(n,w,top+4,d,.02,stone,.015,x,(top-4)/2,HZ+z-d/2)
    blk('mid',2.66,1.86,0,0);blk('wl',1.0,1.22,-1.78,-.16);blk('wr',1.0,1.22,1.78,-.16);blk('crown',1.9,2.02,0,-.08);blk('crown2',1.2,2.14,0,-.16)
    for w,y,x,z in((2.76,1.86,0,.05),(1.08,1.22,-1.78,-.11),(1.08,1.22,1.78,-.11)): slab('corn',w,.07,.22,.015,trim,.012,x,y,HZ+z-.06)
    for x in(-1.30,-.66,.66,1.30): slab('rib',.075,5.7,.10,.012,trim,.01,x,-1.05,HZ+.05)
    em=[]
    for r,y in enumerate(rows):
        for c in range(9):
            wing=c<2 or c>6;x=(-2.03,-1.55,-.98,-.42,0,.42,.98,1.55,2.03)[c]
            if wing and r==0: continue
            z=HZ+(-.16 if wing else 0);w,h=(.27,.37) if wing else ((.36,.40) if c==4 else (.27,.40))
            slab('fr',w+.075,h+.075,.05,.012,trim,.008,x,y,z+.0);slab('hole',w,h,.02,.006,pane,.002,x,y,z+.028)
            on=random.random();k=0 if on<.16 else random.uniform(.55,1.15)
            m=mat('w%d'%r,(0,0,0),1.,emit=0,ecol=(1.,random.uniform(.36,.48),random.uniform(.07,.13)));em.append((m,'row%d'%r,1.7*k))
            half=on>.72;slab('gl',w-.02,(h-.02)*(.58 if half else 1),.01,.004,m,.0,x,y-((h-.02)*.21 if half else 0),z+.043)
            slab('mu',.018,h,.02,.003,iron,.002,x,y,z+.052);slab('mu2',w,.018,.02,.003,iron,.002,x,y+.05,z+.052);slab('sill',w+.12,.035,.10,.006,trim,.006,x,y-h/2-.045,z+.04)
            if c==4 and r<8:
                slab('bal',.62,.03,.24,.01,trim,.008,x,y-h/2-.06,z+.12);slab('rail',.62,.018,.018,.004,iron,.002,x,y-h/2+.10,z+.23)
                for i in range(13): cyl('bar',(x-.30+i*.05,y-h/2-.05,z+.23),(x-.30+i*.05,y-h/2+.10,z+.23),.006,iron,0,8)
    neon=mat('neon',(.0,.0,.0),.5,emit=0,ecol=(1.,.055,.02));em.append((neon,'sign',3.6));dead=mat('tube',(.17,.07,.065),.35,coat=.4)
    font=bpy.data.fonts.load(FONT)
    for m,z,off in((iron,-.05,.026),(dead,.0,.0),(neon,.012,-.012)):
        c=bpy.data.curves.new('t','FONT');c.body='HOTEL';c.font=font;c.size=.80;c.align_x='CENTER';c.space_character=1.16;c.extrude=.04 if m is not neon else .03;c.offset=off;c.materials.append(m);o=link(bpy.data.objects.new('t',c));o.location=(0,2.24,HZ+.02+z)
    for x in(-1.0,-.5,0,.5,1.0): cyl('post',(x,1.95,HZ-.15),(x,2.72,HZ-.06),.014,iron,0,10)
    for y in(2.30,2.70): cyl('post',(-1.15,y,HZ-.08),(1.15,y,HZ-.08),.014,iron,0,10)
    own={}   # the light each row and the sign throw on the walls around them
    def lamp(g,x,y,z,e,c,r=.05):
        d=bpy.data.lights.new('spill','POINT');d.energy=e;d.color=c;d.shadow_soft_size=r;o=link(bpy.data.objects.new('spill',d));o.location=(x,y,z);o.hide_render=True;own.setdefault(g,[]).append(o)
    for r,y in enumerate(rows):
        for x in((-.98,0,.98) if r==0 else (-1.78,-.98,0,.98,1.78)): lamp('row%d'%r,x,y-.31,HZ+.30-(.16 if abs(x)>1.5 else 0),2.6,(1.,.50,.17))
    for x in(-.9,-.3,.3,.9): lamp('sign',x,2.36,HZ+.42,7.,(1.,.07,.03),.1)
    hot=list(bpy.context.scene.collection.all_objects)
    # the phone
    body=mat('body',(.030,.032,.038),.38,.6,coat=.4);rim=mat('rim',(.26,.265,.28),.25,1.)
    TOP=-.06;PW=4.20;ph=[slab('ph',PW,8,.36,.56,body,.09,0,TOP-4,-.18),slab('phr',PW+.05,8.05,.20,.58,rim,.06,0,TOP-4,-.18),slab('phg',PW-.14,7.86,.03,.50,glass,.008,0,TOP-4,.005)]
    for o in ph: o.hide_render=True
    sky((.20,.30,.55),.55);key=L('moon',(-7,7,6),(0,0,HZ),2,2,900,(.62,.76,1));L('rim',(7,4,-1),(0,.5,HZ),1,5,300,(.50,.66,1));L('low',(0,-4,8),(0,0,HZ),6,3,60,(.6,.7,1))
    cam(-3,0,0,blur=.02);lamps=[o for o in bpy.data.objects if o.type=='LIGHT']
    def shot(n): s.render.filepath=OUT+n+'.png';bpy.ops.render.render(write_still=True)
    def lit(which):
        for g,os_ in own.items():
            for o in os_: o.hide_render=g!=which
        for m,g,k in em: m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=k if g==which else 0
    ONLY=os.environ.get('ONLY','')
    if ONLY in('','base'): shot('hotel')
    for o in hot: o.hide_render=True
    for o in ph: o.hide_render=False
    z=.022;q=[(-2.0,TOP-.10,z),(2.0,TOP-.10,z),(2.0,TOP-5.1,z),(-2.0,TOP-5.1,z)]
    bpy.context.view_layer.update();json.dump([[ (lambda c:[c.x*540,(1-c.y)*960])(wcv(s,s.camera,Vector(p))) ][0] for p in q],open(OUT+'hotel.json','w'))
    if ONLY in('','base'): shot('hotel-phone')
    for o in hot: o.hide_render=o.name.startswith('spill')
    for o in ph+lamps: o.hide_render=True
    sky((0,0,0),0);s.render.film_transparent=False;s.render.image_settings.color_mode='RGB'
    for g in ['sign']+['row%d'%i for i in range(9)]:
        if ONLY in('',g): lit(g);shot('hotel-'+g)
FONT=os.environ.get('SIGN_FONT','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')

def spill():      # a second picture: only the light the screen throws into the room, white on black; the page tints it
    x,y,z,w,h=G['scr']
    for o in list(bpy.data.objects):
        if o.type=='LIGHT': o.hide_render=True
    for m in bpy.data.materials:
        if m.name.startswith('amber'): m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=0
    sky((0,0,0),0);a=area('screen',(x,y,z+.02),(x,y,z+5),w,w*h*22,(1,1,1),h);a.data.spread=math.radians(170);a.visible_camera=False
    b=area('wash',(x,y,-1.1 if WHAT=='tv' else -2.),(x,y,-9),w,w*h*10,(1,1,1),h);b.visible_camera=False
    if WHAT=='tv': c=area('floorlight',(x,y-1.2,2.6),(x,-3.9,1.4),4.6,w*h*11,(1,1,1),1.6);c.visible_camera=False;c.visible_glossy=False
    s.render.film_transparent=False;s.render.image_settings.color_mode='RGB';s.render.filepath=OUT+WHAT+'-glow.png';bpy.ops.render.render(write_still=True)
G={}
{'thermostat':thermostat,'camera':camera,'car':car,'tv':tv,'radio':radio,'dawn':dawn,'hotel':hotel}[WHAT]()
