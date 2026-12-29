"""The phone in a dark bedroom of web reel 136-nightphone: it lies on a rumpled duvet; only the light of its screen falls on the folds.
python3.13 scripts/blender/nightphone.py 48 100 <out folder>  ->  night.png (the picture, screen dark), glow0..3.png (only the light of one white part each:
date, list, tick box, note) and quad.json (corners of the glass in 540x960 css px, clockwise from top left).
The white parts are measured in page px (PAGE, PARTS) so the light starts exactly where the reel draws them."""
import sys,os,math,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lib,bpy
from lib import *
from mathutils import noise,Euler
from bpy_extras.object_utils import world_to_camera_view as wcv
SPP=int(sys.argv[1]);PCT=int(sys.argv[2]);OUT=sys.argv[3].rstrip('/')+'/';os.makedirs(OUT,exist_ok=True);ONLY=sys.argv[4] if len(sys.argv)>4 else 'all'
PAGE=(372,760);PARTS=[(20,120,196,60),(228,120,124,60),(20,196,48,48),(20,260,332,76)]
s=reset(1080,1920,SPP);s.render.resolution_percentage=PCT
GROW=float(os.environ.get('GROW','.20'));BEND=float(os.environ.get('BEND','6'));FR=int(os.environ.get('FR','45'))
PW,PH=3.92,8.24;CX,CY=0,-1.92;SW=PW-.26;SH=PH-.26;ROT=math.radians(-2.6)
def slab(name,w,h,d,r,m,b,z,par=None,n=14):
    o=lib.rbox(name,w,h,d,min(r,w/2-.001,h/2-.001),m,b,n,-d/2);o.location=(0,0,z)
    if par:o.parent=par
    return o
# ---- the duvet: a cloth with too much fabric for its frame, so it buckles into real folds; it is held flat only under the phone ----
nx,ny=200,290;WX,WY=10.4,15.;V=[];HOLD=[]
cr,sr=math.cos(-ROT),math.sin(-ROT);smst=lambda k:(lambda q:q*q*(3-2*q))(max(0,min(1,k)))
for j in range(ny):
    for i in range(nx):
        x=-WX/2+WX*i/(nx-1);y=-WY/2+WY*j/(ny-1);px=(x-CX)*cr-(y-CY)*sr;py=(x-CX)*sr+(y-CY)*cr
        d=math.hypot(max(0,abs(px)-PW/2+.12),max(0,abs(py)-PH/2+.12));V.append((x,y,-.2+.85*smst(d/2.2)+.05*noise.noise(Vector((x*1.3,y*1.3,4)))))
        if d<=0 or i in(0,nx-1) or j in(0,ny-1): HOLD.append(j*nx+i)
F=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]
lin=mat('linen',(.105,.120,.165),1.,sheen=.12,spec=.08);n=N(lin);tc=n.n('ShaderNodeTexCoord').outputs['Object']
a=n.n('ShaderNodeTexWave',{'Vector':tc,'Scale':26.,'Distortion':.8,'Detail':1.});a.wave_type='BANDS';a.bands_direction='X'
b=n.n('ShaderNodeTexWave',{'Vector':tc,'Scale':26.,'Distortion':.8,'Detail':1.});b.bands_direction='Y'
c1=n.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':5.5,'Detail':5.,'Roughness':.62});n.bump(n.math('ADD',n.math('MULTIPLY',n.math('MULTIPLY',a.outputs[0],b.outputs[0]),.10),c1.outputs[0]),.34,.05)   # cotton: matt, a weave and small creases
bed=mesh('duvet',V,F,[lin],sharp=180)
g0=bed.vertex_groups.new(name='hold');g0.add(HOLD,1.,'REPLACE')
bm=bed.copy();bm.data=bed.data.copy();link(bm);bm.name='below';bm.location.z=-.10;bm.vertex_groups.clear();bm.modifiers.new('c','COLLISION');bm.collision.thickness_outer=.03;bm.hide_render=True
m=bed.modifiers.new('cloth','CLOTH');q=m.settings;q.quality=6;q.mass=.35;q.tension_stiffness=q.compression_stiffness=22;q.shear_stiffness=8;q.bending_stiffness=BEND;q.vertex_group_mass='hold'
q.shrink_min=-GROW;q.effector_weights.gravity=.25;m.collision_settings.use_self_collision=False;m.point_cache.frame_end=FR
for k in range(1,FR+1): s.frame_set(k)
bpy.context.view_layer.update()
v=bed.modifiers.new('s','SUBSURF');v.levels=v.render_levels=1
# ---- the phone ----
al=mat('frame',(.42,.44,.48),.26,1.);bk=mat('bezel',(.006,.006,.008),.28,coat=.5);gl=mat('glass',(.003,.0035,.005),.06,0,coat=1.,coat_r=.03)
f=slab('frame',PW,PH,.30,.60,al,.07,.0);slab('bz',PW-.09,PH-.09,.05,.56,bk,.015,.142,f)
g=slab('scr',SW,SH,.03,.47,gl,.006,.160,f)
for y,l in((2.35,.62),(1.5,.36),(1.02,.36)): 
    k=slab('key',.09,l,.12,.03,al,.02,0,f);k.location=(PW/2+.01 if l>.5 else -PW/2-.01,y,0)
