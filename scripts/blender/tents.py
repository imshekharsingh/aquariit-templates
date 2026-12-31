"""Two product photos for web reel 167 (product cards): a small yellow ridge tent and a large red family tent with a porch, a lamp on inside.
/tmp/bpyenv/bin/python scripts/blender/tents.py 48 60 <out folder> [small|family]  ->  small.png, family.png (1080 x 1080, cropped to 1080 x 780 from y 215 for the cards)."""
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

def cloth(name,c,k=.45):
    m=mat(name,c,.62,coat=.12,coat_r=.4);n=N(m);t=n.n('ShaderNodeTexNoise',{'Scale':2.2,'Detail':7.});n.bump(t.outputs[0],.35,.10);return m
yel=cloth('yellow',(.78,.40,.035));yd=cloth('yellow2',(.52,.22,.018));red=cloth('red',(.62,.070,.030));rd=cloth('red2',(.34,.030,.016));cream=cloth('cream',(.62,.50,.34))
pole=mat('pole',(.55,.57,.60),.3,1.);rope=mat('rope',(.70,.64,.52),.7);mesh_=mat('mesh',(.020,.030,.040),.6);mat_=mat('mat',(.10,.055,.025),.9)
from mathutils import Vector
def panel(name,a,b,c,d,m,sag=.12,n=28,pull=.03):           # a b along the bottom, d c along the top; sags inwards like cloth on poles
    a,b,c,d=[Vector(p) for p in(a,b,c,d)];nn=((b-a).cross(d-a) if (d-a).length>1e-4 else (b-a).cross(c-a)).normalized();v=[];f=[]
    for j in range(n+1):
        for i in range(n+1):
            u,w=i/n,j/n;p=(a*(1-u)+b*u)*(1-w)+(d*(1-u)+c*u)*w;e=16*u*(1-u)*w*(1-w)
            r=pull*math.sin(9*u*math.pi+3*w)*(1-w)*min(1,8*u*(1-u))*(1 if w>0 else 0)
            v.append(tuple(p-nn*(sag*e+r)))
    for j in range(n):
        for i in range(n): k=j*(n+1)+i;f.append((k,k+1,k+n+2,k+n+1))
    q=mesh(name,v,f,[m],smooth=True);t=q.modifiers.new('t','SOLIDIFY');t.thickness=.025;return q
def tube(name,a,b,r,m):return cyl(name,a,b,r,m)
def peg(P,a,b):P.append(tube('line',a,b,.014,rope));P.append(tube('peg',(b[0],b[1]-.02,b[2]),(b[0]*1.02,b[1]+.22,b[2]+.02),.03,pole))
def group(P,rot,k,x,z):
    e=bpy.data.objects.new('t',None);link(e)
    for q in P:q.parent=e
    e.location=(x,T,z);e.rotation_euler=(0,math.radians(rot),0);e.scale=(k,k,k);return e
def lamp(P,x,y,z,w):
    d=bpy.data.lights.new('lamp','POINT');d.energy=w;d.color=(1,.62,.28);d.shadow_soft_size=.16;q=bpy.data.objects.new('lamp',d);link(q);q.location=(x,y,z);P.append(q)
def small():
    P=[];F,B=(0,2.55,1.35),(0,2.45,-1.75);L0,R0,L1,R1=(-1.75,0,1.65),(1.75,0,1.65),(-1.75,0,-2.0),(1.75,0,-2.0)
    P+=[panel('left',L1,L0,F,B,yel,.16),panel('right',R0,R1,B,F,yel,.16),panel('back',R1,L1,B,B,yd,.05)]
    P+=[panel('fl',L0,(-.82,0,1.62),F,F,yd,.03),panel('fr',(.82,0,1.62),R0,F,F,yd,.03)]
    for x in(-1,1):P.append(tube('roll',(x*.80,.02,1.66),(x*.03,2.45,1.40),.075,yel))
    P.append(panel('ground',(-1.7,.02,1.6),(1.7,.02,1.6),(1.7,.02,-1.9),(-1.7,.02,-1.9),mat_,0,8,0))
    P+=[tube('pole',(0,0,1.50),(0,2.72,1.36),.035,pole),tube('p2',(0,2.4,-1.75),(0,2.62,-1.75),.035,pole)]
    peg(P,(0,2.62,1.36),(.15,0,3.0));peg(P,(-.9,1.25,1.5),(-2.65,0,1.9));peg(P,(.9,1.25,1.5),(2.65,0,1.9));peg(P,(1.0,1.1,-1.8),(2.7,0,-2.2))
    lamp(P,0,.75,.1,55);return P
