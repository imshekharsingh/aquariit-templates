"""What changed? A big ball rolls past a still life; every time it has passed, one thing is different. All the while the wall changes colour in plain view. 12.9 s, 387 pictures, goes round.
python odd.py still <times> <pct> <spp> | anim <first> <end> <spp> [part parts]"""
import sys,os; _A=sys.argv[:]; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from room import *
S=reset(1080,1920); S.view_settings.view_transform='Khronos PBR Neutral'; S.view_settings.look='None'; S.cycles.max_bounces=16; S.cycles.transmission_bounces=16; S.cycles.transparent_max_bounces=16; DUR=12.9; R=17.; BY=-25.
C=(1.7,4.6,7.5,10.7); DIR=(1,-1,1,-1); PI=math.pi
def sm(x,a,b): u=min(1,max(0,(x-a)/(b-a))); return u*u*(3-2*u)
def lin(h): return tuple(((int(h[i:i+2],16)/255)/12.92 if int(h[i:i+2],16)<11 else ((int(h[i:i+2],16)/255+.055)/1.055)**2.4) for i in(0,2,4))
SAND,BLUE=np.array(lin('E9B98C')),np.array(lin('2F6F86'))
# wall and table
wm=mat('wall',(1,1,1),.9); q=N(wm); win=q.n('ShaderNodeSeparateXYZ',{0:q.n('ShaderNodeTexCoord').outputs['Window']}).outputs[0]; EDGE=q.n('ShaderNodeValue'); EDGE.outputs[0].default_value=2.
WM=q.n('ShaderNodeMix',{'Factor':q.math('GREATER_THAN',win,EDGE.outputs[0])},data_type='RGBA'); q.l(WM.outputs[2],q.b.inputs['Base Color'])
mesh('wallp',[(-150,34,-20),(150,34,-20),(150,34,160),(-150,34,160)],[(0,1,2,3)],[wm])
tm=mat('table',lin('F1E6D8'),.45,coat=.15); rbox('table',240,160,5,1,tm,.4,z0=-5.03).location=(0,-46,0)
# ball: a pinwheel seen from the side it rolls on
bl=[mat('b0',lin('E8502F'),.28,coat=.5),mat('b1',lin('F7EBDC'),.28,coat=.5)]; nseg,nr=96,64; v=[];f=[];ix=[]
for i in range(nr+1):
    a=PI*i/nr
    for j in range(nseg): b=2*PI*j/nseg; v.append((R*math.sin(a)*math.cos(b),R*math.cos(a),R*math.sin(a)*math.sin(b)))
for i in range(nr):
    for j in range(nseg): f.append((i*nseg+j,i*nseg+(j+1)%nseg,(i+1)*nseg+(j+1)%nseg,(i+1)*nseg+j)); ix.append(1 if i<5 or i>=nr-5 else (j//12)%2)
me=bpy.data.meshes.new('ball'); me.from_pydata(v,[],f); [me.materials.append(m) for m in bl]; me.polygons.foreach_set('material_index',ix)
import bmesh
def norm(me): b=bmesh.new(); b.from_mesh(me); bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-4); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(me); b.free(); me.shade_smooth()
norm(me); BALL=link(bpy.data.objects.new('ball',me))
def ell(c,r,rot=(0,0,0),m=None,par=None,seg=48):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg*2//3); o=bpy.context.object; o.scale=r; o.location=c; o.rotation_euler=rot; bpy.ops.object.shade_smooth()
    if m: o.data.materials.append(m)
    if par: o.parent=par
    return o
def tube(P,r,m,par=None,taper=None):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=8; c.use_fill_caps=True; q=cat(P,40); s=c.splines.new('POLY'); s.points.add(39)
    for i,p in enumerate(q): s.points[i].co=(*p,1); s.points[i].radius=taper(i/39) if taper else 1
    c.materials.append(m); o=link(bpy.data.objects.new('t',c)); o.parent=par; return o
def join(parts,vox,it,m,par):
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in parts]; bpy.context.view_layer.objects.active=parts[0]; bpy.ops.object.convert(target='MESH'); bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); bpy.ops.object.join(); h=bpy.context.object
    a=h.modifiers.new('r','REMESH'); a.mode='VOXEL'; a.voxel_size=vox; a.use_smooth_shade=True; a=h.modifiers.new('s','SMOOTH'); a.factor=.5; a.iterations=it
    for md in list(h.modifiers): bpy.ops.object.modifier_apply(modifier=md.name)
    h.data.materials.clear(); h.data.materials.append(m); h.parent=par; return h
