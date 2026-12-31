"""A pencil sketch becomes headphones; the first beat floods the room with colour and brings up the name. 1 unit = 1 cm. Everything is set by update(t).
python head_film.py at t1,t2 pct spp outdir | anim first last spp outdir [pct]"""
from room import *
import json
from PIL import Image,ImageDraw,ImageFont
from mathutils import noise
NAME,LINE=os.environ.get('NAME','stillven'),'Feel the room.'
PAGE=(.70,.74,.80); DEEP=(.012,.026,.085); BLUE=(.02,.07,.55)
G=setup(PAGE,((.3,.3,.3),(.3,.3,.3)),wall=(.2,.2,.2)); S=G.S
for n_ in('sheet','wallp','desk'): bpy.data.objects.remove(bpy.data.objects[n_])
Y=-20.; K=empty('K'); K.location=(0,Y,0); DUR=17.6
def par(o,p): o.parent=p; return o
white=mat('white',(.80,.81,.82),.34,coat=.35,coat_r=.25); alu=mat('alu',(.80,.81,.83),.26,1.); dark=mat('dark',(.020,.021,.025),.55); copper=mat('copper',(.80,.38,.20),.28,1.)
soft_=mat('cushion',(.028,.030,.036),.75,sheen=.35); n=N(soft_); n.bump(n.n('ShaderNodeTexNoise',{'Vector':n.n('ShaderNodeTexCoord').outputs['Object'],'Scale':9.,'Detail':3.}).outputs[0],.12,.05)
cob=mat('cobalt',BLUE,.6,sheen=.3); n=N(cob); vo=n.n('ShaderNodeTexVoronoi',{'Vector':n.n('ShaderNodeTexCoord').outputs['Object'],'Scale':7.5}).outputs[0]; n.bump(vo,.35,.03)
cone=mat('cone',(.02,.06,.42),.42,coat=.3); glow=mat('glow',(.75,.76,.78),.4,emit=0.,ecol=(.35,.6,1.))
# ---------- one ear, turned round its own axis: local z points outwards
ZC=4.25; CR=4.15
def arc(cx,cz,r,a,b,n=14): return [(cx+r*math.cos(math.radians(u)),cz+r*math.sin(math.radians(u))) for u in np.linspace(a,b,n)]
def sup(cx,cz,rx,rz,a,b,e=2.6,n=24):
    o=[]
    for u in np.radians(np.linspace(a,b,n)): c,s=math.cos(u),math.sin(u); o.append((cx+rx*math.copysign(abs(c)**(2/e),c),cz+rz*math.copysign(abs(s)**(2/e),s)))
    return o
shellP=[(3.7,6.75),(CR-.12,6.75)]+arc(CR-.12,6.87,.12,-90,0,5)+arc(CR-1.15,7.72,1.15,0,90,18)+[(1.9,8.87),(0,8.87),(0,8.4),(3.3,8.4),(3.7,8.0)]
cushP=sup(3.18,5.68,.98,1.05,-180,180,2.7,64)[:-1]
frameP=[(3.25,6.8),(3.64,6.8),(3.64,7.35),(3.25,7.35)]
coneP=[(0,7.6),(.95,7.6)]+[(.95+1.75*q,7.6-.75*q**.8) for q in np.linspace(.05,1,14)]+arc(2.95,6.9,.25,180,0,9)+[(3.2,6.8),(2.7,6.76)]+[(.95+1.75*q,7.5-.75*q**.8) for q in np.linspace(1,.05,14)]+[(0,7.5)]
magP=[(0,7.9),(1.75,7.9),(1.82,7.97),(1.82,8.28),(1.75,8.35),(0,8.35)]
coilP=[(1.0,7.63),(1.45,7.63),(1.45,7.86),(1.0,7.86)]
meshP=[(0,6.2),(2.14,6.2),(2.14,6.33),(0,6.33)]
dialP=[(0,8.9),(1.28,8.9)]+arc(1.28,9.18,.10,0,90,5)+[(1.0,9.28),(1.0,9.24),(0,9.24)]; haloP=[(1.0,9.20),(1.16,9.20),(1.16,9.30),(1.0,9.30)]
#      name   profile material  spread  lead  in from (radial, turn)
PT=[('shell',shellP,white,6.5,.16),('mag',magP,alu,4.2,.62),('coil',coilP,copper,3.1,.58),('cone',coneP,cone,1.5,.40),('frame',frameP,dark,-.2,.74),('mesh',meshP,cob,-1.3,.62),('cush',cushP,soft_,-2.2,.22)]
EAR=[]
for sd in(-1,1):
    E_=par(empty(f'ear{sd}'),K); E_.location=(0,0,ZC); E_.rotation_euler=(0,sd*math.pi/2,0); D={}
    for nm,P,m,off,ld in PT: o=lathe(f'{nm}{sd}',P,seg=160,m=m,sharp=32); o.parent=E_; D[nm]=o
    for nm,P,m in(('dial',dialP,alu),('halo',haloP,glow)): o=lathe(f'{nm}{sd}',P,seg=120,m=m,sharp=32); o.parent=E_; D[nm]=o
    EAR.append((sd,E_,D))
