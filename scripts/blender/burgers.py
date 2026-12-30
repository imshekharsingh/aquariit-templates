"""Pictures of web reel 153-burgerstairs: three burgers that get taller, the same with something added, an onion ring and a cherry tomato, each on a clear ground.
python scripts/blender/burgers.py b1|b2|b3|b4|b5|b6|tom|ring <samples> <percent> [out folder]"""
import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
WHAT,SPP,PCT=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);OUT=(sys.argv[4] if len(sys.argv)>4 else '.').rstrip('/')+'/';os.makedirs(OUT,exist_ok=True)
s=reset(600,600,SPP);s.render.resolution_percentage=PCT;s.view_settings.view_transform='Standard';s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
bg=s.world.node_tree.nodes['Background'];bg.inputs[0].default_value=(1,.95,.88,1);bg.inputs[1].default_value=.45
def ball(r,l,sc,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=40,radius=r,location=l,rotation=rot);o=bpy.context.object;o.scale=sc;o.data.materials.append(m);o.data.shade_smooth();return o
bun=mat('bun',(.58,.23,.055),.42,coat=.35);seed=mat('seed',(.80,.62,.36),.5);crumb=mat('crumb',(.72,.48,.22),.8)
meat=mat('meat',(.13,.045,.02),.75,coat=.2);chs=mat('chs',(.86,.42,.03),.35,coat=.4);let=mat('let',(.16,.42,.05),.5,coat=.3);tomm=mat('tom',(.66,.045,.02),.22,coat=.9);oni=mat('oni',(.62,.40,.62),.35,coat=.5);pic=mat('pic',(.10,.24,.02),.35,coat=.5);pin=mat('pin',(.42,.56,.12),.4,coat=.5);grn=mat('grn',(.08,.26,.04),.6)
rng=np.random.default_rng(4)
def disc(r,z,h,m,e=.05): lathe('d',[(0,z),(r-e,z),(r,z+e),(r,z+h-e),(r-e,z+h),(0,z+h)],m=m,seg=96)
def wavy(r0,r1,z,amp,k,m,n=180,q=8):
    v=[];f=[]
    for i in range(n):
        a=2*math.pi*i/n
        for j in range(q+1): t=j/q;r=r0+(r1-r0)*t;v.append((r*math.cos(a),r*math.sin(a),z+amp*t*t*math.sin(k*a)+amp*.4*t*math.sin(k*1.7*a+1)-.10*t*t))
    for i in range(n):
        for j in range(q): a,b=i*(q+1)+j,((i+1)%n)*(q+1)+j;f.append((a,b,b+1,a+1))
    o=mesh('wv',v,f,(m,));sd=o.modifiers.new('s','SOLIDIFY');sd.thickness=.05
def cheese(z):
    L=1.30;n=24;v=[];f=[]
    for i in range(n+1):
        for j in range(n+1):
            x=-L+2*L*i/n;y=-L+2*L*j/n;r=math.hypot(x,y);d=max(0,r-1.22);v.append((x,y,z-.9*d*d*2-.35*d))
    for i in range(n):
        for j in range(n): a=i*(n+1)+j;f.append((a,a+n+1,a+n+2,a+1))
    o=mesh('ch',v,f,(chs,));o.rotation_euler[2]=math.radians(38);sd=o.modifiers.new('s','SOLIDIFY');sd.thickness=.08
def ring(z,r=1.0): 
    for q,m in((r,oni),(r*.74,oni)): 
        bpy.ops.mesh.primitive_torus_add(major_radius=q,minor_radius=.10,location=(0,0,z),major_segments=96);bpy.context.object.data.materials.append(m)
def burger(L):
    z=0;disc(1.28,0,.38,bun,.14);z=.38
    for w in L:
        if w=='beef': disc(1.30,z,.36,meat,.14);z+=.36
        elif w=='cheese': cheese(z+.03);z+=.08
        elif w=='lettuce': wavy(.5,1.48,z+.10,.10,11,let);z+=.17
        elif w=='tomato':
            for a in(.3,2.4,4.5): 
                o=lathe('t',[(0,0),(.60,0),(.66,.06),(.60,.14),(0,.14)],m=tomm,seg=64);o.location=(math.cos(a)*.62,math.sin(a)*.62,z)
            z+=.15
        elif w=='pickle':
            for i in range(7):
                a=i*.898+.25;o=lathe('p',[(0,0),(.36,0),(.42,.05),(.36,.11),(0,.11)],m=pic,seg=48);o.location=(math.cos(a)*1.02,math.sin(a)*1.02,z+.03);o.rotation_euler=(0,0,a)
                o=lathe('pi',[(0,.108),(.33,.108),(.33,.118),(0,.118)],m=pin,seg=48);o.location=(math.cos(a)*1.02,math.sin(a)*1.02,z+.03)
            z+=.17
        elif w=='onion': ring(z+.10,1.18);z+=.20
    lathe('top',[(0,z),(1.20,z),(1.32,z+.10),(1.30,z+.32),(1.08,z+.66),(.70,z+.88),(.30,z+.97),(0,z+.99)],m=bun,seg=128)
    for i in range(46):
        a=rng.uniform(0,6.28);r=1.12*math.sqrt(rng.uniform(0,.85));h=float(np.interp(r,[0,.30,.70,1.08,1.30],[.99,.97,.88,.66,.32]));ball(.055,(r*math.cos(a),r*math.sin(a),z+h+.01),(.7,1.25,.45),seed,(0,r*.5,a))
    return z+1
if WHAT=='tom': ball(1.15,(0,0,1.2),(1,1,.94),tomm);[ball(.42,(math.cos(a)*.34,math.sin(a)*.34,2.24),(1,.34,.16),grn,(0,.25,a)) for a in np.linspace(0,5.03,5)];tube('st',[(0,0,2.2),(.06,0,2.62)],.07,grn);Z=1.3;W=3.0
elif WHAT=='ring': ring(1.0,1.18);Z=1.0;W=3.3
else: burger({'b1':['beef'],'b2':['lettuce','beef','cheese'],'b3':['lettuce','beef','cheese','tomato','beef','pickle'],'b5':['beef','cheese'],'b6':['beef','cheese','onion'],'b4':['lettuce','beef','cheese','tomato','beef','pickle','onion']}[WHAT]);Z=1.42;W=3.75
area('k',(-4,-6,7),(0,0,1),2.6,620,(1,.94,.84));area('f',(5,-5,3),(0,0,1),4,150,(.80,.88,1));area('b',(2,5,6),(0,0,1),3,380,(1,.85,.65))
c=camera(50);c.data.type='ORTHO';c.data.sensor_fit='HORIZONTAL';c.data.ortho_scale=W;aim(c,(0,-30,Z+9),(0,0,Z))
s.render.filepath=OUT+WHAT+'.png';bpy.ops.render.render(write_still=True)
