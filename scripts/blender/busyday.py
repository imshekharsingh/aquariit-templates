"""Busy day: marbles are visitors, one small machine answers them all. A panel with holes turns over in front of it: the copies.
   python busyday.py still <shot:sec,shot:sec> <pct> <spp> | anim <first> <end> <spp> [part parts]"""
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from lib import *; import json
from busyday.sim import RB,RA,SLOT,TOPF,NECK,HOLE,holes
S=reset(1080,1920); S.view_settings.view_transform='Khronos PBR Neutral'; S.view_settings.look='None'; S.render.use_motion_blur=True; S.render.motion_blur_shutter=.45
SH=json.load(open(HERE+'/busyday/shots.json'))                     # name: [film start, film end]
def lin(h): return tuple(((c/255+.055)/1.055)**2.4 if c/255>.04045 else c/255/12.92 for c in bytes.fromhex(h))
def stone(name,hexa,rough=.62,sp=.05,scale=9):
    m=mat(name,lin(hexa),rough); k=N(m); o=k.n('ShaderNodeTexCoord').outputs['Object']
    a=k.n('ShaderNodeTexNoise',{'Vector':o,'Scale':scale*6,'Detail':3}).outputs[0]; b=k.n('ShaderNodeTexNoise',{'Vector':o,'Scale':.35,'Detail':3}).outputs[0]
    f=k.math('ADD',k.math('MULTIPLY',a,.55),k.math('MULTIPLY',b,.45)); c=lin(hexa)
    k.l(k.ramp(f,[(.34,tuple(x*(1-2.2*sp) for x in c)),(.62,tuple(min(1,x*(1+sp)) for x in c))]),k.b.inputs['Base Color']); k.bump(a,.10,.02); return m
def marble(name,a,b,c):
    m=mat(name,lin(a),.16,coat=.6,coat_r=.05); k=N(m); o=k.n('ShaderNodeTexCoord').outputs['Object']
    w=k.n('ShaderNodeTexNoise',{'Vector':o,'Scale':3.1,'Detail':2,'Distortion':2.2}).outputs[0]; k.l(k.ramp(w,[(.36,lin(a)),(.52,lin(b)),(.60,lin(c)),(.66,lin(b))]),k.b.inputs['Base Color']); return m
CREAM=stone('cream','DDCFB2'); PALE=stone('pale','F3EBDA'); GROUND=stone('ground','6F8A94',.8,.04,5); NAVY=mat('navy',lin('13294B'),.34,coat=.35,coat_r=.12); DARK=mat('dark',lin('0B1526'),.45)
BLUE=marble('blue','173F86','2A62B8','8FB6E6'); GOLD=marble('gold','E08A12','F2A62B','FFDFA0')
LAMP=mat('lamp',(1,.4,.05),.5,emit=1.,ecol=(1.,.40,.045)); GLOW=mat('glow',(.06,.16,.36),.6,emit=.0,ecol=(.20,.50,1.)); INKT=mat('inkt',lin('13294B'),.55)
FONT=bpy.data.fonts.load(HERE+'/busyday/SchibstedGrotesk-ExtraBold.ttf')
def text(body,size,loc,m,z=.02,track=1.05):
    c=bpy.data.curves.new(body,'FONT'); c.body=body; c.font=FONT; c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=z; c.space_character=track; c.materials.append(m); o=link(bpy.data.objects.new(body,c)); o.location=loc; return o
