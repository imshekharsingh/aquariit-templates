"""Pictures of web reel 147-cookiebar: a hotel pool from above the edge (the booking photo), a flamingo swim ring and a chocolate chip cookie, the last two on a clear ground.
python scripts/blender/poolcookie.py pool|ring|cookie <samples> <percent> [out folder]"""
import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
WHAT,SPP,PCT=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);OUT=(sys.argv[4] if len(sys.argv)>4 else '.').rstrip('/')+'/';os.makedirs(OUT,exist_ok=True)
s=reset(*((1000,560) if WHAT=='pool' else (800,800)),SPP);s.render.resolution_percentage=PCT;s.view_settings.view_transform='Standard'
if WHAT!='pool': s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
bg=s.world.node_tree.nodes['Background'];bg.inputs[0].default_value=(.42,.70,.95,1) if WHAT=='pool' else (1,.95,.88,1);bg.inputs[1].default_value=.8 if WHAT=='pool' else .45
def ball(r,l,sc,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=32,radius=r,location=l,rotation=rot);o=bpy.context.object;o.scale=sc;o.data.materials.append(m);o.data.shade_smooth();return o
def box(l,sc,m):
    bpy.ops.mesh.primitive_cube_add(size=1,location=l);o=bpy.context.object;o.scale=sc;o.data.materials.append(m);return o
if WHAT=='pool':
    w=mat('water',(.02,.42,.60),.08,coat=.4);k=N(w);tc=k.n('ShaderNodeTexCoord').outputs['Object'];v=k.n('ShaderNodeTexVoronoi',{'Vector':tc,'Scale':7.},feature='SMOOTH_F1').outputs[0];k.l(k.ramp(v,[(.05,(.01,.33,.52)),(.45,(.03,.50,.66)),(.75,(.30,.80,.86))]),k.b.inputs['Base Color']);nz=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':6.}).outputs[0];k.bump(nz,.3,.05)
    st=mat('stone',(.62,.50,.36),.8);wal=mat('wal',(.74,.62,.48),.8);hed=mat('hed',(.06,.24,.05),.9,sheen=.4);red=mat('red',(.72,.10,.04),.6);wd=mat('wd',(.42,.22,.09),.6);lin=mat('lin',(.78,.66,.50),.7);nav=mat('nav',(.03,.12,.28),.7)
    o=box((0,0,-.05),(16,9,.1),w);o.scale=(1,1,1);o.data.transform(__import__('mathutils').Matrix.Diagonal((16,9,.1,1)))
    box((0,6.0,.1),(22,3.2,.3),st);box((0,4.5,.2),(22,.5,.22),mat('edge',(.76,.64,.48),.6));box((0,9.2,2.2),(24,.5,4.6),wal)
    for x in(-7,-3.5,0,3.5,7): box((x,8.93,2.3),(1.5,.1,2.4),nav)
    rng=np.random.default_rng(2)
    for x in np.arange(-10,10.1,.8): ball(.62,(x,8.3,.6),(1,1,1+.25*rng.random()),hed)
    for x in(-4.6,3.2):
        box((x,6.0,.55),(1.0,2.3,.12),wd);box((x,6.0,.68),(.95,2.2,.14),lin);b=box((x,6.95,.98),(.95,.9,.14),lin);b.rotation_euler=(.75,0,0)
    for x in(-2.6,5.4):
        lathe('pole',[(0,0),(.06,0),(.06,3.0),(0,3.0)],m=wd,seg=24).location=(x,6.4,.2)
        u=lathe('umb',[(1.7,2.5),(1.2,2.85),(.6,3.12),(0,3.25)],m=red,seg=8,sharp=10);u.location=(x,6.4,.2)
    bpy.ops.object.light_add(type='SUN',rotation=(math.radians(48),0,math.radians(-38)));L=bpy.context.object.data;L.energy=2.7;L.angle=.02;L.color=(1,.90,.74)
    c=camera(35);aim(c,(0,-8.6,4.3),(0,3.4,.55))
