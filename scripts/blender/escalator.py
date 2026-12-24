"""Turns Out: why do escalators have brushes? We ride with the person: steps and feet stay, the wall slides past.
    python escalator.py still <t1,t2,..> <pct> <spp>  |  anim <first> <end> <spp> [part parts]"""
import sys, os, re, time, shutil, bisect
from lib import *
import random
S=reset(1080,1920); rnd=random.Random(3)
GAP,D,R=.10,4.0,2.1; SL=math.atan2(R,D)
def brushed(name,base,rough,axis=1,**k):
    m=mat(name,base,rough,1.,**k); q=N(m); tc=q.n('ShaderNodeTexCoord').outputs['Object']; sc=[40.,40.,40.]; sc[axis]=.6
    mp=q.n('ShaderNodeMapping',{'Vector':tc,'Scale':sc}).outputs[0]; n=q.n('ShaderNodeTexNoise',{'Vector':mp,'Scale':1.,'Detail':3.}).outputs[0]
    q.l(q.ramp(n,[(.3,(rough*.75,)*3),(.7,(rough*1.3,)*3)]),q.b.inputs['Roughness']); q.bump(n,.08,.01); return m
STEEL=brushed('steel',(.62,.63,.65),.36); ALU=brushed('alu',(.30,.31,.33),.42); DARK=mat('dark',(.012,.013,.015),.6); YEL=mat('yel',(.80,.42,.02),.45); BR=mat('bristle',(.016,.016,.019),.55,spec=.5)
RUB=mat('rubber',(.80,.78,.72),.55); CLOTH=mat('canvas',(.52,.055,.035),.8,sheen=.4); k=N(CLOTH); tc=k.n('ShaderNodeTexCoord').outputs['Object']; w=k.n('ShaderNodeTexVoronoi',{'Vector':tc,'Scale':34.}).outputs[0]; k.bump(w,.35,.02)
LACE=mat('lace',(.86,.84,.78),.8,sheen=.5); JEAN=mat('jean',(.022,.040,.085),.9,sheen=.5); k=N(JEAN); tc=k.n('ShaderNodeTexCoord').outputs['Object']; k.bump(k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':26.,'Detail':3.}).outputs[0],.5,.03); STI=mat('stitch',(.55,.28,.08),.8)
# ---------- steps ----------
def comb(name,x0,x1,p,hi,to3,yy,m):
    "a grooved plate: the profile across the step, swept along yy; to3(x,h,y) places it"
    prof=[]; x=x0
    while x<x1-p*.5: prof+=[(x,0),(x+p*.12,hi),(x+p*.42,hi),(x+p*.54,0)]; x+=p
    prof.append((x1,0)); n=len(prof); v=[to3(a,h,y) for y in yy for a,h in prof]; return mesh(name,v,[(i,i+1,n+i+1,n+i) for i in range(n-1)],[m],sharp=20)
W0,W1=-10.,-GAP
for i in range(-3,9):
    y,z=i*D,i*R
    comb('tread',W0,W1-.42,.13,.10,lambda a,h,b:(a,b,z-.10+h),(y,y+D),ALU); comb('edge',W1-.42,W1,.13,.10,lambda a,h,b:(a,b,z-.10+h),(y,y+D),YEL)
    comb('nose',W0,W1,.13,.10,lambda a,h,b:(a,y+b,z-.10+h),(.0,.38),YEL)
    comb('riser',W0,W1,.13,.10,lambda a,h,b:(a,y+.1-h+.02,z-.1-b),(0,R),ALU)
    mesh('side',[(W1,y+.03,z-.02),(W1,y+D,z-.02),(W1,y+D,z-1.6),(W1,y+.03,z-R)],[(0,1,2,3)],[DARK],smooth=False)
# ---------- skirt, brush, deck, glass ----------
dr=lambda s,h,x=0:(x,s*math.cos(SL)-h*math.sin(SL)*0,s*math.sin(SL)+h)      # along the slope, h = height above the nose line
def strip(name,h0,h1,x,m,a=-16,b=150,th=.0):
    v=[dr(a,h0,x),dr(b,h0,x),dr(b,h1,x),dr(a,h1,x)]; f=[(3,2,1,0)]
    if th: v+=[(p[0]+th,p[1],p[2]) for p in v]; f+=[(4,5,6,7),(0,1,5,4),(2,3,7,6)]
    o=mesh(name,v,f,[m],smooth=False); return o
strip('skirt',-6,2.6,0,STEEL); strip('deck',2.6,2.9,-.30,ALU,th=.8); GL=mat('glass',(.75,.9,.88),.02,trans=1.,ior=1.1); strip('glass',2.9,9,.25,GL)
tube('rail',[dr(-16,9.2,.25),dr(150,9.2,.25)],.42,mat('rail',(.012,.012,.013),.3,coat=.6),16)
LED=mat('led',(1,1,1),.5,emit=5.,ecol=(1.,.72,.42)); strip('led',2.42,2.52,-.05,LED,th=.04)
SHOT='gap'; SHOE=Vector((-1.12 if SHOT in('gap','mid','cut') else -1.02,.62,0)); BRUSH=[]
def touch(y,z,x):     # how far the shoe's side pushes a bristle tip
    u=(y-SHOE.y)/2.95; 
    return max(0,(SHOE.x+halfw(u))-x) if 0<u<1 and z<.95 else 0
def halfw(s): return float(np.interp(s,[0,.015,.04,.08,.14,.3,.5,.72,.82,.90,.95,.985,1],[.06,.17,.26,.34,.40,.42,.43,.54,.52,.44,.34,.20,.06]))
def brush():
    BRUSH.append(strip('carrier',.64,.90,-.15,mat('rail2',(.50,.51,.53),.33,1.),th=.15)); v=[];f=[]
    for row,(h,L) in enumerate(((.72,.24),(.76,.26),(.80,.24))):
        s=-15.
        while s<34:
            s+=.020+rnd.random()*.008; y0,z0=dr(s,h)[1:]; tip=(-.15-L-rnd.random()*.015,y0+rnd.uniform(-.03,.03),z0-.06+rnd.uniform(-.03,.02)); t=touch(tip[1],tip[2],tip[0])
            if t>0: tip=(tip[0]+t,tip[1]+.45*min(1,t*3)*L,tip[2]+.10)
            mid=((-.15+tip[0])/2-.04,(y0*.6+tip[1]*.4),(z0*.6+tip[2]*.4)+.02); n=len(v); P=[((-.15,y0,z0),.013),(mid,.011),(tip,.006)]
            for (x,y,z),r in P: v+=[(x,y+r,z),(x,y-r*.5,z+r*.87),(x,y-r*.5,z-r*.87)]
            for a in(0,3): f+=[(n+a+i,n+a+(i+1)%3,n+a+3+(i+1)%3,n+a+3+i) for i in range(3)]
    BRUSH.append(mesh('bristles',v,f,[BR],sharp=60))
PRE=set(S.collection.objects)
# ---------- the shoe ----------
def shoe():
    g=empty('shoe'); SS=np.concatenate([np.linspace(0,.12,13)[:-1],np.linspace(.12,.86,25)[:-1],np.linspace(.86,1,13)]); L=2.95
    top=lambda s: float(np.interp(s,[0,.05,.2,.38,.5,.62,.76,.9,1],[1.15,1.30,1.28,1.28,1.12,.86,.62,.50,.30])); add=lambda o:setattr(o,'parent',g) or o
    out=[(halfw(s)+.05,s*L) for s in SS]; P=out+[(-x,y) for x,y in out[::-1]]; n=len(P)
    for nm,z0,z1,gr,m in(('sole',.03,.30,.03,RUB),('outsole',0,.05,.02,mat('gum',(.20,.09,.035),.7))):
        v=[(x*(1+gr),(y-L/2)*(1+gr*.6)+L/2,z) for z in(z0,z1) for x,y in P]; o=add(mesh(nm,v,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],[m])); bev(o,.03,3,40)
    tube('line',[(x*1.045,(y-L/2)*1.02+L/2,.235) for x,y in P],.012,mat('piping',(.42,.04,.03),.6),6,True).parent=g
    M=33; v=[];f=[]
    for s in SS:
        a,h=halfw(s),top(s)-.26
        for j in range(M):
            q=math.pi*j/(M-1); c,sn=math.cos(q),math.sin(q); e=.72 if s>.7 else .6+.12*s/.7; v.append((a*math.copysign(abs(c)**e,c)*(1-.22*sn*(s<.55)),s*L,.26+h*abs(sn)**.75))
    f=[(i*M+j,i*M+j+1,(i+1)*M+j+1,(i+1)*M+j) for i in range(len(SS)-1) for j in range(M-1)]; f.append(tuple(range(M))); add(mesh('upper',v,f,[CLOTH],sharp=80)); q0=Vector((0,.0,0)); add(tube('heelstrip',[(0,-.02,z) for z in np.linspace(.28,.98,8)],.09,RUB,8))
    i0=34; v2=[(x*1.03,y+.01,.26+(z-.26)*1.05) for x,y,z in v[i0*M:]]; add(mesh('toecap',v2,[(i*M+j,i*M+j+1,(i+1)*M+j+1,(i+1)*M+j) for i in range(len(SS)-1-i0) for j in range(M-1)],[RUB],sharp=80))
    def on(s,q): a,h=halfw(s),top(s)-.26; c,sn=math.cos(q),math.sin(q); e=.66; return Vector((a*math.copysign(abs(c)**e,c)*(1-.22*sn*(s<.55))*1.02,s*L,.26+h*abs(sn)**.75+.035))
    EY=mat('eyelet',(.6,.6,.62),.25,1.)
    for i in range(6):
        s=.43+.062*i; q0,q1=1.05,2.09; add(tube('lace%d'%i,[on(s,q0+(q1-q0)*u/10)+Vector((0,.02,.02*math.sin(math.pi*u/10))) for u in range(11)],.042,LACE,8))
        if i<5: add(tube('lx%d'%i,[on(s+.062*u/10,q0+(q1-q0)*u/10)+Vector((0,.02,.03)) for u in range(11)],.036,LACE,8))
        for q in(q0,q1): e=add(lathe('ey',[(.03,0),(.065,0),(.065,.02),(.03,.02)],m=EY,seg=16)); e.location=on(s,q)
    g.location=SHOE; return g,on
