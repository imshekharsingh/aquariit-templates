"""A split-flap departures board in a dark station hall with a phone held in front of it, for web reel 156-flapboard.
/tmp/bpyenv/bin/python scripts/blender/stationboard.py 48 100 <out folder>  ->  base.png (board window and screen dark), lamp.png (only the board's own
strip light), screen.png (only the light of the phone) and quad.json (corners of the board's window and of the glass, 540x960 css px, clockwise from top left).
The flaps and the page are drawn by the reel, inside those corners."""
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
hs=mat('housing',(.030,.034,.042),.42,.75);n=N(hs);q=n.n('ShaderNodeTexNoise',{'Scale':9.,'Detail':6.,'Roughness':.65});n.l(n.math('ADD',.26,n.math('MULTIPLY',q.outputs[0],.34)),n.b.inputs['Roughness'])
dk=mat('dark',(.006,.007,.009),.6);al=mat('alu',(.30,.31,.33),.28,1.);br=mat('brass',(.42,.27,.10),.30,1.)
BX,BY,BW,BH=0,1.10,5.02,2.72                       # the window the flaps sit in
F=.17;Z=0
box('back',BW+.3,BH+.3,.2,.06,dk,.01,(BX,BY,Z-.32))
for nme,w,h,x,y in(('t',BW+2*F,F*1.5,0,BH/2+F*.75),('b',BW+2*F,F*1.3,0,-BH/2-F*.65),('l',F,BH,-BW/2-F/2,0),('r',F,BH,BW/2+F/2,0)): box(nme,w,h,.62,.03,hs,.025,(BX+x,BY+y,Z-.05))
box('lipT',BW,.03,.05,.01,al,.008,(BX,BY+BH/2+.012,.27));box('lipB',BW,.03,.05,.01,al,.008,(BX,BY-BH/2-.012,.27))
for x in(-BW/2-F/2,BW/2+F/2):
    for y in(-1.2,1.2): c=lathe('sc',[(0,0),(.045,0),(.045,.02),(.03,.035),(0,.035)],m=al);c.location=(BX+x,BY+y,.26)
box('hood',BW+.5,.10,.95,.03,hs,.02,(BX,BY+BH/2+F*1.5+.04,.12))
# the hall behind: tall arched windows, far and out of focus
wl=mat('wall',(.030,.034,.046),.8);mesh('w',[(-14,-12,-9),(14,-12,-9),(14,16,-9),(-14,16,-9)],[(0,1,2,3)],[wl],smooth=False)
gl_=bpy.data.materials.new('pane');gl_.use_nodes=True;nt=gl_.node_tree;nt.nodes.clear();e=nt.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(.20,.27,.42,1);e.inputs[1].default_value=.20;u=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(e.outputs[0],u.inputs[0])
for cx in(-4.9,0,4.9):
    P=[(cx-1.7,-1),(cx+1.7,-1),(cx+1.7,4.2)]+[(cx+1.7*math.cos(a),4.2+1.7*math.sin(a)) for a in np.radians(np.linspace(0,180,40))[1:-1]]+[(cx-1.7,4.2)]
    mesh('p%d'%cx,[(x,y,-8.9) for x,y in P],[tuple(range(len(P)))],[gl_],smooth=False)
    for k in(-.57,.57): tube('m',[(cx+k,-1,-8.8),(cx+k,5.8,-8.8)],.05,dk,8)
    for y in(.6,2.2,3.9): tube('m',[(cx-1.7,y,-8.8),(cx+1.7,y,-8.8)],.05,dk,8)
# ---- the phone, held up in front of the board; it runs off the bottom of the picture ----
PW,PH=3.30,6.8;SW,SH=PW-.22,PH-.22
fm=mat('frame',(.42,.44,.48),.26,1.);bk=mat('bezel',(.006,.006,.008),.28,coat=.5);gl=mat('glass',(.003,.0035,.005),.06,0,coat=1.,coat_r=.03)
f=empty('phone');f.location=(.0,-3.93,2.0);f.rotation_euler=(math.radians(-7),0,math.radians(-2.4))
box('fr',PW,PH,.30,.56,fm,.07,(0,0,0),f);box('bz',PW-.09,PH-.09,.05,.52,bk,.015,(0,0,.142),f);box('scr',SW,SH,.03,.44,gl,.006,(0,0,.160),f)
for y,l in((2.0,.6),(1.2,.36)): box('key',.09,l,.12,.03,fm,.02,((PW/2+.01) if l>.5 else(-PW/2-.01),y,0),f)
bpy.context.view_layer.update()
def at(u,v): return f.matrix_world@Vector((-SW/2+u*SW,SH/2-v*SH,.1765))
def sky(c,k): q=s.world.node_tree.nodes['Background'];q.inputs[0].default_value=(*c,1);q.inputs[1].default_value=k
sky((.10,.14,.26),.10)
def L(name,loc,to,sx,sy,e,col): o=area(name,loc,to,sx,e,col,sy);o.visible_camera=False;return o
L('key',(-6,5,5),(0,1,0),2.5,2.5,300,(.72,.82,1.));L('rim',(6.5,-1.5,1.5),(0,-1.5,1.5),1.2,4,220,(.55,.70,1.));L('rimL',(-6,-3,1.),(0,-2,1.8),1,3,120,(1.,.74,.46));L('up',(0,-1,6),(0,2.4,0),4,1,60,(.8,.88,1.))
D=17.;c=bpy.data.cameras.new('c');o=link(bpy.data.objects.new('c',c));s.camera=o;t=math.radians(-6);o.rotation_mode='QUATERNION'
aim(o,Vector((0,D*math.sin(t),D*math.cos(t))),Vector((0,0,0)),0,(0,1,0));c.sensor_fit='HORIZONTAL';c.sensor_width=36;c.lens=36*D/5.9;c.shift_y=.026;c.dof.use_dof=True;c.dof.focus_distance=D-.9;c.dof.aperture_fstop=.17
bpy.context.view_layer.update()
px=lambda p:(lambda q:[round(q.x*540,2),round((1-q.y)*960,2)])(wcv(s,o,p))
W=lambda x,y:Vector((BX+x*BW/2,BY+y*BH/2,-.02))
json.dump({'board':[px(W(*p)) for p in((-1,1),(1,1),(1,-1),(-1,-1))],'glass':[px(at(*p)) for p in((0,0),(1,0),(1,1),(0,1))]},open(OUT+'quad.json','w'))
def shot(q): s.render.filepath=OUT+q;bpy.ops.render.render(write_still=True)
if ONLY in('all','base'): shot('base.png')
if ONLY in('all','light'):
    for q in bpy.data.objects:
        if q.type=='LIGHT':q.hide_render=True
    sky((0,0,0),0);gl_.node_tree.nodes['Emission'].inputs[1].default_value=0;s.cycles.samples=max(16,SPP//2)
    l=L('strip',(BX,BY+BH/2+.10,.42),(BX,BY-.6,-.2),4.6,.10,60,(1.,.78,.50));shot('lamp.png');bpy.data.objects.remove(l)
    em=bpy.data.materials.new('em');em.use_nodes=True;nt=em.node_tree;nt.nodes.clear();e=nt.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(.75,.85,1.,1);e.inputs[1].default_value=6.;u=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(e.outputs[0],u.inputs[0])
    P=mesh('p',[at(.03,.97),at(.97,.97),at(.97,.03),at(.03,.03)],[(0,1,2,3)],[em],smooth=False);P.location.z+=.004;P.visible_camera=False;shot('screen.png')