else:
    if WHAT=='ring':
        pk=mat('pink',(.92,.20,.34),.22,coat=1.,coat_r=.06);dp=mat('deep',(.80,.09,.22),.3,coat=.8);wt=mat('wt',(.80,.68,.58),.35,coat=.5);bk=mat('bk',(.01,.01,.012),.1,coat=1.);or_=mat('or',(.95,.38,.03),.3,coat=.6)
        bpy.ops.mesh.primitive_torus_add(major_radius=1.15,minor_radius=.46,location=(0,0,.32),major_segments=128,minor_segments=40);o=bpy.context.object;o.data.materials.append(pk);o.data.shade_smooth()
        P=[(.95,-.30,.55),(1.35,-.36,1.05),(1.35,-.36,1.65),(1.02,-.36,2.12),(1.00,-.36,2.45),(1.25,-.36,2.68)]
        import numpy as _n
        t=_n.linspace(0,5,40);pts=[tuple(float(_n.interp(q,range(6),[p[i] for p in P])) for i in range(3)) for q in t]
        for _ in range(6): pts=[pts[0]]+[tuple((pts[i-1][j]+2*pts[i][j]+pts[i+1][j])/4 for j in range(3)) for i in range(1,len(pts)-1)]+[pts[-1]]
        tube('neck',pts,.25,pk,seg=32,rad=[1.25-.35*i/39 for i in range(40)])
        ball(.36,(1.28,-.36,2.66),(1.1,.95,.92),pk);tube('beak',[(1.55,-.36,2.66),(1.80,-.36,2.58),(1.92,-.36,2.40)],.15,or_,seg=24,rad=[1,.8,.35]);ball(.075,(1.92,-.36,2.38),(1,1,1.2),bk)
        ball(.075,(1.38,-.70,2.76),(1,.6,1.1),bk);ball(.022,(1.355,-.755,2.80),(1,1,1),mat('hl',(1,1,1),.2,emit=1,ecol=(1,1,1)))
        for i,a in enumerate((.35,.0,-.35)): ball(.50,(-1.15-.12*i,-.30+.2*i,.78+.24*i),(1.0,.35,.42),dp if i%2 else pk,(0,.5+a*.3,0))
        CAM=(4.6,1.32,14)
    else:
        ck=mat('cookie',(.62,.32,.11),.85);k=N(ck);tc=k.n('ShaderNodeTexCoord').outputs['Object'];nz=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':2.6,'Detail':6.}).outputs[0];k.l(k.ramp(nz,[(.35,(.70,.38,.14)),(.65,(.44,.19,.05))]),k.b.inputs['Base Color']);k.bump(nz,.7,.12)
        ch=mat('choc',(.09,.030,.012),.35,coat=.4);rng=np.random.default_rng(7)
        o=lathe('ck',[(0,0),(1.5,0),(1.86,.12),(1.95,.30),(1.82,.50),(1.3,.62),(0,.66)],m=ck,seg=160)
        for v in o.data.vertices:
            a=math.atan2(v.co.y,v.co.x);f=1+.018*math.sin(5*a+1)+.014*math.sin(9*a);v.co.x*=f;v.co.y*=f
        for i in range(13):
            a=i*2.4;r=.42*math.sqrt(i+.3);ball(.22+.06*rng.random(),(r*math.cos(a),r*math.sin(a),.60),(1.1,.9,.55),ch,(0,0,a))
        CAM=(4.4,.3,40)
    area('k',(-4,-6,6),(0,0,.6),2.4,540,(1,.95,.86));area('f',(5,-5,2),(0,0,.6),4,130,(.80,.88,1));area('b',(2,5,5),(0,0,.6),3,340,(1,.85,.65))
    c=camera(50);c.data.type='ORTHO';c.data.sensor_fit='HORIZONTAL';W,Z,E=CAM;c.data.ortho_scale=W;aim(c,(0,-30,Z+E),(0,0,Z))
s.render.filepath=OUT+WHAT+'.png';bpy.ops.render.render(write_still=True)
