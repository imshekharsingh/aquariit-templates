"""An old taxi meter with number wheels on a dashboard at night and a phone in its holder below it, for web reel 157-taxiprice.
/tmp/bpyenv/bin/python scripts/blender/taximeter.py 48 100 <out folder>  ->  base.png (wheels and screen dark), lamp.png (only the meter's own lamp),
screen.png (only the light of the phone), pass.png (only a street lamp going by) and quad.json (corners of the wheel window and of the glass, 540x960 css px).
The numbers and the page are drawn by the reel, inside those corners."""
import sys,os,math,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lib,bpy
from lib import *
from bpy_extras.object_utils import world_to_camera_view as wcv
SPP=int(sys.argv[1]);PCT=int(sys.argv[2]);OUT=sys.argv[3].rstrip('/')+'/';os.makedirs(OUT,exist_ok=True);ONLY=sys.argv[4] if len(sys.argv)>4 else 'all'
s=reset(1080,1920,SPP);s.render.resolution_percentage=PCT
# picture plane = x right, y up, camera on +z; 5.5 units = the frame's width
def box(name,w,h,d,r,m,b,loc,par=None,rot=(0,0,0)):
    o=rbox(name,w,h,d,min(r,w/2-.001,h/2-.001),m,b,12,-d/2);o.location=loc;o.rotation_euler=rot
    if par:o.parent=par
    return o
hs=mat('enamel',(.075,.026,.016),.32,.1,coat=.5,coat_r=.15);n=N(hs);q=n.n('ShaderNodeTexNoise',{'Scale':160.,'Detail':2.});n.bump(q.outputs[0],.05,.004)
dk=mat('dark',(.006,.007,.009),.55);al=mat('chrome',(.62,.60,.56),.16,1.);lt=mat('dash',(.016,.017,.021),.62);n=N(lt);q=n.n('ShaderNodeTexNoise',{'Scale':46.,'Detail':5.});n.bump(q.outputs[0],.32,.02)
BX,BY,BW,BH=0,1.12,3.96,1.20                       # the window the number wheels sit in
box('body',4.86,2.36,1.5,.34,hs,.12,(0,1.10,-.72));box('trim',4.62,2.12,.10,.26,al,.04,(0,1.10,.04));box('face',4.50,2.00,.10,.22,hs,.03,(0,1.10,.075))
F=.10
for nme,w,h,x,y in(('t',BW+2*F,F,0,BH/2+F/2),('b',BW+2*F,F,0,-BH/2-F/2),('l',F,BH,-BW/2-F/2,0),('r',F,BH,BW/2+F/2,0)): box(nme,w,h,.16,.02,al,.03,(BX+x,BY+y,.16))
box('well',BW,BH,.02,.01,dk,.004,(BX,BY,.13))
for x in(-2.08,2.08):
    for y in(.26,1.94): c=lathe('sc',[(0,0),(.055,0),(.055,.02),(.035,.04),(0,.04)],m=al);c.location=(x,y,.125)
box('foot',2.6,.5,1.1,.12,hs,.06,(0,-.22,-.75))
# the flag on the right side, folded down while the taxi is hired
p=lathe('hub',[(0,0),(.17,0),(.17,.16),(.12,.20),(0,.20)],m=al);p.location=(2.42,1.55,-.4);p.rotation_euler=(0,math.radians(90),0)
for x,m,R in((-1.55,al,.13),(1.55,al,.13),(1.15,al,.09)): c=lathe('knob',[(0,0),(R,0),(R,.12),(R*.8,.17),(0,.17)],m=m);c.location=(x,.30,.12)
# the dashboard under the meter, the windscreen's lower edge and blurred town lights far behind it
D0=box('dash',16,5.0,5,.6,lt,.5,(0,-3.02,-3.05),rot=(math.radians(-7),0,0))
import random;random.seed(11)
def glow(name,c,k):
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();e=nt.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(*c,1);e.inputs[1].default_value=k;u=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(e.outputs[0],u.inputs[0]);return m
GL=[glow('g0',(1.,.55,.20),15),glow('g1',(1.,.78,.50),12),glow('g2',(.35,.55,1.),9),glow('g3',(1.,.16,.10),10)]
for i in range(26):
    x=random.choice((-1,1))*random.uniform(5.2,8.2);y=random.uniform(-.6,3.2);bpy.ops.mesh.primitive_uv_sphere_add(radius=random.uniform(.05,.11),location=(x,y,-24+random.uniform(-4,3)));bpy.context.object.data.materials.append(random.choice(GL))
