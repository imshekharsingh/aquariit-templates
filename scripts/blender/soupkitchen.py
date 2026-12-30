"""A tablet with a recipe behind a pot of soup in a dark kitchen, for web reel 159-recipejump.
/tmp/bpyenv/bin/python scripts/blender/soupkitchen.py 48 100 <out folder>  ->  base.png (screen dark), screen.png (only the light of the tablet),
salt.png (a heap of salt alone, clear background, same view), carton.png (the salt box alone) and quad.json (corners of the glass, the middle of the soup; 540x960 css px).
The recipe and the falling salt are drawn by the reel."""
import sys,os
A=sys.argv[:];OUT=A[3].rstrip('/')+'/';os.makedirs(OUT,exist_ok=True)
sys.argv=['objectset.py','phone',A[1],A[2],OUT];sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import objectset as o
from objectset import *
PCT=int(A[2]);SPP=int(A[1]);ONLY=A[4] if len(A)>4 else 'all'
s=o.s=reset(1080,1920,SPP);s.render.resolution_percentage=PCT
TILT=17
sky(NIGHT,.38)
# the kitchen: tiles far behind, a wooden worktop, a tablet on it that faces the camera, a pot in front
tl=mat('tile',(.020,.026,.034),.16,coat=.4);gr=mat('joint',(.008,.009,.011),.8)
slab('wall',30,30,.2,.02,gr,0,0,4,-5.2)
for i in range(-7,8):
    for j in range(-2,12): slab('t',1.40,.92,.10,.03,tl,.02,i*1.46+(.73 if j%2 else 0),-1.6+j*.98,-5.06)
T=-3.55
top=wood('top',(.022,.010,.005),(.085,.038,.018),.30);w=slab('top',16,9,.4,.05,top,.04,0,T-.2,.6,(90,0,0))
W,H=4.62,4.46;SW,SH=W-.34,H-.34
f=empty('tab');f.location=(0,-.07,-.9);f.rotation_euler=(math.radians(-TILT-2),0,0)
fm=mat('alu',(.30,.31,.34),.28,1.);bz=mat('bz',(.006,.006,.008),.25,coat=.5);g=glassm()
for nme,a in(('body',(W,H,.22,.34,fm,.05,0,0,-.02)),('bez',(W-.07,H-.07,.05,.31,bz,.015,0,0,.09)),('glass',(SW,SH,.03,.20,g,.006,0,0,.112))):
    q=slab(nme,*a);q.parent=f
