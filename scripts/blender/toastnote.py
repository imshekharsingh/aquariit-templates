"""A toaster on a kitchen worktop in the early morning; a slice of bread carries an app's message, for web reel 161-toastgone.
/tmp/bpyenv/bin/python scripts/blender/toastnote.py 48 100 <out folder> [part]  ->  base.png (toaster, slot empty), front.png (only the toaster's front half
and the worktop, clear background, laid over the bread), lever.png, bread.png and burnt.png (one toast alone, clear background, at its highest place) and quad.json
(corners of the flat part of the bread, y of the slot; 540x960 css px). The words on the toast are drawn by the reel."""
import sys,os
A=sys.argv[:];OUT=A[3].rstrip('/')+'/';os.makedirs(OUT,exist_ok=True)
sys.argv=['objectset.py','phone',A[1],A[2],OUT];sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import objectset as o
from objectset import *
PCT=int(A[2]);SPP=int(A[1]);ONLY=A[4] if len(A)>4 else 'all'
s=o.s=reset(1080,1920,SPP);s.render.resolution_percentage=PCT
sky(NIGHT,.40)
tl=mat('tile',(.022,.030,.040),.18,coat=.4);gr=mat('joint',(.008,.009,.011),.8);slab('wall',30,30,.2,.02,gr,0,0,4,-5.2)
for i in range(-7,8):
    for j in range(-4,12): slab('t',1.40,.92,.10,.03,tl,.02,i*1.46+(.73 if j%2 else 0),-1.6+j*.98,-5.06)
T=-3.95;top=wood('top',(.022,.010,.005),(.085,.038,.018),.30);slab('top',16,9,.4,.05,top,.04,0,T-.2,.6,(90,0,0))
# the toaster: a rounded steel body with one long slot, dark ends, a lever and a dial on the front
W,H,D_=4.7,2.35,2.3;Y=T+.16+H/2;st=brushed('steel',(.50,.50,.52),.24);dk=mat('dark',(.010,.011,.014),.45,coat=.3);ch=mat('chrome',(.7,.7,.7),.12,1.);am=mat('am',(.9,.40,.05),.4)
SW,SD=3.55,.62;SZ=.10                                      # the slot, and its place in depth
F=[slab('front',W,H,.95,.42,st,.16,0,Y,SZ+SD/2+.475)];B=[slab('back',W,H,.75,.42,st,.16,0,Y,SZ-SD/2-.375)]
for x in(-1,1): w=(W-SW)/2;q=slab('side',w,H-.02,SD+.5,.10,st,.02,x*(SW/2+w/2-.06),Y-.04,SZ);B.append(q)
B.append(slab('inner',SW,H-.5,SD,.02,mat('hole',(.004,.004,.005),.9),0,0,Y-.2,SZ-.30))
rf=slab('rimf',SW+.16,.10,.10,.04,ch,.03,0,Y+H/2-.02,SZ+SD/2+.02);F.append(rf);B.append(slab('rimb',SW+.16,.10,.10,.04,ch,.03,0,Y+H/2-.02,SZ-SD/2-.02))
zf=SZ+SD/2+.95;F.append(slab('plate',W-1.0,.10,.03,.04,dk,.01,0,Y-H/2+.30,zf));kn=turned('knob',[(0,0),(.30,0),(.30,.16),(.25,.21),(0,.21)],dk,1.55,Y-.30,zf);F.append(kn);F.append(slab('mark',.045,.20,.02,.01,am,.004,1.55,Y-.14,zf+.215))
F.append(slab('rail',.12,1.35,.03,.05,dk,.01,-1.75,Y+.1,zf))
for x in(-1.6,1.6): F.append(turned('foot',[(0,0),(.16,0),(.16,.2),(0,.2)],dk,x,T,.6)); F[-1].rotation_euler=(math.radians(-90),0,0)
LV=slab('lever',.52,.20,.34,.08,dk,.05,-1.75,Y+.58,zf+.16);F.append(LV)
# the toast: a slice with a rounded top, brown crust and a lighter face
BW,BH=3.35,3.55
def outline(k):
    P=[];w,h=BW/2*k,BH/2*k
    for a in np.linspace(-90,0,8): P.append((w-.22+.22*math.cos(math.radians(a)),-h+.22+.22*math.sin(math.radians(a))))
    for u in np.linspace(0,1,40):
        a=math.pi*u;x=math.cos(a);P.append((x*w*(1+.07*math.sin(math.pi*min(1,2*min(u,1-u)*1.6))),h*.42+(h*.58)*math.sin(a)**.62))
    for a in np.linspace(180,270,8): P.append((-w+.22+.22*math.cos(math.radians(a)),-h+.22+.22*math.sin(math.radians(a))))
    return P