# ---- the phone, held up in front of the board; it runs off the bottom of the picture, held by a clip ----
PW,PH=4.10,7.2;SW,SH=PW-.22,PH-.22
fm=mat('frame',(.42,.44,.48),.26,1.);bk=mat('bezel',(.006,.006,.008),.28,coat=.5);gl=mat('glass',(.003,.0035,.005),.06,0,coat=1.,coat_r=.03)
f=empty('phone');f.location=(.0,-4.05,1.6);f.rotation_euler=(math.radians(-7),0,math.radians(1.6))
box('fr',PW,PH,.30,.56,fm,.07,(0,0,0),f);box('bz',PW-.09,PH-.09,.05,.52,bk,.015,(0,0,.142),f);box('scr',SW,SH,.03,.44,gl,.006,(0,0,.160),f)
for y,l in((2.0,.6),(1.2,.36)): box('key',.09,l,.12,.03,fm,.02,((PW/2+.01) if l>.5 else(-PW/2-.01),y,0),f)
bpy.context.view_layer.update()
def at(u,v): return f.matrix_world@Vector((-SW/2+u*SW,SH/2-v*SH,.1765))
for x in(-1,1):
    box('clip',.30,1.0,.52,.10,dk,.06,(x*(PW/2+.05),1.05,.02),f);box('pad',.12,1.0,.10,.04,dk,.03,(x*(PW/2-.02),1.05,.21),f)
def sky(c,k): q=s.world.node_tree.nodes['Background'];q.inputs[0].default_value=(*c,1);q.inputs[1].default_value=k
sky((.10,.14,.26),.09)
def L(name,loc,to,sx,sy,e,col): o=area(name,loc,to,sx,e,col,sy);o.visible_camera=False;return o
L('key',(-5,5.5,8),(0,.9,0),2.6,2.2,1500,(1.,.84,.64));L('front',(3,1.5,11),(0,.9,0),1.6,3,260,(.78,.86,1.));L('rim',(6.5,1,.5),(1.5,.6,0),1.2,5,300,(.50,.68,1.));L('rimP',(6,-3,1.),(0,-2,1.5),1,4,150,(.50,.68,1.));L('up',(0,6,2.5),(0,1.4,-.4),5,1,120,(.8,.88,1.))
D=17.;c=bpy.data.cameras.new('c');o=link(bpy.data.objects.new('c',c));s.camera=o;t=math.radians(-6);o.rotation_mode='QUATERNION'
aim(o,Vector((0,D*math.sin(t),D*math.cos(t))),Vector((0,0,0)),0,(0,1,0));c.sensor_fit='HORIZONTAL';c.sensor_width=36;c.lens=36*D/5.9;c.shift_y=.026;c.dof.use_dof=True;c.dof.focus_distance=D-.9;c.dof.aperture_fstop=.12
bpy.context.view_layer.update()
px=lambda p:(lambda q:[round(q.x*540,2),round((1-q.y)*960,2)])(wcv(s,o,p))
W=lambda x,y:Vector((BX+x*BW/2,BY+y*BH/2,.145))
json.dump({'wheels':[px(W(*p)) for p in((-1,1),(1,1),(1,-1),(-1,-1))],'glass':[px(at(*p)) for p in((0,0),(1,0),(1,1),(0,1))]},open(OUT+'quad.json','w'))
def shot(q): s.render.filepath=OUT+q;bpy.ops.render.render(write_still=True)
if ONLY in('all','base'): shot('base.png')
if ONLY in('all','light'):
    for q in bpy.data.objects:
        if q.type=='LIGHT':q.hide_render=True
    sky((0,0,0),0);[setattr(m.node_tree.nodes['Emission'].inputs[1],'default_value',0) for m in GL];s.cycles.samples=max(16,SPP//2)
    l=L('strip',(BX,BY+BH/2+.05,.40),(BX,BY-.4,.0),3.9,.10,26,(1.,.72,.38));shot('lamp.png');bpy.data.objects.remove(l)
    l=L('pass',(-5.5,7,5),(0,.4,.3),1.4,1.4,520,(1.,.70,.40));shot('pass.png');bpy.data.objects.remove(l)
    em=bpy.data.materials.new('em');em.use_nodes=True;nt=em.node_tree;nt.nodes.clear();e=nt.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(.75,.85,1.,1);e.inputs[1].default_value=6.;u=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(e.outputs[0],u.inputs[0])
    P=mesh('p',[at(.03,.97),at(.97,.97),at(.97,.03),at(.03,.03)],[(0,1,2,3)],[em],smooth=False);P.location.z+=.004;P.visible_camera=False;shot('screen.png')
