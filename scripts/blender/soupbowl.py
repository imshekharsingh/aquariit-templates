"""A food photo for the recipe page of web reel 159-recipejump: a served bowl of tomato soup. Bright, seen from above.
/tmp/bpyenv/bin/python scripts/blender/soupbowl.py 48 <out folder>  ->  bowl.png (1104x426)"""
import sys,os
if len(sys.argv)<3: sys.exit(__doc__)
SP=int(sys.argv[1]);OUT=sys.argv[2].rstrip('/')+'/';os.makedirs(OUT,exist_ok=True);sys.argv=['x','phone',str(SP),'100',OUT];sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import objectset as o
from objectset import *
def setup():
    s=o.s=lib.reset(1104,426,SP);s.render.resolution_percentage=100;sky((.75,.85,1.),.5)
    L('key',(-7,5,8),(0,0,0),3,3,1150,(1,.93,.82));L('fill',(7,2,9),(0,0,0),5,5,300,(.85,.92,1)); return s
def view(s,tilt,w):
    cam(tilt,0,blur=.05);s.camera.data.lens=36*17/w
def leaf(x,y,z,a,k,m):
    K=16;v=[(i/K*k,.27*k*math.sin(math.pi*(i/K)**.8),.10*k*math.sin(i/K*3)) for i in range(K+1)]+[(i/K*k,-.27*k*math.sin(math.pi*(i/K)**.8),.10*k*math.sin(i/K*3)) for i in range(K-1,0,-1)]
    c=len(v);v+=[(i/K*k,0,.10*k*math.sin(i/K*3)-.05*k) for i in range(1,K)];q=mesh('leaf',v,[(i,i+1,c+min(i,K-2),c+max(i-1,0)) for i in range(1,K-1)]+[(2*K-i,2*K-i-1,c+min(i,K-2),c+max(i-1,0)) for i in range(1,K-1)],[m],sharp=180);q.location=(x,y,z);q.rotation_euler=(0,0,a);return q
s=setup()
cl=mat('linen',(.10,.17,.25),.9);n=N(cl);t=n.n('ShaderNodeTexNoise',{'Scale':40.,'Detail':3.});n.bump(t.outputs[0],.3,.02);slab('cloth',30,30,.2,.01,cl,0,0,0,-.1)
cer=mat('ceramic',(.86,.84,.80),.20,coat=.6,coat_r=.06);sp=mat('soup',(.55,.045,.006),.34,coat=.12,coat_r=.2);cr=mat('cream',(.92,.84,.70),.3,coat=.3);lf=mat('basil',(.050,.20,.022),.42,sss=.1);st=mat('steel',(.7,.7,.7),.18,1.);br=mat('bread',(.62,.34,.12),.8);cb=mat('crumb',(.84,.70,.46),.9)
turned('plate',[(0,.05),(1.2,.05),(2.35,.24),(2.42,.28),(2.35,.30),(1.2,.12),(0,.12)],cer);turned('bowl',[(0,.12),(.8,.12),(1.45,.55),(1.72,1.0),(1.76,1.04),(1.68,1.05),(1.50,.80),(0,.5)],cer);turned('soup',[(0,.86),(1.56,.86)],sp)
sw=[(r*math.cos(a),r*math.sin(a),.885) for a,r in((i*.16,.12+i*.0165) for i in range(62))];tube('cream',sw,.040,cr,12)
for a in(.3,2.3,4.3): leaf(.03*math.cos(a),.03*math.sin(a)+.05,.95,a,.62,lf)
q=tube('spoon',[(2.9,-2.2,.10),(2.75,.2,.12)],.055,st,12);b=turned('sb',[(0,-.02),(.25,.05),(.33,.13),(.24,.07),(0,.01)],st,2.72,.62,.06);b.scale=(1,1.45,1)
for k,(x,y,r) in enumerate(((-3.0,-.2,.35),(-3.5,.75,.1))):
    z=.16+k*.02;slab('crust',1.35,1.75,.34,.55,br,.08,x,y,z,(0,0,math.degrees(r)));slab('crumb',1.16,1.55,.34,.46,cb,.03,x,y,z+.03,(0,0,math.degrees(r)))
view(s,-24,8.4);s.render.filepath=OUT+'bowl.png';bpy.ops.render.render(write_still=True)