def family():
    P=[];W,D,H,R,J=2.55,1.5,1.45,2.75,1.35
    a,b,c,d=(-W,0,D),(W,0,D),(W,0,-D),(-W,0,-D);A2,B2,C2,D2=(-W*.95,H,D*.97),(W*.95,H,D*.97),(W*.95,H,-D*.97),(-W*.95,H,-D*.97);r0,r1=(-J,R,0),(J,R,0);g=.72
    P+=[panel('roof',A2,B2,r1,r0,red,.13),panel('roofb',C2,D2,r0,r1,red,.1),panel('hl',D2,A2,r0,r0,rd,.08),panel('hr',B2,C2,r1,r1,rd,.08)]
    P+=[panel('wl',d,a,A2,D2,rd,.05),panel('wr',b,c,C2,B2,rd,.05),panel('wb',c,d,D2,C2,rd,.05)]
    P+=[panel('f1',a,(-g,0,D),(-g*.97,H,D*.97),A2,cream,.04),panel('f2',(g,0,D),b,B2,(g*.97,H,D*.97),cream,.04)]
    for x in(-1,1):
        P.append(tube('roll',(x*g,.02,D+.05),(x*g,H,D+.03),.08,red));P.append(slab('win',.92,.56,.03,.08,mesh_,.01,x*1.62,.86,D+.0));
        for q,w,h in((0,1.0,.05),(1,1.0,.05)):P.append(slab('fr',w,h,.05,.02,red,.01,x*1.62,.86+(.30 if q else -.30),D+.02))
    z=D+1.35;P.append(panel('porch',(-1.25,H-.12,z),(1.25,H-.12,z),(1.25,H+.03,D),(-1.25,H+.03,D),red,.10));
    P.append(panel('val',(-1.25,H-.34,z+.01),(1.25,H-.34,z+.01),(1.25,H-.11,z),(-1.25,H-.11,z),rd,.0,28,.05))
    for x in(-1,1):P.append(tube('pp',(x*1.22,0,z),(x*1.22,H-.05,z),.035,pole));peg(P,(x*1.22,H-.1,z),(x*1.95,0,z+.45));peg(P,(x*W*.95,H,D*.9),(x*3.25,0,D+.5))
    P.append(panel('ground',(-W,.02,D),(W,.02,D),(W,.02,-D),(-W,.02,-D),mat_,0,8,0));lamp(P,0,.9,-.1,70);return P
L('key',(-5,7,6),(0,-.4,0),2.4,2.4,1000,(1,.86,.68));L('top',(0,8,2),(0,-1,0),6,1.6,380,(.86,.92,1));L('edge',(6,2.5,-1.6),(1,0,0),1.4,7,600,(.55,.72,1));L('front',(2.5,3,11),(0,0,0),2.4,3,110,(.9,.94,1));L('wall',(4,6,0),(0,1,-3.6),4,3,300,(.55,.78,.95),False)
cam(9,0,blur=.03,focus=0)
if ONLY in('all','small'):
    e=group(small(),-24,.84,-.15,-.4);shot('small.png')
    for q in list(e.children):q.hide_render=True
if ONLY in('all','family'):
    group(family(),-14,.74,0,-.6);shot('family.png')
