"""Pictures of web reel 146-cartbar: a delivery scooter seen from the side (it rides the end of the free delivery bar), a pizza and a strawberry cake, each on a clear ground.
python scripts/blender/deliverybar.py scooter|wheel|pizza|cake <samples> <percent> [out folder]"""
import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
WHAT,SPP,PCT=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);OUT=(sys.argv[4] if len(sys.argv)>4 else '.').rstrip('/')+'/';os.makedirs(OUT,exist_ok=True)
s=reset(800,800,SPP);s.render.resolution_percentage=PCT;s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='Standard'
bg=s.world.node_tree.nodes['Background'];bg.inputs[0].default_value=(1,.95,.88,1);bg.inputs[1].default_value=.45
def ball(r,l,sc,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=32,radius=r,location=l,rotation=rot);o=bpy.context.object;o.scale=sc;o.data.materials.append(m);o.data.shade_smooth();return o
def disc(name,r,h,l,m,rot=(math.pi/2,0,0),b=.03):
    o=lathe(name,[(0,-h/2),(r-b,-h/2),(r,-h/2+b),(r,h/2-b),(r-b,h/2),(0,h/2)],m=m,seg=96,sharp=50);o.location=l;o.rotation_euler=rot;return o
red=mat('red',(.80,.06,.03),.25,coat=1.,coat_r=.05);cream=mat('cream',(.78,.62,.42),.4);dk=mat('dk',(.02,.02,.025),.6);steel=mat('steel',(.55,.55,.58),.25,.9)
def wheel(x):
    bpy.ops.mesh.primitive_torus_add(major_radius=.40,minor_radius=.13,location=(x,0,.53),rotation=(math.pi/2,0,0),major_segments=96,minor_segments=24);o=bpy.context.object;o.data.materials.append(dk);o.data.shade_smooth()
    disc('hub',.32,.14,(x,0,.53),cream);disc('cap',.10,.24,(x,0,.53),steel)
if WHAT=='scooter':
    wheel(-1.15);wheel(1.25)
    def sweep(name,pts,r,m,rad=None): return tube(name,pts,r,m,seg=24,rad=rad)
    ball(.62,(-1.0,0,1.05),(1.35,.62,.72),red)                                              # tail
    b=rbox('floor',1.6,.62,.16,.08,red,b=.05,z0=.55);b.location.x=.10
    sweep('shield',[(.80,0,.62),(.98,0,1.0),(1.05,0,1.5),(.96,0,1.95)],.17,red);ball(.30,(1.25,0,.95),(1.25,.65,.55),red)
    sweep('fork',[(1.25,-.2,.55),(1.12,-.2,1.0)],.05,steel);sweep('bar',[(.95,0,1.9),(.86,0,2.2),(.62,-.22,2.28)],.055,steel);sweep('grip',[(.70,-.18,2.27),(.46,-.30,2.28)],.08,dk)
    ball(.17,(1.12,0,2.0),(1,.9,1),mat('lamp',(1,.85,.5),.2,emit=1.2,ecol=(1,.80,.42)));disc('mir',.13,.05,(.84,-.3,2.62),steel,(0,math.pi/2,0));sweep('ms',[(.86,-.1,2.2),(.84,-.3,2.6)],.02,steel)
    st=rbox('seat',1.15,.52,.18,.09,dk,b=.07,z0=1.42);st.location.x=-.62
    bx=rbox('box',1.15,.95,1.05,.10,mat('bx',(.90,.42,.03),.4,coat=.4),b=.05,z0=1.62);bx.location.x=-1.02
    ld=rbox('lid',1.22,1.02,.14,.10,mat('ld',(.70,.26,.02),.4),b=.05,z0=2.60);ld.location.x=-1.02
    # a small pizza slice as the sign on the box
    y=-.485;o=mesh('sl',[(-1.30,y,2.36),(-.74,y,2.36),(-1.02,y,1.84),(-1.30,y-.03,2.36),(-.74,y-.03,2.36),(-1.02,y-.03,1.84)],[(3,4,5),(0,2,1),(0,1,4,3),(1,2,5,4),(2,0,3,5)],[cream],smooth=False)
    for x,z in((-1.12,2.25),(-.92,2.22),(-1.02,2.05)): disc('p',.055,.03,(x,y-.04,z),red,b=.01)
    CAM=(3.7,1.42,0)