f.location=(CX,CY,.02);f.rotation_euler=(0,0,ROT)
bpy.context.view_layer.update();ZT=.1765
def at(px,py): return f.matrix_world@Vector((-SW/2+px/PAGE[0]*SW,SH/2-py/PAGE[1]*SH,ZT))
quad=[at(0,0),at(PAGE[0],0),at(*PAGE),at(0,PAGE[1])]
# ---- night: a little moon from the top left, a colder breath from the right ----
def sky(c,k): q=s.world.node_tree.nodes['Background'];q.inputs[0].default_value=(*c,1);q.inputs[1].default_value=k
sky((.10,.14,.26),.10)
def L(name,loc,to,sx,sy,e,col): o=area(name,loc,to,sx,e,col,sy);o.visible_camera=False;return o
L('moon',(-7.5,1.5,2.8),(0,-.5,0),1.6,1.6,170,(.62,.76,1.));L('rim',(7,-1,1.6),(0,-1,0),3,1.2,130,(.55,.70,1.))
L('edge',(-1.5,5.5,2.2),(0,2.2,0),5,.5,40,(.75,.85,1.));r=L('card',(-3.8,7.5,10),(-.6,-.6,0),1.0,3.6,34,(.7,.82,1.))
D=17.;c=bpy.data.cameras.new('c');o=link(bpy.data.objects.new('c',c));s.camera=o;t=math.radians(-9);o.rotation_mode='QUATERNION'
aim(o,Vector((0,D*math.sin(t),D*math.cos(t))),Vector((0,0,0)),0,(0,1,0));c.sensor_fit='HORIZONTAL';c.sensor_width=36;c.lens=36*D/5.5
bpy.context.view_layer.update()
json.dump([[round(v,2) for v in(lambda q:(q.x*540,(1-q.y)*960))(wcv(s,o,p))] for p in quad],open(OUT+'quad.json','w'))
def shot(q): s.render.filepath=OUT+q;bpy.ops.render.render(write_still=True)
if ONLY in('all','base'): shot('night.png')
if ONLY in('all','light'):
    # the light alone: each white part shines by itself; no contrast curve, added in the page with mix-blend-mode: screen
    for q in bpy.data.objects:
        if q.type=='LIGHT':q.hide_render=True
    sky((0,0,0),0);s.cycles.samples=max(16,SPP//2)
    em=bpy.data.materials.new('em');em.use_nodes=True;nt=em.node_tree;nt.nodes.clear();e=nt.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(1.,.93,.80,1);e.inputs[1].default_value=60.;u=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(e.outputs[0],u.inputs[0])
    for i,(x,y,w,h) in enumerate(PARTS):
        P=mesh('p%d'%i,[at(x,y+h)+Vector((0,0,.004)),at(x+w,y+h)+Vector((0,0,.004)),at(x+w,y)+Vector((0,0,.004)),at(x,y)+Vector((0,0,.004))],[(0,1,2,3)],[em],smooth=False);P.visible_camera=False
        shot('glow%d.png'%i);bpy.data.objects.remove(P)
