"""Pictures of web reel 148-noheads: a family photo at New Year (Mum, Leo and Nana in their jumpers) the dog Leo holds and his arms, each on its own clear ground.
python scripts/blender/familyphoto.py family|dog|arms <samples> <percent> [out folder]"""
import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
WHAT,SPP,PCT=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);OUT=(sys.argv[4] if len(sys.argv)>4 else '.').rstrip('/')+'/';os.makedirs(OUT,exist_ok=True)
s=reset(936,1248,SPP);s.render.resolution_percentage=PCT;s.view_settings.view_transform='Standard'
if WHAT!='family': s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
bg=s.world.node_tree.nodes['Background'];bg.inputs[0].default_value=(1,.95,.88,1);bg.inputs[1].default_value=.40
def ball(r,l,sc,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=40,radius=r,location=l,rotation=rot);o=bpy.context.object;o.scale=sc;o.data.materials.append(m);o.data.shade_smooth();return o
def curve(P,n=48,it=8):
    t=np.linspace(0,len(P)-1,n);p=[tuple(float(np.interp(q,range(len(P)),[a[i] for a in P])) for i in range(3)) for q in t]
    for _ in range(it): p=[p[0]]+[tuple((p[i-1][j]+2*p[i][j]+p[i+1][j])/4 for j in range(3)) for i in range(1,len(p)-1)]+[p[-1]]
    return p
blk=mat('blk',(.008,.008,.01),.08,coat=1.);wht=mat('hl',(1,1,1),.2,emit=1,ecol=(1,1,1))
def eye(x,y,z,r=.09): ball(r,(x,y,z),(1,.6,1.2),blk);ball(r*.28,(x-r*.3,y-r*.62,z+r*.5),(1,.6,1),wht)
SK={'mum':(.74,.40,.22),'leo':(.46,.22,.10),'nana':(.80,.48,.32)};HR={'mum':(.10,.035,.012),'leo':(.012,.009,.008),'nana':(.33,.32,.36)}
SH={'mum':((.80,.30,.04),(.72,.58,.36)),'leo':((.05,.34,.20),(.74,.62,.40)),'nana':((.42,.12,.46),(.78,.46,.10))}
def head(w,X,Z):
    sk=mat('skin'+w,SK[w],.55,sheen=.2);hr=mat('hair'+w,HR[w],.5,sheen=.4);B=lambda r,l,sc,m,rot=(0,0,0):ball(r,(X+l[0],l[1],Z+l[2]),sc,m,rot)
    B(1.0,(0,0,.1),(.96,.92,1.06),sk)
    for sx in(-1,1):
        eye(X+sx*.34,-.89,Z+.15,.10);B(.18,(sx*.96,0,.05),(.5,.8,1),sk);tube('br',[(X+sx*.20,-.93,Z+.42),(X+sx*.34,-.92,Z+.47),(X+sx*.50,-.85,Z+.43)],.035,hr);B(.16,(sx*.55,-.80,-.16),(1,.3,.7),mat('ch',(.85,.26,.20),.6))
    B(.10,(0,-.97,-.02),(1,.8,.9),sk);tube('mo',curve([(X-.28,-.86,Z-.26),(X-.12,-.92,Z-.42),(X+.12,-.92,Z-.42),(X+.28,-.86,Z-.26)]),.035,mat('mo',(.35,.03,.02),.5))
    if w=='mum':
        B(1.06,(0,.20,.24),(1.02,.92,1.0),hr);B(.60,(-.42,-.52,.72),(1.1,.55,.55),hr,(0,.5,0));B(.55,(.48,-.50,.74),(1,.5,.5),hr,(0,-.6,0));B(.36,(0,.45,1.24),(1,1,.8),hr)
    elif w=='leo':
        rng=np.random.default_rng(5)
        for i in range(60):
            a=rng.uniform(0,6.28);h=rng.uniform(.35,1.5);x,y,z=math.cos(a)*math.cos(h),math.sin(a)*math.cos(h),math.sin(h)
            if y<-.55 and z<.72: continue
            B(.27,(x*.93,y*.92+.05,z*.95+.16),(1,1,1),hr)
    else:
        B(1.05,(0,.22,.26),(1.03,.92,.98),hr)
        for i in range(9): a=math.pi*(.08+.84*i/8);B(.26,(math.cos(a)*.92,-.42,.34+math.sin(a)*.64),(1,1,1),hr)
        g=mat('glass',(.75,.42,.05),.25,.7)
        for sx in(-1,1):
            bpy.ops.mesh.primitive_torus_add(major_radius=.25,minor_radius=.03,location=(X+sx*.34,-1.0,Z+.14),rotation=(math.pi/2,0,0),major_segments=64);bpy.context.object.data.materials.append(g)
        tube('gb',[(X-.09,-1.02,Z+.17),(X+.09,-1.02,Z+.17)],.028,g)
