"""The bike computer of web reel 130-biketen: one still picture with a clear background; the reel lays its live screen, light and road around it.
python scripts/blender/bikecomputer.py 48 100 [out folder]  ->  beauty.png (1080x1920, RGBA) and quad.json (the glass corners in 540x960 css px)
The scene holds rows 520 to 1920 of the picture as WebP (quality 96) and a matrix3d made from quad.json. About 1 minute on 4 cores."""
import sys,os,math,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
import bpy,bmesh
from bpy_extras.object_utils import world_to_camera_view as wcv
SPP=int(sys.argv[1]);PCT=int(sys.argv[2]);OUT=(sys.argv[3] if len(sys.argv)>3 else '.').rstrip('/')+'/'
os.makedirs(OUT,exist_ok=True)
s=reset(1080,1920,SPP);s.render.resolution_percentage=PCT;s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
s.world.node_tree.nodes['Background'].inputs[0].default_value=(.05,.07,.12,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.35
def rbox(name,w,h,d,r,m,b=.1,z=0,x=0,y=0,seg=14):
    v=[]
    for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(seg+1):
            a=math.radians(a0+90*i/seg);v.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    n=len(v);V=[(p[0],p[1],-d/2) for p in v]+[(p[0],p[1],d/2) for p in v]
    F=[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    o=mesh(name,V,F,[m],smooth=False);o.location=(x,y,z)
    if b: bev(o,b,6,50)
    smooth_(o,40);return o
def cyl(name,p,q,r,m):
    p,q=Vector(p),Vector(q);bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=(q-p).length,location=(p+q)/2,vertices=96);o=bpy.context.object;o.name=name
    o.rotation_mode='QUATERNION';o.rotation_quaternion=(q-p).to_track_quat('Z','Y');o.data.materials.append(m);bev(o,.04);smooth_(o,40);return o
# materials
shell=mat('shell',(.035,.037,.045),.38,0,coat=.25,coat_r=.25);n=N(shell);t=n.n('ShaderNodeTexNoise',{'Scale':260.,'Detail':2.});n.bump(t.outputs[0],.06,.004)
rim=mat('rim',(.16,.165,.18),.24,1.)
glass=mat('glass',(.004,.004,.006),.06,0,coat=1.,coat_r=.02)
alu=mat('alu',(.17,.18,.21),.33,1.);n=N(alu);t=n.n('ShaderNodeTexNoise',{'Scale':90.,'Detail':3.});n.bump(t.outputs[0],.05,.003)
rub=mat('rub',(.035,.036,.042),.55);n=N(rub)
tc=n.n('ShaderNodeTexCoord');w=n.n('ShaderNodeTexWave',{'Vector':tc.outputs['Object'],'Scale':3.2,'Distortion':0.});w.bands_direction='Z';n.bump(w.outputs[0],.5,.05)
stm=mat('stm',(.045,.05,.062),.55)
btn=mat('btn',(.05,.052,.06),.5)
steel=mat('steel',(.5,.5,.52),.22,1.)
# the bike computer
W,H=4.62,3.3
rbox('body',W,H,.62,.62,shell,.15,0)
rbox('ring',4.2,2.52,.10,.40,rim,.035,.30,0,.2)
rbox('scr',4.08,2.40,.10,.35,glass,.012,.322,0,.2)
for x in(-.62,.62): rbox('b%d'%(x>0),.86,.2,.12,.1,btn,.045,.315,x,-1.32)
rbox('mount',1.5,1.3,.5,.3,shell,.08,-.5,0,-.2)
# bar, clamp, stem
Yb=-.75;Zb=-1.25
cyl('bar',(-9,Yb,Zb),(9,Yb,Zb),.52,alu)
for sx in(-1,1): cyl('tape%d'%sx,(sx*2.05,Yb,Zb),(sx*9,Yb,Zb),.62,rub); cyl('end%d'%sx,(sx*1.97,Yb,Zb),(sx*2.07,Yb,Zb),.64,steel)
rbox('clamp',1.75,1.5,1.5,.3,alu,.12,Zb,0,Yb)
rbox('stem',1.25,7.,1.15,.35,stm,.3,Zb-.15,0,Yb-3.9)
# light: a low warm sun from top left, a soft sky card for the glass, a cool edge from the right
def area(name,loc,to,sx,sy,e,col):
    l=bpy.data.lights.new(name,'AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=e;l.color=col;o=link(bpy.data.objects.new(name,l));o.location=loc;o.rotation_mode='QUATERNION';o.rotation_quaternion=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y');return o
L=[area('key',(-7,8,6),(0,0,0),2.2,2.2,2300,(1,.88,.74)),area('sky',(4.6,5.6,12),(1.5,.4,0),4.2,13,165,(.62,.76,1)),area('top',(0,7,5),(0,1,0),7,1.2,700,(.86,.92,1)),area('barl',(-5,3.5,7),(-2.6,-.8,-1),6,1.1,900,(1,.90,.78)),area('edge',(9,1,4),(0,0,0),1.5,5,620,(.45,.6,1)),area('roadl',(-12,18,-3),(0,6,-15),7,7,3000,(1,.80,.62))]
# camera: from the saddle, looking down
cam=bpy.data.cameras.new('c');co=link(bpy.data.objects.new('c',cam));s.camera=co
tilt=math.radians(17);D=17.;aim=Vector((0,-.42,0));co.location=aim+Vector((0,-D*math.sin(tilt),D*math.cos(tilt)));co.rotation_euler=(tilt,0,0)
cam.sensor_fit='HORIZONTAL';cam.sensor_width=36;cam.lens=36*D/5.02
cam.dof.use_dof=True;cam.dof.focus_distance=D-.35;cam.dof.aperture_fstop=cam.lens/1000/(2*.14)   # aperture radius .30
bpy.context.view_layer.update()
zt=.322+.05;q=[(-2.04,1.4),(2.04,1.4),(2.04,-1.0),(-2.04,-1.0)]
json.dump([[ (lambda c:[c.x*540,(1-c.y)*960])(wcv(s,co,Vector((x,y,zt)))) ][0] for x,y in q],open(OUT+'quad.json','w'))
def go(f): s.render.filepath=OUT+f;bpy.ops.render.render(write_still=True)
go('beauty.png')
