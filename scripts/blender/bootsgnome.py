"""Two product photos for web reel 166: a pair of yellow rain boots, and a garden gnome (alone, and wearing the boots).
/tmp/bpyenv/bin/python scripts/blender/bootsgnome.py 48 100 <out folder> [boots|gnome|both]  ->  boots.png, gnome.png, both.png (1080x1080, on a wet dark step)."""
import sys,os
A=sys.argv[:];OUT=A[3].rstrip('/')+'/';os.makedirs(OUT,exist_ok=True)
sys.argv=['objectset.py','phone',A[1],A[2],OUT];sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import objectset as o
from objectset import *
PCT=int(A[2]);SPP=int(A[1]);ONLY=A[4] if len(A)>4 else 'all'
s=o.s=reset(1080,1080,SPP);s.render.resolution_percentage=PCT
sky(NIGHT,.55)
T=-2.0
slab('wall',30,20,.4,.05,plaster('wall',(.030,.052,.060),.25),.03,0,4,-3.6)
fl=mat('floor',(.030,.034,.040),.30,coat=.6,coat_r=.12);n=N(fl);t=n.n('ShaderNodeTexNoise',{'Scale':2.6,'Detail':8.});n.bump(t.outputs[0],.35,.05);slab('floor',30,16,.4,.05,fl,.05,0,T-.2,1.5,(90,0,0))
yel=mat('rubber',(.80,.40,.018),.22,coat=.9,coat_r=.06);sole=mat('sole',(.20,.085,.012),.5);inn=mat('inner',(.10,.045,.01),.8)
def loft(name,S,m,cap=True,seg=48,lv=2):                 # S: (x,y,z of the middle, half width, half depth, tilt in degrees around x)
    v=[];f=[]
    for (x,y,z,a,b,tl) in S:
        c,q=math.cos(math.radians(tl)),math.sin(math.radians(tl))
        for i in range(seg):
            u=2*math.pi*i/seg;px,pz=a*math.cos(u),b*math.sin(u);v.append((x+px,y-pz*q,z+pz*c))
    K=len(S)
    for j in range(K-1):
        for i in range(seg): f.append((j*seg+i,j*seg+(i+1)%seg,(j+1)*seg+(i+1)%seg,(j+1)*seg+i))
    if cap: f.append(tuple(range((K-1)*seg,K*seg)));f.append(tuple(range(seg-1,-1,-1)))
    q=mesh(name,v,f,[m],smooth=True);m=q.modifiers.new('sub','SUBSURF');m.levels=m.render_levels=lv if name in('arm','body','hat','beard') else 0;return q
def boot(x,rot):
    # a shaft and a foot, melted into one skin; the sole follows the foot's own outline
    F=[(-.64,.40,.10,.12),(-.58,.42,.30,.28),(-.40,.47,.46,.38),(-.10,.51,.53,.44),(.30,.52,.54,.46),(.75,.49,.57,.43),(1.15,.45,.60,.39),(1.50,.41,.57,.35),(1.78,.37,.47,.30),(1.96,.33,.31,.22),(2.05,.31,.10,.10)]
    q=loft('boot',[(0,2.72,0,.62,.64,0),(0,2.2,0,.60,.62,0),(0,1.6,0,.56,.59,0),(0,1.1,-.02,.52,.57,0),(0,.70,-.03,.51,.56,0),(0,.45,-.03,.48,.52,0)],yel)
    w=loft('foot',[(0,y,z,a,h,90) for z,y,a,h in F],yel)
    bpy.ops.object.select_all(action='DESELECT');q.select_set(True);w.select_set(True);bpy.context.view_layer.objects.active=q;bpy.ops.object.join()
    m=q.modifiers.new('r','REMESH');m.mode='VOXEL';m.voxel_size=.035;m.use_smooth_shade=True;m=q.modifiers.new('s','SMOOTH');m.factor=.5;m.iterations=30
    P=[q]
    bpy.ops.mesh.primitive_torus_add(major_radius=.62,minor_radius=.075,major_segments=96,minor_segments=24,rotation=(math.radians(90),0,0),location=(0,2.70,0));r=bpy.context.object;r.data.materials.append(yel);smooth_(r,60);P.append(r)
    P.append(turned('in',[(0,0),(.57,0),(.57,.02),(0,.02)],inn));P[-1].rotation_euler=(math.radians(-90),0,0);P[-1].location=(0,2.74,0)
    side=[(0,-.63),(.24,-.60),(.40,-.47),(.465,-.2),(.475,.2),(.51,.7),(.535,1.1),(.52,1.45),(.43,1.76),(.25,1.95),(0,2.01)]
    # round the outline off with a fine curve
    def cr(p,n=8):
        o_=[]
        for i in range(len(p)-1):
            p0,p1,p2,p3=p[max(0,i-1)],p[i],p[i+1],p[min(len(p)-1,i+2)]
            for k in range(n):
                u=k/n;o_.append(tuple(.5*(2*p1[c]+(p2[c]-p0[c])*u+(2*p0[c]-5*p1[c]+4*p2[c]-p3[c])*u*u+(3*p1[c]-p0[c]-3*p2[c]+p3[c])*u**3) for c in(0,1)))
        return o_+[p[-1]]
    R=cr(side);pts=R+[(-a,z) for a,z in reversed(R[1:-1])];K=len(pts)
    v=[(a,0,z) for a,z in pts]+[(a,.19,z) for a,z in pts]
    P.append(mesh('sole',v,[tuple(range(K-1,-1,-1)),tuple(range(K,2*K))]+[(i,(i+1)%K,K+(i+1)%K,K+i) for i in range(K)],[sole],smooth=False));bev(P[-1],.03)
    e=bpy.data.objects.new('b',None);link(e)
    for q in P:q.parent=e
    e.location=(x,T+.06,0);e.rotation_euler=(0,math.radians(rot),0);return P,e
