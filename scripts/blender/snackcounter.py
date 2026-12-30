"""A cinema snack counter that ends in the middle of nowhere and three tubs of popcorn as single pictures, for web reel 158-popcornfall.
/tmp/bpyenv/bin/python scripts/blender/snackcounter.py 48 100 <out folder>  ->  base.png (the empty counter), glow.png (only the warm lamp over it),
tub-S.png, tub-M.png, tub-L.png (clear background, same light and same scale: 1 unit = 192 px, the foot of the tub 40 px above the lower edge) and
corn-0.png to corn-4.png (loose popped corn). The reel stands the tubs on the counter, pushes them and lets the last one fall."""
import sys,os
A=sys.argv[:];OUT=A[3].rstrip('/')+'/';os.makedirs(OUT,exist_ok=True)
sys.argv=['objectset.py','popcorn',A[1],A[2],OUT];sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import objectset as o
from objectset import *
PCT=int(A[2]);SPP=int(A[1]);ONLY=A[4] if len(A)>4 else 'all'
s=o.s=reset(1080,1920,SPP);s.render.resolution_percentage=PCT
sky(NIGHT,.40)
T=-2.14;EDGE=2.08                                 # height of the counter top, and where it ends (540 css px are 5.6 units; the picture is 680 css px wide, so the reel can move along it)
def lights(k=1.):
    L('key',(-6,7,7),(0,-.6,0),2.2,2.2,1050*k,(1,.84,.66));L('top',(0,8,2),(0,-.5,-.4),6,1.4,420*k,(.80,.86,1));L('edge',(7,3,-1.2),(1.2,-1,.4),1.2,6,620*k,(.52,.68,1));L('front',(1.5,1.5,13),(0,-.6,0),3,2,200*k,(1.,.92,.82))
R=random.Random(4)
if ONLY in('all','base','light'):
    ground(None,-9,1.)
    top=wood('top',(.030,.012,.006),(.105,.045,.020),.24);body=paint('body',(.085,.012,.014),.36,.4);br=brushed('brass',(.42,.27,.11),.24)
    W=9.;b=slab('top',W,.20,2.6,.08,top,.06,EDGE-W/2,T-.10,-.2);slab('lip',W-.10,.075,2.62,.03,br,.02,EDGE-W/2-.05,T-.245,-.2);slab('body',W-.34,3.6,2.2,.05,body,.05,EDGE-W/2-.17,T-2.05,-.35)
    for i in range(7): slab('rib',.05,3.0,.05,.02,br,.015,EDGE-.55-i*.9,T-2.05,.77)
    lights();L('wall',(4,8,-3),(1.2,2.4,-9),5,3,300,(.62,.76,1),False)
    cam(5,0,blur=.10,focus=-.4);s.render.resolution_x=1360;s.camera.data.lens=36*17/(5.6*1360/1080);s.camera.data.shift_x=70/680;s.camera.data.sensor_fit='HORIZONTAL'
    bpy.context.view_layer.update()
    px=lambda p:(lambda q:[round(q.x*680,2),round((1-q.y)*960,2)])(wcv(s,s.camera,Vector(p)))
    json.dump({'stand':[px((x,T,.35)) for x in(-2,-1,0,1,EDGE)]},open(OUT+'quad.json','w'))
    if ONLY!='light': shot('base.png')
    for x in bpy.data.objects:
        if x.type=='LIGHT':x.hide_render=True
    sky((0,0,0),0);L('lamp',(0,5.4,1.6),(0,T,.2),.9,.9,420,(1.,.74,.42));shot('glow.png')
if ONLY in('all','tubs'):
    for x in list(bpy.data.objects): bpy.data.objects.remove(x)
    st=mat('stripes',(.5,.1,.05),.55,coat=.15);n=N(st);tc=n.n('ShaderNodeTexCoord').outputs['Object'];sp=n.n('ShaderNodeSeparateXYZ',{0:tc});an=n.math('MULTIPLY',n.math('ARCTAN2',sp.outputs[1],sp.outputs[0]),18/math.tau);fr=n.math('FRACT',n.math('ADD',an,40.))
    n.l(n.ramp(fr,[(.49,(.30,.020,.018)),(.50,(.34,.30,.24))]),n.b.inputs['Base Color'])
    pc=mat('corn',(.66,.52,.27),.62,sss=.25);n=N(pc);ns=n.n('ShaderNodeTexNoise',{'Vector':n.n('ShaderNodeTexCoord').outputs['Object'],'Scale':1.6,'Detail':3.});n.l(n.ramp(ns.outputs[0],[(.36,(.40,.20,.040)),(.50,(.48,.35,.15)),(.62,(.50,.41,.25))]),n.b.inputs['Base Color']);K=popped(random.Random(2),pc)
    s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA';lights(1.25)
    def one(name,H,W): # a flat view: the picture is W x H px at 192 px a unit, foot 40 px above the lower edge
        s.render.resolution_x,s.render.resolution_y=W,H;D=17.;c=bpy.data.cameras.new('c');k=link(bpy.data.objects.new('c',c));s.camera=k;a=math.radians(5);t=Vector((0,(H/2-40)/192,.2));k.rotation_mode='QUATERNION';aim(k,t+D*Vector((0,math.sin(a),math.cos(a))),t,0,(0,1,0))
        c.sensor_fit='HORIZONTAL';c.sensor_width=36;c.lens=36*D/(W/192);shot(name);bpy.data.objects.remove(k)
    for q,h,r0,r1 in(('S',.98,.40,.54),('M',1.24,.48,.66),('L',1.54,.57,.79)):
        O=tub(R,K,0,0,0,h,r0,r1,st,int(46*r1/.6),.155);one('tub-%s.png'%q,560,460)
        for x in O: bpy.data.objects.remove(x)
    for i in range(5):
        c=link(bpy.data.objects.new('c',K[i]));c.location=(0,.25,.2);c.scale=(.155,)*3;c.rotation_euler=(i*1.3,i*.7,i*2.1);s.render.resolution_percentage=100;one('corn-%d.png'%i,176,176);bpy.data.objects.remove(c)
