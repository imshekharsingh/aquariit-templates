"""The pen film's world: one shop with its front, till and back. python world.py lum|id <first> <last> <step>
lum = soft light for the shading, id = which object every pixel belongs to, for clean pen lines. Frames are 12 a second. pen.py draws them."""
import sys,math,os,random,json
MODE=sys.argv[1]; F0,F1,FK=map(int,sys.argv[2:5]); LUM=MODE=='lum'; sys.argv=['x',os.environ['BL_OUT']+'/x.png','5' if LUM else '1','540' if LUM else '1440','clay']

import sys,math,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import lib,bpy,bmesh,random; from lib import *
from mathutils import Vector
out=sys.argv[1]; spp=int(sys.argv[2]) if len(sys.argv)>2 else 40; W=int(sys.argv[3]) if len(sys.argv)>3 else 1080; CLAY='clay' in sys.argv
s=reset(W,W*16//9,spp); rnd=random.Random(5)
def box(n,c,d,m,b=.03):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); [setattr(v,'co',Vector((v.co.x*d[0]+c[0],v.co.y*d[1]+c[1],v.co.z*d[2]+c[2]))) for v in bm.verts]
    me=bpy.data.meshes.new(n); bm.to_mesh(me); me.materials.append(m); o=link(bpy.data.objects.new(n,me))
    if b: q=o.modifiers.new('b','BEVEL'); q.width=b; q.segments=3
    return o
white=mat('w',(.82,.82,.80),.55); wall=mat('wall',(.80,.79,.76),.6); dark=mat('dark',(.02,.03,.05),.25); orange=mat('or',(.9,.27,.03),.45); figm=mat('fig',(.74,.76,.80),.5,sss=.1); frame=mat('fr',(.04,.09,.2),.35)
glass=mat('gl',(.75,.85,.95),.04,trans=1.,ior=1.15); lampon=mat('sg',(.5,.06,.01),.4,emit=.75,ecol=(1.,.10,.006)); chalk=mat('ch',(.75,.86,1.),.7,emit=.55,ecol=(.7,.84,1.)); faint=mat('fa',(.2,.36,.62),.8,emit=.10,ecol=(.5,.7,1.))
paper=mat('paper',(.022,.075,.21),.75); q=N(paper); tc=q.n('ShaderNodeTexCoord').outputs['Object']; q.bump(q.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':9.,'Detail':6.}).outputs[0],.25,.02)
if CLAY: 
    for m in(paper,):m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.85,.85,.85,1)
box('sheet',(0,2,-.05),(60,60,.1),paper,0)
if CLAY: chalk=faint=mat('none',(.85,.85,.85),.9); lampon=mat('sg2',(.9,.2,.02),.6)

grey=lambda n,v,r=.7:mat(n,(v,v,v*1.02),r)
white=grey('w2',.88); wall=grey('wl',.80); dark=grey('dk',.10); frame=grey('fr2',.20); mid=grey('md',.45); figm=grey('fg',.80); orange=grey('og',.62); blue=grey('bl',.50); glass=grey('gls',.06,.3)
font=bpy.data.fonts.load(os.path.dirname(os.path.abspath(__file__))+'/sg800.ttf')
def word(t,at,size,m,rot=(0,0,0),al='CENTER',ext=.004):
    c=bpy.data.curves.new(t,'FONT'); c.body=t; c.font=font; c.size=size; c.align_x=al; c.align_y='CENTER'; c.extrude=ext; o=link(bpy.data.objects.new(t,c)); o.data.materials.append(m); o.location=at; o.rotation_euler=rot; return o

OB={}; CAT={}; NAME={}
def reg(o,cat='',name=None):
    k=len(OB)+1; o.pass_index=k; OB[k]=o; CAT[k]=cat; NAME[k]=name or o.name; return o
