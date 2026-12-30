"""Pictures of web reel 145-cutdot: a ginger cat (its photo backdrop is drawn by the reel) and a New Year hat, each on a clear ground.
python scripts/blender/partycat.py cat|blink|hat <samples> <percent> [out folder]"""
import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
WHAT,SPP,PCT=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);OUT=(sys.argv[4] if len(sys.argv)>4 else '.').rstrip('/')+'/';os.makedirs(OUT,exist_ok=True)
s=reset(800,800,SPP);s.render.resolution_percentage=PCT;s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='Standard'
bg=s.world.node_tree.nodes['Background'];bg.inputs[0].default_value=(1,.95,.88,1);bg.inputs[1].default_value=.45
def ball(r,l,sc,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=40,radius=r,location=l,rotation=rot);o=bpy.context.object;o.scale=sc;o.data.materials.append(m);o.data.shade_smooth();return o
if WHAT in('cat','blink'):
    fur=mat('fur',(.86,.30,.05),.75,sheen=.6);k=N(fur);tc=k.n('ShaderNodeTexCoord').outputs['Object']
    w=k.n('ShaderNodeTexWave',{'Vector':tc,'Scale':1.15,'Distortion':2.2,'Detail':1.5},bands_direction='X').outputs[1];k.l(k.ramp(w,[(.62,(.88,.34,.06)),(.80,(.60,.16,.02))]),k.b.inputs['Base Color']);nz=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':38.,'Detail':3.}).outputs[0];k.bump(nz,.25,.03)
    cream=mat('cream',(.74,.52,.32),.85,sheen=.5);pink=mat('pink',(.90,.32,.30),.5);blk=mat('blk',(.006,.006,.008),.06,coat=1.);wht=mat('wht',(1,1,1),.2,emit=.6,ecol=(1,1,1));iris=mat('iris',(.20,.62,.20),.12,coat=1.);dark=mat('dark',(.20,.06,.02),.8)
    ball(1.25,(0,.3,-1.9),(1.05,.9,1.25),fur);ball(.75,(0,-.52,-1.55),(1,.6,1.1),cream)
    ball(1.12,(0,0,.05),(1.12,1,.94),fur)
    for sx in(-1,1):
        v=[];n=24     # ears: a soft cone
        e=lathe('ear',[(0,0),(.50,0),(.42,.30),(.24,.66),(.07,.90),(0,.93)],m=fur,seg=48,sharp=80);e.location=(sx*.68,.05,.68);e.scale=(1,.55,1);e.rotation_euler=(0,sx*.36,0)
        e=lathe('eari',[(0,0),(.33,0),(.27,.24),(.14,.52),(0,.70)],m=pink,seg=48,sharp=80);e.location=(sx*.70,-.13,.74);e.scale=(1,.42,1);e.rotation_euler=(.06,sx*.36,0)
        ball(.36,(sx*.24,-.93,-.30),(1.05,.8,.78),cream)
        if WHAT=='cat':
            ball(.27,(sx*.44,-.93,.18),(1,.5,1.08),iris);ball(.17,(sx*.42,-1.03,.18),(.85,.4,1.2),blk);ball(.055,(sx*.42-.06,-1.10,.28),(1,.5,1),wht)
        else: tube('lid',[(sx*.45+.22*math.cos(a),-1.0-.02*math.sin(a),.12+.13*math.sin(a)) for a in np.linspace(.1,math.pi-.1,16)],.032,dark)
        for i in(-1,0,1): tube('wh',[(sx*.42,-1.12,-.30+i*.07),(sx*1.0,-1.16,-.26+i*.15),(sx*1.45,-1.0,-.30+i*.22)],.011,wht,rad=[1,.8,.2])
    ball(.10,(0,-1.20,-.12),(1.25,.7,.8),pink)
    for sx in(-1,1): tube('m',[(0,-1.21,-.20),(0,-1.215,-.28),(sx*.09,-1.205,-.36),(sx*.20,-1.17,-.34)],.018,dark)
    ball(.30,(0,-.80,-.62),(1.1,.7,.55),cream)
elif WHAT=='hat':
    m=mat('hat',(.12,.10,.50),.35,coat=.6);k=N(m);tc=k.n('ShaderNodeTexCoord').outputs['Object'];sp=k.n('ShaderNodeSeparateXYZ',{'Vector':tc});a=k.math('ARCTAN2',sp.outputs[1],sp.outputs[0]);f=k.math('FRACT',k.math('ADD',k.math('MULTIPLY',a,6/6.2832),k.math('MULTIPLY',sp.outputs[2],1.1)))
    k.l(k.ramp(f,[(.48,(.03,.16,.62)),(.50,(1.,.62,.03))]),k.b.inputs['Base Color'])
    lathe('hat',[(0,0),(.70,0),(.70,.03),(.02,1.9),(0,1.9)],m=m,seg=160,sharp=60);gold=mat('gold',(1,.62,.03),.3,.3,coat=1.)
    rng=np.random.default_rng(3);bpy.ops.mesh.primitive_torus_add(major_radius=.70,minor_radius=.07,location=(0,0,.03),major_segments=120,minor_segments=24);o=bpy.context.object;o.data.materials.append(gold);o.data.shade_smooth()
    p=mat('pom',(.92,.05,.05),.8,sheen=.6)
    for i in range(70): 
        d=Vector(rng.normal(size=3)).normalized();ball(.12,Vector((0,0,1.96))+d*.17,(1,1,1),p)
else:
    red=mat('red',(.88,.035,.03),.25,coat=1.,coat_r=.05);ball(1.,(0,0,0),(1,.55,1),red)
area('k',(-4,-6,5),(0,0,0),2.4,520,(1,.95,.86));area('f',(5,-5,1),(0,0,0),4,130,(.80,.88,1));area('b',(2,5,4),(0,0,0),3,380,(1,.85,.65))
c=camera(50);c.data.type='ORTHO';c.data.sensor_fit='HORIZONTAL';W,Z={'cat':(3.6,-.2),'blink':(3.6,-.2),'hat':(2.6,1.05),'dot':(2.1,0)}[WHAT];c.data.ortho_scale=W;aim(c,(0,-30,Z+(2.5 if WHAT=='hat' else 0)),(0,0,Z))
s.render.filepath=OUT+WHAT+'.png';bpy.ops.render.render(write_still=True)