red=mat('hat',(.52,.028,.020),.42,coat=.35,coat_r=.25);n=N(red);t=n.n('ShaderNodeTexNoise',{'Scale':14.,'Detail':5.});n.bump(t.outputs[0],.25,.02)
blue=mat('coat',(.030,.10,.17),.42,coat=.35);skin=mat('skin',(.62,.30,.18),.45,coat=.25,sss=.0) if False else mat('skin',(.62,.30,.18),.45,coat=.25)
bw=mat('beard',(.62,.58,.50),.55);n=N(bw);tc=n.n('ShaderNodeTexCoord').outputs['Object'];mp=n.n('ShaderNodeMapping',{'Vector':tc,'Scale':(7,.8,7)}).outputs[0];t=n.n('ShaderNodeTexNoise',{'Vector':mp,'Scale':1.6,'Detail':5.});n.bump(t.outputs[0],.9,.10)
blk=mat('belt',(.012,.010,.010),.35,coat=.4);gold=mat('gold',(.75,.42,.10),.3,1.)
def ball(name,x,y,z,r,m,sc=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,segments=64,ring_count=32,location=(x,y,z));q=bpy.context.object;q.name=name;q.scale=sc;q.data.materials.append(m);smooth_(q,60);return q
def gnome(y0,boots=True):
    P=[loft('body',[(0,0,0,.70,.60,0),(0,.05,0,.86,.74,0),(0,.5,0,.92,.80,0),(0,1.0,0,.84,.72,0),(0,1.45,0,.62,.55,0),(0,1.62,0,.40,.38,0)],blue)]
    P.append(loft('belt',[(0,.52,0,.935,.815,0),(0,.74,0,.925,.800,0)],blk,False));P.append(slab('buckle',.36,.32,.06,.05,gold,.02,0,.63,.83));P.append(slab('bk2',.20,.16,.08,.02,blk,.01,0,.63,.835))
    P.append(ball('head',0,1.86,.02,.50,skin,(1,.95,.95)))
    P.append(loft('beard',[(0,1.98,.20,.50,.34,0),(0,1.80,.34,.56,.34,0),(0,1.50,.44,.55,.34,0),(0,1.20,.55,.42,.30,0),(0,.95,.62,.24,.20,0),(0,.78,.64,.06,.06,0)],bw))
    for x in(-1,1): P.append(ball('mo',x*.20,1.80,.60,.20,bw,(1.35,.62,.8)));P[-1].rotation_euler=(0,0,x*-.35)
    P.append(ball('nose',0,1.92,.62,.17,skin))
    for x in(-1,1): P.append(ball('eye',x*.21,2.06,.44,.055,blk))
    P.append(loft('hat',[(0,2.08,.02,.66,.64,-8),(0,2.16,.02,.64,.62,-8),(0,2.5,-.03,.50,.48,-4),(.02,2.95,-.05,.34,.33,0),(.08,3.4,-.03,.19,.19,4),(.20,3.75,.0,.08,.08,8),(.24,3.84,.0,.02,.02,8)],red))
    for x in(-1,1):
        P.append(loft('arm',[(x*.66,1.40,.02,.20,.20,0),(x*.84,1.25,.06,.22,.22,10),(x*.95,1.05,.18,.23,.23,20),(x*.96,.90,.33,.225,.22,38),(x*.92,.78,.50,.21,.21,55),(x*.72,.70,.74,.19,.19,75)],blue));P.append(ball('hand',x*.62,.70,.86,.18,skin))
        if boots:P.append(ball('shoe',x*.40,-.06,.36,.36,blk,(1,.62,1.5)))
        else:P.append(cyl('leg',(x*.80,.0,0),(x*.42,.55,0),.26,blk))
    e=bpy.data.objects.new('g',None);link(e)
    for q in P:q.parent=e
    e.location=(0,T+y0,0);return P,e
