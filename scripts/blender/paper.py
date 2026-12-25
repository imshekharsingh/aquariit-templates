"""Pages as sheets of paper: the look of the menu sample the client picked on 24 Dec 2026 (how it works: README.md, "Paper look").
start() sets the scene, light() the light, sheet() makes a page that bends, slab() a thick stiff one. 1 unit = 100 css px of the interface picture."""
import struct, tempfile
from lib import *

TABLE=-.36      # height of the table top; pages lie on 0

def start(w=1080,h=1920,spp=32):
    s=reset(w,h,spp); s.view_settings.view_transform='Khronos PBR Neutral'; s.view_settings.look='None'      # AgX dulls the colours
    s.render.use_motion_blur=True; s.render.motion_blur_shutter=.22                                          # short, so small moving words don't smear
    return s

def colours():
    return dict(white=mat('white',(.86,.88,.90),.5),verm=mat('verm',(1.,.075,.02),.4,coat=.3),vdeep=mat('vdeep',(.75,.04,.012),.45),butter=mat('butter',(1.,.60,.14),.45,coat=.2),
                ink=mat('ink',(.012,.028,.045),.35,coat=.4),mist=mat('mist',(.36,.53,.62),.55),table=mat('table',(.40,.55,.62),.75,sheen=.2),night=mat('night',(.0125,.0135,.030),.55,sheen=.1),peach=mat('peach',(.93,.62,.42),.45,coat=.2),slate=mat('slate',(.16,.17,.30),.4,coat=.3),wood=mat('wood',(.80,.56,.33),.55))

def tex(path,rough=.45,coat=.25):
    m=mat('t'+os.path.basename(path),(1,1,1),rough,0,coat=coat,coat_r=.2); k=N(m)
    im=k.n('ShaderNodeTexImage',{},extension='EXTEND'); im.image=bpy.data.images.load(path); k.l(im.outputs[0],k.b.inputs['Base Color']); return m

def light():
    sun=bpy.data.lights.new('sun','SUN'); sun.energy=2.6; sun.angle=.12; sun.color=(1,.93,.84)
    o=link(bpy.data.objects.new('sun',sun)); o.rotation_mode='QUATERNION'; o.rotation_quaternion=Vector((.62,-.55,-.72)).to_track_quat('-Z','Y')
    area('key',(-14,14,17),(0,0,0),12,2300,(1,.96,.92)); area('kick',(16,8,5),(0,0,0),7,700,(1,.75,.6))
    b=bpy.context.scene.world.node_tree.nodes['Background']; b.inputs[0].default_value=(.78,.88,1,1); b.inputs[1].default_value=.55

def dark(side=1):
    """side -1 puts the lamp on the right, so covers next to each other differ. the web channel's dark look (client, 24 Dec 2026): ink desk, one warm lamp from the left, a violet edge light from behind. Use it in place of light(); the desk is C['night']"""
    area('lamp',(-11*side,9,13),(.5,0,0),6,3900,(1,.91,.80)); area('edge',(12*side,15,7),(0,1,0),7,2300,(.72,.70,1.)); area('fill',(3,-16,15),(0,-1,0),14,650,(.85,.88,1))
    b=bpy.context.scene.world.node_tree.nodes['Background']; b.inputs[0].default_value=(.40,.42,.60,1); b.inputs[1].default_value=.12

def uvs(o,w,h):
    v=o.data.vertices; co=np.array([(v[l.vertex_index].co.x/w+.5,v[l.vertex_index].co.y/h+.5) for l in o.data.loops],'f')
    o.data.uv_layers.new().data.foreach_set('uv',co.ravel())

