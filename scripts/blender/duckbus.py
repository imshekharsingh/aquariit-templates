"""Pictures of web reel 154-duckbus: a street in the evening with a bus stop, the bus, and a rubber duck.
python scripts/blender/duckbus.py street|bus|duck <samples> <percent> [out folder]"""
import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
WHAT,SPP,PCT=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);OUT=(sys.argv[4] if len(sys.argv)>4 else '.').rstrip('/')+'/';os.makedirs(OUT,exist_ok=True)
s=reset(*{'street':(936,960),'bus':(1200,600),'duck':(600,600)}[WHAT],SPP);s.render.resolution_percentage=PCT;s.view_settings.view_transform='Standard'
if WHAT!='street': s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
bg=s.world.node_tree.nodes['Background'];bg.inputs[0].default_value=(1,.92,.84,1);bg.inputs[1].default_value=.40
def ball(r,l,sc,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=40,radius=r,location=l,rotation=rot);o=bpy.context.object;o.scale=sc;o.data.materials.append(m);o.data.shade_smooth();return o
def box(l,sz,m,b=.06):
    bpy.ops.mesh.primitive_cube_add(size=1,location=l);o=bpy.context.object;o.scale=sz;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(m)
    if b: q=o.modifiers.new('b','BEVEL');q.width=b;q.segments=5;o.data.shade_smooth()
    return o
def cyl(l,r,d,m,b=.03):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,location=l,rotation=(math.pi/2,0,0),vertices=72);o=bpy.context.object;o.data.materials.append(m);q=o.modifiers.new('b','BEVEL');q.width=b;q.segments=3;o.data.shade_smooth();return o
blk=mat('blk',(.012,.012,.016),.35,coat=.4);wht=mat('hl',(1,1,1),.2,emit=1,ecol=(1,1,1))
if WHAT=='duck':
    y=mat('y',(.86,.50,.02),.22,coat=.9);o=mat('o',(.84,.17,.02),.3,coat=.7)
    ball(1.25,(0,0,1.0),(1.18,1,.80),y);ball(.82,(-.42,-.12,2.28),(1,.96,.97),y);ball(.55,(1.22,0,1.45),(.75,.7,.55),y,(0,-.7,0))
    ball(.72,(.28,-1.0,1.10),(1,.32,.62),y,(0,-.25,0))
    ball(.34,(-1.22,-.22,2.16),(1.25,1.1,.34),o,(0,.12,0));ball(.30,(-1.16,-.22,2.02),(1.1,1.0,.26),o,(0,-.15,0))
    for dx,dy in((-.86,-.68),): ball(.13,(dx,dy,2.52),(.8,.6,1.15),blk);ball(.042,(dx-.05,dy-.09,2.60),(1,.6,1),wht)
    Z,W=1.52,3.7;P=(0,-30,Z+6)
elif WHAT=='bus':
    r=mat('r',(.62,.055,.03),.28,coat=.8);cr=mat('cr',(.70,.55,.34),.35,coat=.6);gl=mat('gl',(.70,.42,.16),.2,emit=.22,ecol=(1,.62,.25));fr=mat('fr',(.03,.05,.07),.3,coat=.5);tyre=mat('ty',(.018,.018,.022),.8);hub=mat('hub',(.45,.45,.48),.3,.7);lamp=mat('lp',(1,.8,.45),.2,emit=2.2,ecol=(1,.75,.38))
    box((0,0,1.75),(7.6,2.3,2.5),r,.32);box((0,-1.12,1.18),(7.45,.12,.22),cr,.04)
    for i in range(5): box((-2.95+i*1.28,-1.14,2.22),(1.08,.10,.92),fr,.10);box((-2.95+i*1.28,-1.19,2.22),(.94,.06,.78),gl,.08)
    box((3.10,-1.14,1.75),(.78,.10,1.95),fr,.10);box((3.10,-1.19,1.75),(.64,.06,1.80),gl,.06)
    heads=[(-2.95,(.46,.22,.10),(.03,.02,.015)),(-.39,(.74,.42,.25),(.20,.07,.02)),(.89,(.60,.33,.19),(.02,.015,.012))]
    for x,sk,hr in heads:
        a=mat('sk%f'%x,sk,.6);b=mat('hr%f'%x,hr,.6);ball(.21,(x,-1.24,2.17),(1,.35,1.1),a);ball(.22,(x-.03,-1.235,2.27),(1,.34,.8),b);ball(.30,(x,-1.235,1.87),(1,.2,.35),mat('to%f'%x,(.05,.25,.32),.7))
    for x in(-2.35,2.05): cyl((x,-1.02,.55),.62,.42,fr);cyl((x,-1.14,.52),.52,.42,tyre);cyl((x,-1.30,.52),.27,.16,hub)
    ball(.17,(3.78,-.8,.98),(.5,1,1),lamp);box((0,-1.10,2.90),(1.9,.12,.34),fr,.06)
    Z,W=1.62,8.4;P=(0,-30,Z+3)
