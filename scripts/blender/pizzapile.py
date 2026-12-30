"""A hall table at night with a phone standing on a holder and room for a pile of pizza boxes, for web reel 160-pizzapile.
/tmp/bpyenv/bin/python scripts/blender/pizzapile.py 48 100 <out folder> [part]  ->  base.png (no boxes, screen dark), screen.png (only the light of the phone),
box0..box4.png (one closed box each, at its place in the pile, clear background, same view), open1..open4.png (the lowest box with its lid going up) and quad.json (corners of the glass; 540x960 css px).
The app is drawn by the reel; the boxes fall into place there."""
import sys,os
A=sys.argv[:];OUT=A[3].rstrip('/')+'/';os.makedirs(OUT,exist_ok=True)
sys.argv=['objectset.py','phone',A[1],A[2],OUT];sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import objectset as o
from objectset import *
PCT=int(A[2]);SPP=int(A[1]);ONLY=A[4] if len(A)>4 else 'all'
s=o.s=reset(1080,1920,SPP);s.render.resolution_percentage=PCT
sky(NIGHT,.34)
wl=plaster('wall',(.020,.026,.038),.25);slab('wall',30,30,.2,.02,wl,0,0,4,-4.4)
sk=mat('skirt',(.03,.035,.045),.4);T=-3.22
top=wood('top',(.030,.013,.006),(.12,.052,.022),.28);w=slab('top',18,9,.4,.06,top,.05,0,T-.2,.2,(90,0,0))
# the phone stands behind, large, on a small dark holder
W,H=3.62,5.20;SW,SH=W-.20,H-.20
f=empty('ph');f.location=(-.86,-.35,-1.35);f.rotation_euler=(math.radians(-7),math.radians(5),0)
fm=mat('alu',(.36,.38,.42),.26,1.);bz=mat('bz',(.005,.005,.007),.25,coat=.5);g=glassm();rb=mat('rubber',(.012,.013,.016),.6)
for nme,a in(('body',(W,H,.26,.46,fm,.06,0,0,-.02)),('bez',(W-.08,H-.08,.05,.42,bz,.015,0,0,.11)),('glass',(SW,SH,.03,.34,g,.006,0,0,.132))):
    q=slab(nme,*a);q.parent=f
bpy.context.view_layer.update()
at=lambda u,v:f.matrix_world@Vector((-SW/2+u*SW,SH/2-v*SH,.15))
slab('foot',2.0,.34,2.0,.10,rb,.06,-.86,T+.17,-1.5);slab('lip',1.7,.62,.30,.08,rb,.05,-.86,T+.45,-1.05)
# the boxes: brown card, a printed ring and one word on the lid, each a little turned
cd=mat('card',(.40,.235,.115),.82);n=N(cd);t=n.n('ShaderNodeTexNoise',{'Scale':60.,'Detail':4.});n.bump(t.outputs[0],.22,.010)
ed=mat('edge',(.27,.150,.070),.9);rd=mat('red',(.46,.035,.018),.7);wh=mat('cream',(.62,.52,.36),.8)
BW,BH=2.42,.37
def box(i,x,z,a):
    e=empty('b%d'%i);e.location=(x,T+BH*i+BH/2+.012*i,z);e.rotation_euler=(0,math.radians(a),0);P=[]
    def add(q): q.parent=e;P.append(q);return q
    add(slab('low',BW,BH-.12,BW,.03,cd,.012,0,-.05,0));add(slab('lid',BW+.06,.22,BW+.06,.03,cd,.012,0,BH/2-.12,0));add(slab('gap',BW+.02,.03,BW+.02,.01,ed,.003,0,BH/2-.24,0))
    add(slab('tab',.50,.15,.03,.03,ed,.006,0,-.05,BW/2+.02))
    lid=lambda q:(setattr(q,'rotation_euler',(math.radians(-90),0,0)),setattr(q,'location',(0,BH/2-.008,0)),add(q))
    lid(lathe('ring',[(.84,.004),(.91,.004),(.91,.012),(.84,.012)],seg=120,m=rd))
    lid(lathe('ring2',[(.74,.004),(.76,.004),(.76,.012),(.74,.012)],seg=120,m=rd))
    tx=bpy.data.curves.new('tx','FONT');tx.body='PIZZA';tx.size=.37;tx.align_x='CENTER';tx.align_y='CENTER';tx.extrude=.002;tx.font=bpy.data.fonts.load(FONT);q=link(bpy.data.objects.new('tx',tx));tx.materials.append(rd);lid(q);q.location=(0,BH/2+.004,.02)
    return P
