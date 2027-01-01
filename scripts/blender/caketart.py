"""Pictures of web reel 155-pricetorn: a cherry cake and a lemon tart, each on a clear ground.
python scripts/blender/caketart.py cake|tart <samples> <percent> [out folder]"""
import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
WHAT,SPP,PCT=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);OUT=(sys.argv[4] if len(sys.argv)>4 else '.').rstrip('/')+'/';os.makedirs(OUT,exist_ok=True)
s=reset(600,600,SPP);s.render.resolution_percentage=PCT;s.view_settings.view_transform='Standard';s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
bg=s.world.node_tree.nodes['Background'];bg.inputs[0].default_value=(1,.95,.88,1);bg.inputs[1].default_value=.42
def ball(r,l,sc,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=40,radius=r,location=l,rotation=rot);o=bpy.context.object;o.scale=sc;o.data.materials.append(m);o.data.shade_smooth();return o
def swirl(x,y,z,m,r=.24):   # a piped blob of cream
    v=[];f=[];N,Q=48,14
    for j in range(Q+1):
        t=j/Q;R=r*(1-t)**.75*(1.05 if j else .9)
        for i in range(N): a=2*math.pi*i/N;q=R*(1+.16*math.cos(6*a));v.append((x+q*math.cos(a+t*2.2),y+q*math.sin(a+t*2.2),z+t*r*1.55))
    for j in range(Q):
        for i in range(N): f.append((j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i))
    mesh('sw',v,f,(m,))
cream=mat('cream',(.74,.56,.42),.45,coat=.3);plate=mat('pl',(.16,.30,.36),.25,coat=.8)
lathe('plate',[(0,0),(1.2,0),(1.75,.12),(1.78,.17),(1.70,.17),(1.2,.07),(0,.07)],m=plate,seg=128)
if WHAT=='cake':
    choc=mat('ch',(.10,.032,.014),.55,coat=.3);gl=mat('gl',(.16,.012,.02),.12,coat=1.);red=mat('red',(.46,.008,.02),.10,coat=1.);st=mat('st',(.10,.20,.04),.5)
    z=.09
    for h,m in((.42,choc),(.13,cream),(.42,choc),(.13,cream)): lathe('l',[(0,z),(1.24,z),(1.28,z+.04),(1.28,z+h-.04),(1.24,z+h),(0,z+h)],m=m,seg=128);z+=h
    lathe('gl',[(0,z),(1.30,z-.02),(1.35,z+.06),(1.28,z+.16),(0,z+.17)],m=gl,seg=128)
    for i in range(16):
        a=2*math.pi*i/16;d=.16+.20*((i*7)%5)/4;tube('dr',[(1.31*math.cos(a),1.31*math.sin(a),z+.06),(1.35*math.cos(a),1.35*math.sin(a),z-d*.6),(1.34*math.cos(a),1.34*math.sin(a),z-d-.10)],.085,gl);ball(.095,(1.34*math.cos(a),1.34*math.sin(a),z-d-.10),(1,1,1.1),gl)
    z+=.16
    for i in range(8): a=2*math.pi*i/8+.2;swirl(1.0*math.cos(a),1.0*math.sin(a),z,cream,.27);ball(.19,(1.0*math.cos(a),1.0*math.sin(a),z+.50),(1,1,.95),red);tube('st',[(1.0*math.cos(a),1.0*math.sin(a),z+.66),(1.0*math.cos(a)+.06,1.0*math.sin(a),z+.86),(1.0*math.cos(a)+.18,1.0*math.sin(a),z+1.02)],.018,st)
    Z=1.12
else:
    cr=mat('cr',(.60,.30,.10),.65);lem=mat('lem',(.86,.56,.03),.10,coat=1.);lf=mat('lf',(.09,.28,.05),.45,coat=.3);pith=mat('pt',(.80,.66,.30),.5);pulp=mat('pu',(.86,.50,.02),.15,coat=1.)
    n=180;v=[];f=[]
    for i in range(n):
        a=2*math.pi*i/n;w=1+.028*math.cos(22*a)
        for r,z in((1.12,.09),(1.38*w,.62),(1.42*w,.70),(1.30*w,.70),(1.22,.56)): v.append((r*math.cos(a),r*math.sin(a),z))
    for i in range(n):
        for j in range(4): a,b=i*5+j,((i+1)%n)*5+j;f.append((a,b,b+1,a+1))
    mesh('crust',v,f,(cr,));lathe('fill',[(0,.3),(1.24,.3),(1.27,.60),(1.18,.655),(0,.67)],m=lem,seg=128)
    for i in range(9): a=2*math.pi*i/9+.1;swirl(.98*math.cos(a),.98*math.sin(a),.65,cream,.24)
    for x,y,rx,rz in((-.18,-.10,1.15,.2),(.30,.12,1.05,-.4)):
        g=[lathe('s',[(0,-.05),(.40,-.05),(.44,0),(.40,.05),(0,.05)],m=lem,seg=72),lathe('s2',[(0,-.056),(.36,-.056),(.36,.056),(0,.056)],m=pith,seg=72)]
        for k in range(8):
            a=2*math.pi*k/8;o=ball(.10,(0,0,0),(1.25,.95,.62),pulp);o.location=(math.cos(a)*.20,math.sin(a)*.20,0);o.rotation_euler=(0,0,a);g.append(o)
        e=bpy.data.objects.new('e',None);link(e)
        for o in g: o.parent=e
        e.location=(x,y,1.02);e.rotation_euler=(rx,0,rz)
    for q in(-.5,.5): ball(.26,(.62*q-.05,-.42,.78),(1.2,.5,.12),lf,(.4,-.3,q*2.2))
    Z=.78
area('k',(-4,-6,7),(0,0,.8),2.6,600,(1,.94,.84));area('f',(5,-5,3),(0,0,.8),4,150,(.80,.88,1));area('b',(2,5,6),(0,0,.8),3,380,(1,.85,.65))
c=camera(50);c.data.type='ORTHO';c.data.sensor_fit='HORIZONTAL';c.data.ortho_scale=3.75;aim(c,(0,-30,Z+14),(0,0,Z))
s.render.filepath=OUT+WHAT+'.png';bpy.ops.render.render(write_still=True)