def prism(name,poly,z0,z1,m,b=.07):
    n=len(poly); v=[(x,y,z0) for x,y in poly]+[(x,y,z1) for x,y in poly]; f=[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    o=mesh(name,v,f,[m],sharp=30); bev(o,b,4,30); return o
# ground, board (two parts with a pit between them), rails and funnel
mesh('ground',[(-80,-80,-1.6),(80,-80,-1.6),(80,90,-1.6),(-80,90,-1.6)],[(0,1,2,3)],[GROUND],smooth=False)
P0,P1=7.15,10.75
rq=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
prism('low',rq(-5.25,5.25,-3.3,P0-.03),-1.6,0,CREAM,.03); prism('high',rq(-5.25,5.25,P1+.03,40),-1.6,0,CREAM,.03); prism('pit',rq(-5.25,5.25,P0,P1),-1.6,-1.45,DARK,.0001)
for s in(-1,1):
    prism(f'rail{s}',rq(*sorted((s*4.72,s*5.25)),TOPF-.6,40),-.02,.615,PALE)
    prism(f'jamb{s}',rq(*sorted((s*4.72,s*5.25)),P0,P1),-1.6,.0,CREAM,.0001)
prism('funnel',[(-5.25,-3.3),(5.25,-3.3),(5.25,TOPF),(4.72,TOPF),(SLOT,NECK),(SLOT,-1.2),(-SLOT,-1.2),(-SLOT,NECK),(-4.72,TOPF),(-5.25,TOPF)],-.02,.62,PALE)
# the machine
rb=rbox('mach',5.6,3.5,1.5,.55,NAVY,.12,z0=.55); rb.location=(0,-.72,0)
pn=rbox('sign',4.3,1.55,.10,.26,DARK,.03,z0=2.03); pn.location=(0,-1.05,0)
text('OPEN',1.42,(0,-1.07,2.14),LAMP,.015,1.12); text('YOUR WEBSITE',.44,(0,.40,2.06),PALE,.012,1.14)
lamp=bpy.data.lights.new('signlight','AREA'); lamp.size=4; lamp.size_y=1.4; lamp.shape='RECTANGLE'; lamp.color=(1,.6,.25); lo=link(bpy.data.objects.new('signlight',lamp)); lo.location=(0,-1.05,3.2); lo.visible_camera=False
# the panel: plain on one side, holes on the other
PC=(P0+P1)/2; piv=empty('panel'); piv.location=(0,PC,-.5)
pl=rbox('panelbody',9.40,P1-P0-.02,1.,.05,PALE,.03); pl.location=(0,0,-.5); pl.parent=piv
cut=[]
import bmesh
bm=bmesh.new()
for x,y in holes(): 
    bmesh.ops.create_cone(bm,cap_ends=True,segments=40,radius1=HOLE,radius2=HOLE,depth=1.6,matrix=Matrix.Translation((x,y-PC,.62)))   # bottom at -.05
me=bpy.data.meshes.new('cut'); bm.to_mesh(me); bm.free(); me.materials.append(GLOW); co=link(bpy.data.objects.new('cut',me)); co.parent=piv; co.hide_render=True
pl.data.materials.append(GLOW)
bo=pl.modifiers.new('h','BOOLEAN'); bo.object=co; bo.operation='DIFFERENCE'; bo.solver='EXACT'; bo.material_mode='TRANSFER'
bpy.context.view_layer.objects.active=pl; bpy.ops.object.select_all(action='DESELECT'); pl.select_set(True)
for md in list(pl.modifiers): bpy.ops.object.modifier_apply(modifier=md.name)
for q in pl.data.polygons:
    if q.material_index==1 and q.normal.z<.9: q.material_index=0
smooth_(pl,30)
tx=text('COPIES OF YOUR PAGES',.56,(0,7.78-PC,.502),INKT,.004,1.08); tx.parent=piv
# light
S.world.node_tree.nodes['Background'].inputs[0].default_value=(.62,.74,.9,1); S.world.node_tree.nodes['Background'].inputs[1].default_value=.38
KEYL=area('key',(-15,17,22),(0,5,0),5.5,8200,(1,.87,.70)); area('fill',(16,-6,18),(0,4,0),14,700,(.72,.86,1))
cam=camera(70); cd=cam.data
# balls: one pool per simulation
mb=[]
for r,m in((RB,BLUE),(RA,GOLD)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=20,radius=r); o=bpy.context.object; o.data.materials.append(m); o.data.shade_smooth(); mb.append(o.data); bpy.data.objects.remove(o)
BASE={n:i*1000 for i,n in enumerate(SH)}
def curves(o,path,vals,f0):
    ac=o.animation_data.action if o.animation_data else None
    for f,v in ((f0,vals[0]),): setattr(o,path,v); o.keyframe_insert(path,frame=f)
    ac=o.animation_data.action; cb=ac.layers[0].strips[0].channelbags[0]; n=len(vals)
    for i in range(len(vals[0])):
        fc=next(c for c in cb.fcurves if c.data_path==path and c.array_index==i); fc.keyframe_points.clear(); fc.keyframe_points.add(n)
        a=np.empty(2*n); a[0::2]=f0+np.arange(n); a[1::2]=vals[:,i]; fc.keyframe_points.foreach_set('co',a); fc.keyframe_points.foreach_set('interpolation',[1]*n); fc.update()
POOL={}
BAKED=np.load(HERE+'/busyday/marbles.npz')                    # made once with busyday/bake.py: every render machine must show the same marbles
def pool(shot):
    P,Q,big=BAKED[shot+'_p']/1000.,BAKED[shot+'_q']/30000.,BAKED[shot+'_big']; L=[]
    for i in range(P.shape[1]):
        o=link(bpy.data.objects.new('b',mb[int(big[i])])); o.rotation_mode='QUATERNION'; p=P[:,i].copy(); hid=p[:,2]<-20
        for f in range(1,len(p)):                                    # no streak when a ball leaves
            if hid[f] and not hid[f-1]: p[f]=p[f-1]+(0,0,-1.5)
        curves(o,'location',p,BASE[shot]); curves(o,'rotation_quaternion',Q[:,i],BASE[shot]); L.append(o)
    POOL[shot]=L
for k in ('hook','calm','flood','look','split','orders','end'): pool(k)
DOWN,HOOKDOWN=3.6,1.7                                          # when the sign gives up, seconds into the shot
CAM={'look':[((0,-7.2,25.4),(0,.75,0)),((0,-7.0,24.4),(0,.7,0))],'hook':[((0,-7.5,25),(0,.35,0)),((0,-7.2,24),(0,.35,0))],'calm':[((0,-9.5,37),(0,2.1,0)),((0,-9.2,36),(0,2.1,0))],'flood':[((0,-9.5,37),(0,2.1,0)),((0,-9,34),(0,1.9,0))],
 'flip':[((0,-6,34),(0,3.5,0)),((0,-6,33),(0,3.5,0))],'split':[((0,-8.6,36.5),(0,2.9,0)),((0,-8.4,35.5),(0,2.8,0))],'orders':[((0,-7,26),(0,1.5,0)),((0,-7.4,25),(0,1.0,0))],'end':[((0,-9.5,37),(0,2.2,0)),((0,-9.5,36.4),(0,2.2,0))]}
LIFT={'look':.55,'hook':.4,'flip':1.95,'split':1.05,'orders':1.1}                                                    # room for two lines of words under the board
def STATE(k,s):
    d=SH[k][1]-SH[k][0]; lift=Vector((0,-LIFT.get(k,.55),0)); u=smooth(s/d); (p,q),(p2,q2)=CAM[k]; aim(cam,Vector(p).lerp(Vector(p2),u)+lift,Vector(q).lerp(Vector(q2),u)+lift,up=(0,1,0))
    on=1.
    down={'hook':HOOKDOWN,'flood':DOWN-.0}.get(k)
    if down is not None:
        x=s-down; on=1 if x<0 else (.25 if x<.12 else .9 if x<.24 else .15 if x<.42 else .6 if x<.5 else 0)
    if k=='look': on=0
    if k=='flip': on=0 if s<1.75 else 1
    LAMP.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.42*on; LAMP.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*(np.array((1,.5,.1))*on+np.array((.035,.045,.07))*(1-on)),1); lamp.energy=14*on
    holes_=k in('split','orders','end'); r=180.
    if holes_: r=0.
    if k=='flip': r=180*(1-smooth(s,.1,1.3))
    piv.rotation_euler=(math.radians(r),0,0); piv.location.z=-.5+1.9*math.sin(math.radians(r))
    GLOW.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=(.5 if holes_ else .5*smooth(s,1.4,1.7) if k=='flip' else 0)