bpy.context.view_layer.update()
at=lambda u,v:f.matrix_world@Vector((-SW/2+u*SW,SH/2-v*SH,.13))
# the pot: enamel, two handles, tomato soup
en=mat('enamel',(.018,.040,.070),.22,coat=.7,coat_r=.06);rm=mat('rim',(.50,.50,.50),.18,1.);sp=mat('soup',(.36,.040,.010),.22,coat=.5,coat_r=.12)
n=N(sp);tc=n.n('ShaderNodeTexCoord').outputs['Object'];no=n.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':2.2,'Detail':5.});n.bump(no.outputs[0],.25,.05);n.l(n.ramp(no.outputs[0],[(.35,(.26,.022,.006)),(.6,(.46,.075,.018))]),n.b.inputs['Base Color'])
PZ=2.15;R0=1.92;HT=1.35;PY=T
def upright(o_,y): o_.matrix_world=Matrix.Translation((0,y,PZ))@Matrix.Rotation(math.radians(-90),4,'X');return o_
upright(lathe('pot',[(0,0),(R0*.93,0),(R0,.12),(R0,HT),(R0-.07,HT),(R0-.07,.3),(0,.3)],seg=200,m=en,sharp=40),PY);upright(lathe('rim',[(R0-.08,HT),(R0+.05,HT),(R0+.05,HT+.06),(R0-.08,HT+.06)],seg=200,m=rm),PY)
SY=PY+HT-.22;upright(lathe('soup',[(0,0),(R0-.08,0),(R0-.08,-.05)],seg=160,m=sp),SY)
for x in(-1,1): tube('h',[(x*R0,PY+1.02,PZ-.38),(x*(R0+.42),PY+1.05,PZ-.32),(x*(R0+.42),PY+1.05,PZ+.32),(x*R0,PY+1.02,PZ+.38)],.085,en,16)
wh=mat('salt',(.86,.86,.85),.5,sss=.12);N_=N(wh);tc=N_.n('ShaderNodeTexCoord').outputs['Object'];t_=N_.n('ShaderNodeTexVoronoi',{'Vector':tc,'Scale':34.});N_.bump(t_.outputs[0],1.,.030);N_.l(N_.ramp(t_.outputs['Color'],[(.15,(.55,.56,.58)),(.5,(.88,.88,.87)),(.9,(.97,.97,.96))]),N_.b.inputs['Base Color'])
hf=lambda r_:.99*max(0,1-r_/1.32)**1.25/(1+.0*r_)*(1-.10*math.exp(-(r_/.10)**2))
RR=list(np.linspace(.02,1.32,40));SG=140;hv=[(r_*math.cos(a),hf(r_)+.012*math.sin(a*9+r_*14)*(r_<1.2),r_*math.sin(a)) for r_ in RR for a in np.linspace(0,math.tau,SG,endpoint=False)]+[(0,hf(0),0)]
heap=mesh('heap',hv,[(i*SG+j,i*SG+(j+1)%SG,(i+1)*SG+(j+1)%SG,(i+1)*SG+j) for i in range(len(RR)-1) for j in range(SG)]+[(len(hv)-1,(j+1)%SG,j) for j in range(SG)],[wh],sharp=180);heap.location=(0,SY-.02,PZ)
import bmesh;bm=bmesh.new();bm.from_mesh(heap.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(heap.data);bm.free();heap.hide_render=True
def lights():
    L('key',(-6,7,6),(0,-1,0),2.,2.,900,(1,.82,.60));L('top',(0,7.5,1.),(0,-3,1.6),4,1.6,360,(1.,.86,.66));L('edge',(7,2,-1),(1.6,-1,.4),1.2,6,480,(.52,.68,1))
lights();L('wall',(5,7,-1),(1.,1.5,-5),4,3,240,(.60,.74,1),False)
cam(TILT,0,blur=.07,focus=0);s.camera.data.lens=36*17/5.6
bpy.context.view_layer.update()
px=lambda p:(lambda q:[round(q.x*540,2),round((1-q.y)*960,2)])(wcv(s,s.camera,Vector(p)))
json.dump({'glass':[px(at(*p)) for p in((0,0),(1,0),(1,1),(0,1))],'soup':px((0,SY,PZ)),'peak':px((0,SY+.9,PZ)),'rim':[px((x,PY+HT,PZ)) for x in(-R0,R0)]},open(OUT+'quad.json','w'))
if ONLY in('all','base'): shot('base.png')
if ONLY in('all','salt','carton'):
    old=(s.camera,s.render.resolution_x,s.render.resolution_y);ca=empty('ca');bx=mat('carton',(.030,.085,.20),.45,coat=.2);wt=mat('white',(.60,.57,.50),.5)
    P_=[slab('ct',1.24,1.80,.62,.03,bx,.015,0,0,0),slab('bd',1.244,.62,.624,.012,wt,.006,0,-.02,0),slab('sp',.34,.10,.30,.02,wt,.01,-.36,.94,0)]
    tx=bpy.data.curves.new('tx','FONT');tx.body='SALT';tx.size=.44;tx.align_x='CENTER';tx.align_y='CENTER';tx.extrude=.003;tx.font=bpy.data.fonts.load(FONT);to=link(bpy.data.objects.new('tx',tx));to.location=(0,-.02,.318);tx.materials.append(bx);P_.append(to)
    H_=[q for q in bpy.data.objects if q.type in('MESH','CURVE','FONT') and q not in P_]
    for q in H_:q.hide_render=True
    for q in P_:q.location.y+=2.;q.location.z+=2.5
    s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA';s.render.resolution_x=s.render.resolution_y=480;c=bpy.data.cameras.new('c2');k=link(bpy.data.objects.new('c2',c));s.camera=k;t=Vector((0,2.,2.5));k.rotation_mode='QUATERNION';aim(k,t+Vector((0,2.2,17)),t,0,(0,1,0));c.sensor_width=36;c.lens=36*17/2.5;L('near',(-3,5,12),(0,2,2.5),3,3,420,(1,.90,.76));shot('carton.png')
    for q in P_+[k]+[q for q in bpy.data.objects if q.name.startswith('near')]:bpy.data.objects.remove(q)
    s.camera,s.render.resolution_x,s.render.resolution_y=old;s.render.film_transparent=False;s.render.image_settings.color_mode='RGB'
    for q in H_:q.hide_render=(q==heap)
if ONLY in('all','salt'):
    hid=[q for q in bpy.data.objects if q.type in('MESH','CURVE') and q!=heap]
    for q in hid:q.hide_render=True
    heap.hide_render=False;s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA';shot('salt.png');s.render.film_transparent=False;s.render.image_settings.color_mode='RGB';heap.hide_render=True
    for q in hid:q.hide_render=False
if ONLY in('all','light'):
    for x in bpy.data.objects:
        if x.type=='LIGHT':x.hide_render=True
    sky((0,0,0),0);em=bpy.data.materials.new('em');em.use_nodes=True;nt=em.node_tree;nt.nodes.clear();e=nt.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(1,.95,.86,1);e.inputs[1].default_value=4.;u=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(e.outputs[0],u.inputs[0])
    P=mesh('p',[at(.03,.97),at(.97,.97),at(.97,.03),at(.03,.03)],[(0,1,2,3)],[em],smooth=False);P.location.z+=.006;P.visible_camera=False;shot('screen.png')
