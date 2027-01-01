"""Pictures of web trial 164-waits: the layers of a burger one by one, a cherry cake without its cherries and one cherry, a glass and the tea rising in it. Same camera for all parts of one thing, so they stack.
python scripts/blender/waitset.py <samples> <percent> [out folder]"""
import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,'/home/user/aquariit-templates/scripts/blender')
from lib import *
SPP,PCT=int(sys.argv[1]),int(sys.argv[2]);OUT=(sys.argv[3] if len(sys.argv)>3 else '.').rstrip('/')+'/';os.makedirs(OUT,exist_ok=True)
def shot(n): bpy.context.scene.render.filepath=OUT+n+'.png';bpy.ops.render.render(write_still=True)
def start():
    s=reset(600,600,SPP);s.render.resolution_percentage=PCT;s.view_settings.view_transform='Standard';s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
    bg=s.world.node_tree.nodes['Background'];bg.inputs[0].default_value=(1,.95,.88,1);bg.inputs[1].default_value=.45
    return s
def swirl(x,y,z,m,r=.24):   # a piped blob of cream
    v=[];f=[];N,Q=48,14
    for j in range(Q+1):
        t=j/Q;R=r*(1-t)**.75*(1.05 if j else .9)
        for i in range(N): a=2*math.pi*i/N;q=R*(1+.16*math.cos(6*a));v.append((x+q*math.cos(a+t*2.2),y+q*math.sin(a+t*2.2),z+t*r*1.55))
    for j in range(Q):
        for i in range(N): f.append((j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i))
    mesh('sw',v,f,(m,))
def balls(r,l,sc,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=40,radius=r,location=l,rotation=rot);o=bpy.context.object;o.scale=sc;o.data.materials.append(m);o.data.shade_smooth();return o
def layer(w,z):
    start();ball=balls
    bun=mat('bun',(.58,.23,.055),.42,coat=.35);seed=mat('seed',(.80,.62,.36),.5);crumb=mat('crumb',(.72,.48,.22),.8)
    meat=mat('meat',(.13,.045,.02),.75,coat=.2);chs=mat('chs',(.86,.42,.03),.35,coat=.4);let=mat('let',(.16,.42,.05),.5,coat=.3);tomm=mat('tom',(.66,.045,.02),.22,coat=.9);oni=mat('oni',(.62,.40,.62),.35,coat=.5);grn=mat('grn',(.08,.26,.04),.6)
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
    if w=='bun': disc(1.28,0,.38,bun,.14)
    if w=='lettuce': wavy(.5,1.48,z+.10,.10,11,let)
    if w=='beef': disc(1.30,z,.36,meat,.14)
    if w=='cheese': cheese(z+.03)
    if w=='tomato':
        for a in(.3,2.4,4.5): o=lathe('t',[(0,0),(.60,0),(.66,.06),(.60,.14),(0,.14)],m=tomm,seg=64);o.location=(math.cos(a)*.62,math.sin(a)*.62,z)
    if w=='top':
        lathe('top',[(0,z),(1.20,z),(1.32,z+.10),(1.30,z+.32),(1.08,z+.66),(.70,z+.88),(.30,z+.97),(0,z+.99)],m=bun,seg=128)
        for i in range(46):
            a=rng.uniform(0,6.28);r=1.12*math.sqrt(rng.uniform(0,.85));h=float(np.interp(r,[0,.30,.70,1.08,1.30],[.99,.97,.88,.66,.32]));ball(.055,(r*math.cos(a),r*math.sin(a),z+h+.01),(.7,1.25,.45),seed,(0,r*.5,a))
    area('k',(-4,-6,7),(0,0,1),2.6,620,(1,.94,.84));area('f',(5,-5,3),(0,0,1),4,150,(.80,.88,1));area('b',(2,5,6),(0,0,1),3,380,(1,.85,.65))
    c=camera(50);c.data.type='ORTHO';c.data.sensor_fit='HORIZONTAL';c.data.ortho_scale=3.75;aim(c,(0,-30,1.25+9),(0,0,1.25))
    shot('l_'+w)