SH,on=shoe()
K=on(.42,math.pi/2)+SHOE
def loops():
    for sx in(-1,1): tube('bow',[K+Vector((sx*(.05+.27*math.sin(math.pi*u/16)),.10+.10*math.sin(2*math.pi*u/16),.10-.26*math.sin(math.pi*u/16)**2+.05*sx*math.sin(2*math.pi*u/16))) for u in range(17)],.040,LACE,8)
    tube('knot',[K+Vector((.09*math.cos(a),.05*math.sin(a),.09)) for a in np.linspace(0,6,12)],.05,LACE,8)
loops()
def dangle(to_gap):    # the loose end: either straight for the gap, or resting on the bristles
    p=([K+Vector((.05,.02,.08)),K+Vector((.40,-.08,-.10)),Vector((-.58,1.75,.75)),Vector((-.45,2.05,.20)),Vector((-.28,2.35,.06)),Vector((-.10,2.62,.06)),Vector((-.05,2.72,-.12)),Vector((-.05,2.74,-.7))] if SHOT in('gap','mid','cut') else [K+Vector((.05,.02,.08)),K+Vector((.38,-.08,-.10)),Vector((-.48,1.50,.62)),Vector((-.40,1.00,.12)),Vector((-.26,.55,.05)),Vector((-.10,.22,.05)),Vector((-.05,.0,-.10)),Vector((-.05,-.04,-.75))]) if to_gap else [K+Vector((.05,.02,.08)),K+Vector((.40,.06,-.14)),Vector((-.56,1.95,1.10)),Vector((-.46,2.15,1.85)),Vector((-.33,2.45,2.24)),Vector((-.27,2.85,2.42)),Vector((-.30,3.20,2.60))]
    f=spline(np.linspace(0,1,len(p)),[list(q) for q in p]); tube('loose',[f(u/40) for u in range(41)],.040,LACE,8); e=f(1)
    if not to_gap: tube('aglet',[f(.97),f(1.)],.044,mat('tip',(.9,.9,.9),.2,coat=1.),8)
