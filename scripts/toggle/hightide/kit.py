"""shared palette and small makers for the whole-scene films"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
import random
R=random.Random(4); V=Vector; DUR=16.; TAU=2*math.pi; LOOP=lambda k,t,p=0: math.sin(TAU*k*t/DUR+p)
S=reset(1080,1920,24); S.cycles.use_light_tree=True; S.cycles.max_bounces=5; S.view_settings.look='AgX - Medium High Contrast'
W=S.world.node_tree.nodes['Background']
# ------------------------------------------------------------ quiet matte palette, one accent
wall =[mat('w%d'%i,c,.75) for i,c in enumerate([(.80,.77,.71),(.70,.69,.66),(.60,.63,.64),(.74,.68,.60)])]
roofs=[mat('r%d'%i,c,.7) for i,c in enumerate([(.085,.145,.205),(.15,.215,.27),(.26,.30,.32)])]
RED=mat('accent',(.78,.115,.030),.42,coat=.2,coat_r=.25)
land=[mat('l%d'%i,c,.85) for i,c in enumerate([(.22,.33,.23),(.27,.38,.26),(.31,.42,.29),(.36,.46,.32),(.42,.50,.36),(.49,.55,.41),(.57,.60,.48),(.66,.67,.57)])]
plinth=mat('plinth',(.70,.69,.66),.6); white=mat('white',(.84,.83,.80),.55); dark=mat('dark',(.035,.045,.055),.5); road=mat('road',(.46,.47,.46),.8); rail=mat('rail',(.30,.31,.32),.35,.6); sleeper=mat('sleeper',(.50,.48,.44),.8)
leaf=[mat('t%d'%i,c,.85) for i,c in enumerate([(.060,.135,.090),(.090,.180,.110),(.140,.230,.130)])]; trunk=mat('trunk',(.28,.22,.17),.8)
glass=mat('glass',(.10,.14,.17),.18); wool=mat('wool',(.86,.84,.79),.95); cloudm=mat('cloud',(.90,.90,.89),.9)
def glow(name,off,on,rough=.4):
    "object colour's red channel is how much the lamp is on"
    m=mat(name,off,rough); n=N(m); f=n.n('ShaderNodeSeparateColor',{0:n.n('ShaderNodeObjectInfo').outputs['Color']}).outputs[0]
    n.b.inputs['Emission Color'].default_value=(*on,1); n.l(f,n.b.inputs['Emission Strength']); return m
winM=glow('win',(.10,.14,.17),(1.,.56,.22),.18); lampM=glow('lamp',(.80,.78,.74),(1.,.62,.28)); bulbM=glow('bulb',(.82,.80,.76),(1.,.70,.38)); redM=glow('redl',(.45,.08,.03),(1.,.16,.04))
# ------------------------------------------------------------ helpers
def box(n,x,y,z,w,d,h,m,b=.03,rot=0,par=None):
    o=mesh(n,[(sx*w/2,sy*d/2,sz*h) for sz in(0,1) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],[m],sharp=30)
    if b: bev(o,b,3,40)
    o.location=(x,y,z); o.rotation_euler[2]=rot; o.parent=par; return o
def gable(n,x,y,z,w,d,h,m,rot=0,over=.07,par=None):
    w+=2*over; d+=2*over
    o=mesh(n,[(-w/2,-d/2,0),(w/2,-d/2,0),(w/2,d/2,0),(-w/2,d/2,0),(-w/2,0,h),(w/2,0,h)],[(3,2,1,0),(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],[m],sharp=20); bev(o,.025,2,20); o.location=(x,y,z); o.rotation_euler[2]=rot; o.parent=par; return o
def cyl(n,x,y,z,r,h,m,b=.02,seg=48,par=None,r2=None):
    r2=r if r2 is None else r2; o=lathe(n,[(0,0),(r,0),(r2,h),(0,h)],seg=seg,m=m,bevel=b); o.location=(x,y,z); o.parent=par; return o
def ball(n,x,y,z,r,m,sz=1.,seg=20,par=None):
    o=lathe(n,[(r*math.sin(a),-r*math.cos(a)*sz) for a in np.linspace(0,math.pi,seg)],seg=32,m=m,sharp=80); o.location=(x,y,z); o.parent=par; return o
def blob(rx,ry,p=2.6,n=160,wob=0.,ph=0.):
    o=[]
    for a in np.linspace(0,TAU,n,endpoint=False):
        c,s=math.cos(a),math.sin(a); k=(abs(c)**p+abs(s)**p)**(-1/p)*(1+wob*math.sin(3*a+ph)+wob*.6*math.sin(5*a+2*ph)); o.append((rx*k*c,ry*k*s))
    return o
def slab(n,pts,z,h,m,b=.05):
    k=len(pts); o=mesh(n,[(x,y,z) for x,y in pts]+[(x,y,z+h) for x,y in pts],[tuple(reversed(range(k))),tuple(range(k,2*k))]+[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)],[m],sharp=40); b and bev(o,b,3,40); return o

def ramp(t,a,b): return min(1,max(0,(t-a)/(b-a)))
def setc(o,v): o.color=(max(0,v),0,0,1)
def run(update,outdir):
    def render_(frames,out,pct,spp):
        S.render.resolution_percentage=pct; S.cycles.samples=spp; os.makedirs(out,exist_ok=True)
        for f in frames:
            p=f'{out}/f{f:04d}.png'
            if os.path.exists(p): continue
            q=time.time(); S.frame_set(f); update(f/30); bpy.context.view_layer.update(); S.render.filepath=p; bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-q,1),flush=True)
    a=sys.argv[1:]; out=os.environ.get('BL_OUT',outdir)
    if a[0]=='still': shutil.rmtree(out+'/still',ignore_errors=True); render_([round(float(x)*30) for x in a[1].split(',')],out+'/still',int(a[2]),int(a[3]))
    else: p,n=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); render_(range(int(a[1])+p,int(a[2]),n),out+'/fr',int(os.environ.get('PCT',100)),int(a[3]))