def body(w,X,Z):   # Z = centre of the head; the jumper starts under the chin
    a,b=(mat('sh%s%d'%(w,i),c,.75,sheen=.5) for i,c in enumerate(SH[w]));sk=bpy.data.materials['skin'+w]
    lathe('neck',[(0,-1.5),(.34,-1.5),(.34,-.7),(0,-.7)],m=sk,seg=48).location=(X,0,Z)
    R=[(.40,-1.16),(.62,-1.24),(.92,-1.50),(1.05,-1.95),(1.06,-2.6),(1.04,-3.3),(1.05,-4.1),(1.08,-4.75),(1.00,-4.92)]
    lathe('jumper',R+[(0,-4.92)],m=a,seg=96).location=(X,.05,Z)
    r=lambda z:float(np.interp(-z,[-q[1] for q in R],[q[0] for q in R]))
    bpy.ops.mesh.primitive_torus_add(major_radius=.42,minor_radius=.13,location=(X,0,Z-1.17),major_segments=72);bpy.context.object.data.materials.append(b)
    for z in((-1.95,-2.55,-3.15,-3.75,-4.35) if w!='leo' else (-1.95,)):
        if w=='nana':   # little dots
            for i in range(9): q=math.pi+math.pi*(i+.5*(int(-z*10)%4>1)+.25)/9;ball(.12,(X+math.cos(q)*r(z),.05+math.sin(q)*r(z),Z+z),(1,1,1),b)
        else: lathe('stripe',[(r(z-.11)+.0,z-.11),(r(z-.11)+.025,z-.10),(r(z+.11)+.025,z+.10),(r(z+.11),z+.11)],m=b,seg=96).location=(X,.05,Z)
    tr=mat('tr'+w,{'mum':(.06,.10,.20),'leo':(.30,.18,.08),'nana':(.10,.20,.24)}[w],.8)
    for sx in(-1,1): lathe('leg',[(0,-9),(.46,-9),(.52,-4.8),(0,-4.8)],m=tr,seg=48).location=(X+sx*.52,.05,Z)
    if w!='leo':
        for sx in(-1,1):
            p=curve([(X+sx*.92,.05,Z-1.75),(X+sx*1.22,-.1,Z-2.7),(X+sx*1.10,-.45,Z-3.6)]);tube('arm',p,.31,a,seg=28);ball(.30,p[-1],(1,1,1),sk);ball(.33,p[-4],(1,1,.55),b)