# ---------- jeans: a turned-up cuff, folds piling up above it, a seam down the outside ----------
def denim(name,a,b):
    m=mat(name,a,.9,sheen=.35); k=N(m); tc=k.n('ShaderNodeTexCoord').outputs['Object']
    big=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':1.3,'Detail':4.}).outputs[0]; fine=k.n('ShaderNodeTexNoise',{'Vector':k.n('ShaderNodeMapping',{'Vector':tc,'Scale':(60.,60.,7.)}).outputs[0],'Scale':1.,'Detail':2.}).outputs[0]
    tw=k.n('ShaderNodeTexWave',{'Vector':k.n('ShaderNodeMapping',{'Vector':tc,'Rotation':(0.,.55,0.)}).outputs[0],'Scale':9.,'Distortion':.4,'Detail':1.},bands_direction='Z').outputs[1]
    f=k.math('ADD',k.math('MULTIPLY',big,.75),k.math('MULTIPLY',fine,.30)); k.l(k.ramp(f,[(.34,a),(.70,b)]),k.b.inputs['Base Color']); k.bump(k.math('ADD',k.math('MULTIPLY',tw,.6),fine),.35,.018); return m
JEAN=denim('jean',(.020,.040,.095),(.075,.125,.215)); CUFF=denim('cuff',(.16,.215,.29),(.30,.37,.45))
def leg(cx,cy,ph,outer):
    "cx, cy = the ankle's centre; ph shifts the folds so no two legs match; outer = the side (in x) the seam runs down"
    Z0,C,H=1.00,.56,9.5; M=144; CR=lambda x: 1-2*abs(math.sin(x))**.7
    F=lambda z,q: (.085*CR(3.3*z+.9*math.sin(q+ph)+ph)*math.exp(-max(0,z-Z0-C)*.55)*(.55+.45*math.sin(q+ph+.8)) + .075*CR(1.35*z+1.3*math.cos(q-ph)+2*ph)*(.5+.5*math.sin(q*2+ph))*min(1,max(0,z-Z0-C)) + .03*math.sin(2*q+1.1*z+ph))
    def P(z,q,g=0): 
        u=(z-Z0)/H; r=.70+.24*u+F(max(z,Z0+C),q)*(1 if z>Z0+C else .35)+g; return (cx+r*.90*math.cos(q),cy+r*1.08*math.sin(q)-.55*u*u*3+.12*math.sin(math.pi*min(1,u*1.6)),z+.07*math.sin(q)*(1-min(1,u*3)))
    zs=np.concatenate([np.linspace(Z0+C-.12,Z0+3.2,90),np.linspace(Z0+3.2,Z0+H,60)[1:]]); v=[P(z,2*math.pi*j/M) for z in zs for j in range(M)]
    mesh('leg',v,[(i*M+j,i*M+(j+1)%M,(i+1)*M+(j+1)%M,(i+1)*M+j) for i in range(len(zs)-1) for j in range(M)],[JEAN],sharp=80)
    prof=[(0,.0),(0,.075),(.05,.105),(.28,.115),(.50,.105),(C,.075),(C+.02,.0)]; v=[P(Z0+z,2*math.pi*j/M,g+.012*math.sin(5*2*math.pi*j/M+ph)) for z,g in prof for j in range(M)]+[P(Z0+.02,2*math.pi*j/M,-.05) for j in range(M)]
    n=len(prof)+1; o=mesh('cuff',v,[(i*M+j,i*M+(j+1)%M,(i+1)*M+(j+1)%M,(i+1)*M+j) for i in range(n-2) for j in range(M)]+[((n-1)*M+j,(n-1)*M+(j+1)%M,(j+1)%M,j) for j in range(M)],[CUFF],sharp=50)
    qs=0 if outer>0 else math.pi
    tube('seam',[P(z,qs,.012) for z in zs],.030,JEAN,8)
    for dq in(-.075,.075):
        for z in np.arange(Z0+C+.05,Z0+H,.105): tube('st',[P(z,qs+dq,.010),P(z+.066,qs+dq,.010)],.0085,STI,4)
    for z0 in(.10,.46):
        for j in range(0,M,3): tube('sc',[P(Z0+z0,2*math.pi*(j+u)/M,.122) for u in(0,.9,1.8)],.0085,STI,4)
