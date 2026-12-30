"""The phone on a train table at night, for web reel 152-thumbmiss: a fold-down table under a dark window, a paper cup, a ticket.
/tmp/bpyenv/bin/python scripts/blender/trainphone.py 48 100 <out folder>  ->  base.png (screen dark), lampL/lampR.png (only the light of a lamp passing
outside, left and right), glow.png (only the light of the screen) and quad.json (corners of the glass and of the window, 540x960 css px, clockwise from
top left). The lamps outside are drawn by the reel, inside the window's corners."""
import sys,os,math,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lib,bpy
from lib import *
from bpy_extras.object_utils import world_to_camera_view as wcv
SPP=int(sys.argv[1]);PCT=int(sys.argv[2]);OUT=sys.argv[3].rstrip('/')+'/';os.makedirs(OUT,exist_ok=True);ONLY=sys.argv[4] if len(sys.argv)>4 else 'all'
s=reset(1080,1920,SPP);s.render.resolution_percentage=PCT
PW,PH=3.62,6.7;SW,SH=PW-.24,PH-.24;CX,CY=0,-1.1;ROT=math.radians(-2.2);WY=3.55
def box(name,w,d,h,r,m,b,loc,par=None,rot=(0,0,0)):
    o=rbox(name,w,d,h,min(r,w/2-.001,d/2-.001),m,b,12);o.location=loc;o.rotation_euler=rot
    if par:o.parent=par
    return o
# ---- the table: dark laminate with fine speckle and small scratches, a raised rounded rim ----
tb=mat('table',(.040,.046,.058),.42,coat=.25,coat_r=.3);n=N(tb);tc=n.n('ShaderNodeTexCoord').outputs['Object']
v=n.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':38.,'Detail':6.,'Roughness':.7});n.l(n.ramp(v.outputs[0],[(.35,(.026,.030,.040)),(.62,(.050,.058,.074)),(.75,(.085,.095,.115))]),n.b.inputs['Base Color'])
w=n.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':3.2,'Detail':7.,'Roughness':.65});n.l(n.math('ADD',.30,n.math('MULTIPLY',w.outputs[0],.32)),n.b.inputs['Roughness']);n.bump(v.outputs[0],.06,.02)
box('table',9.6,9.2,.22,.5,tb,.06,(0,-1.55,-.22))
rim=mat('rim',(.05,.055,.065),.35,.9);tube('rim',[(-4.7,2.95,.03),(4.7,2.95,.03)],.07,rim,16)
# ---- the wall with its window: rubber seal, metal frame, the glass is black here ----
wl=mat('wall',(.055,.060,.072),.62);n=N(wl);q=n.n('ShaderNodeTexNoise',{'Scale':60.,'Detail':3.});n.bump(q.outputs[0],.10,.01)
sill=box('sill',12,.5,.12,.05,wl,.04,(0,WY-.12,.02));mesh('wallb',[(-7,WY+.05,-2),(7,WY+.05,-2),(7,WY+.05,.32),(-7,WY+.05,.32)],[(0,1,2,3)],[wl],smooth=False)
al=mat('alu',(.22,.23,.25),.30,1.);rb=mat('seal',(.010,.010,.012),.55)
WX0,WX1,WZ0,WZ1=-3.05,3.05,.34,7.5
tube('fr',[(WX0-.12,WY,WZ0-.10),(WX1+.12,WY,WZ0-.10)],.10,al,20);tube('sl',[(WX0-.05,WY-.02,WZ0-.01),(WX1+.05,WY-.02,WZ0-.01)],.06,rb,16)
for x in(WX0,WX1): tube('v',[(x+(-.12 if x<0 else .12),WY,WZ0-.1),(x+(-.12 if x<0 else .12),WY,WZ1)],.10,al,20);tube('vs',[(x,WY-.02,WZ0),(x,WY-.02,WZ1)],.06,rb,16);
for a,b in((-9,WX0-.1),(WX1+.1,9)): mesh('p',[(a,WY+.03,.4),(b,WY+.03,.4),(b,WY+.03,9),(a,WY+.03,9)],[(0,1,2,3)],[wl],smooth=False)
pane=mat('pane',(.002,.0025,.004),.08,spec=.5);pn=mesh('pane',[(WX0,WY+.06,WZ0),(WX1,WY+.06,WZ0),(WX1,WY+.06,WZ1),(WX0,WY+.06,WZ1)],[(0,1,2,3)],[pane],smooth=False)
# ---- the phone ----
fm=mat('frame',(.42,.44,.48),.26,1.);bk=mat('bezel',(.006,.006,.008),.28,coat=.5);gl=mat('glass',(.003,.0035,.005),.06,0,coat=1.,coat_r=.03)
f=empty('phone');f.location=(CX,CY,.0);f.rotation_euler=(0,0,ROT)
box('fr2',PW,PH,.30,.60,fm,.07,(0,0,.01),f);box('bz',PW-.09,PH-.09,.05,.56,bk,.015,(0,0,.285),f);box('scr',SW,SH,.03,.47,gl,.006,(0,0,.32),f)
for y,l in((2.0,.62),(1.2,.36),(.75,.36)): box('key',.09,l,.12,.03,fm,.02,((PW/2+.01) if l>.5 else(-PW/2-.01),y,.10),f)
bpy.context.view_layer.update();ZT=.352
def at(u,v): return f.matrix_world@Vector((-SW/2+u*SW,SH/2-v*SH,ZT))
# ---- a paper cup with a lid at the back right, a ticket under the phone's left edge ----
cp=mat('cup',(.20,.145,.085),.75);n=N(cp);q=n.n('ShaderNodeTexNoise',{'Scale':30.,'Detail':5.});n.bump(q.outputs[0],.12,.01);ld=mat('lid',(.022,.024,.028),.35,coat=.3)
c1=lathe('cup',[(0,.0),(.44,.0),(.47,.03),(.64,1.42),(.60,1.42),(0,1.38)],m=cp,bevel=.01);c2=lathe('lid',[(0,1.40),(.67,1.40),(.685,1.46),(.66,1.52),(.60,1.55),(.57,1.66),(.54,1.68),(.50,1.62),(0,1.62)],m=ld,bevel=.01)
for o in(c1,c2): o.location=(2.78,1.25,0)
tk=mat('ticket',(.34,.27,.17),.8);box('ticket',1.25,2.5,.012,.08,tk,.003,(-2.35,-2.6,.004),None,(0,0,math.radians(17)))
for i,(y,wd) in enumerate(((.75,.8),(.45,.55),(-.7,.8))): 
    b=box('ln%d'%i,wd,.09,.002,.02,mat('ink',(.05,.045,.05),.8),0,(-2.35,-2.6,.017));b.rotation_euler=(0,0,math.radians(17));d=Matrix.Rotation(math.radians(17),3,'Z')@Vector((0,y,0));b.location+=d