HZ=7.30
if WHAT=='family':
    for w,X,Z in(('mum',-2.32,HZ),('leo',0,HZ+.08),('nana',2.32,HZ-.05)): head(w,X,Z);body(w,X,Z)
    wall=mat('wall',(.16,.36,.42),.9);bpy.ops.mesh.primitive_plane_add(size=40,location=(0,3.2,5),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(wall)
    fl=mat('fl',(.24,.11,.05),.6);bpy.ops.mesh.primitive_plane_add(size=40,location=(0,0,-1));bpy.context.object.data.materials.append(fl)
    pan=mat('pan',(.11,.27,.32),.8);bpy.ops.mesh.primitive_cube_add(size=1,location=(0,3.1,1.3));o=bpy.context.object;o.scale=(40,.12,4.6);o.data.materials.append(pan)
    wire=mat('wire',(.02,.05,.05),.7);p=curve([(-5,2.6,9.2),(-2.4,2.6,8.75),(0,2.6,9.35),(2.4,2.6,8.75),(5,2.6,9.2)],72);tube('w',p,.03,wire)
    for i,q in enumerate(p[4:-4:5]):
        c=[(1,.55,.12),(.95,.16,.10),(.20,.65,.45)][i%3];ball(.15,(q[0],q[1]-.03,q[2]-.2),(1,1,1.35),mat('bulb%d'%i,c,.3,emit=1.1,ecol=c))
elif WHAT=='dog':
    fur=mat('fur',(.62,.30,.09),.8,sheen=.6);cr=mat('crm',(.76,.58,.36),.8,sheen=.5);dk=mat('ear',(.22,.075,.025),.8,sheen=.6);pk=mat('tong',(.80,.18,.18),.4,coat=.5);Z=4.72
    ball(.95,(0,-1.35,Z-1.05),(.92,.75,1.12),fur);ball(.62,(0,-1.75,Z-1.0),(.9,.7,1.05),cr)
    ball(.86,(0,-1.75,Z+.30),(1.08,.92,.98),fur);ball(.30,(0,-2.40,Z+.62),(.55,.5,1.5),cr);ball(.46,(0,-2.42,Z+.06),(1.05,.80,.78),cr)
    ball(.17,(0,-2.80,Z+.24),(1.25,.8,.85),blk);ball(.05,(-.06,-2.93,Z+.31),(1.4,.5,.7),wht)
    for sx in(-1,1):
        eye(sx*.36,-2.46,Z+.48,.115);ball(.44,(sx*.93,-1.75,Z+.28),(.48,.62,1.35),dk,(0,sx*-.28,0));tube('dm',curve([(0,-2.80,Z+.02),(sx*.10,-2.80,Z-.10),(sx*.27,-2.68,Z-.04)]),.028,blk)
        tube('br',[(sx*.26,-2.50,Z+.73),(sx*.38,-2.46,Z+.77),(sx*.49,-2.38,Z+.74)],.03,dk)
        ball(.25,(sx*.42,-2.95,Z-.98),(.95,.9,1.0),cr)
    ball(.15,(0,-2.72,Z-.20),(.9,.5,1.3),pk)
    for sx in(-1,1): ball(.30,(sx*.44,-1.75,2.55),(.8,.9,1.5),fur);ball(.24,(sx*.44,-1.95,2.18),(1.0,1.1,.75),cr)
else:
    a=mat('shl',SH['leo'][0],.75,sheen=.5);b=mat('shl2',SH['leo'][1],.75,sheen=.5);sk=mat('skl',SK['leo'],.55)
    for sx,P in((1,[(.84,-.05,5.52),(1.20,-.35,4.95),(1.34,-1.0,4.25),(1.20,-1.9,3.62),(.55,-2.45,3.38),(-.20,-2.55,3.36)]),(-1,[(-.84,-.05,5.52),(-1.20,-.35,4.95),(-1.34,-1.0,4.15),(-1.20,-2.0,3.42),(-.45,-2.85,3.12),(.45,-2.95,3.14)])):
        p=curve(P,64,14);tube('arm',p,.31,a,seg=36,rad=[.72+.28*min(1,i/14) for i in range(64)]);q=p[-1];ball(.31,(q[0]-sx*.14,q[1],q[2]),(1.15,.9,.9),sk);tube('cuff',[p[-6],p[-4],p[-2]],.35,b,seg=36)
area('k',(-5,-8,12),(0,0,5.5),3.4,1500,(1,.93,.82));area('f',(7,-7,5),(0,0,5),5,420,(.80,.88,1));area('b',(3,2.4,11.5),(0,0,7),3,300,(1,.85,.65))
c=camera(50);c.data.type='ORTHO';c.data.sensor_fit='HORIZONTAL';c.data.ortho_scale=7.2;aim(c,(0,-30,5.4),(0,0,4.8))
s.render.filepath=OUT+WHAT+'.png';bpy.ops.render.render(write_still=True)
