import bpy, math, sys, os, time, shutil
import numpy as np
from mathutils import Vector, Matrix, Quaternion, Euler
FPS=24
def reset(w=1080,h=1920,spp=8):
    w=int(os.environ.get('BL_W') or w); h=int(os.environ.get('BL_H') or h)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine='CYCLES'
    s.render.resolution_x,s.render.resolution_y=w,h; s.render.resolution_percentage=100
    c=s.cycles; c.samples=spp; c.use_adaptive_sampling=False; c.use_light_tree=False; c.use_animated_seed=True
    c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'
    c.max_bounces=7; c.transmission_bounces=7; c.transparent_max_bounces=8; c.diffuse_bounces=2; c.glossy_bounces=3
    c.sample_clamp_indirect=6; c.blur_glossy=0.6; c.caustics_reflective=False; c.caustics_refractive=False
    s.render.fps=FPS; s.render.use_persistent_data=False
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'
    s.render.image_settings.file_format='PNG'; s.render.image_settings.compression=15
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True
    return s
def link(o):
    bpy.context.scene.collection.objects.link(o); return o
def mat(name,base=(.8,.8,.8),rough=.4,metal=0,**k):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*base,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    for kk,v in k.items():
        n={'trans':'Transmission Weight','ior':'IOR','coat':'Coat Weight','coat_r':'Coat Roughness','emit':'Emission Strength','ecol':'Emission Color','sss':'Subsurface Weight','aniso':'Anisotropic','sheen':'Sheen Weight','alpha':'Alpha','spec':'Specular IOR Level','film':'Thin Film Thickness','film_ior':'Thin Film IOR'}[kk]
        b.inputs[n].default_value=(*v,1) if isinstance(v,tuple) else v
    return m
class N:
    "tiny node helper"
    def __init__(s,m): s.m=m; s.t=m.node_tree; s.b=s.t.nodes.get('Principled BSDF')
    def n(s,typ,ins={},**props):
        x=s.t.nodes.new(typ)
        for k,v in props.items(): setattr(x,k,v)
        for k,v in ins.items():
            if isinstance(v,bpy.types.NodeSocket): s.t.links.new(v,x.inputs[k])
            else: x.inputs[k].default_value=v
        return x
    def l(s,a,b): s.t.links.new(a,b)
    def math(s,op,a,b=0.): return s.n('ShaderNodeMath',{0:a,1:b},operation=op).outputs[0]
    def ramp(s,f,stops):
        x=s.n('ShaderNodeValToRGB',{'Fac':f}); e=x.color_ramp.elements
        while len(e)<len(stops): e.new(.5)
        for q,(p,c) in zip(e,stops): q.position=p; q.color=(*c,1)
        return x.outputs[0]
    def bump(s,h,st=.2,d=.01): 
        x=s.n('ShaderNodeBump',{'Height':h,'Strength':st,'Distance':d}); s.l(x.outputs[0],s.b.inputs['Normal']); return x
def mesh(name,v,f,mats=(),idx=None,smooth=True,sharp=35):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(map(float,p)) for p in v],[],f); me.validate()
    for m in mats: me.materials.append(m)
    if idx is not None and len(idx)==len(me.polygons): me.polygons.foreach_set('material_index',idx)
    o=link(bpy.data.objects.new(name,me))
    if smooth: smooth_(o,sharp)
    return o
def smooth_(o,ang=35):
    me=o.data; me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(ang))
def lathe(name,prof,a0=0,a1=360,seg=128,m=None,cut=None,bevel=0,sharp=30):
    """closed profile [(r,z)...] swept a0..a1; end caps use the cut material"""
    full=abs(a1-a0)>=360; n=len(prof); k=max(3,int(seg*abs(a1-a0)/360)); A=np.radians(np.linspace(a0,a1,k+1))
    if full: A=A[:-1]
    v=[(r*math.cos(a),r*math.sin(a),z) for a in A for r,z in prof]; f=[];ix=[]
    for i in range(len(A) if full else len(A)-1):
        j=(i+1)%len(A)
        for q in range(n):
            w=(q+1)%n
            if prof[q][0]<1e-6 and prof[w][0]<1e-6: continue
            f.append((i*n+q,j*n+q,j*n+w,i*n+w)); ix.append(0)
    if not full:
        f.append(tuple(range(n))); ix.append(1); f.append(tuple(reversed([ (len(A)-1)*n+q for q in range(n)]))); ix.append(1)
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f)
    for x in (m,cut or m):
        if x: me.materials.append(x)
    if m: me.polygons.foreach_set('material_index',ix)
    import bmesh; b=bmesh.new(); b.from_mesh(me); bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-6); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(me); b.free()
    o=link(bpy.data.objects.new(name,me)); smooth_(o,sharp)
    if bevel: bev(o,bevel)
    return o
def bev(o,w,seg=3,ang=30):
    b=o.modifiers.new('b','BEVEL'); b.width=w; b.segments=seg; b.limit_method='ANGLE'; b.angle_limit=math.radians(ang); b.harden_normals=False
    return o
def ringz(name,ri,ro,zb,zt,seg=360,a0=0,a1=360,m=None):
    "ring whose bottom/top heights are functions of the angle in degrees"
    full=abs(a1-a0)>=360; A=np.linspace(a0,a1,seg+1); A=A[:-1] if full else A
    v=[];f=[];L=len(A)
    for a in A:
        c,s=math.cos(math.radians(a)),math.sin(math.radians(a))
        for r,z in((ri,zb(a)),(ro,zb(a)),(ro,zt(a)),(ri,zt(a))): v.append((r*c,r*s,z))
    for i in range(L if full else L-1):
        j=(i+1)%L
        for q in range(4): f.append((i*4+q,j*4+q,j*4+(q+1)%4,i*4+(q+1)%4))
    if not full: f+= [(3,2,1,0),tuple((L-1)*4+q for q in range(4))]
    return mesh(name,v,f,[m] if m else [],sharp=25)