elif WHAT=='pizza':
    crust=mat('crust',(.72,.34,.09),.75);k=N(crust);tc=k.n('ShaderNodeTexCoord').outputs['Object'];nz=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':4.,'Detail':5.}).outputs[0];k.l(k.ramp(nz,[(.35,(.80,.44,.14)),(.62,(.42,.15,.03))]),k.b.inputs['Base Color']);k.bump(nz,.3,.05)
    ch=mat('cheese',(.95,.58,.12),.35,coat=.5);k=N(ch);tc=k.n('ShaderNodeTexCoord').outputs['Object'];nz=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':2.4,'Detail':4.}).outputs[0];k.l(k.ramp(nz,[(.40,(.92,.55,.12)),(.62,(.78,.26,.03))]),k.b.inputs['Base Color']);k.bump(nz,.4,.08)
    lathe('base',[(0,0),(1.75,0),(1.98,.10),(2.02,.26),(1.90,.40),(1.72,.36),(1.62,.24),(0,.24)],m=crust,seg=128);lathe('ch',[(0,.24),(1.66,.24),(1.62,.31),(1.3,.33),(0,.33)],m=ch,seg=128)
    pep=mat('pep',(.62,.05,.02),.4,coat=.5);gr=mat('gr',(.08,.30,.04),.5);rng=np.random.default_rng(4)
    for a,r in((.3,1.15),(1.35,1.2),(2.4,1.12),(3.45,1.2),(4.5,1.15),(5.5,1.2),(.9,.45),(3.0,.5),(5.0,.42)): disc('pp',.29,.09,(r*math.cos(a),r*math.sin(a),.36),pep,(rng.uniform(-.08,.08),rng.uniform(-.08,.08),0))
    for a,r in((.85,1.2),(1.9,1.1),(2.95,1.25),(4.0,1.1),(5.0,1.3),(6.0,.85),(2.1,.3)):
        o=ball(.20,(r*math.cos(a),r*math.sin(a),.40),(1.3,.62,.14),gr,(0,0,a*2))
    CAM=(4.5,.2,24)
elif WHAT=='cake':
    sp=mat('sponge',(.70,.38,.12),.85);cr=mat('icing',(.80,.62,.52),.4,coat=.3);pk=mat('pink',(.82,.22,.26),.35,coat=.6);st=mat('straw',(.80,.03,.03),.28,coat=.8);gr=mat('gr',(.07,.30,.05),.5);pl=mat('plate',(.22,.40,.50),.3,coat=.6)
    lathe('plate',[(0,0),(1.5,0),(2.15,.16),(2.15,.21),(1.5,.08),(0,.08)],m=pl,seg=128)
    lathe('c1',[(0,.08),(1.5,.08),(1.5,.62),(0,.62)],m=sp,seg=128,sharp=40);lathe('cc',[(0,.60),(1.53,.60),(1.57,.68),(1.53,.78),(0,.78)],m=cr,seg=128);lathe('c2',[(0,.76),(1.5,.76),(1.5,1.32),(0,1.32)],m=sp,seg=128,sharp=40)
    lathe('top',[(0,1.30),(1.55,1.30),(1.60,1.40),(1.52,1.54),(0,1.56)],m=pk,seg=128)
    for i in range(16):
        a=i*2*math.pi/16;h=.20+.16*abs(math.sin(i*2.3));o=ball(.15,(1.53*math.cos(a),1.53*math.sin(a),1.36-h/2),(1,1,.9+h*2),pk)
    for i in range(8):
        a=i*2*math.pi/8+.2;x,y=1.14*math.cos(a),1.14*math.sin(a);ball(.25,(x,y,1.62),(1,1,.55),cr);o=lathe('sb',[(0,.42),(.09,.38),(.20,.18),(.21,.05),(.12,-.04),(0,-.05)],m=st,seg=40,sharp=90);o.location=(x,y,1.76)
    ball(.30,(0,0,1.62),(1,1,.5),cr);o=lathe('sb',[(0,.60),(.12,.54),(.28,.25),(.30,.08),(.16,-.05),(0,-.06)],m=st,seg=48,sharp=90);o.location=(0,0,1.76)
    CAM=(4.7,.80,13)
area('k',(-4,-6,6),(0,0,.6),2.4,560,(1,.95,.86));area('f',(5,-5,2),(0,0,.6),4,130,(.80,.88,1));area('b',(2,5,5),(0,0,.6),3,340,(1,.85,.65))
c=camera(50);c.data.type='ORTHO';c.data.sensor_fit='HORIZONTAL';W,Z,E=CAM;c.data.ortho_scale=W;aim(c,(0,-30,Z+E),(0,0,Z))
s.render.filepath=OUT+WHAT+'.png';bpy.ops.render.render(write_still=True)