def cone(c,r,h,rot):
    bpy.ops.mesh.primitive_cone_add(vertices=40,radius1=r,radius2=.25,depth=h,location=c,rotation=rot); return bpy.context.object
# cat
fur=mat('fur',lin('3B3A45'),.6,sheen=.35); eye=mat('eye',lin('F4C84A'),.08,coat=1.); blk=mat('blk',(.006,.006,.008),.1,coat=1.); pink=mat('pink',lin('E59A93'),.45)
CAT=empty('cat'); CAT.location=(8.,2.,0)
tail=tube([(4.2,3.,1.4),(7.,1.,1.3),(6.6,-4.,1.2),(2.8,-6.6,1.15),(-.8,-6.3,1.15)],1.15,fur,CAT,lambda u:1-.25*u); ell((-.8,-6.3,1.15),(.8625,)*3,m=fur,par=CAT,seg=32)
join([ell((0,1.4,5.6),(6.3,5.8,6.4)),ell((0,-.3,11.),(4.4,4.,6.4)),ell((-3.9,-1.2,3.),(2.9,4.2,3.4)),ell((3.9,-1.2,3.),(2.9,4.2,3.4)),ell((-1.75,-3.3,5.6),(1.45,1.5,6.)),ell((1.75,-3.3,5.6),(1.45,1.5,6.)),ell((-1.8,-4.4,.95),(1.6,2.1,1.1)),ell((1.8,-4.4,.95),(1.6,2.1,1.1))],.22,12,fur,CAT)
HEAD=empty('head',CAT); HEAD.location=(0,-1.2,18.)
join([ell((0,0,0),(5.1,4.4,4.3)),ell((-1.1,-3.4,-1.3),(1.6,1.5,1.25)),ell((1.1,-3.4,-1.3),(1.6,1.5,1.25)),cone((-3.1,.2,4.1),2.2,4.6,(0,-.36,0)),cone((3.1,.2,4.1),2.2,4.6,(0,.36,0))],.17,9,fur,HEAD)
PUP=[]
for s in(-1,1):
    ell((2.0*s,-3.52,.75),(1.22,.95,1.28),(0,0,.42*s),eye,HEAD); p=ell((2.05*s,-4.18,.75),(.62,.42,1.0),(0,0,.3*s),blk,HEAD); PUP.append(p); ell((2.05*s-.24*(s>0)+.05*(s<0),-4.50,1.12),(.17,.08,.18),(0,0,0),mat('gl',(1,1,1),.2,emit=1.5,ecol=(1,1,1)),HEAD)
ell((0,-4.95,-.62),(.55,.35,.38),(0,0,0),pink,HEAD)
# bowl, water, fish, tumbler
gl=mat('glass',(1,1,1),.0,trans=1.,ior=1.3); wa=mat('water',(.90,.97,.98),.0,trans=1.,ior=1.12)
def shell(r,z0,z1,th): 
    A=np.linspace(math.asin(max(-1,(z0-r)/r)),math.asin((z1-r)/r),50); o=[(r*math.cos(a),r+r*math.sin(a)) for a in A]; i=[((r-th)*math.cos(a),r+(r-th)*math.sin(a)) for a in A[::-1]]; return [(0,o[0][1])]+o+i+[(0,i[-1][1])]