def go(shot,sec,path):
    for k,L in POOL.items():
        for o in L: o.hide_render=k!=shot
    f=BASE[shot]+sec*FPS; S.frame_set(int(f),subframe=f-int(f)); STATE(shot,sec)
    S.render.filepath=path; t=time.time(); bpy.ops.render.render(write_still=True); print('FR',shot,round(sec,2),round(time.time()-t,1),flush=True)
def at(f):
    t=f/FPS
    for k,(a,b) in SH.items():
        if a-1e-6<=t<b-1e-6: return k,t-a
    return k,t-a
a=sys.argv[1:]; out=os.environ.get('BL_OUT','/tmp/w'); 
if a[0]=='still':
    os.makedirs(out+'/still',exist_ok=True); S.render.resolution_percentage=int(a[2]); S.cycles.samples=int(a[3])
    for i,x in enumerate(a[1].split(',')): k,s=x.split(':'); go(k,float(s),f'{out}/still/{i:02d}_{k}_{s}.png')
elif a[0]=='anim':
    p,n=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); S.cycles.samples=int(a[3]); os.makedirs(out+'/fr_busyday',exist_ok=True); S.render.resolution_percentage=int(os.environ.get('BL_PCT','100'))
    for f in range(int(a[1])+p,int(a[2]),n):
        q=f'{out}/fr_busyday/f{f:04d}.png'
        if not os.path.exists(q): go(*at(f),q)