def tube(name,pts,r,m=None,seg=12,cyc=False,rad=None):
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=max(1,seg//4); c.use_fill_caps=True
    s=c.splines.new('POLY'); s.points.add(len(pts)-1)
    s.points.foreach_set('co',[x for p in pts for x in (*map(float,p),1.)]); s.use_cyclic_u=cyc; s.use_smooth=True
    if rad is not None: s.points.foreach_set('radius',list(map(float,rad)))
    if m: c.materials.append(m)
    return link(bpy.data.objects.new(name,c))
def rbox(name,w,d,h,r,m=None,b=.02,seg=10,z0=0):
    "rounded rectangle slab w x d, corner r, bevelled edge b"
    p=[]
    for cx,cy,s in((w/2-r,d/2-r,0),(-w/2+r,d/2-r,90),(-w/2+r,-d/2+r,180),(w/2-r,-d/2+r,270)):
        for i in range(seg+1):
            a=math.radians(s+90*i/seg); p.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    n=len(p); v=[(x,y,z0) for x,y in p]+[(x,y,z0+h) for x,y in p]
    f=[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    o=mesh(name,v,f,[m] if m else [],sharp=30)
    if b: bev(o,b,4,40)
    return o
def area(name,loc,target,size,power,col=(1,1,1),sy=None,parent=None):
    l=bpy.data.lights.new(name,'AREA'); l.energy=power; l.color=col; l.shape='RECTANGLE'; l.size=size; l.size_y=sy or size
    o=link(bpy.data.objects.new(name,l)); o.location=loc; o.rotation_mode='QUATERNION'
    o.rotation_quaternion=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y')
    return o
def empty(name,parent=None):
    o=link(bpy.data.objects.new(name,None)); o.parent=parent; return o
def camera(lens=85):
    c=bpy.data.cameras.new('cam'); c.sensor_fit='VERTICAL'; c.sensor_height=36; c.lens=lens; c.clip_start=.01; c.clip_end=2000
    o=link(bpy.data.objects.new('cam',c)); o.rotation_mode='QUATERNION'; bpy.context.scene.camera=o; return o
def aim(o,pos,tgt,roll=0,up=(0,0,1)):
    pos,tgt=Vector(pos),Vector(tgt); f=(tgt-pos).normalized(); u=Vector(up); r=f.cross(u).normalized(); u=r.cross(f)
    M=Matrix((r,u,-f)).transposed(); q=M.to_quaternion() @ Quaternion((0,0,1),math.radians(roll))
    if o.rotation_quaternion.dot(q)<0: q=-q
    o.location=pos; o.rotation_quaternion=q
def key(o,f,*paths):
    for p in paths: o.keyframe_insert(p,frame=f)
def smooth(x,a=0.,b=1.):
    x=min(1,max(0,(x-a)/(b-a))); return x*x*x*(x*(6*x-15)+10)
def spline(ts,vs):
    from scipy.interpolate import PchipInterpolator, CubicSpline
    p=PchipInterpolator(ts,np.array(vs,float),axis=0); return lambda t: p(min(max(t,ts[0]),ts[-1]))
def render(frames,outdir,pct=100,spp=None):
    s=bpy.context.scene; s.render.resolution_percentage=pct
    if spp: s.cycles.samples=spp
    os.makedirs(outdir,exist_ok=True)
    for f in frames:
        p=f'{outdir}/f{f:04d}.png'
        if os.path.exists(p): continue
        t=time.time(); s.frame_set(f); s.render.filepath=p; bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-t,1),flush=True)
def main(T,outdir):
    """still <t1,t2> <pct> <spp>  |  anim <first> <end> <spp> [part parts]  |  save <file.blend>   (parts split the frames for parallel machines)"""
    if sys.argv[1]=='save': bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(sys.argv[2]),compress=True); return
    a=sys.argv[1:]; base=os.environ.get('BL_OUT','/tmp/w')
    if a[0]=='still':
        o=f'{base}/still_{outdir}'; shutil.rmtree(o,ignore_errors=True); render([round(float(x)*FPS) for x in a[1].split(',')],o,int(a[2]),int(a[3]))
    else:
        p,n=(int(a[4]),int(a[5])) if len(a)>5 else (0,1)
        render(range(int(a[1])+p,int(a[2]),n),f'{base}/fr_{outdir}',100,int(a[3]))
def load(blend,*names):
    """bring named objects (with their children, materials and lights) from a saved scene into this one; returns {name: object}"""
    with bpy.data.libraries.load(blend,link=False) as (src,dst):
        miss=[n for n in names if n not in src.objects]
        if miss: raise SystemExit(f'not in {blend}: {miss}\nhas: {sorted(src.objects)}')
        dst.objects=list(src.objects)
    objs=[o for o in dst.objects if o]; top={n:next(o for o in objs if o.name.split(".")[0]==n.split(".")[0] and (o.name==n or n not in [q.name for q in objs])) for n in names}
    keep=set(top.values())
    while True:
        more={o for o in objs if o.parent in keep}-keep
        if not more: break
        keep|=more
    for o in objs:
        if o in keep: link(o)
        else: bpy.data.objects.remove(o)
    return top