BX=-9.6; bw=lathe('bowl',shell(7.4,.35,12.6,.28),seg=140,m=gl,sharp=180); bw.location=(BX,1,-.33)
A=np.linspace(-PI/2+.02,math.asin(2.4/7.05),50); wt=lathe('bwater',[(0,7.4-7.05)]+[(7.05*math.cos(a),7.4+7.05*math.sin(a)) for a in A]+[(0,7.4+2.4)],seg=120,m=wa,sharp=60); wt.location=(BX,1,-.33)
peb=[mat('p%d'%i,lin(h),.5) for i,h in enumerate(('F7EBDC','8FB3B0','D98E73'))]; r_=np.random.default_rng(2)
for i in range(46): a,rr=r_.uniform(0,2*PI),4.3*math.sqrt(r_.uniform()); ell((BX+rr*math.cos(a),1+rr*math.sin(a),1.15+rr*rr*.05+r_.uniform(0,.5)),(.75,.65,.5),(0,0,a),peb[i%3],None,16)
TX,TY=-1.2,-8.; tb=lathe('tumbler',[(0,0),(3.1,0),(3.55,9.6),(3.3,9.6),(2.88,.7),(0,.7)],seg=110,m=gl,sharp=40); tb.location=(TX,TY,.02); lathe('twater',[(0,.74),(2.85,.74),(3.17,7.3),(0,7.3)],seg=100,m=wa,sharp=40).location=(TX,TY,.02)
for o in(bw,wt,tb,bpy.data.objects['twater']): o.visible_shadow=False
fm=mat('fish',lin('F58A1F'),.3,coat=.6); fn=mat('fin',lin('FBB45A'),.4); FISH=empty('fish'); ell((0,0,0),(2.1,1.05,1.35),(0,0,0),fm,FISH)
TAIL=empty('ft',FISH); TAIL.location=(1.8,0,0); o=mesh('fin',[(0,0,.25),(2.,0,1.5),(1.5,0,0),(2.,0,-1.5),(0,0,-.25)],[(0,1,2,3,4)],[fn]); o.parent=TAIL; q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.16; q.offset=0; o=mesh('fin2',[(-.7,0,1.2),(.5,0,2.1),(1.1,0,.9)],[(0,1,2)],[fn]); o.parent=FISH; q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.14; q.offset=0
for s in(-1,1): ell((-1.25,.72*s,.35),(.38,.28,.38),(0,0,0),bl[1],FISH,20); ell((-1.32,.93*s,.35),(.2,.14,.2),(0,0,0),blk,FISH,16)
# cactus
gr=mat('cactus',lin('5E8F63'),.55); pot=mat('pot',lin('C9684A'),.6); CAC=empty('cac'); CAC.location=(-1.6,15.,0)
lathe('pot',[(0,0),(4.,0),(5.2,8.),(5.7,8.),(5.7,10.),(4.8,10.),(4.7,8.8),(0,8.8)],seg=90,m=pot,bevel=.15).parent=CAC
def rib(c,r,h,k=12):
    v=[];f=[];n=k*8; zs=[(math.sin(a),math.cos(a)) for a in np.linspace(0,PI/2,14)]; prof=[(r*.86,0),(r,h*.4)]+[(r*z[1],h-r+r*z[0]) for z in zs]
    for rr,z in prof:
        for j in range(n): a=2*PI*j/n; w=rr*(1-.13*(1-abs(math.cos(k*a/2)))**1.5); v.append((c[0]+w*math.cos(a),c[1]+w*math.sin(a),c[2]+z))
    for i in range(len(prof)-1):
        for j in range(n): f.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    o=mesh('c',v,f,[gr],sharp=180); norm(o.data); o.parent=CAC
rib((0,0,8.6),3.7,21.); tube([(3.,0,17.),(5.4,0,17.6),(6.5,0,20.),(6.5,0,23.5)],1.5,gr,CAC); ell((6.5,0,23.5),(1.5,1.5,1.5),m=gr,par=CAC); tube([(-3.,0,20.),(-5.2,0,20.4),(-6.2,0,22.4),(-6.2,0,25.)],1.3,gr,CAC); ell((-6.2,0,25.),(1.3,1.3,1.3),m=gr,par=CAC)
FL=empty('fl',CAC); FL.location=(0,-.6,29.4); pt=mat('petal',lin('F48FA6'),.5)
for ring,(n,l,ti) in enumerate(((9,3.1,.42),(7,2.3,.95))):
    for j in range(n):
        a=2*PI*(j+.5*ring)/n; e=empty('e',FL); e.rotation_euler=(0,0,a); ell((l*.62*math.cos(ti),0,l*.62*math.sin(ti)),(l*.62,l*.30,.16),(0,-ti,0),pt,e,20)
ell((0,0,.9),(.75,.75,.6),m=eye,par=FL,seg=24)
SUN=sunlight(V((.60,.55,-.62)).normalized(),3.1,(1.,.95,.88),2.); area('fill',(-30,-70,60),(0,0,12),50,30000,(1,.97,.93)); bg=S.world.node_tree.nodes['Background']; bg.inputs[0].default_value=(1,.97,.94,1); bg.inputs[1].default_value=.5
# two suns in one direction: the one for table and wall draws the ball's shadow there, the other lights the things and leaves the ball out, so nothing but the changes changes
flat_=bpy.data.collections.new('flat'); thing=bpy.data.collections.new('thing'); noball=bpy.data.collections.new('noball')
for o in S.objects:
    if o.type in('MESH','CURVE'):
        (flat_ if o.name.startswith(('wallp','table')) or o is BALL else thing).objects.link(o)
        if o is not BALL: noball.objects.link(o)
