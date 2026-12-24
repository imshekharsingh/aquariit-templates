"one-off: a canvas holdall slumping over its contents (Blender cloth) -> bag.npy"
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from keygeo import *
import bmesh
S=reset(700,560); S.render.threads_mode='FIXED'; S.render.threads=2
W,D,H=25.,10.5,12.0; nu,nv=int(os.environ.get('NU','168')),int(os.environ.get('NV','56')); U,V_=np.meshgrid(np.arange(nu)/nu,np.linspace(0,1,nv)); th=2*math.pi*U; e=.52
cx=np.sign(np.cos(th))*np.abs(np.cos(th))**e; cy=np.sign(np.sin(th))*np.abs(np.sin(th))**e; w=W/2*(1+.05*np.sin(V_*math.pi)-.08*V_**3); d=D/2*(1+.16*np.sin(V_*math.pi*.95)-.12*V_**4)
P=np.stack([cx*w,cy*d,.12+H*V_],-1).reshape(-1,3); P+=(gaussian_filter(np.random.default_rng(4).normal(0,1,(nv,nu,3)),(5,5,0),mode='wrap')*1.6).reshape(-1,3); f=[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(nv-1) for i in range(nu)]
m0=mat('c',(.3,.3,.27),.7); o=mesh('bag',P,f,[m0],sharp=180)
def ball(c,s,p=1.):
    b=bmesh.new(); bmesh.ops.create_uvsphere(b,u_segments=40,v_segments=24,radius=1)
    for v in b.verts: v.co=Vector([math.copysign(abs(x)**p,x) for x in v.co])
    me=bpy.data.meshes.new('b'); b.to_mesh(me); b.free(); q=link(bpy.data.objects.new('b',me)); q.location=c; q.scale=s; q.modifiers.new('c','COLLISION'); q.collision.thickness_outer=.1; q.collision.cloth_friction=20; q.hide_render=True
ball((-5.6,0,4.7),(6.3,4.7,4.9),.75); ball((5.2,.3,4.4),(6.6,4.6,4.6),.75); ball((0,-.2,4.8),(6.0,4.8,4.9),.75)
fl=mesh('fl',[(-40,-40,0),(40,-40,0),(40,40,0),(-40,40,0)],[(0,1,2,3)],[m0]); fl.modifiers.new('c','COLLISION'); fl.collision.thickness_outer=.05
vg=o.vertex_groups.new(name='pin'); vg.add(list(range(nu*2)),1.,'REPLACE')
c=o.modifiers.new('cl','CLOTH'); q=c.settings; q.quality=8; q.mass=.4; q.vertex_group_mass='pin'; q.tension_stiffness=40; q.compression_stiffness=40; q.shear_stiffness=15; q.bending_stiffness=float(os.environ.get('BS','6')); q.air_damping=2; q.bending_damping=1.5
k=c.collision_settings; k.use_self_collision=True; k.self_distance_min=.06; k.distance_min=.08; k.collision_quality=3; S.gravity=(0,0,-float(os.environ.get('GR','14'))); c.point_cache.frame_end=60; t0=time.time()
for fr in range(1,int(os.environ.get('NFR','32'))): S.frame_set(fr); bpy.context.view_layer.update()
ev=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); a=np.empty(len(P)*3,'f4'); ev.vertices.foreach_get('co',a); a=a.reshape(-1,3); np.save(__file__.replace('bagsim.py','bag.npy'),a.reshape(nv,nu,3)); print('cloth',time.time()-t0, a.reshape(nv,nu,3)[-1,:,2].min(),a[:,2].max())
o.modifiers.remove(c); o.data.vertices.foreach_set('co',a.ravel()); o.data.update(); mm=o.modifiers.new('ss','SUBSURF'); mm.render_levels=2
area('k',(-20,-20,25),(0,0,4),8,7000); cam=camera(50); aim(cam,(10,-40,22),(0,0,5)); S.render.filepath='/tmp/bag.png'; S.cycles.samples=16; bpy.ops.render.render(write_still=True)