def B(n,c,d,m,cat='',b=.02): return reg(box(n,c,d,m,b),cat,n)
FL=[]                                                        # paving and floor lines, thin
sheet=bpy.data.objects['sheet']; reg(sheet,'','sheet')
for x in range(-9,10): FL.append(B('pave',(x*1.25,-6.3,.003),(.018,12.6,.006),dark,b=0))
for y in range(-10,1): FL.append(B('pave',(0,y*1.25,.003),(24,.018,.006),dark,b=0))
D=8.2; H=2.5
B('floor',(0,D/2,.03),(4.6,D,.06),white)
for x in(-2.24,2.24): B('side',(x,D/2,H/2),(.12,D,H),wall)
B('backw',(0,D-.06,H/2),(4.6,.12,H),wall)
ROOF=[B('roof',(0,D/2,H+.05),(4.8,D+.2,.12),white)]
B('fascia',(0,.02,2.22),(4.6,.16,.72),frame)
for x in(-2.2,-.62,.62,2.2): B('post',(x,.02,1.0),(.09,.12,2.0),frame,b=.01)
for x in(-1.41,1.41): B('sill',(x,.02,.3),(1.5,.14,.45),mid,b=.01); B('pane',(x,.04,1.2),(1.5,.03,1.4),glass,b=0)
DOOR=B('door',(0,.02,1.0),(1.15,.05,1.95),mid,b=.01); BAR=B('bar',(.4,-.05,1.0),(.05,.05,.6),white)
import mathutils
for k in range(9):
    o=box('aw',(-2.05+k*.5125,-.38,1.92),(.5,.95,.05),white if k%2 else frame,.015); T=mathutils.Matrix.Translation; o.data.transform(T((0,-.38,1.92))@mathutils.Matrix.Rotation(math.radians(20),4,'X')@T((0,.38,-1.92))); reg(o,'','awn')
reg(word('yourwebsite.com',(0,-.075,2.24),.40,white,(math.pi/2,0,0),ext=.015),'','name')
RAIL=B('rail',(0,.3,2.72),(3.6,.06,.06),frame); OPN=reg(word('OPEN',(0,.25,3.22),1.25,frame,(math.radians(78),0,0),ext=.05),'blue','OPEN'); DWN=reg(word('DOWN',(0,.25,3.22),1.25,orange,(math.radians(78),0,0),ext=.05),'orange','DOWN')
# front: two copies of the page on stands
COP=[]
for sx in(-1.72,1.72):
    g=[]
    for dx in(-.5,.5): g.append(B('leg',(sx+dx,-1.5,.45),(.06,.06,.9),frame,b=.01))
    g+=[B('page',(sx,-1.5,1.55),(1.62,.08,1.5),white),B('bar_',(sx,-1.55,2.19),(1.62,.05,.22),mid,b=.01),B('pic',(sx-.36,-1.55,1.62),(.66,.03,.72),mid,b=.01),B('btn',(sx+.42,-1.55,1.36),(.56,.03,.2),orange,'orange',.01)]
    for i,w in enumerate((.56,.46,.36)): g.append(B('txt',(sx+.14+w/2,-1.55,1.92-i*.14),(w,.03,.05),dark,b=0))
    g.append(reg(word('copy',(sx-.72,-1.585,2.185),.17,white,(math.pi/2,0,0),'LEFT',.004),'','copyw')); COP+=g
# till
TILL=[B('counter',(1.15,4.1,.5),(1.5,.62,1.0),mid),B('top',(1.15,4.1,1.03),(1.66,.76,.07),white),B('till',(1.42,4.1,1.22),(.42,.36,.30),dark),B('tills',(1.42,3.90,1.30),(.32,.03,.16),white,b=0),reg(word('CHECKOUT',(1.15,3.775,.56),.35,white,(math.pi/2,0,0),ext=.012),'','TILLw')]
ROPE=[]
for x in(-1.75,-.95,-.15): ROPE+=[B('stand',(x,3.28,.42),(.05,.05,.84),dark,'blue'),B('foot',(x,3.28,.05),(.2,.2,.04),dark,'blue')]
for x in(-1.35,-.55): ROPE.append(B('rope',(x,3.28,.70),(.8,.035,.035),dark,'blue',0))
# back: two machines, one line that feeds them
RK=[]; LED=[]
for m,x in enumerate((-1.12,1.12)):
    g=[B('rack',(x,7.1,.95),(1.15,.8,1.78),frame)]; L=[]
    for r in range(4): 
        z=.34+r*.41; g.append(B('unit',(x,6.68,z),(1.0,.06,.33),mid,b=.01))
        for c in range(3): L.append(B('led',(x+.17+c*.13,6.63,z),(.085,.05,.085),white,'led%d'%m,.01))
        for c in range(4): g.append(B('vent',(x-.40+c*.10,6.635,z),(.035,.03,.2),dark,b=0))
    RK.append(g); LED.append(L)