SUN2=SUN.copy(); SUN2.data=SUN.data.copy(); link(SUN2); SUN.light_linking.receiver_collection=flat_; SUN2.light_linking.receiver_collection=thing; SUN2.light_linking.blocker_collection=noball
cam=camera(75); CH=65.; CG=(0,0,17.)
from scipy.interpolate import PchipInterpolator
_K=np.array([(-.95,-60),(-.45,-38),(0,-31.6),(.5,-30.2),(.95,-27.5),(1.35,-14),(1.7,0),(2.05,14.5),(2.5,34),(3.1,60)],float); _P=PchipInterpolator(*_K.T)
def first(t): return _P(np.clip(t,-.95,3.1))
def bx(t):
    "where the ball is: four passes, waiting outside the picture between them"
    x=-60.
    for c,d in zip(C,DIR):
        if t>c-1.25: x=d*max(-60,min(60,(t-c)*48))
    if t<3.1 or t>C[3]+1.25: x=float(first(t if t<6 else t-DUR))
    return x
def hop(t,a): u=t-a; return abs(math.sin(u*PI/.30))*math.exp(-u*3.2) if 0<u<1.2 else 0.
def wallc(u):
    "peach, rose, lilac, blue: the brightness goes down in one even line, only the hue wanders"
    f=lambda y: float(np.interp(u,(0,1/3,2/3,1),y)); fy=(f((78.,66.7,55.3,44.))+16)/116; X=np.array([fy+f((12.,24.,15.,-13.))/500,fy,fy-f((29.,8.,-20.,-19.))/200]); X=np.where(X>6/29,X**3,(X-4/29)*3*(6/29)**2)*np.array([.95047,1.,1.08883])
    return np.clip(np.array([[3.2406,-1.5372,-.4986],[-.9689,1.8758,.0415],[.0557,-.2040,1.0570]])@X,0,1)
def update(t):
    t=t%DUR; x=bx(t); BALL.location=(x,BY,R); BALL.rotation_euler=(0,x/R,0)
    a1=t>C[0] and t<C[3]; a2=t>C[1]-8/48 and t<C[3]-8/48; a3=t>C[2] and t<C[3]
    for o in[FL,*FL.children_recursive]: o.hide_render=not a1
    k=1.22+.45*hop(t,3.25); FL.scale=(k,k,k)
    HEAD.rotation_euler=(.10*a2+.10*hop(t,6.1),.05*math.sin(2*PI*t/DUR*2),-.85*a2+.03*math.sin(2*PI*t/DUR*3)); HEAD.location[2]=18.+.9*hop(t,6.1)
    if a3: FISH.location=(TX+.1*math.sin(t*2.2),TY,4.4+.35*math.sin(t*3)+5.4*hop(t,8.95)); FISH.rotation_euler=(0,.75+.1*math.sin(t*3),0); FISH.scale=(.80,)*3
    else: w=2*PI*t/DUR*2+1.35; FISH.location=(BX+2.3*math.cos(w),1+1.7*math.sin(w),6.6+.6*math.sin(2*w)); FISH.rotation_euler=(0,0,w+PI*1.5+PI/2*0); FISH.scale=(1,1,1)
    TAIL.rotation_euler=(0,0,.5*math.sin(2*PI*t/DUR*34))
    u=min(1,max(0,(t-1.3)/8.3)); u=u if t<C[3]+.9 else 0; now=wallc(u); e=2.
    if C[3]-1<t<C[3]+.9: d=CH/2/math.tan(cam.data.angle_y/2); e=.5+x/((d+BY)/d*CH*9/16); 
    WM.inputs[6].default_value=(*now,1); WM.inputs[7].default_value=(*SAND,1); EDGE.outputs[0].default_value=e
    look(cam,CG,CH,2.*math.sin(2*PI*t/DUR),7.,.35,.0,2.)
exec(open(HERE+'/runner.py').read())
if __name__=='__main__': run('/tmp/odd/out')
