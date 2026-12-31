"""A train window at night and a phone held up in front of it, for web reel 165-firstkeys.
/tmp/bpyenv/bin/python scripts/blender/trainkeys.py 48 100 <out folder>  ->  base.png (window and screen dark),
pass.png (only a lamp going by outside), mask.png (white = the window's glass that is not covered) and quad.json (corners of the phone's glass, 540x960 css px).
The lights outside and the page are drawn by the reel: the lights inside the mask, the page inside the corners."""
import sys,os,math,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lib,bpy
from lib import *
from bpy_extras.object_utils import world_to_camera_view as wcv
SPP=int(sys.argv[1]);PCT=int(sys.argv[2]);OUT=sys.argv[3].rstrip('/')+'/';os.makedirs(OUT,exist_ok=True)
s=reset(1080,1920,SPP);s.render.resolution_percentage=PCT
D=17.;U=5.9/540
def box(name,w,h,d,r,m,b,loc,par=None,rot=(0,0,0)):
    o=rbox(name,w,h,d,min(r,w/2-.001,h/2-.001),m,b,12,-d/2);o.location=loc;o.rotation_euler=rot
    if par:o.parent=par
    return o
def pos(cx,cy,z): k=U*(D-z)/D;return (cx-270)*k,(480-cy)*k,k     # a point of the picture at depth z
wl=mat('wall',(.030,.036,.048),.55,coat=.15,coat_r=.4);n=N(wl);q=n.n('ShaderNodeTexNoise',{'Scale':90.,'Detail':3.});n.bump(q.outputs[0],.10,.006)
rb=mat('rubber',(.004,.0045,.006),.62);al=mat('alu',(.50,.51,.54),.24,1.);gs=mat('pane',(.002,.0025,.004),.05,0,coat=1.,coat_r=.02);hd=mat('hand',(.40,.20,.045),.34,coat=.4)
Z=-1.3
def at_css(name,x0,y0,x1,y1,d,r,m,b,z):
    a=pos(x0,y0,z);c=pos(x1,y1,z);return box(name,c[0]-a[0],a[1]-c[1],d,r*a[2],m,b,((a[0]+c[0])/2,(a[1]+c[1])/2,z))
box('wall',14,16,.2,.1,wl,.01,(0,0,Z-.35))
at_css('panel',-60,212,600,742,.16,60,wl,.05,Z-.20)
at_css('seal',6,236,534,712,.16,56,rb,.04,Z-.10);at_css('rim',13,243,527,705,.16,51,al,.045,Z-.05);G=at_css('pane',24,254,516,694,.10,42,gs,.01,Z+.02)
# the small table under the window
tb=mat('table',(.055,.050,.046),.34,coat=.3,coat_r=.2);x,y,k=pos(270,770,-.6);box('table',9,.24,1.9,.10,tb,.06,(0,y,-.55));box('edge',9,.05,.05,.02,al,.02,(0,y+.09,.42))
# ---- the phone ----
PW,PH=4.16,7.4;SW,SH=PW-.22,PH-.22
fm=mat('frame',(.42,.44,.48),.26,1.);bk=mat('bezel',(.006,.006,.008),.28,coat=.5);gl=mat('glass',(.003,.0035,.005),.06,0,coat=1.,coat_r=.03)
f=empty('phone');x,y,k=pos(270,352,1.6);f.location=(0,y-PH/2,1.6);f.rotation_euler=(math.radians(-5),0,math.radians(-1.4))
box('fr',PW,PH,.30,.56,fm,.07,(0,0,0),f);box('bz',PW-.09,PH-.09,.05,.52,bk,.015,(0,0,.142),f);box('scr',SW,SH,.03,.44,gl,.006,(0,0,.160),f)
for y,l in((2.2,.6),(1.4,.36)): box('key',.09,l,.12,.03,fm,.02,((PW/2+.01) if l>.5 else(-PW/2-.01),y,0),f)
bpy.context.view_layer.update()
def at(u,v): return f.matrix_world@Vector((-SW/2+u*SW,SH/2-v*SH,.1765))
def sky(c,k): q=s.world.node_tree.nodes['Background'];q.inputs[0].default_value=(*c,1);q.inputs[1].default_value=k
sky((.10,.14,.26),.10)
def L(name,loc,to,sx,sy,e,col): o=area(name,loc,to,sx,e,col,sy);o.visible_camera=False;return o
L('read',(-4.5,6.5,4.5),(-.4,1.6,-1),1.6,1.2,300,(1.,.80,.56));fr=L('front',(3,2.,11),(0,.4,0),1.6,3,130,(.78,.86,1.));fr.visible_glossy=False;L('rim',(6.5,1.5,.6),(1.6,1.,0),1.2,5,330,(.50,.68,1.));L('rimL',(-6.5,0,1.4),(-2,0,1.5),1.2,5,160,(1.,.74,.48));L('top',(0,6.5,1.2),(0,1.6,1.4),4,.6,120,(.86,.92,1.))
c=bpy.data.cameras.new('c');o=link(bpy.data.objects.new('c',c));s.camera=o;o.rotation_mode='QUATERNION'
aim(o,Vector((0,0,D)),Vector((0,0,0)),0,(0,1,0));c.sensor_fit='HORIZONTAL';c.sensor_width=36;c.lens=36*D/5.9;c.dof.use_dof=True;c.dof.focus_distance=D-1.4;c.dof.aperture_fstop=.55
bpy.context.view_layer.update()
px=lambda p:(lambda q:[round(q.x*540,2),round((1-q.y)*960,2)])(wcv(s,o,p))
json.dump({'glass':[px(at(*p)) for p in((0,0),(1,0),(1,1),(0,1))]},open(OUT+'quad.json','w'))
def shot(q): s.render.filepath=OUT+q;bpy.ops.render.render(write_still=True)
shot('base.png')
for q in bpy.data.objects:
    if q.type=='LIGHT':q.hide_render=True
sky((0,0,0),0);s.cycles.samples=max(16,SPP//2)
l=L('pass',(-.6,3.6,1.3),(0,1.3,-.9),3.6,.5,150,(1.,.78,.50));shot('pass.png');bpy.data.objects.remove(l)
def em(c,k):
    m=bpy.data.materials.new('em');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();e=nt.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(*c,1);e.inputs[1].default_value=k;u=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(e.outputs[0],u.inputs[0]);return m
bl=em((0,0,0),0.);wt=em((1,1,1),40.)
for q in bpy.data.objects:
    if q.type=='MESH': q.data.materials.clear();q.data.materials.append(wt if q==G else bl)
shot('mask.png')