leg(SHOE.x,SHOE.y+.66,.4,1)
FA=set(S.collection.objects); OTHER=[o for o in S.collection.objects if o.name.split('.')[0] in('knot','bow')]
def second(dx,dy,rot):     # the other foot: the same shoe, turned out a little
    g=empty('shoe2'); g.location=SHOE+Vector((dx,dy,0)); g.rotation_euler=(0,0,math.radians(rot))
    for o in list(SH.children): c=link(o.copy()); c.parent=g
    for o in OTHER: c=link(o.copy()); c.parent=g; c.location=o.location-SHOE
    leg(SHOE.x+dx-.02,SHOE.y+dy+.66,2.3,-1)
second(-2.15,-.42,7); FB=set(S.collection.objects)
# ---------- place and light ----------
wn=S.world.node_tree.nodes['Background']; wn.inputs[0].default_value=(.05,.07,.10,1); wn.inputs[1].default_value=.35
far=empty('far')
for i in range(10):      # ceiling light strips climbing away, and shop fronts out of focus
    e=mat('strip%d'%i,(1,1,1),.5,emit=7.,ecol=((1.,.80,.58),(.60,.85,1.))[i%4==3]); b=rbox('lamp%d'%i,9,.5,.2,.1,e,0,4); b.location=(-6,14+i*9,24+i*4.7)
for i in range(16):
    e=mat('shop%d'%i,(1,1,1),.5,emit=rnd.uniform(.8,3),ecol=rnd.choice(((1.,.45,.22),(.20,.75,.72),(1.,.75,.45),(.9,.9,1.)))); w=rnd.uniform(2,7); b=rbox('shop%d'%i,w,.3,rnd.uniform(2,6),.1,e,0,4); b.location=(rnd.uniform(-34,30),62+rnd.uniform(-6,6),rnd.uniform(6,46))
