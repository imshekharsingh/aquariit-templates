"""Look A: an architect's blueprint; the shop on it has become a small real model, scale figures jam its door. BL: python model.py out.png [spp] [w]"""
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
# blueprint lines on the sheet
def ln(a,b,w=.035,m=chalk): 
    a,b=Vector((*a,0)),Vector((*b,0)); d=b-a; o=box('l',(0,0,0),(d.length+w,w,.006),m,0); o.location=((a+b)/2)+Vector((0,0,.006)); o.rotation_euler=(0,0,math.atan2(d.y,d.x))
for i in range(-14,15): ln((i,-12),(i,16),.010,faint); ln((-14,i+2),(14,i+2),.010,faint)
if CLAY: ln=lambda *a,**k:None
def rect(x0,y0,x1,y1,w=.04): ln((x0,y0),(x1,y0),w); ln((x1,y0),(x1,y1),w); ln((x1,y1),(x0,y1),w); ln((x0,y1),(x0,y0),w)
rect(-2.3,0,2.3,2.6,.05)
for y0,y1 in((2.6,5.2),(5.2,8.2)): rect(-2.3,y0,2.3,y1,.05); rect(-2.18,y0+.12,2.18,y1-.12,.02)
rect(-1.4,3.5,.9,4.1,.03); 
for k in range(3): rect(-1.7+k*1.25,6.1,-.8+k*1.25,7.4,.03); [ln((-1.6+k*1.25,6.3+j*.25),(-.9+k*1.25,6.3+j*.25),.018) for j in range(4)]
ln((3.0,0),(3.0,8.2),.02); [ln((2.85,y),(3.15,y),.02) for y in(0,2.6,5.2,8.2)]
font=bpy.data.fonts.load(os.path.dirname(os.path.abspath(__file__))+'/sg800.ttf')
def word(t,at,size,m,rot=(0,0,0),al='CENTER',ext=.004):
    c=bpy.data.curves.new(t,'FONT'); c.body=t; c.font=font; c.size=size; c.align_x=al; c.align_y='CENTER'; c.extrude=ext; o=link(bpy.data.objects.new(t,c)); o.data.materials.append(m); o.location=at; o.rotation_euler=rot; return o
for i,(t,y) in enumerate((('1  front',1.3),('2  till',3.9),('3  back',6.7))): CLAY or word(t,(3.4,y,.012),.46,chalk,al='LEFT')
# the shop: walls, glass front, awning, sign
H=2.5
box('floor',(0,1.3,.04),(4.6,2.6,.08),white,.02)
for x in(-2.24,2.24): box('side',(x,1.3,H/2),(.12,2.6,H),wall)
box('backw',(0,2.54,H/2),(4.6,.12,H),wall); box('roof',(0,1.3,H+.05),(4.8,2.8,.12),white); box('fascia',(0,.02,2.22),(4.6,.16,.72),frame)
for x in(-2.2,-.62,.62,2.2): box('post',(x,.02,1.05),(.09,.12,2.1),frame,.01)
box('sill',(-1.41,.02,.3),(1.5,.14,.45),frame,.01); box('sill',(1.41,.02,.3),(1.5,.14,.45),frame,.01)
for x,w in((-1.41,1.5),(1.41,1.5)): box('gl',(x,.02,1.3),(w,.03,1.6),glass,0)
box('door',(0,.0,1.02),(1.15,.05,2.0),dark,.01); box('bar',(.4,-.07,1.0),(.05,.05,.6),white,.02)
for k in range(9): 
    o=box('aw',(-2.05+k*.5125,-.38,1.92),(.5,.95,.05),white if k%2 else mat('blu',(.06,.20,.55),.6),.02); o.rotation_euler=(0,0,0)
    o.data.transform(__import__('mathutils').Matrix.Translation((0,.38,-1.92))); o.data.transform(__import__('mathutils').Matrix.Rotation(math.radians(20),4,'X')); o.data.transform(__import__('mathutils').Matrix.Translation((0,-.38,1.92)))
word('yourwebsite.com',(0,-.075,2.28),.40,white,(math.pi/2,0,0),ext=.015); sg=box('closed',(0,-.09,1.35),(.86,.04,.42),dark,.02)
word('DOWN',(0,.25,3.22),1.25,lampon,(math.radians(78),0,0),ext=.05); box('rail',(0,.3,2.72),(3.6,.06,.06),frame,.01)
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
P=[fig('a',0,1),fig('b',.10,0),fig('c',0,1,1),fig('d',.13,1)]; O=[fig('e',.09,0,0,1),fig('f',0,0,1,1)]
for l,m in((P,figm),(O,orange)):
    for x in l: x.materials.clear(); x.materials.append(m)
pts=[]; tries=0
while len(pts)<260 and tries<60000:
    tries+=1; r=abs(rnd.gauss(0,1))*3.0+.35; a=rnd.uniform(math.pi*1.02,math.pi*1.98); x,y=math.cos(a)*r*1.05,math.sin(a)*r-.25
    if y>-.30 or abs(x)>5.2 or y<-5.0-1.1*rnd.random(): continue
    dmin=.27+.045*max(0,r-1.5)
    if all((x-u)**2+(y-v)**2>dmin**2 for u,v in pts): pts.append((x,y))
for i,(x,y) in enumerate(pts):
    me=rnd.choice(O) if rnd.random()<.09 else rnd.choice(P); o=link(bpy.data.objects.new('p',me)); o.location=(x,y,0); o.rotation_euler=(0,0,math.atan2(-(0-x),(0.2-y))+math.pi+rnd.gauss(0,.25)); k=rnd.uniform(.93,1.07); o.scale=(k,)*3
# light: a low warm lamp from the left, a cool fill
def area(loc,tgt,size,e,col):
    l=bpy.data.lights.new('a','AREA'); l.size=size; l.energy=e; l.color=col; o=link(bpy.data.objects.new('a',l)); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
area((-9,-5,8),(0,0,0),2.2,2100 if not CLAY else 1300,(1,.86,.68)); area((9,-9,9),(0,0,0),8,420,(.6,.76,1)); s.world.node_tree.nodes['Background'].inputs[0].default_value=(.35,.5,.9,1); s.world.node_tree.nodes['Background'].inputs[1].default_value=.10 if not CLAY else .8
c=bpy.data.cameras.new('c'); c.lens=52; cam=link(bpy.data.objects.new('c',c)); cam.location=(-4.4,-14.6,12.6); tg=Vector((.3,-.1,.55)); cam.rotation_euler=(tg-cam.location).to_track_quat('-Z','Y').to_euler(); s.camera=cam; c.dof.use_dof=True; c.dof.focus_distance=(Vector((0,-.5,1))-cam.location).length; c.dof.aperture_fstop=.9 if not CLAY else 30
if CLAY: cam.location=(-5.2,-15.5,6.6); c.lens=50; tg=Vector((.1,-.6,1.25)); cam.rotation_euler=(tg-cam.location).to_track_quat('-Z','Y').to_euler(); s.view_settings.view_transform='Standard'; s.view_settings.look='None'
s.render.filepath=out; bpy.ops.render.render(write_still=True)
