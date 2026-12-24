"pictures the phone films: the child swaying (12 frames) and the whole stage once"
import sys; sys.argv=[sys.argv[0]]; from desk import *
K_=picset(); kidcam(); s.render.resolution_percentage=40; s.cycles.samples=10; os.makedirs(HERE+'/zoom',exist_ok=True)
def sway(K_,t,k=1.): K_.rotation_euler=(.10*k*math.sin(t*4.2),0,math.radians(-90)+.10*k*math.sin(t*2.1)); K_.location.z=3.14+.10*k*abs(math.sin(t*4.2))
for i in range(12): sway(K_,i/12*2*math.pi/2.1); s.render.filepath=f'{HERE}/zoom/k{i:02d}.png'; bpy.ops.render.render(write_still=True)
sway(K_,0,0.); stagecam(); s.render.resolution_percentage=100; s.cycles.samples=20; s.render.filepath=HERE+'/zoom/stage.png'; bpy.ops.render.render(write_still=True); print('LOOPDONE')