area('key',(-9,-6,13),(-1,1,.5),5,2100,(1.,.86,.68)); area('rim',(-3,16,14),(-1,1,.8),4,1500,(.55,.80,1.)); area('skirt',(-7,5,7),(0,3,2),6,1100,(.75,.9,1.)); area('gapl',(-.05,2.,-1.2),(-.05,2.,1),.06,26,(1.,.42,.10),sy=7); area('fill',(-12,-14,5),(-1,0,0),8,480,(.8,.9,1.))
CAM=camera(50); cd=CAM.data; cd.dof.use_dof=True
def view(p,t,lens,foc,fs): aim(CAM,p,t); cd.lens=lens; cd.dof.focus_distance=(Vector(foc)-Vector(p)).length; cd.dof.aperture_fstop=fs
import json
# ---------- the film ----------
from mathutils import Matrix, Euler
FPS_=24; V=[.25,3.24,5.1,9.15,11.75,17.6,21.7]; END=26.0
CUT=V[5]+1.35; CUTS=[0,V[2]-.15,V[4]-.2,V[5]-.15,CUT,END]      # along the brush; into the gap; the touch; the bow; the ride
ease=lambda x,a=0.,b=1.: smooth(x,a,b)
_t=np.arange(-1,40,.01); _v=np.array([1.15+2.5*sum(ease(x,a-.5,a+.3)*(1-ease(x,a+1.7,a+2.6)) for a in(V[2]-.1,V[4]+.1)) for x in _t]); _v=_v*np.array([(1-.6*(1-ease(x,3.4,4.6)))*(1-.8*ease(x,V[4]+2.1,V[4]+2.7)*(1-ease(x,V[4]+4.6,V[4]+5.4))) for x in _t]); _w=np.cumsum(_v)*.01; _w-=np.interp(0,_t,_w)
WALL=lambda t: float(np.interp(t,_t,_w))      # how far the wall has slid past; quicker while a brush leaves or arrives
F1,F2,WORLD,FARW=[empty(n) for n in('F1','F2','WORLD','FARW')]
for o in FA-PRE:
    if o.parent is None: o.parent=F1
for o in FB-FA:
    if o.parent is None: o.parent=F2
for o in list(S.collection.objects):
    n=o.name.split('.')[0]
    if n in('skirt','deck','glass','rail','led'): o.parent=WORLD
    elif n.startswith(('lamp','shop')): o.parent=FARW
area('edge',(-1.6,5.5,9.6),(-.6,2.2,.8),1.2,520,(.86,.94,1.))
ds=Vector((0,math.cos(SL),math.sin(SL)))
# ---------- the brush: two lengths with a bare stretch of wall between them ----------
U1=7.6+WALL(V[2]-.3); U2=7.6+WALL(V[4]-.55)
RAIL=mat('rail2',(.50,.51,.53),.33,1.); PARTS=((-16.,U1),(U2,WALL(END)+34))
for a,b in PARTS: strip('carrier',.64,.90,-.15,RAIL,a=a,b=b,th=.15).parent=WORLD
rg=np.random.default_rng(3); rows=[]
for h,L in((.72,.24),(.76,.26),(.80,.24)):
    for a,b in PARTS:
        s=np.arange(a,b,.024)+0.; n=len(s); s=s+rg.uniform(0,.008,n); y0=s*math.cos(SL); z0=s*math.sin(SL)+h
        rows.append(np.stack([y0,z0,-.15-L-rg.random(n)*.015,y0+rg.uniform(-.03,.03,n),z0-.06+rg.uniform(-.03,.02,n),np.full(n,L)],1))
B=np.concatenate(rows); NB=len(B)
def bristles(W,fx,fy,M=None):
    "vertices for the wall's own frame; the shoe (in the rider's frame) pushes the tips aside"
    y0,z0,tx,ty,tz,L=B.T; yr,zr=ty-W*math.cos(SL),tz-W*math.sin(SL); xs=tx
    if M is not None:      # the foot is tilted: measure the push in the shoe's own frame
        I=np.array(M.inverted()); q=I[:3,:3]@np.stack([tx,yr,zr])+I[:3,3:4]; tx,yr,zr=q; fx=fy=0
    u=(yr-(SHOE.y+fy))/2.95
    hw=np.interp(u,[0,.015,.04,.08,.14,.3,.5,.72,.82,.90,.95,.985,1],[.06,.17,.26,.34,.40,.42,.43,.54,.52,.44,.34,.20,.06]); push=np.where((u>0)&(u<1)&(zr<1.0)&(zr>-.1),np.clip(SHOE.x+fx+hw+.03-tx,0,.24),0)
    w=(yr-(SHOE.y+fy+.70))/.86; push=np.maximum(push,np.where((abs(w)<1)&(zr>.95)&(zr<6),np.clip(SHOE.x+fx+.78*np.sqrt(np.clip(1-w*w,0,1))+.03-tx,0,.24),0))     # the trouser leg pushes too
    tx=xs+push; ty=ty-np.minimum(1,push*3)*.5*L; tz=tz+push*.45; mx,my,mz=(-.15+tx)/2-.04-push*.1,y0*.6+ty*.4,z0*.6+tz*.4+.02
    out=[]
    for x,y,z,r in((np.full(NB,-.15),y0,z0,.013),(mx,my,mz,.011),(tx,ty,tz,.006)): out+=[np.stack([x,y+r,z],1),np.stack([x,y-r*.5,z+r*.87],1),np.stack([x,y-r*.5,z-r*.87],1)]
    return np.stack(out,1).reshape(-1,3).astype(np.float32)