W0=[B('wire',(0,5.55,.075),(.07,1.0,.03),blue,'blue',0)]; W=[[B('wire',(sg*.56,6.02,.075),(1.19,.07,.03),blue,'wire%d'%m,0),B('wire',(sg*1.12,6.33,.075),(.07,.62,.03),blue,'wire%d'%m,0)] for m,sg in((0,-1),(1,1))]
SW=B('switch',(0,6.02,.10),(.24,.24,.07),white,'')
X=[B('cross',(-1.12,6.55,1.0),(.16,.05,1.9),orange,'orange',.01),B('cross',(-1.12,6.55,1.0),(.16,.05,1.9),orange,'orange',.01)]
for o,a_ in zip(X,(35,-35)): 
    o.data.transform(T((1.12,-6.55,-1.0))); o.location=(-1.12,6.5,1.0); o.rotation_euler=(0,math.radians(a_),0)
# scale figures, three poses, like the ones on an architect's model
def cap(bm,a,b,ra,rb):
    a,b=Vector(a),Vector(b); d=b-a; q=d.to_track_quat('Z','Y'); g=bmesh.ops.create_cone(bm,cap_ends=True,segments=14,radius1=ra,radius2=rb,depth=d.length)['verts']
    for v in g: v.co=q@v.co+(a+b)/2
    for c,r in((a,ra),(b,rb)): 
        g=bmesh.ops.create_uvsphere(bm,u_segments=14,v_segments=8,radius=r)['verts']
        for v in g: v.co+=c
def fig(n,st,arm,skirt=0,bag=0):
    bm=bmesh.new()
    for j in(-1,1): f=j*st; cap(bm,(j*.045,0,.50),(j*.05,f*.5,.27),.062,.045); cap(bm,(j*.05,f*.5,.27),(j*.055,f+(-.03 if f else 0),.035),.045,.032); cap(bm,(j*.055,f,.03),(j*.06,f-.09,.025),.03,.024)
    cap(bm,(0,0,.50),(0,-.01,.80),.105,.115); cap(bm,(-.07,0,.80),(.07,0,.80),.075,.075); cap(bm,(0,0,.86),(0,-.01,.93),.034,.034)
    if skirt: cap(bm,(0,0,.38),(0,0,.58),.135,.10)
    g=bmesh.ops.create_uvsphere(bm,u_segments=16,v_segments=10,radius=.07)['verts']
    for v in g: v.co=Vector((v.co.x,v.co.y*1.08,v.co.z*1.22))+Vector((0,-.015,1.0))
    for j in(-1,1):
        e=(j*.17,-.02,.62) if not(arm and j>0) else (.16,-.10,.68); h=(j*.15,-.05,.47) if not(arm and j>0) else (.09,-.22,.80); cap(bm,(j*.125,0,.82),e,.042,.034); cap(bm,e,h,.034,.027)
    if bag: g=bmesh.ops.create_cube(bm,size=1)['verts']; [setattr(v,'co',Vector((v.co.x*.07-.19,v.co.y*.19-.05,v.co.z*.22+.33))) for v in g]
    me=bpy.data.meshes.new(n); bm.to_mesh(me); o=link(bpy.data.objects.new(n,me)); r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=.012; k=o.modifiers.new('s','SMOOTH'); k.iterations=5; k.factor=.6
    dg=bpy.context.evaluated_depsgraph_get(); m2=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o); m2.shade_smooth(); return m2

P=[fig('a',0,1),fig('b',.10,0),fig('c',0,1,1),fig('d',.13,1)]; O=[fig('e',.09,0,0,1),fig('f',0,0,1,1)]; WK=[fig('w0',-.15,0),fig('w1',-.05,1),fig('w2',.05,0),fig('w3',.15,1)]; WO=[fig('v0',-.15,0,0,1),fig('v1',-.05,0,0,1),fig('v2',.05,0,0,1),fig('v3',.15,0,0,1)]; OW=[fig('own',.03,1),fig('own2',0,0)]
for l,m in((P,figm),(O,orange),(WK,figm),(WO,orange),(OW,blue)):
    for x in l: x.materials.clear(); x.materials.append(m)
def man(cat): return reg(link(bpy.data.objects.new('p',(O if cat=='orange' else P)[0])),cat,'man')
pts=[]; tries=0
while len(pts)<250 and tries<60000:
    tries+=1; r=abs(rnd.gauss(0,1))*3.0+.35; a=rnd.uniform(math.pi*1.02,math.pi*1.98); x,y=math.cos(a)*r*1.05,math.sin(a)*r-.25
    if y>-.45 or abs(x)>5.2 or y<-5.0-1.1*rnd.random(): continue
    if all((x-u)**2+(y-v)**2>(.27+.045*max(0,r-1.5))**2 for u,v in pts): pts.append((x,y))
