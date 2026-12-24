"wooden blocks knocked over by a toy car, worked out once and saved, so every render machine shows the same fall"
import bpy,numpy as np,math,sys
from mathutils import Vector
def run(blocks,path,dur,out,sz=.62,fps=24,sub=10):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.fps=fps; n=int(dur*fps)+2; s.frame_end=n
    bpy.ops.rigidbody.world_add(); w=s.rigidbody_world; w.substeps_per_frame=sub*4; w.solver_iterations=60; w.point_cache.frame_end=n; s.gravity=(0,0,-26)   # toy size: a block here is about 3 cm
    def box(loc,d,typ,rz=0,kin=False):
        bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.scale=d; bpy.ops.object.transform_apply(location=False,rotation=False); o.rotation_euler=(0,0,rz); bpy.ops.rigidbody.object_add(type=typ); r=o.rigid_body; r.collision_shape='BOX'; r.use_margin=True; r.collision_margin=.004; r.friction=.55; r.restitution=.12; r.kinematic=kin; r.mass=.4; r.linear_damping=.05; r.angular_damping=.12; return o
    box((0,0,-.5),(80,80,1),'PASSIVE'); B=[box((x,y,sz/2+z*(sz+.002)),(sz,)*3,'ACTIVE',rz) for x,y,z,rz in blocks]
    c=box((0,0,.45),(2.16,1.0,.62),'PASSIVE',0,True)
    for f in range(n+1): x,y,a=path(f/fps); c.location=(x,y,.45); c.rotation_euler=(0,0,a); c.keyframe_insert('location',frame=f+1); c.keyframe_insert('rotation_euler',frame=f+1)
    for fc in c.animation_data.action.layers[0].strips[0].channelbags[0].fcurves if hasattr(c.animation_data.action,'layers') else c.animation_data.action.fcurves:
        for k in fc.keyframe_points: k.interpolation='LINEAR'
    R=[]; dg=bpy.context.evaluated_depsgraph_get()
    for f in range(1,n+1):
        s.frame_set(f); dg.update(); R.append([[*b.evaluated_get(dg).matrix_world.translation,*b.evaluated_get(dg).matrix_world.to_quaternion()] for b in B])
    R=np.array(R); np.save(out,R.astype(np.float32)); print(out,R.shape,'moved',np.abs(R[-1]-R[0])[:,:3].max(1).round(2),'rest z',R[-1][:,2].round(2))