crm=mat('crumb',(.60,.33,.12),.85);n=N(crm);tc=n.n('ShaderNodeTexCoord').outputs['Object'];t=n.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':1.1,'Detail':6.});t2=n.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':26.,'Detail':4.})
n.l(n.ramp(n.math('ADD',n.math('MULTIPLY',t.outputs[0],.75),n.math('MULTIPLY',t2.outputs[0],.25)),[(.34,(.70,.43,.17)),(.52,(.56,.29,.09)),(.68,(.34,.14,.035))]),n.b.inputs['Base Color']);n.bump(t2.outputs[0],.7,.03)
cru=mat('crust',(.20,.075,.020),.7);n=N(cru);t=n.n('ShaderNodeTexNoise',{'Scale':9.,'Detail':5.});n.bump(t.outputs[0],.4,.03)
def loaf(name,k,d,m,b):
    P=outline(k);K=len(P);v=[(x,y,-d/2) for x,y in P]+[(x,y,d/2) for x,y in P];q=mesh(name,v,[tuple(range(K,2*K)),tuple(range(K-1,-1,-1))]+[(i,(i+1)%K,K+(i+1)%K,K+i) for i in range(K)],[m],smooth=True);bev(q,b,4);return q
UP=Y+H/2+BH/2-.30
BR=[loaf('crust',1.,.40,cru,.09),loaf('face',.93,.43,crm,.03)]
for q in BR:q.location=(0,UP,SZ)
bpy.context.view_layer.update()
def lights():
    L('key',(-6,7,7),(0,0,0),2.2,2.2,1050,(1,.84,.64));L('top',(0,8.5,1.),(0,-2,.6),5,1.6,420,(1.,.88,.70));L('edge',(7,2,-1),(1.6,-1,.4),1.2,6,560,(.52,.68,1));L('front',(2.5,2,12),(0,0,0),2,3,150,(.9,.92,1))
lights();L('wall',(5,7,-1),(1.,1.5,-5),4,3,260,(.60,.74,1),False)
cam(11,0,blur=.05,focus=0);s.camera.data.lens=36*17/5.6
bpy.context.view_layer.update()
px=lambda p:(lambda q:[round(q.x*540,2),round((1-q.y)*960,2)])(wcv(s,s.camera,Vector(p)))
json.dump({'face':[px((x*1.30,UP+y,SZ+.215)) for x,y in((-1,1.35),(1,1.35),(1,-1.05),(-1,-1.05))],'slot':px((0,Y+H/2,SZ+SD/2)),'lever':[px((-1.75,Y+.58,zf+.3)),px((-1.75,Y-.40,zf+.3))],'unit':px((0,1,SZ))[1]-px((0,0,SZ))[1]},open(OUT+'quad.json','w'))
every=[q for q in bpy.data.objects if q.type in('MESH','CURVE','FONT')]
def alone(P):
    for q in every:q.visible_camera=q in P
    s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
def full():
    for q in every:q.visible_camera=True
    s.render.film_transparent=False;s.render.image_settings.color_mode='RGB'
if ONLY=='test': shot('test.png')
if ONLY in('all','bread'):
    alone(BR);shot('bread.png')
    for m,cs in((crm,((.020,.013,.010),(.010,.007,.006),(.040,.020,.012))),(cru,None)):
        nt=m.node_tree
        if cs:
            for e_,c_ in zip([q for q in nt.nodes if q.type=='VALTORGB'][0].color_ramp.elements,cs): e_.color=(*c_,1)
        else: [q for q in nt.nodes if q.type=='BSDF_PRINCIPLED'][0].inputs['Base Color'].default_value=(.008,.006,.005,1)
    shot('burnt.png');full()
for q in BR:q.hide_render=True
if ONLY in('all','base'):
    LV.hide_render=True;shot('base.png');alone(F);shot('front.png');LV.hide_render=False;alone([LV]);shot('lever.png');full()