def sheet(name,w,h,r,th,front,side,back,fn,frames,nx=40,ny=72):
    """a soft sheet w x h with round corners. fn(X,Y,t) -> x,y,z arrays, X to the right and Y up from its centre. Every frame's shape is stored in a point cache, so motion blur works"""
    P=[]
    for y in np.linspace(h/2,-h/2,ny+1):
        d=max(0,abs(y)-(h/2-r)); k=1-(r-math.sqrt(max(0,r*r-d*d)))/(w/2)
        P+=[(x*k,y) for x in np.linspace(-w/2,w/2,nx+1)]
    P=np.array(P); q=nx+1; f=[(j*q+i,(j+1)*q+i,(j+1)*q+i+1,j*q+i+1) for j in range(ny) for i in range(nx)]
    o=mesh(name,[(x,y,0) for x,y in P],f,[front,back,side],sharp=180); uvs(o,w,h)
    path=os.path.join(tempfile.mkdtemp(prefix='sheet_'),name+'.pc2')
    with open(path,'wb') as out:
        out.write(struct.pack('<12siiffi',b'POINTCACHE2\0',1,len(P),0.,1.,frames))
        for k in range(frames): out.write(np.stack(fn(P[:,0],P[:,1],k/FPS),1).astype('<f4').tobytes())
    m=o.modifiers.new('cache','MESH_CACHE'); m.cache_format='PC2'; m.filepath=path; m.frame_start=0; m.forward_axis='POS_Y'; m.up_axis='POS_Z'
    m=o.modifiers.new('thick','SOLIDIFY'); m.thickness=th; m.offset=-1; m.material_offset=1; m.material_offset_rim=2; m.use_quality_normals=True
    m=o.modifiers.new('edge','BEVEL'); m.width=th*.3; m.segments=3; m.limit_method='ANGLE'; m.angle_limit=math.radians(50); m.material=2
    return o

def slab(name,w,h,r,th,front,side,loc=(0,0,0),b=.07):
    o=rbox(name,w,h,th,r,side,b,seg=24); o.data.materials.append(front); uvs(o,w,h)
    for p in o.data.polygons:
        if p.normal.z>.9: p.material_index=1
    o.location=loc; return o

def spring(t,a,w=15,k=6):
    return 0. if t<a else 1-math.exp(-k*(t-a))*math.cos(w*(t-a))

def shot(cam,f,keys,side=-1):
    """the one camera move of a paper reel: close and tilted on the first action, easing back to the whole page when there is something to read.
    keys: (time, aim x, aim y, distance, lean, turn, roll, blur), eased from one to the next. side: -1 seen from the left, 1 from the right.
    Degrees: lean = away from straight above, turn = round the page, roll = tilt of the frame"""
    t=f/FPS; k=np.array(keys,float); i=int(np.clip(np.searchsorted(k[:,0],t,'right')-1,0,len(k)-2)); u=smooth(t,k[i,0],k[i+1,0])
    x,y,d,lean,turn,roll,blur=(k[i]+(k[i+1]-k[i])*u)[1:]; a,b=math.radians(lean),math.radians(turn); c=Vector((x,y,0))
    aim(cam,c+Vector((side*math.sin(a)*math.sin(b),-math.sin(a)*math.cos(b),math.cos(a)))*d,c,side*roll); key(cam,f,'location','rotation_quaternion')
    k=cam.data.dof; k.use_dof=True; k.focus_distance=d-.2; k.aperture_fstop=cam.data.lens/1000/blur; k.keyframe_insert('focus_distance',frame=f); k.keyframe_insert('aperture_fstop',frame=f)

# --- parts every dark reel uses
def desk(): return mesh('desk',[(-150,-150,TABLE),(150,-150,TABLE),(150,150,TABLE),(-150,150,TABLE)],[(0,1,2,3)],[mat('desk',(.0125,.0135,.030),.55,sheen=.1)],smooth=False)

def finger(white=False): return lathe('touch',[(0,0),(.66,0),(.80,.10),(.80,.24),(.66,.36),(0,.38)],m=mat('touch',(.97,.95,.90),.12,trans=.12,ior=1.3,coat=1.) if white else mat('touch',(1.,.10,.03),.15,trans=.35,ior=1.3,coat=1.),seg=72,bevel=.03)

def codecard(path,w,h,at,frames,C):
    "the white code card: it flops down from the right at `at`; place() it on every frame"
    def fn(X,Y,t):
        a=at+.55; k=max(0,t-a); s=X/w+.5
        return X,Y,.8*(1-smooth(t,at,a))*s**2+(.26*math.exp(-k*6)*abs(math.cos(k*13)) if t>a else 0)*np.clip((s-.7)/.3,0,1)**2
    o=sheet('code',w,h,.4,.14,tex(path,.35,.4),C['white'],C['verm'],fn,frames,60,40); o['at']=at; return o

def place(cod,f,x=0,y=5.6,z=.42):
    t=f/FPS; q=smooth(t,cod['at'],cod['at']+.55); cod.location=(x+9*(1-q),y+1.2*(1-q),z+2.4*(1-q)); cod.rotation_euler=(0,0,-.4*(1-q)); cod.hide_render=t<cod['at']; key(cod,f,'location','rotation_euler','hide_render')