def cake(what):
    start();ball=balls
    cream=mat('cream',(.74,.56,.42),.45,coat=.3);plate=mat('pl',(.16,.30,.36),.25,coat=.8)
    choc=mat('ch',(.10,.032,.014),.55,coat=.3);gl=mat('gl',(.16,.012,.02),.12,coat=1.);red=mat('red',(.46,.008,.02),.10,coat=1.);st=mat('st',(.10,.20,.04),.5)
    z=.09
    for h,m in((.42,choc),(.13,cream),(.42,choc),(.13,cream)): lathe('l',[(0,z),(1.24,z),(1.28,z+.04),(1.28,z+h-.04),(1.24,z+h),(0,z+h)],m=m,seg=128);z+=h
    lathe('gl',[(0,z),(1.30,z-.02),(1.35,z+.06),(1.28,z+.16),(0,z+.17)],m=gl,seg=128)
    for i in range(16):
        a=2*math.pi*i/16;d=.16+.20*((i*7)%5)/4;tube('dr',[(1.31*math.cos(a),1.31*math.sin(a),z+.06),(1.35*math.cos(a),1.35*math.sin(a),z-d*.6),(1.34*math.cos(a),1.34*math.sin(a),z-d-.10)],.085,gl);ball(.095,(1.34*math.cos(a),1.34*math.sin(a),z-d-.10),(1,1,1.1),gl)
    z+=.16
    if what=='cherry':
        for ob in list(bpy.context.scene.objects): bpy.data.objects.remove(ob)
        ball(.19,(0,0,z+.50),(1,1,.95),red);tube('st',[(0,0,z+.66),(.06,0,z+.86),(.18,0,z+1.02)],.018,st)
    else:
        lathe('plate',[(0,0),(1.2,0),(1.75,.12),(1.78,.17),(1.70,.17),(1.2,.07),(0,.07)],m=plate,seg=128)
        for i in range(8): a=2*math.pi*i/8+.2;swirl(1.0*math.cos(a),1.0*math.sin(a),z,cream,.27)
    area('k',(-4,-6,7),(0,0,1),2.6,620,(1,.94,.84));area('f',(5,-5,3),(0,0,1),4,150,(.80,.88,1));area('b',(2,5,6),(0,0,1),3,380,(1,.85,.65))
    c=camera(50);c.data.type='ORTHO';c.data.sensor_fit='HORIZONTAL';c.data.ortho_scale=3.75;aim(c,(0,-30,1.12+14),(0,0,1.12))
    shot(what)
def glass():
    s=start();s.cycles.film_transparent_glass=True;s.cycles.film_transparent_roughness=.3
    g=mat('g',(.92,.97,1),.02,trans=1.,ior=1.35);R=lambda z:.72+.10*z
    lathe('glass',[(0,0),(R(0),0),(R(2.1),2.1),(R(2.1)-.06,2.12),(R(.14)-.07,.14),(0,.14)],m=g,seg=128)
    area('k',(-4,-6,7),(0,0,1),2.6,620,(1,.94,.84));area('f',(5,-5,3),(0,0,1),4,150,(.80,.88,1));area('b',(2,5,6),(0,0,1),3,380,(1,.85,.65))
    c=camera(50);c.data.type='ORTHO';c.data.sensor_fit='HORIZONTAL';c.data.ortho_scale=3.0;aim(c,(0,-30,1.05+7),(0,0,1.05))
    shot('glass')
    for o in list(s.objects):
        if o.type=='MESH': bpy.data.objects.remove(o)
    tea=mat('tea',(.62,.17,.015),.12,coat=.6);tp=mat('tp',(.80,.33,.05),.08,coat=1.)
    for k in range(24):
        h=.16+1.62*(k+.35)/23.35
        a=lathe('t',[(0,.16),(R(.16)-.08,.16),(R(h)-.08,h),(0,h)],m=tea,seg=128);b=lathe('u',[(0,h),(R(h)-.09,h),(R(h)-.09,h+.012),(0,h+.012)],m=tp,seg=128)
        shot('tea%02d'%k);bpy.data.objects.remove(a);bpy.data.objects.remove(b)
W=sys.argv[4:] or['burger','cake','glass']
if 'burger' in W:
    z=.38;layer('bun',0)
    for w,h in(('lettuce',.17),('beef',.36),('cheese',.08),('tomato',.15),('top',1)): layer(w,z);z+=h
if 'cake' in W: cake('cake0');cake('cherry')
if 'glass' in W: glass()