else:
    road=mat('road',(.045,.05,.065),.85);pav=mat('pav',(.17,.17,.20),.85);kerb=mat('kerb',(.30,.29,.30),.8)
    box((0,2,-.15),(40,9,.3),road,0);box((0,8.5,.05),(40,4.2,.5),pav,.05);box((0,6.4,.08),(40,.25,.5),kerb,.05);box((0,-3.4,.05),(40,2.2,.5),pav,.05)
    wn=mat('wn',(.60,.34,.10),.4,emit=.30,ecol=(1,.55,.18));wd=mat('wd',(.05,.08,.12),.3,coat=.5);rng=np.random.default_rng(8)
    for x,w,h,c in((-6.0,3.6,7.2,(.30,.12,.09)),(-2.3,3.5,9.0,(.10,.20,.25)),(1.4,3.6,7.8,(.36,.22,.10)),(5.1,3.5,9.6,(.16,.12,.24))):
        box((x,12,h/2),(w,2,h),mat('h%f'%x,c,.85),.06);box((x,11.9,h+.12),(w+.25,2.2,.3),mat('rf%f'%x,tuple(q*.5 for q in c),.8),.05)
        for i in range(3):
            for j in range(int((h-2.6)//1.75)): box((x-1.1+1.1*i,10.98,2.9+1.75*j),(.62,.1,1.0),wn if rng.random()<.45 else wd,.05)
        box((x,10.98,1.05),(1.0,.1,1.7),wd,.06)
    pole=mat('pole',(.12,.13,.15),.4,.6);tube('p',[(-3.05,6.9,.2),(-3.05,6.9,4.4)],.07,pole);cyl((-3.05,6.8,4.6),.52,.10,mat('sg',(.62,.055,.03),.4,coat=.5));box((-3.05,6.73,4.6),(.62,.05,.30),mat('sb',(.75,.62,.42),.5),.03)
    sky=mat('sky',(.05,.09,.16),1,emit=.35,ecol=(.10,.16,.30));bpy.ops.mesh.primitive_plane_add(size=80,location=(0,20,10),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(sky)
    Z,W=4.3,9.4;P=(0,-30,Z+5)
k={'street':(820,(-7,-6,14),6),'bus':(1500,(-5,-10,10),4),'duck':(560,(-4,-6,7),2.6)}[WHAT]
area('k',k[1],(0,0,1),k[2],k[0],(1,.90,.76));area('f',(7,-9,4),(0,0,1),5,k[0]*.22,(.72,.82,1))
if WHAT!='street': area('b',(2,6,8),(0,0,1),3,k[0]*.5,(1,.85,.65))
c=camera(50);c.data.type='ORTHO';c.data.sensor_fit='HORIZONTAL';c.data.ortho_scale=W;aim(c,P,(0,0,Z))
s.render.filepath=OUT+WHAT+'.png';bpy.ops.render.render(write_still=True)