BX=[box(i,*p) for i,p in enumerate(((.98,1.15,-6),(1.05,1.10,5),(.93,1.18,-3),(1.03,1.12,7),(.97,1.16,-5)))]
L('key',(-6,7,7),(0,-1,0),2.,2.,1000,(1,.82,.60));L('top',(0,8,2.),(0,-3,1.),4,2.,420,(1.,.86,.66));L('edge',(7,2,-1),(1.6,-1,.4),1.2,6,520,(.52,.68,1));L('wall',(5,7,-.5),(1.6,1.5,-4.4),4,3,300,(1.,.66,.36),False)
cam(13,0,blur=.06,focus=0);s.camera.data.lens=36*17/5.6
bpy.context.view_layer.update()
px=lambda p:(lambda q:[round(q.x*540,2),round((1-q.y)*960,2)])(wcv(s,s.camera,Vector(p)))
json.dump({'glass':[px(at(*p)) for p in((0,0),(1,0),(1,1),(0,1))],'tops':[px((.98,T+(BH+.012)*(i+1),1.1)) for i in range(5)]},open(OUT+'quad.json','w'))
def show(P,v): [setattr(q,'hide_render',not v) for q in P]
[show(P,False) for P in BX]
if ONLY in('all','base'): shot('base.png')
if ONLY=='test': [show(P,True) for P in BX];shot('test.png');[show(P,False) for P in BX]
if ONLY in('all','box'):
    hid=[q for q in bpy.data.objects if q.type in('MESH','CURVE','FONT') and not any(q in P for P in BX)];s.render.image_settings.color_mode='RGBA';s.render.film_transparent=True
    for q in hid:q.visible_camera=False
    for i,P in enumerate(BX): show(P,True);shot('box%d.png'%i);show(P,False)
    s.render.film_transparent=False;s.render.image_settings.color_mode='RGB'
    for q in hid:q.visible_camera=True