v0=bristles(0,-9,0); k=np.arange(NB)[:,None]*9; quads=np.concatenate([np.concatenate([k+a+i,k+a+(i+1)%3,k+a+3+(i+1)%3,k+a+3+i],1) for a in(0,3) for i in range(3)])
me=bpy.data.meshes.new('bristles'); me.vertices.add(len(v0)); me.vertices.foreach_set('co',v0.ravel()); me.loops.add(quads.size); me.loops.foreach_set('vertex_index',quads.ravel().astype(np.int32)); me.polygons.add(len(quads)); me.polygons.foreach_set('loop_start',np.arange(0,quads.size,4,dtype=np.int32)); me.update(calc_edges=True); me.materials.append(BR)
BR.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.062,.065,.072,1); BRO=link(bpy.data.objects.new('bristles',me)); BRO.parent=WORLD
area('tips',(-3.4,1.2,7.2),(-.35,1.9,1.6),.7,330,(.90,.96,1.)).parent=None
# ---------- joints and screws on the wall, so the eye sees it slide past ----------
SEAM=mat('seamline',(.02,.02,.022),.6); SCR=mat('screw',(.75,.76,.78),.22,1.)
for i in range(-5,40):
    a=i*2.6+.9; o=mesh('joint',[dr(a,-6,-.004),dr(a+.045,-6,-.004),dr(a+.045,2.6,-.004),dr(a,2.6,-.004)],[(3,2,1,0)],[SEAM],smooth=False); o.parent=WORLD
    for da in(-.28,.32):
        for h in(1.45,.28):
            o=lathe('screw',[(0,.03),(.05,.03),(.075,.012),(.085,0)],m=SCR,seg=20); o.rotation_euler=(0,-math.pi/2,0); o.location=dr(a+da,h,-.002); o.parent=WORLD
            o=mesh('slot',[dr(a+da-.055,h-.010,-.036),dr(a+da+.055,h-.010,-.036),dr(a+da+.055,h+.010,-.036),dr(a+da-.055,h+.010,-.036)],[(3,2,1,0)],[SEAM],smooth=False); o.parent=WORLD
# ---------- the loose lace ----------
P=lambda *q:[np.array(x,float) for x in q]; k0,k1=np.array(K+Vector((.05,.02,.08))),np.array(K+Vector((.40,-.08,-.10)))
OUT =P(k0,k1,(-.62,1.72,.75),(-.70,2.02,.16),(-.62,2.40,.05),(-.70,2.75,.05),(-.64,3.05,.05),(-.70,3.35,.05))
EDGE=P(k0,k1,(-.60,1.72,.75),(-.52,2.00,.20),(-.44,2.35,.05),(-.34,2.60,.05),(-.22,2.80,.05),(-.13,2.98,.04))
IN  =P(k0,k1,(-.58,1.75,.75),(-.45,2.05,.20),(-.28,2.35,.06),(-.10,2.60,.06),(-.05,2.70,-.12),(-.05,2.72,-.7))
TAUT=P(k0,k1,(-.56,1.74,.72),(-.42,1.86,.48),(-.28,1.98,.26),(-.11,2.10,.07),(-.05,2.14,-.12),(-.05,2.15,-.7))
WGT=np.array([1,1,1,.8,.5,.2,0,0.])
def lace(t,fx,fy,fz):
    a=ease(t,V[2]+1.3,V[2]+3.3); b=ease(t,V[3]-.35,V[3]+.75); c=ease(t,V[3]+.65,V[3]+1.45); d=ease(t,V[3]+1.75,V[3]+2.15)
    p=[(o*(1-a)+e*a) for o,e in zip(OUT,EDGE)]; p=[x*(1-b)+i*b for x,i in zip(p,IN)]; p=[x*(1-c)+i*c for x,i in zip(p,TAUT)]; p=[x*(1-d)+i*d for x,i in zip(p,OUT)]
    w=WGT if d<.01 else np.ones(8); hop=np.array([0,0,0,.2,.35,.5,.6,.6])*math.sin(math.pi*d); p=[q+np.array([fx,fy,fz])*g+np.array([-.2*h,0,h]) for q,g,h in zip(p,w,hop)]
    if c<.01: p[-1]=p[-1]+np.array([0,.03*math.sin(t*5)*(1-b),0])
    f=spline(np.linspace(0,1,8),[list(q) for q in p]); r=.93*ease(t,V[5]+.05,V[5]+.6); return [f(u/48*(1-r)) for u in range(49)]
