"""Picture of web reel 163-tabbars: a paper cup with a straw. python scripts/blender/sodacup.py <samples> <percent> [out folder]"""
import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,'/home/user/aquariit-templates/scripts/blender')
from lib import *
SPP,PCT=int(sys.argv[1]),int(sys.argv[2]);OUT=(sys.argv[3] if len(sys.argv)>3 else '.').rstrip('/')+'/';os.makedirs(OUT,exist_ok=True)
s=reset(600,600,SPP);s.render.resolution_percentage=PCT;s.view_settings.view_transform='Standard';s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
bg=s.world.node_tree.nodes['Background'];bg.inputs[0].default_value=(1,.95,.88,1);bg.inputs[1].default_value=.42
red=mat('red',(.55,.03,.03),.3,coat=.6);cr=mat('cr',(.78,.62,.44),.4,coat=.4);lid=mat('lid',(.70,.56,.42),.2,coat=1.);st=mat('st',(.05,.30,.42),.25,coat=.8)
N=16;Q=12;v=[];f=[];mi=[]   # sixteen flat stripes, red and cream
for i in range(N):
    for j in range(Q+1):
        a=2*math.pi*(i+j/Q)/N;b=len(v);v+= [(.78*math.cos(a),.78*math.sin(a),0),(1.12*math.cos(a),1.12*math.sin(a),2.5)]
        if j: f.append((b-2,b,b+1,b-1));mi.append(i%2)
o=mesh('cup',v,f,(red,cr))
for p,m in zip(o.data.polygons,mi): p.material_index=m
lathe('lid',[(0,2.72),(.98,2.72),(1.06,2.66),(1.10,2.60),(1.20,2.58),(1.22,2.50),(1.20,2.42),(0,2.42)],m=lid,seg=128)
tube('str',[(.15,0,2.6),(.28,0,3.4),(.34,0,3.72),(.75,0,3.95)],.085,st)
area('k',(-4,-6,7),(0,0,1.6),2.6,600,(1,.94,.84));area('f',(5,-5,3),(0,0,1.6),4,150,(.80,.88,1));area('b',(2,5,6),(0,0,1.6),3,380,(1,.85,.65))
c=camera(50);c.data.type='ORTHO';c.data.sensor_fit='HORIZONTAL';c.data.ortho_scale=4.5;aim(c,(0,-30,9),(0,0,1.95))
s.render.filepath=OUT+'soda.png';bpy.ops.render.render(write_still=True)