# the same people later: round the copies, a clear lane for orders
gp=[]; tries=0
while len(gp)<250 and tries<90000:
    tries+=1; x=rnd.choice((-1,1))*rnd.uniform(.62,4.6); y=-rnd.uniform(2.1,7.0)
    if all((x-u)**2+(y-v)**2>.31**2 for u,v in gp): gp.append((x,y))
MEN=[]; free=list(gp)
for i,(x,y) in enumerate(pts):
    cat='orange' if rnd.random()<.09 else ''; o=man(cat); q=None
    if not cat: q=min(free,key=lambda g:(g[0]-x)**2+(g[1]-y)**2); free.remove(q)
    d=math.hypot(x,y); n=Vector((x+rnd.uniform(-.8,.8),y-.9)).normalized(); far=6.5+rnd.random()*2.5
    MEN.append(dict(o=o,cat=cat,e=Vector((x,y)),s=Vector((x,y))+n*far,g=Vector(q) if q else None,r=rnd.random(),r2=rnd.random(),st=rnd.choice(O if cat else P),k=rnd.uniform(.93,1.07),d=d))
ORD=[m for m in MEN if m['cat']]; ORD.sort(key=lambda m:-m['e'].y)
DAY=[(man('orange' if i in(1,4) else ''),i) for i in range(7)]; QUE=[man('orange') for _ in range(12)]; OWN=reg(link(bpy.data.objects.new('own',OW[1])),'blue','owner')
c=bpy.data.cameras.new('c'); c.lens=50; cam=link(bpy.data.objects.new('c',c)); s.camera=cam
def area(loc,tgt,size,e,col):
    l=bpy.data.lights.new('a','AREA'); l.size=size; l.energy=e; l.color=col; o=link(bpy.data.objects.new('a',l)); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
area((-9,-6,11),(0,1.5,0),2.2,1900,(1,1,1)); area((9,-9,9),(0,0,0),8,420,(1,1,1)); s.world.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1); s.world.node_tree.nodes['Background'].inputs[1].default_value=.34
s.view_settings.view_transform='Standard'; s.view_settings.look='None'; s.render.dither_intensity=0
if not LUM:
    s.view_settings.view_transform='Raw'; m=bpy.data.materials.new('id'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); N_=t.nodes.new; L_=t.links.new
    def M_(op,a,b=0.):
        x=N_('ShaderNodeMath'); x.operation=op
        for i,v in enumerate((a,b)): L_(v,x.inputs[i]) if isinstance(v,bpy.types.NodeSocket) else setattr(x.inputs[i],'default_value',v)
        return x.outputs[0]
    ix=N_('ShaderNodeObjectInfo').outputs['Object Index']; ge=N_('ShaderNodeNewGeometry'); dt=N_('ShaderNodeVectorMath'); dt.operation='DOT_PRODUCT'; L_(ge.outputs['Normal'],dt.inputs[0]); dt.inputs[1].default_value=(.62,.35,.70)
    cb=N_('ShaderNodeCombineColor'); L_(M_('DIVIDE',M_('MODULO',ix,256.),255.),cb.inputs[0]); L_(M_('DIVIDE',M_('FLOOR',M_('DIVIDE',ix,256.)),255.),cb.inputs[1]); L_(M_('ADD',M_('MULTIPLY',dt.outputs['Value'],.45),.5),cb.inputs[2])
    em=N_('ShaderNodeEmission'); L_(cb.outputs[0],em.inputs[0]); ou=N_('ShaderNodeOutputMaterial'); L_(em.outputs[0],ou.inputs[0]); s.view_layers[0].material_override=m
    s.cycles.use_denoising=False; s.cycles.max_bounces=0; s.cycles.pixel_filter_type='BOX'; s.cycles.filter_width=.01; s.world.node_tree.nodes['Background'].inputs[1].default_value=0
s.cycles.use_animated_seed=False
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'acts.py')).read())
os.makedirs(os.environ['BL_OUT']+f'/{MODE}',exist_ok=True)
for f in range(F0,F1,FK):
    p=os.environ['BL_OUT']+f'/{MODE}/{f:04d}.png'
    if os.path.exists(p): continue
    meta=pose(f/12); s.render.filepath=p[:-4]+'_.png'; bpy.ops.render.render(write_still=True); os.rename(p[:-4]+'_.png',p)
    if not LUM: json.dump(meta,open(os.environ['BL_OUT']+f'/id/{f:04d}.json','w'))