LC=tube('loose',[(0,0,i*.1) for i in range(49)],.040,LACE,8)
# ---------- the bow that ends the trouble ----------
def bow(par,extra):
    q=on(.55,math.pi/2)+SHOE+Vector((*extra,.05)); e=empty('bow_at',par); e.location=q
    for sx in(-1,1):
        o=tube('loop',[Vector((sx*(.05+.44*math.sin(math.pi*u/20)**.8*(u/20*.5+.5)),.02+.17*math.sin(2*math.pi*u/20)+.05,.05+.16*math.sin(math.pi*u/20))) for u in range(21)],.045,LACE,8); o.parent=e
        o=tube('tail',[Vector((sx*(.04+.34*u/12),.05+.34*u/12,.06+.10*math.sin(math.pi*u/12)-.34*(u/12)**2)) for u in range(13)],.040,LACE,8); o.parent=e
    o=tube('knot2',[Vector((.075*math.cos(a),.06*math.sin(a)+.03,.07)) for a in np.linspace(0,6,12)],.055,LACE,8); o.parent=e; return e
BOW1=bow(F1,(0,0)); bow(F2,(-2.15,-.42))
# ---------- timing ----------
SH=[((-.80,5.15,5.05),(-.70,4.95,4.75),(-.48,2.2,2.0),(-.46,2.25,1.75),40,(-.5,2.2,1.6),3.),
    ((-1.05,5.7,6.1),(-.72,5.15,4.8),(-.58,2.3,.25),(-.27,2.42,.05),58,(-.1,2.6,0),2.4),
    ((-1.25,-1.9,3.05),(-1.00,-1.42,2.70),(-.36,.70,1.02),(-.33,.74,1.02),50,(-.3,.7,1.0),2.8),
    ((-1.80,6.6,8.2),(-1.75,5.9,6.6),(-1.30,1.9,.65),(-1.60,2.05,.75),52,(-1.2,2.3,.9),2.3)]
def cam(t,n):
    p,p2,g,g2,l,foc,fs=SH[n]; u=ease(t,CUTS[n]-.8,CUTS[n+1]+.5) if n!=1 else ease(t,CUTS[1]+.2,V[3]+.6); view(Vector(p).lerp(Vector(p2),u),Vector(g).lerp(Vector(g2),u),l,foc,fs)
def feet(t):
    if t<CUT:
        if t<CUTS[1]:      # rubbing the shoe on the brush
            w=(t+.2)*2*math.pi/.85; return (.27+.03*math.cos(w),.40*math.sin(w)-.05,.03*abs(math.cos(w))),(0,0,0)
        if t<CUTS[2]: jerk=ease(t,V[3]+1.72,V[3]+2.0); return (-.22*jerk,0,.05*math.sin(math.pi*jerk)),(0,0,0)
        if t<CUTS[3]: k=ease(t,V[4]+1.75,V[4]+2.75); d=ease(t,V[4]+3.95,V[4]+4.65); return (-.22+.54*k-.85*d,0,.14*math.sin(math.pi*d)),(0,0,0)
        return (-.72,0,0),(0,0,0)
    q=t-CUT; a,b=ease(q,1.0,1.7),ease(q,1.6,2.3)      # one small step to the middle
    c=ease(t,V[6]+.75,V[6]+1.35); d=ease(t,V[6]+2.75,V[6]+3.05); r=c*(1-d)      # and one sneaky polish, given up
    return (-.35-1.5*b+2.02*r,.30*math.sin((t-V[6])*2*math.pi/.5)*(c>.98)*(1-d),.45*math.sin(math.pi*b)+.30*math.sin(math.pi*c)+.35*math.sin(math.pi*d)),(-1.5*a,0,.45*math.sin(math.pi*a))
def polish(t):      # the foot is lifted along the slope and its side pressed into the bristles, back and forth
    w=(t+.2)*2*math.pi/.85; p=Vector((SHOE.x,SHOE.y,0)); r=Euler((SL,0,0)).to_matrix().to_4x4()@Euler((0,ROLL,0)).to_matrix().to_4x4()
    return Matrix.Translation(p+Vector((FX+.02*math.cos(w),-.25,FZ))+ds*.42*math.sin(w))@r@Matrix.Translation(-p)