# ---- night light ----
def sky(c,k): q=s.world.node_tree.nodes['Background'];q.inputs[0].default_value=(*c,1);q.inputs[1].default_value=k
sky((.10,.14,.26),.10)
def L(name,loc,to,sx,sy,e,col): o=area(name,loc,to,sx,e,col,sy);o.visible_camera=False;return o
L('win',(0,WY-.1,3.6),(0,-1.5,0),5.6,3.2,150,(.55,.70,1.));L('ceil',(-4.5,-3.5,7),(0,-.5,0),2.2,2.2,250,(.80,.86,1.));L('rim2',(6.5,-1,2.4),(0,-1,0),3,1.2,110,(.55,.70,1.));L('cupl',(5.4,3.0,3.4),(2.6,1.7,.9),1,1,40,(1.,.80,.55))
D=16.;EL=math.radians(53);cd=bpy.data.cameras.new('c');o=link(bpy.data.objects.new('c',cd));s.camera=o;o.rotation_mode='QUATERNION'
T=Vector((0,-.95,.2));aim(o,T+Vector((0,-D*math.cos(EL),D*math.sin(EL))),T,0,(0,0,1));cd.sensor_fit='HORIZONTAL';cd.sensor_width=36;cd.lens=36*D/5.5;cd.shift_y=float(os.environ.get('SHY','0'))
bpy.context.view_layer.update()
px=lambda p:(lambda q:[round(q.x*540,2),round((1-q.y)*960,2)])(wcv(s,o,p))
json.dump({'glass':[px(at(*p)) for p in((0,0),(1,0),(1,1),(0,1))],'window':[px(Vector(p)) for p in((WX0,WY+.06,WZ1),(WX1,WY+.06,WZ1),(WX1,WY+.06,WZ0),(WX0,WY+.06,WZ0))]},open(OUT+'quad.json','w'))
def shot(q): s.render.filepath=OUT+q;bpy.ops.render.render(write_still=True)
if ONLY in('all','base'): shot('base.png')
if ONLY in('all','light'):
    for q in bpy.data.objects:
        if q.type=='LIGHT':q.hide_render=True
    sky((0,0,0),0);s.cycles.samples=max(16,SPP//2)
    for nme,x in(('lampL',-2.3),('lampR',2.3)):
        l=L(nme,(x,WY-.05,3.0),(x*.3,-2,0),.9,1.6,260,(1.,.72,.42));shot(nme+'.png');bpy.data.objects.remove(l)
    em=bpy.data.materials.new('em');em.use_nodes=True;nt=em.node_tree;nt.nodes.clear();e=nt.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(1.,.80,.62,1);e.inputs[1].default_value=9.;u=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(e.outputs[0],u.inputs[0])
    z=Vector((0,0,.004));P=mesh('p',[at(.03,.97)+z,at(.97,.97)+z,at(.97,.03)+z,at(.03,.03)+z],[(0,1,2,3)],[em],smooth=False);P.visible_camera=False;pn.hide_render=True;shot('glow.png')