# ---------- the band: one flat strip from ear to ear, with a soft pad under its top
XS=9.05; ZA=10.2; TOPZ=19.7
half=[(XS,0,z) for z in np.linspace(ZC,ZA,20)]+[(XS*math.cos(u)**(2/2.25),0,ZA+(TOPZ-ZA)*math.sin(u)**(2/2.25)) for u in np.linspace(0,math.pi/2,70)[1:]]
def even(P,st=.15): P=np.array(P,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; q=np.linspace(0,s[-1],max(8,int(s[-1]/st))); return np.stack([np.interp(q,s,P[:,i]) for i in range(3)],1)
BP=even(half+[(-x,y,z) for x,y,z in half[::-1][1:]]); BL=len(BP)
def prof2(nm,a,b,r):
    c=bpy.data.curves.new(nm,'CURVE'); c.dimensions='2D'; s=c.splines.new('POLY'); p=[(sx*(a-r)+r*math.cos(u),sy*(b-r)+r*math.sin(u)) for sx,sy,u0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)) for u in np.radians(np.linspace(u0,u0+90,8))]
    s.points.add(len(p)-1); s.points.foreach_set('co',[v for x,y in p for v in(x,y,0,1)]); s.use_cyclic_u=True; o=link(bpy.data.objects.new(nm,c)); o.location=(0,0,-500); return o
def strip(nm,P,a,b,r,m):
    o=par(tube(nm,P,.5,m,8),K); o.data.bevel_mode='OBJECT'; o.data.bevel_object=prof2(nm+'p',a,b,r); o.data.use_fill_caps=True; return o
BAND=strip('band',BP,.13,1.15,.09,alu)                          # which way round the strip lies is checked in the stills
pad=BP[int(BL*.27):int(BL*.73)]; tn=np.gradient(pad,axis=0); tn/=np.linalg.norm(tn,axis=1)[:,None]; nr=np.c_[-tn[:,2],0*tn[:,0],tn[:,0]]; nr*=np.sign((nr*(np.array([0,0,8.])-pad)).sum(1))[:,None]
w_=np.linspace(0,1,len(pad)); PR=np.clip(np.minimum(w_,1-w_)/.17,0,1); PR=.05+.95*np.sqrt(1-(1-PR)**2)       # it thins out towards both ends and lies against the metal
PADP=pad+nr*(.11+.40*PR)[:,None]; PAD=strip('pad',PADP,1.10,.40,.38,soft_); PAD.data.splines[0].points.foreach_set('radius',list(map(float,PR)))
def grow(o,a,b): o.hide_render=b-a<1e-3; c=o.data; c.bevel_factor_mapping_start=c.bevel_factor_mapping_end='SPLINE'; c.bevel_factor_start,c.bevel_factor_end=max(0,a),min(1,b)