B1,e1=boot(-.98,14);B2,e2=boot(.98,-6)
for e in(e1,e2):e.location.z=-.3
G1,g=gnome(.28)
L('key',(-5,7,6),(0,-.4,0),2.4,2.4,1050,(1,.86,.68));L('top',(0,8,2),(0,-1,0),6,1.6,420,(.86,.92,1));L('edge',(6,2.5,-1.6),(1,0,0),1.4,7,700,(.55,.72,1));L('front',(2.5,3,11),(0,0,0),2.4,3,130,(.9,.94,1));L('wall',(4,6,0),(0,1,-3.6),4,3,300,(.55,.78,.95),False)
cam(9,0,blur=.03,focus=0)
terra=mat('terra',(.42,.135,.055),.62);cact=mat('cactus',(.045,.20,.075),.5,coat=.15);soil=mat('soil',(.02,.013,.009),.9);pet=mat('petal',(.80,.16,.24),.45)
POT=[turned('pot',[(0,0),(.86,0),(.92,.05),(1.16,1.35),(1.30,1.36),(1.32,1.42),(1.32,1.78),(1.28,1.84),(1.16,1.84),(1.12,1.78),(1.10,1.6),(0,1.6)],terra),turned('soil',[(0,1.66),(1.10,1.66),(1.10,1.60),(0,1.60)],soil)]
for q in POT:q.rotation_euler=(math.radians(-90),0,0);q.location=(0,T+.02,0)
def ribs(name,r,h,y,x=0,z=0,k=14,tilt=0):
    v=[];f=[];U,V=112,32
    for j in range(V+1):
        a=math.pi*j/V
        for i in range(U):
            u=2*math.pi*i/U;w=r*math.sin(a)**.8*(1+.085*math.cos(k*u));v.append((w*math.cos(u),-h*math.cos(a),w*math.sin(u)))
    for j in range(V):
        for i in range(U):f.append((j*U+i,j*U+(i+1)%U,(j+1)*U+(i+1)%U,(j+1)*U+i))
    q=mesh(name,v,f,[cact],smooth=True);q.location=(x,y,z);q.rotation_euler=(0,0,math.radians(tilt));return q
POT+=[ribs('c1',.78,1.05,T+2.45),ribs('c2',.36,.48,T+2.75,.86,.1,10,-28)]
for i in range(9):
    u=2*math.pi*i/9;q=ball('pt',.17*math.cos(u),T+3.55,.17*math.sin(u),.13,pet,(.8,1.25,.8));POT.append(q)
def vis(P,k):
    for q in P:q.hide_render=not k
sc=lambda e,k,y=0:(setattr(e,'scale',(k,k,k)),setattr(e.location,'y',T+y))
vis(POT,False)
if ONLY in('all','pot'):
    vis(B1+B2+G1,False);vis(POT,True);shot('pot.png');vis(POT,False);vis(B1+B2+G1,True)
if ONLY in('all','boots'):
    vis(G1,False);[sc(e,1.15,.06) for e in(e1,e2)];shot('boots.png');vis(G1,True)
if ONLY in('all','gnome'):
    vis(B1+B2,False);sc(g,.98,.26);shot('gnome.png');vis(B1+B2,True)
if ONLY in('all','both'):
    for q in G1:
        if q.name.startswith('shoe'):q.hide_render=True
    for e,x in((e1,-.55),(e2,.55)): sc(e,.55,.05);e.location.x=x;e.location.z=.25
    sc(g,.71,1.26);shot('both.png')
