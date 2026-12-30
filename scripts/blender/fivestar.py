"""Pictures of web reel 144-splitstars: a small seaside hotel (one still) and a glossy gold star on a clear ground.
python scripts/blender/fivestar.py hotel|star <samples> <percent> [out folder]"""
import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
WHAT,SPP,PCT=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);OUT=(sys.argv[4] if len(sys.argv)>4 else '.').rstrip('/')+'/';os.makedirs(OUT,exist_ok=True)
rng=np.random.default_rng(5)
def sun(e,d,col=(1,.88,.70),a=.03):
    l=bpy.data.lights.new('sun','SUN');l.energy=e;l.angle=a;l.color=col;o=link(bpy.data.objects.new('sun',l));o.rotation_mode='QUATERNION';o.rotation_quaternion=Vector(d).to_track_quat('-Z','Y')
if WHAT=='star':
    s=reset(400,400,SPP);s.render.resolution_percentage=PCT;s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='Standard';s.view_settings.look='None'
    bg=s.world.node_tree.nodes['Background'];bg.inputs[0].default_value=(1,.93,.80,1);bg.inputs[1].default_value=.55
    m=mat('gold',(1.,.43,.004),.30,.0,coat=1.,coat_r=.06)
    # a rounded five-pointed star, puffed in the middle
    P=[]
    for i in range(10):
        a=math.pi/2+i*math.pi/5;r=1. if i%2==0 else .56;P.append(Vector((r*math.cos(a),r*math.sin(a))))
    Q=[]
    for i,p in enumerate(P):
        a,b=P[i-1],P[(i+1)%10];k=.24 if i%2==0 else .10;u,v=p+(a-p)*k,p+(b-p)*k
        for t in np.linspace(0,1,12): Q.append((1-t)**2*u+2*t*(1-t)*p+t*t*v)
    n=len(Q);v=[];L=26
    for j in range(L):
        q=j/(L-1);h=.30*math.sqrt(max(0,1-(1-q)**2.2));sc=1-q
        for p in Q: v.append((p[0]*sc,-h,p[1]*sc))
    f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(L-1) for i in range(n)];o=mesh('star',v,f,[m],sharp=60)
    area('k',(-3,-4,5),(0,0,0),1.6,230,(1,.97,.90));area('t',(1.5,-3,5),(0,0,.2),3,90,(1,.95,.85),1);area('e',(4,-2,-1),(0,0,0),2,70,(1,.75,.45),4)
    c=camera(50);c.data.type='ORTHO';c.data.sensor_fit='HORIZONTAL';c.data.ortho_scale=2.1;aim(c,(0,-20,.095),(0,0,.095));f='star.png'