if ONLY in('all','open'):
    [show(P,False) for P in BX];hid=[q for q in bpy.data.objects if q.type in('MESH','CURVE','FONT')]
    for q in hid:q.visible_camera=False
    s.render.image_settings.color_mode='RGBA';s.render.film_transparent=True;x,z,a=.98,1.15,-6
    e=empty('op');e.location=(x,T+BH/2,z);e.rotation_euler=(0,math.radians(a),0);KP=BW/2.95;add=lambda q,p=e:(setattr(q,'parent',p),q)[1]
    add(slab('fl',BW,BW,.03,.03,cd,.005,0,-BH/2+.02,0,(90,0,0)))
    for w_,d_,X,Z in((BW,.05,0,BW/2),(BW,.05,0,-BW/2),(.05,BW,-BW/2,0),(.05,BW,BW/2,0)): add(slab('wa',w_,BH-.06,d_,.012,cd,.006,X,-.02,Z))
    h=empty('hinge');h.parent=e;h.location=(0,BH/2-.04,-BW/2)
    add(slab('ld',BW+.07,BW+.07,.04,.03,cd,.008,0,.02,BW/2,(90,0,0)),h);add(slab('lf',BW+.07,.20,.04,.012,cd,.006,0,-.08,BW+.02),h)
    for X in(-1,1): add(slab('ls',.04,.20,BW+.05,.012,cd,.006,X*(BW/2+.03),-.08,BW/2),h)
    cr=mat('crust',(.56,.27,.075),.75);n=N(cr);t=n.n('ShaderNodeTexNoise',{'Scale':5.,'Detail':6.});n.l(n.ramp(t.outputs[0],[(.35,(.66,.36,.12)),(.55,(.50,.21,.05)),(.72,(.16,.055,.015))]),n.b.inputs['Base Color']);n.bump(t.outputs[0],.5,.05)
    sa=mat('sauce',(.50,.045,.008),.32,coat=.4,coat_r=.2);n=N(sa);t=n.n('ShaderNodeTexNoise',{'Scale':7.,'Detail':6.});n.bump(t.outputs[0],.6,.04);ch=mat('mozz',(.84,.70,.44),.34,sss=.2,coat=.4,coat_r=.2);lf=mat('basil',(.045,.17,.018),.4)
    up=lambda q,y=0,X=0,Z=0:(setattr(q,'rotation_euler',(math.radians(-90),0,0)),setattr(q,'location',(X,-BH/2+.06+y,Z)),add(q))
    up(lathe('crust',[(0,0),(1.28,0),(1.38,.06),(1.40,.15),(1.33,.23),(1.22,.20),(1.14,.12),(0,.12)],seg=160,m=cr));up(lathe('sauce',[(0,.155),(1.10,.150),(1.19,.12)],seg=120,m=sa))
    R_=random.Random(4)
    for i in range(13):
        a_=i*2.4;d_=1.02*math.sqrt((i+.4)/13);q=lathe('m',[(0,.045),(.14,.040),(.24,.026),(.30,.008),(.32,-.01)],seg=40,m=ch);up(q,.145,d_*math.cos(a_),d_*math.sin(a_));k=R_.uniform(.6,1.1);q.scale=(k,k*R_.uniform(.7,1.25),1);q.rotation_mode='ZYX';q.rotation_euler=(math.radians(-90),0,R_.uniform(0,3))
    for X,Z,ro in((-.35,.30,.4),(.42,.10,2.2),(-.05,-.50,4.),(.15,.75,5.4),(-.75,-.2,1.2)):
        K=16;v=[(i/K*.42,.115*math.sin(math.pi*(i/K)**.8),.05*math.sin(i/K*3)) for i in range(K+1)]+[(i/K*.42,-.115*math.sin(math.pi*(i/K)**.8),.05*math.sin(i/K*3)) for i in range(K-1,0,-1)]
        q=mesh('leaf',v,[tuple(range(len(v)))],[lf],smooth=False);up(q,.23,X,Z);q.rotation_mode='ZYX';q.rotation_euler=(math.radians(-90),0,ro)
    for q in list(e.children):
        if q.name.split('.')[0] in('crust','sauce','m','leaf'): q.scale=[k*KP for k in q.scale];q.location.x*=KP;q.location.z*=KP;q.location.y=-BH/2+.05+(q.location.y+BH/2-.05)*KP
    for i,g_ in enumerate((22,52,80,95)): h.rotation_euler=(math.radians(-g_),0,0);shot('open%d.png'%(i+1))
    for q in hid:q.visible_camera=True
    for n_ in [q.name for q in e.children_recursive]+[e.name]: bpy.data.objects.remove(bpy.data.objects[n_])
    s.render.film_transparent=False;s.render.image_settings.color_mode='RGB'
if ONLY in('all','light'):
    for x in bpy.data.objects:
        if x.type=='LIGHT':x.hide_render=True
    sky((0,0,0),0);em=bpy.data.materials.new('em');em.use_nodes=True;nt=em.node_tree;nt.nodes.clear();e=nt.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(1,.95,.86,1);e.inputs[1].default_value=4.;u=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(e.outputs[0],u.inputs[0])
    P=mesh('p',[at(.03,.97),at(.97,.97),at(.97,.03),at(.03,.03)],[(0,1,2,3)],[em],smooth=False);P.location.z+=.006;P.visible_camera=False;shot('screen.png')