FX,FZ,ROLL=.52,.22,-.10
def trail(t):      # while polishing, the loose lace runs from the knot over the toe cap and drags on the step
    m=polish(t); p=[m@(on(u,q)+SHOE+Vector((0,.02,h))) for u,q,h in((.53,1.62,.03),(.59,1.30,.09),(.68,1.08,.07),(.80,1.20,.05),(.91,1.42,.05))]
    e=m@(Vector((.04,3.04,.30))+SHOE); sw=.09*math.sin((t+.05)*2*math.pi/.85); p+=[e,Vector((e.x-.10+sw,e.y*.5+1.72,e.z*.45)),Vector((-.72+sw*.4,3.42,.05)),Vector((-.98,3.46,.05)),Vector((-1.16,3.20,.05))]
    f=spline(np.linspace(0,1,10),[list(x) for x in p]); return [f(u/48) for u in range(49)]
EXP0=S.view_settings.exposure
OFF=lambda t: 2.9 if t>=CUTS[2] else 0      # the second brush is nearer after the cut, so it slides in on its word
def state(t,n):
    a,b=feet(t); m=polish(t) if t<CUTS[1] else Matrix.Translation(Vector(a)); F1.rotation_mode='XYZ'; F1.location=m.to_translation(); F1.rotation_euler=m.to_euler(); F2.location=b; WORLD.location=-ds*(WALL(t)+OFF(t))+Vector((.07 if n==1 else 0,0,0)); FARW.location=-ds*WALL(t)*.12
    if n<4: cam(t,n)
    else: u=(t-CUT)/(END-CUT); view((-6.6-.3*u,-12.6-1.0*u,6.6+.9*u),(-1.45-.15*u,3.2,1.35+.1*u),46,(-1.6,1.8,.8),2.)
BACK=area('back',(-8.5,-9,9),(-1.5,1.5,1.8),4,1500,(1.,.93,.84))
VOID=mat('void',(0,0,0),1.,spec=0.); GL=bpy.data.objects['gapl']; area('walll',(-5.,3.5,4.),(0,1.5,.6),2.,420,(.92,.96,1.))
for i in range(-3,9): mesh('void',[(-.11,i*D+.12,i*R-.13),(.25,i*D+.12,i*R-.13),(.25,i*D+D,i*R-.13),(-.11,i*D+D,i*R-.13)],[(0,1,2,3)],[VOID],smooth=False)      # the slot beside the step is dark inside
MOV=[F1,F2,WORLD,FARW,CAM]
def frame(f,pct,spp,path):
    t=f/FPS_; n=bisect.bisect_right(CUTS,t+1e-6)-1
    for o in MOV+[cd]: o.animation_data_clear()
    S.view_settings.exposure=EXP0-(.85 if n==0 else 0); S.frame_set(f); a,_=feet(t); me.vertices.foreach_set('co',bristles(WALL(t)+OFF(t),a[0],a[1],polish(t) if t<CUTS[1] else None).ravel()); me.update()
    tie=ease(t,V[5]+.35,V[5]+.8); BOW1.scale=(max(.001,tie*(1+.25*math.sin(math.pi*tie))),)*3 if n<4 else (1,1,1); BACK.hide_render=n in(1,3); GL.hide_render=n not in(0,4); LC.hide_render=n==4 or tie>.5; pts=trail(t) if t<CUTS[1] else lace(t,*a); LC.data.splines[0].points.foreach_set('co',[x for p in pts for x in(*map(float,p),1.)])
    for df in(-1,1):
        g=f+df*.25; state(max(CUTS[n],min(CUTS[n+1]-1e-3,g/FPS_)),n)
        for o in MOV: key(o,g,'location','rotation_quaternion') if o is CAM else key(o,g,'location')
        cd.dof.keyframe_insert('focus_distance',frame=g); cd.keyframe_insert('lens',frame=g)
    S.frame_set(f); S.render.resolution_percentage=pct; S.cycles.samples=spp; S.render.filepath=path; q=time.time(); bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-q,1),flush=True)
if __name__=='__main__':
    bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'; S.render.use_motion_blur=True; S.render.motion_blur_shutter=.3
    a=sys.argv[1:]; base=os.environ.get('BL_OUT','/tmp/w')
    if a[0]=='still': fr=[round(float(x)*FPS_) for x in a[1].split(',')]; pct,spp,o=int(a[2]),int(a[3]),f'{base}/still_esc'; shutil.rmtree(o,ignore_errors=True)
    else: p,m=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); fr=range(int(a[1])+p,int(a[2]),m); pct,spp,o=int(os.environ.get('BL_PCT','100')),int(a[3]),f'{base}/fr_escalator'
    os.makedirs(o,exist_ok=True)
    for f in fr:
        path=f'{o}/f{f:04d}.png'
        if not os.path.exists(path): frame(f,pct,spp,path)