else:
    s=reset(1000,640,SPP);s.render.resolution_percentage=PCT;s.view_settings.look='AgX - Punchy'
    w=s.world;k=w.node_tree;bg=k.nodes['Background'];tc=k.nodes.new('ShaderNodeTexCoord');sp=k.nodes.new('ShaderNodeSeparateXYZ');rp=k.nodes.new('ShaderNodeValToRGB');k.links.new(tc.outputs['Generated'],sp.inputs[0]);k.links.new(sp.outputs[2],rp.inputs[0]);k.links.new(rp.outputs[0],bg.inputs[0])
    e=rp.color_ramp.elements;e[0].position=.50;e[0].color=(.62,.84,1,1);e[1].position=.66;e[1].color=(.06,.30,.78,1);bg.inputs[1].default_value=1.0;sun(4.2,(.55,.62,-.50))
    wall=mat('wall',(.93,.80,.64),.75);trim=mat('trim',(.96,.93,.86),.6);glass=mat('glass',(.10,.22,.30),.08,.3,coat=1.);lit=mat('lit',(1,.72,.34),.4,emit=1.6,ecol=(1,.60,.24));red=mat('red',(.80,.12,.06),.55);roof=mat('roof',(.62,.22,.12),.7);stone=mat('stone',(.80,.74,.64),.8);wood=mat('wood',(.34,.16,.07),.6);leaf=mat('leaf',(.08,.26,.07),.6);leaf2=mat('leaf2',(.16,.36,.08),.6);trunk=mat('trunk',(.34,.22,.12),.9);rail=mat('rail',(.10,.10,.11),.4,1.)
    pool=mat('pool',(.02,.42,.52),.06,0,coat=1.,coat_r=.02);q=N(pool);t=q.n('ShaderNodeTexNoise',{'Scale':1.6,'Detail':2.});q.bump(t.outputs[0],.25,.08)
    def box(x,y,w,d,h,m,z=0,b=.05): o=rbox('b',w,d,h,min(w,d)*.05+.01,m,b,seg=4);o.location=(x,y,z);return o
    box(0,12,120,60,.2,stone,-.2,0)
    W=17;F=4;FH=2.6
    box(0,4,W,7,F*FH+1.2,wall);box(0,4,W+.8,7.8,.45,trim,F*FH+1.2);box(0,4.4,W-3,5,1.3,wall,F*FH+1.6);box(0,4.4,W-2.4,5.6,.4,roof,F*FH+2.9)
    for i in range(F):
        z=i*FH+.55
        if i: box(0,.45,W+.2,.2,.16,trim,i*FH+.1,.03)
        for j in range(6):
            x=-7+j*2.8
            if i==0 and j in(2,3): continue
            box(x,.42,1.5,.2,1.75,trim,z,.04);box(x,.34,1.22,.2,1.5,lit if rng.random()<.45 else glass,z+.12,.02)
            if i:
                box(x,-.05,2.1,1.0,.12,trim,z-.2,.02)
                for u in np.linspace(-1,1,9): tube('r',[(x+u,-.5,z-.1),(x+u,-.5,z+.62)],.022,rail)
                tube('r',[(x-1,.4,z+.62),(x-1,-.5,z+.62),(x+1,-.5,z+.62),(x+1,.4,z+.62)],.035,rail)
            if (i+j)%3==1 and i: mesh('aw',[(x-.95,.3,z+2.05),(x+.95,.3,z+2.05),(x+.95,-.6,z+1.6),(x-.95,-.6,z+1.6)],[(0,1,2,3)],[red],smooth=False)
    box(0,.35,3.0,.3,2.5,lit,.1,.03);box(-.02,.2,.12,.2,2.5,wood,.1,.01);box(0,-.7,4.6,2.4,.22,red,2.75,.05)
    for x in(-2.1,2.1): lathe('col',[(0,0),(.16,0),(.13,2.75),(0,2.75)],m=trim,seg=24).location=(x,-1.6,0)
    box(0,-2.3,3.4,4,.06,mat('carpet',(.55,.04,.03),.9),0,.01)
    def palm(x,y,h,s):
        b=[(x+.5*(t**2)*s,y,h*t) for t in np.linspace(0,1,14)];tube('t',b,.17,trunk);tx,ty,tz=b[-1]
        for a in np.linspace(0,2*math.pi,13)[:-1]:
            vv=[];n=10;l=2.7*rng.uniform(.85,1.1)
            for i in range(n+1):
                u=i/n;r=l*u;zz=tz+.9*math.sin(u*2.0)-1.7*u*u;wd=.34*math.sin(math.pi*min(1,u*.93+.06))
                for sd in(-1,0,1): vv.append((tx+r*math.cos(a)-sd*wd*math.sin(a),ty+r*math.sin(a)+sd*wd*math.cos(a),zz-abs(sd)*.10))
            mesh('lf',vv,[(i*3+j,i*3+j+1,(i+1)*3+j+1,(i+1)*3+j) for i in range(n) for j in range(2)],[leaf if rng.random()<.6 else leaf2],sharp=80)
    palm(-11.2,-1,7.2,-1);palm(11.4,-.5,8.0,1);palm(-13.8,2.5,8.8,1);palm(14.4,3,6.4,-1)
    for x in list(np.arange(-8.2,-2.6,.95))+list(np.arange(2.9,8.6,.95)):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=rng.uniform(.45,.62),location=(x,-.9,.38));o=bpy.context.object;o.data.materials.append(leaf if rng.random()<.5 else leaf2);o.data.shade_smooth()
    box(0,-9,30,7,.1,trim,0,.02);box(0,-9,28.6,5.8,.12,pool,.02,0)
    c=camera(50);aim(c,(-4,-34,6.2),(0,0,4.9));c.data.sensor_fit='HORIZONTAL';c.data.sensor_width=36;c.data.lens=46;f='hotel.png'
s.render.filepath=OUT+f;bpy.ops.render.render(write_still=True)
