"""143: our own little animal made of bevelled cubes, two leg pictures and a jump, two cacti, a roller, a sun and a cloud. One orthographic camera a little above, so everything can slide sideways.
python dino.py <samples> <pixels> <out folder>"""
import bpy,sys,math,os
from mathutils import Vector
SPP,PX,OUT=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3].rstrip('/')+'/'
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=SPP;s.cycles.use_denoising=True;s.render.film_transparent=True;s.view_settings.view_transform='Standard'
s.render.resolution_x=s.render.resolution_y=PX;w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.95,.72,.5,1);w.node_tree.nodes['Background'].inputs[1].default_value=.55
def mat(n,c,r=.5,coat=0,em=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Coat Weight'].default_value=coat
    if em: b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=em
    return m
skin=mat('skin',(.115,.020,.028),.42,.35);belly=mat('belly',(.36,.085,.04),.5,.2);spike=mat('spike',(.80,.20,.045),.4,.3);eye=mat('eye',(.95,.86,.7),.25,.6);dark=mat('dark',(.01,.008,.01),.2,.8);green=mat('green',(.045,.13,.085),.55,.2);green2=mat('green2',(.11,.23,.13),.55,.2);steel=mat('steel',(.32,.33,.37),.32);steel.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=1;hub=mat('hub',(.85,.33,.06),.4,.3)
def cube(x,y,z,m,sx=1,sy=1,sz=1,b=.10):   # x right, z up, y away from the camera
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=bpy.context.object;o.scale=(sx*.985,sy*.985,sz*.985);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(m);d=o.modifiers.new('b','BEVEL');d.width=b;d.segments=3;return o
def clear():
    for o in list(bpy.data.objects):
        if o.type=='MESH': bpy.data.objects.remove(o)
def light(loc,e,sz,c):
    d=bpy.data.lights.new('l','AREA');d.energy=e;d.size=sz;d.color=c;o=bpy.data.objects.new('l',d);s.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector((0,0,6))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
light((-14,-22,26),9000,7,(1,.86,.68));light((20,10,14),5200,6,(1,.62,.36));light((4,-26,3),1300,12,(1,.8,.65))
c=bpy.data.cameras.new('c');c.type='ORTHO';cam=bpy.data.objects.new('c',c);s.collection.objects.link(cam);s.camera=cam
def shoot(n,size,cx,cz,tilt=9):   # size = units across the square picture
    a=math.radians(tilt);cam.rotation_euler=(math.pi/2-a,0,0);cam.location=(cx,-60*math.cos(a),cz+60*math.sin(a));c.ortho_scale=size;s.render.filepath=OUT+n+'.png';bpy.ops.render.render(write_still=True)
# the animal, 16 wide: our own drawing, a small long-necked dinosaur with plates down its back and four short legs
BODY=["............###.","............####","............####","............##..","............##..","#...........##..","##...######.##..",".#############..",".############...","..##########....","...########....."]
def animal(legs,neck=0):
    clear();n=len(BODY)
    for r,row in enumerate(BODY):
        for q,ch in enumerate(row):
            if ch!='#': continue
            z=n-1-r+3.5;head=r<3;nk=q>=11 and r<7;tail=q<3;dep=4 if head else 3 if nk or tail else 6
            cube(q,0,z,belly if r>=9 or (nk and q==13 and r>2) or (head and r==2) else skin,1,dep,1)
    for q,z,k in((3,7.4,.8),(4.4,8.3,1.),(6,8.6,1.25),(7.8,8.6,1.4),(9.5,8.5,1.2),(11.1,8.3,.95),(11.2,10.2,.8),(11.2,12.2,.7)):
        o=cube(q,0,z+.1,spike,1.15*k,.7,1.15*k,.12);o.rotation_euler=(0,math.pi/4,0)
    cube(13.1,-2.05,12.7,eye,1.25,.3,1.35,.12);cube(13.45,-2.25,12.65,dark,.65,.2,.75,.08);cube(15.3,-2.02,12.1,dark,.35,.1,.3,.03)
    def leg(x,y,h,fw=0): cube(x+fw,y,3.6-h/2,skin,1.7,1.6,h);cube(x+.25+fw*1.5,y,3.6-h-.25,spike,2.2,1.8,.75)
    a,b=legs;leg(4.,-2.,*a);leg(9.6,-2.,*b);leg(5.4,2.,*b);leg(11.,2.,*a)
for i in range(12):   # one run, twelve pictures: each foot swings forward lifted and slides back on the ground
    f=lambda p:(3.0-1.5*max(0,math.sin(p)),-1.15*math.cos(p)*1.)
    p=math.tau*i/12;animal((f(p),f(p+math.pi)));shoot('run%02d'%i,20,7.8,7.6)
animal(((2.0,-.8),(2.0,.8)));shoot('jump',20,7.8,7.6)
if len(sys.argv)>4: sys.exit()
def cactus(big):
    clear();h=9 if big else 6.4
    cube(0,0,h/2,green,2,2,h,.45);cube(0,-1.02,h/2,green2,.35,.12,h*.86,.05)
    cube(-1.7,0,h*.45,green,2.4,1.1,1.1,.2);cube(-2.8,0,h*.45+1.1,green,1.4,1.4,3.6,.45);cube(1.7,0,h*.62,green,2.4,1.1,1.1,.2);cube(2.8,0,h*.62+.8,green,1.4,1.4,3.0,.45)
    cube(.1,-.1,h+.3,spike,.9,.9,.7,.25)
for n,b in(('cactus1',1),('cactus2',0)): cactus(b);shoot(n,12,0,5.4)
clear()
def cyl(r,d,y,m,x=0,z=0,b=.06):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,location=(x,y,z),rotation=(math.pi/2,0,0),vertices=96);o=bpy.context.object;o.data.materials.append(m);q=o.modifiers.new('b','BEVEL');q.width=b;q.segments=3;q.limit_method='ANGLE';bpy.ops.object.shade_smooth()
cyl(4.7,3,0,steel);cyl(4.0,.4,-1.5,dark);cyl(1.3,1.2,-1.6,hub)
for i in range(5):
    a=i*math.tau/5;o=cube(2.5*math.sin(a),-1.6,2.5*math.cos(a),steel,.8,.5,2.6,.12);o.rotation_euler=(0,a,0)
shoot('roller',10,0,0,0)
