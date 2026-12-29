"""The bell of web reel 136-badgespill: one still picture on a clear ground; the reel lays its live red badge over it.
python scripts/blender/bellstill.py 64 100 [out folder]  ->  bell.png (900x900, RGBA). About 1 minute on 4 cores."""
import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
SPP=int(sys.argv[1]);PCT=int(sys.argv[2]);OUT=(sys.argv[3] if len(sys.argv)>3 else '.').rstrip('/')+'/'
os.makedirs(OUT,exist_ok=True)
s=reset(900,900,SPP);s.render.resolution_percentage=PCT;s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
bg=s.world.node_tree.nodes['Background'];bg.inputs[0].default_value=(.05,.07,.12,1);bg.inputs[1].default_value=.35
metal=mat('metal',(.085,.09,.11),.3,1.,coat=.35,coat_r=.12);n=N(metal);t=n.n('ShaderNodeTexNoise',{'Scale':70.,'Detail':3.});n.bump(t.outputs[0],.035,.004)
rim=mat('rim',(.20,.205,.235),.24,1.)
# outside of the bell from the crown to the lip, then back up inside
P=[(0,2.02),(.30,2.0),(.58,1.9),(.80,1.72),(.95,1.46),(1.03,1.12),(1.08,.70),(1.14,.28),(1.24,-.12),(1.40,-.46),(1.60,-.72),(1.72,-.84)]
from scipy.interpolate import PchipInterpolator
import numpy as np
q=np.array(P);u=np.linspace(0,1,len(P));f=PchipInterpolator(u,q,axis=0)(np.linspace(0,1,90))
out=[tuple(p) for p in f]+[(1.74,-.90),(1.72,-.97),(1.62,-.99)];ins=[(max(0,r-.13),z-.10) for r,z in reversed(P)]
lathe('bell',out+ins,seg=256,m=metal,sharp=50)
def ring(z,r,w):
    bpy.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=w,location=(0,0,z),major_segments=200,minor_segments=32);o=bpy.context.object;o.data.materials.append(rim);smooth_(o,60)
ring(-.93,1.675,.085)
bpy.ops.mesh.primitive_torus_add(major_radius=.23,minor_radius=.085,location=(0,0,2.2),rotation=(math.pi/2,0,0),major_segments=120,minor_segments=32);o=bpy.context.object;o.data.materials.append(rim);smooth_(o,60)
bpy.ops.mesh.primitive_uv_sphere_add(radius=.40,location=(0,0,-1.14),segments=96,ring_count=48);o=bpy.context.object;o.data.materials.append(rim);smooth_(o,60)
# light: a warm key from the upper left, a soft top, a cool edge from the right (as in the bike film)
area('key',(-6,-7,5),(0,0,.4),2.0,1500,(1,.86,.70),4.5)
area('top',(0,-2.5,8),(0,0,.5),5,420,(.86,.92,1),2.5)
area('edge',(7,2.5,2),(0,0,.3),1.4,900,(.50,.66,1),6)
area('edgel',(-7,3.5,1),(0,0,.2),1.2,500,(1,.80,.58),6)
area('fill',(1.5,-9,1.5),(0,0,.2),7,130,(.72,.80,1),7)
area('low',(0,-4,-4.5),(0,0,-1.),3,90,(1,.86,.72),2)
c=camera(85);aim(c,(0,-13.5,1.6),(0,0,.42))
c.data.lens=85
s.render.filepath=OUT+'bell.png';bpy.ops.render.render(write_still=True)
