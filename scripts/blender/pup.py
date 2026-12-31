"The small dog: head, ears, brows and lids that act; sits in a basket or runs and leaps. Built in cm, faces -y. Ears are never posed: they swing after the head."
import math,numpy as np,bpy,sdf
from mathutils import Vector
E,C,U=sdf.ell,sdf.cap,sdf.U
sm=lambda x,a,b: (lambda v:v*v*(3-2*v))(max(0.,min(1.,(x-a)/(b-a))))
def over(x,a,b,k=.12):
    "from 0 to 1 with a small dip before and a small overshoot after"
    v=(x-a)/(b-a)
    if v<=0: return 0.
    w=1-math.exp(-5.2*v)*math.cos(5.6*v); return w if v<3 else 1.
class Pup: pass
def coat(G,o,mats,cnt,ln,seed=0,bare=(),wd=.07,flow=(0,.55,-1.),wet=.88,clump=24,skip=None):
    "a short wet coat: tapering hairs laid along the skin, drawn together into tufts. bare = (centre, radius) places kept clear"
    me=o.data; me.calc_loop_triangles(); V=np.array([v.co for v in me.vertices]); T=np.array([t.vertices for t in me.loop_triangles]); rg=np.random.default_rng(seed); A=V[T[:,0]];B_=V[T[:,1]];C_=V[T[:,2]]; cr=np.cross(B_-A,C_-A); ar=np.linalg.norm(cr,axis=1); pk=rg.choice(len(T),cnt,p=ar/ar.sum()); u=rg.random((cnt,2)); f=u.sum(1)>1; u[f]=1-u[f]
    P=A[pk]+(B_-A)[pk]*u[:,:1]+(C_-A)[pk]*u[:,1:]; N=cr[pk]/ar[pk][:,None]; L=ln*rg.uniform(.6,1.15,cnt)
    for c,r in bare: L*=np.clip((np.linalg.norm(P-np.array(c),axis=1)-r)/(r*.22+.05),0,1)
    if skip: L=np.where(skip(P)>0,L,0)
    k=L>.12*ln; P,N,L=P[k],N[k],L[k]; fl=np.array(flow)+rg.normal(0,.16,(len(P),3)); fl-=(fl*N).sum(1)[:,None]*N; fl/=np.linalg.norm(fl,axis=1)[:,None]+1e-6
    tip=P+(fl*.88+N*.36)*L[:,None]; mid=P+(fl*.40+N*.30)*L[:,None]
    from scipy.spatial import cKDTree
    ci=rg.choice(len(P),max(8,len(P)//clump),replace=False); near=cKDTree(P[ci]).query(P)[1]; w=wet*rg.uniform(.6,1.,len(P))[:,None]; tip=tip*(1-w)+tip[ci][near]*w; mid=mid*(1-w*.45)+mid[ci][near]*w*.45
    s=np.cross(fl,N)*wd/2; X=np.stack([P-s,P+s,mid+s*.8,mid-s*.8,tip],1).reshape(-1,3); n=len(P); h=G.mesh(X.tolist(),[q for i in range(n) for q in((5*i,5*i+1,5*i+2,5*i+3),(5*i+3,5*i+2,5*i+4))],mats[0],o)
    for m in mats[1:]: h.data.materials.append(m)
    mi=np.repeat(near%len(mats),2); h.data.polygons.foreach_set('material_index',mi.astype(np.int32)); return h
def build(G,par,loc):
    P=Pup(); mat,empty,tube,lnk=G.mat,G.empty,G.tube,G.lnk
    FUR=mat('fur',(.62,.41,.21),.62); CRM=mat('crm',(.76,.69,.58),.62); BRN=mat('brn',(.12,.050,.021),.55); F2=mat('f2',(.40,.24,.11),.28,coat=.5); C2=mat('c2',(.55,.48,.38),.30,coat=.5); W_=None; B2=mat('b2',(.070,.029,.013),.42); WH=mat('wh',(.40,.33,.27),.06,coat=1.); LID=mat('lid',(.075,.034,.016),.95); PUP=mat('pupil',(.003,.003,.003),.03,coat=1.); EF=[((-3.55,-6.0,1.35),1.78),((3.55,-6.0,1.35),1.78),((0,-10.7,-.9),1.45),((0,-10.9,-3.7),.35)]; hx=lambda b:[(tuple(np.array(c)),r) for c,r in b]; EYE=mat('eye',(.060,.022,.008),.05,coat=1.); NOS=G.noisebump(mat('nos',(.016,.012,.012),.42,coat=.25),5.5,.35,.035); GL=mat('gl',(1,1,1),.5,em=3.); RB=G.noisebump(mat('rb',(.33,.016,.014),.75),9,.6,.08)
    R=P.root=empty(loc,par); R.scale=(.01,)*3; HP=np.array((0,3.,-6.)); H=P.head=empty(tuple(HP),R)
    def sk(f,lo,hi,m,res=.32,pr=H,off=HP): o=sdf.sculpt('d',f,lo,hi,res,m,pr); o.location=tuple(-np.array(off)); return o
    patch=E((-4.6,-4.6,2.6),(3.4,3.0,3.8)); hd=U(2.4,E((0,.8,6.2),(3.4,3.2,2.4)),E((0,1,1.2),(8.2,7.6,7.6)),E((-3.6,-3.2,-2.6),(3.6,3.8,3.2)),E((3.6,-3.2,-2.6),(3.6,3.8,3.2)),E((0,-6.4,-2.2),(3.3,3.6,2.7)),E((0,2,-7),(5.6,5.6,5)))
    BL=E((.2,-6.5,3.4),(1.45,4.4,6.6)); mzf=U(1.2,E((0,-7.0,-2.4),(3.7,3.9,3.0)),E((0,-3.8,-5.2),(3.6,3.6,3.)))
    coat(G,sk(hd,(-11,-13,-13),(11,12,12),FUR),[FUR,F2],52000,1.15,1,EF,wd=.042,skip=lambda P:np.minimum(BL(P)+.15,np.minimum(patch(P)+.1,mzf(P)-.05))); coat(G,sk(sdf.inter(.3,sdf.off(hd,.10),patch),(-11,-10,-5),(1,4,9),BRN),[BRN,B2],11000,1.0,2,EF,wd=.042,skip=lambda P:np.minimum(BL(P)+.1,mzf(P))); MZ=sk(U(1.2,E((0,-7.0,-2.4),(3.7,3.9,3.0)),E((0,-3.8,-5.2),(3.6,3.6,3.))),(-7,-13,-10),(7,2,9),CRM); coat(G,sk(sdf.inter(.3,sdf.off(hd,.14),BL),(-2.4,-11.5,-4),(2.8,1,11),CRM),[CRM,C2],11000,.95,31,EF,wd=.036); coat(G,MZ,[CRM,C2],26000,.62,3,EF,wd=.034)
    P.eyes=[]; P.gl=[]
    P.ears=[];P.brows=[];P.lids=[]; P.tips=(FUR,hd)
    for s in(-1,1):
        pv=np.array((s*6.4,1.,6.4)); e=empty(tuple(pv-HP),H); P.ears.append((s,e)); EA=sk(U(1.8,E((s*7.2,1.0,5.6),(3.0,3.2,2.2),sdf.rot('y',s*34)),E((s*10.4,.2,1.6),(1.9,3.7,4.2),sdf.rot('y',-s*14)),E((s*11.4,-.4,-3.2),(1.6,3.9,4.4),sdf.rot('y',-s*6))),(-17,-7,-12),(17,8,11),BRN,pr=e,off=pv); coat(G,EA,[BRN,B2],26000,1.35,4+s,wd=.042,flow=(s*.1,.1,-1.))
        ey=np.array((s*3.55,-5.35,1.35))
        for r,dx,m in((1.75,(0,0,0),WH),):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=r,segments=36,ring_count=18); o=bpy.context.object; o.parent=H; o.location=tuple(ey+np.array(dx)-HP); o.data.materials.append(m); [setattr(p,'use_smooth',True) for p in o.data.polygons]; P.gl+=[(o,.20 if r>.3 else .52)]*(r<1)
        g=empty(tuple(ey-HP),H); a_=np.linspace(0,math.radians(68),12); b_=np.linspace(0,2*math.pi,41)[:-1]; o=G.mesh([(1.80*math.sin(a)*math.cos(b),-1.80*math.cos(a),1.80*math.sin(a)*math.sin(b)) for a in a_ for b in b_],[(i*40+j,i*40+(j+1)%40,(i+1)*40+(j+1)%40,(i+1)*40+j) for i in range(11) for j in range(40)],EYE,g); [setattr(p,'use_smooth',True) for p in o.data.polygons]; P.eyes.append(g); a_=np.linspace(0,math.radians(31),8); o=G.mesh([(1.825*math.sin(a)*math.cos(b),-1.825*math.cos(a),1.825*math.sin(a)*math.sin(b)) for a in a_ for b in b_],[(i*40+j,i*40+(j+1)%40,(i+1)*40+(j+1)%40,(i+1)*40+j) for i in range(7) for j in range(40)],PUP,g); [setattr(p,'use_smooth',True) for p in o.data.polygons]
        l=empty(tuple(ey-HP),H); th=np.linspace(0,math.pi*.5,12); ph=np.linspace(0,2*math.pi,33)[:-1]; v=[(1.93*math.sin(a)*math.cos(b),-1.93*math.cos(a),1.93*math.sin(a)*math.sin(b)) for a in th for b in ph]; n=len(ph); f=[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(11) for j in range(n)]; o=G.mesh(v,f,BRN if s<0 else FUR,l); [setattr(p,'use_smooth',True) for p in o.data.polygons]; P.lids.append(l); coat(G,o,[BRN,B2] if s<0 else [FUR,F2],7000,.62,40+s,wd=.042,flow=(s*.25,-.3,-1.),clump=30); th=np.linspace(-1.15,1.15,17); tube([(1.99*math.sin(a),-1.99*math.cos(a)*.93,-.62-.30*math.cos(a*1.3)) for a in th],.13,PUP,l,[.4+.6*math.cos(a) for a in th])
        bc=np.array((s*3.4,-5.7,4.6)); b=empty(tuple(bc-HP),H); o=sk(U(.8,E((s*2.6,-5.85,4.9),(.75,.45,.34)),E((s*3.9,-5.25,4.7),(.95,.55,.34))),(min(s*1,s*6),-8,3.5),(max(s*1,s*6),-3.5,6.5),BRN,.2,pr=b,off=bc); coat(G,o,[BRN,BRN],1500,.55,20+s,wd=.04,flow=(s*.8,0,-.5)); P.brows.append((s,b))
    sk(U(.5,E((0,-10.6,-.9),(1.75,1.1,1.15)),E((0,-10.4,-1.8),(.7,.8,.7))),(-3,-13,-4),(3,-8,1),NOS,.16)
    tube([tuple(np.array(q)-HP) for q in((-1.7,-9.7,-4.3),(-.8,-10.4,-3.7),(0,-10.6,-3.2),(.8,-10.4,-3.7),(1.7,-9.7,-4.3))],.10,NOS,H)
    ring=lambda pr,o=(0,0,0): tube([(5.9*math.cos(a)-o[0],2+5.7*math.sin(a)-o[1],-8.4+.5*math.sin(a)-o[2]) for a in np.linspace(0,2*math.pi,33)],.95,RB,pr)
    ring(H,HP)
    # sitting up: chest and two paws on the rim
    P.sitp=empty((0,0,0),R); Z=(0,0,0); sk(U(2.,E((0,5,-13),(7.0,6.2,9.5)),E((-5.2,1.5,-10.5),(2.6,2.8,4.)),E((5.2,1.5,-10.5),(2.6,2.8,4.))),(-10,-3,-24),(10,13,-2),FUR,pr=P.sitp,off=Z); coat(G,P.sitp.children[-1],[FUR,F2],20000,1.5,7,wd=.05); sk(E((0,.8,-13.5),(4.6,4.2,6.)),(-6,-5,-21),(6,6,-6),CRM,pr=P.sitp,off=Z); coat(G,P.sitp.children[-1],[CRM,C2],11000,1.5,8,wd=.05)
    P.paws=[]
    for s in(-1,1): pv=(s*5.6,1,-9.5); e=empty(pv,P.sitp); sk(U(1.2,C((s*5.8,1,-9.0),(s*5.9,-8.6,-3.1),2.1,1.75),E((s*5.9,-10.9,-2.9),(2.15,2.2,1.55)),E((s*5.9,-12.9,-4.3),(1.95,1.2,1.9))),(-9,-15.5,-13),(9,4,1),CRM,.28,pr=e,off=pv); coat(G,e.children[-1],[CRM,C2],11000,.75,9+s,wd=.036); P.paws.append((s,e))
    # running: a long body, four legs, a tail
    P.runp=empty((0,0,0),R); sk(U(3.,E((0,5,-12),(6.4,6.4,6.4)),C((0,8,-12.5),(0,22,-12.),5.6,5.0)),(-9,-4,-21),(9,30,-3),FUR,pr=P.runp,off=Z); coat(G,P.runp.children[-1],[FUR,F2],34000,1.6,11,wd=.055,clump=44,wet=.95); sk(E((0,2.4,-13.5),(4.4,4.6,5.2)),(-6,-4,-20),(6,8,-7),CRM,pr=P.runp,off=Z); coat(G,P.runp.children[-1],[CRM,C2],14000,1.5,12,wd=.055,clump=44,wet=.95); P.legs=[]
    for s in(-1,1):
        for y in(4,22): pv=(s*3.9,y,-14.); e=empty(pv,P.runp); sk(U(1.,C((s*3.9,y,-14),(s*3.9,y-.6,-23.5),2.3,1.6),E((s*3.9,y-1.6,-24.3),(2.1,2.6,1.5))),(s*3.9-4,y-6,-27),(s*3.9+4,y+4,-10),CRM if y==4 else FUR,.3,pr=e,off=pv); coat(G,e.children[-1],[CRM,C2] if y==4 else [FUR,F2],7000,.8,13+y+s,wd=.04,clump=40,wet=.95); P.legs.append((s,y,e))
    pv=(0,26,-10); P.tail=empty(pv,P.runp); sk(U(1.2,C((0,26,-10),(0,32,-5),1.5,1.2),C((0,32,-5),(0,34,2),1.2,.6)),(-3,23,-13),(3,37,5),BRN,.3,pr=P.tail,off=pv); coat(G,P.tail.children[-1],[BRN,B2],3000,1.5,17,flow=(0,.5,.6))
    P.RB=RB; P.all=set(R.children_recursive); P.y=0
    def ears(fn,t,extra=(0,0)):
        "a spring that hangs from the head: yaw and nod throw it out, it falls back late"
        h=1/240; a=va=b=vb=0.; T=max(0,t-1.2); q=fn(T); q1=fn(T-h); out=[]
        while T<t:
            q2=fn(T); ay=(q2[0]-2*q[0]+q1[0])/h/h; ax=(q2[1]-2*q[1]+q1[1])/h/h; sw=(q2[0]-q[0])/h; q1,q=q,q2; va+=(-190*a-11*va-.10*ay)*h; a+=va*h; vb+=(-190*b-11*vb-.12*ax+.0008*sw*abs(sw)*0)*h; b+=vb*h; T+=h
        v=abs((fn(t)[0]-fn(t-h)[0])/h)
        for s,e in P.ears: e.rotation_euler=(math.radians(max(-70,min(70,b+extra[0]))),math.radians(max(-95,min(95,-s*(min(34,v*.06)+extra[1])-a*.6))),0)
    def face(blink,brow,worry):
        for o,k in P.gl: o.scale=(1e-3,)*3 if blink>k else (1,)*3
        for l in P.lids: l.rotation_euler=(math.radians(-129+129*blink),0,0)
        for s,b in P.brows: b.location.z=4.6-HP[2]+brow; b.rotation_euler=(0,math.radians(s*(6+16*worry)),0)
    def act_look(t):
        "yaw (+ = its left), nod (+ = down), tilt, sink, blink, brow, worry"
        fl=sm(t,.64,.73)*(1-sm(t,.95,1.35)); hes=9*math.exp(-((t-2.62)/.16)**2)          # it starts to turn away from the car, stops, looks once more
        y=-46*over(t,1.20,1.46)+92*over(t,2.0,2.3)-46*over(t,2.95,3.25)-hes; nod=-5+13*fl-13*over(t,2.97,3.3)+4*over(t,1.22,1.5)+4*(math.exp(-((t-2.08)/.12)**2)+math.exp(-((t-3.03)/.12)**2)); tl=3-3*over(t,1.2,1.5)+15*over(t,3.72,3.98)
        bl=max(fl,*(math.exp(-((t-a)/.05)**2) for a in(1.26,2.08,3.02,4.2))); return y+.35*math.sin(t*58)*(.4+.6*math.sin(t*2.3)**2),nod,tl,5*fl,min(1,bl),.9*over(t,3.3,3.6)-1.2*fl,.35+.65*over(t,3.3,3.6)
    def gaze(t):
        "the eyes are there 0.18 s before the head"
        q=t+.20; want=-46*over(q,1.20,1.36)+92*over(q,2.0,2.16)-46*over(q,2.95,3.10); have=act_look(t)[0]; return max(-30,min(30,want-have)),-8*over(q,2.97,3.1)-9
    P.act_look=act_look
    def pose(s):
        for a,h in((P.sitp,not s),(P.runp,s)):
            for o in a.children_recursive: o.hide_render=h
    def stand(t,pos,yaw=0,hy=0,nod=0,tilt=0,lift=0,legs=0,blink=0,crouch=0,pit=0,roll=0,air=0):
        "on its feet anywhere in the world. yaw 0 = facing you; lift = ears standing up by themselves"
        pose(False); R.parent=None; R.location=(pos[0],pos[1],pos[2]+.265-.05*crouch+.002*math.sin(t*3.6)); R.rotation_euler=(math.radians(pit),math.radians(roll),math.radians(yaw)); H.rotation_euler=(math.radians(nod-6-pit*.7),math.radians(tilt),math.radians(hy))
        face(max(blink,math.exp(-((t%2.6-1.7)/.05)**2)),.9*lift,.55); [setattr(e,'rotation_euler',(math.radians(-9),0,0)) for e in P.eyes]
        for s,e in P.ears: e.rotation_euler=(math.radians(-22*air),math.radians(-s*(66*air+58*lift+3*lift*math.sin(t*61))),0)
        for s,yy,e in P.legs: e.rotation_euler=(math.radians((-1 if yy<10 else 1)*legs),0,0)
        P.tail.rotation_euler=(0,0,math.radians(22*math.sin(t*13)))
    P.stand=stand
    def sit(t,act):
        pose(True); R.parent=par
        y,n,tl,sink,bl,br,wo=act(t); R.location=(loc[0],loc[1],loc[2]-.010*sink+.002*math.sin(t*3.6)); R.rotation_euler=(math.radians(-8),0,math.radians(y*.16)); H.rotation_euler=(math.radians(n-4),math.radians(tl),math.radians(y)); face(bl,br,wo); gy,gx=gaze(t); [setattr(e,'rotation_euler',(math.radians(gx),0,math.radians(gy))) for e in P.eyes]; ears(lambda q:act(q)[:2],t)
        for s,e in P.paws: e.location.z=-9.5+sink*.75; e.rotation_euler=(math.radians(-10*sink/4.5),0,math.radians(-y*.16))
    P.sit=sit
    # out in the rain -> across the road -> through the door
    T0,T1,T2=1.12,2.92,3.54; SL=T0+1.02
    def path(t):
        if t<T0: return 5.3-.42*(sm(t,.34,.52)-sm(t,.60,.84)),.03*math.sin(math.pi*max(0,min(1,(t-.34)/.2)))
        if t<T1: u=(t-T0)/(T1-T0); g=math.exp(-((t-SL)/.12)**2); return 5.3-(u**1.10)*3.6,abs(math.sin((t-T0)/.30*math.pi))*(.075+.04*u)*(1-g)-.03-.035*g
        u=(t-T1)/(T2-T1); return 1.7-2.10*min(1.,u),(4*.36*min(1,u)*(1-min(1,u)*.665))
    def side(t): u=max(0,min(1,(t-T0)/(T1-T0))); return -.24*math.sin(math.pi*u)*(1-.25*u)
    def run(t,inn):
        pose(False)
        R.parent=inn; y,z=path(t); P.y=y; ph=(t-T0)/.30*math.pi; x_=side(t); dx,dy=side(t+.04)-side(t-.04),path(t+.04)[0]-path(t-.04)[0]; hd_=math.degrees(math.atan2(dx,max(.02,-dy)))*sm(t,T0,T0+.12)*(1-sm(t,T1-.1,T1+.15)); sg=math.exp(-((t-SL)/.13)**2)+.35*math.exp(-((t-SL-.24)/.10)**2); P.x=x_; z-=.035*(t<T1)*(1-sm(t,T1-.1,T1)); air=sm(t,T1,T1+.18)*(1-sm(t,T2-.02,T2+.1)); go=sm(t,T0,T0+.15); land=t>T2; k=math.exp(-7*max(0,t-T2))*math.sin(max(0,t-T2)*16)
        sl=sm(t,T2,T2+.22) if land else 0; R.location=(x_+.05*sg+.085*sl*(1-.5*sm(t,T2+.35,T2+.7)),y-.10*sl,.265+z+(-.075*sl*(1-sm(t,T2+.35,T2+.7))-.03*k if land else 0)); pit=(15*math.cos(ph*2)+4)*go*(1-air)-24*air*(1-sm(t,T1+.3,T2))+14*air*sm(t,T1+.3,T2); R.rotation_euler=(math.radians(pit+9*sg+13*sl*(1-sm(t,T2+.35,T2+.7))),math.radians(24*sg-19*sl*(1-sm(t,T2+.38,T2+.75))),math.radians(hd_+26*sg+4*math.sin(t*7)*go*(1-air)-16*sl*(1-sm(t,T2+.4,T2+.8))))
        up=1-sm(t,.10,.30)+.8*(sm(t,.62,.74)-sm(t,.92,1.08)); shake=sm(t,4.35,4.5)*(1-sm(t,5.05,5.3)); H.rotation_euler=(math.radians(-pit*.75+(14*up)-6),math.radians(3*math.sin(t*5)+34*shake*math.sin(t*46)),math.radians(26*up-hd_*.75-14*sg+24*shake*math.sin(t*46+.8)))
        face(max(up*.25,math.exp(-((t-3.94)/.09)**2),shake),1.4*air+.6*(1-up),.6-.5*air)
        fl=(-30*math.sin(ph*2-1.)+22)*go*(1-air)*(t<T1)+68*air+(-30*k if land else 0); ears(lambda q:(0,0),t,(-20*air,fl+60*shake*math.sin(t*46+1.6)))
        for s,yy,e in P.legs:
            fr=yy<10; e.rotation_euler=(math.radians(((-66 if fr else 66)*math.sin(ph*2+(0 if fr else .5)+.25*s)-(40*sg if fr else -75*sg))*go*(1-air)*(t<T1)+(-88 if fr else 66)*air+((-62 if s>0 else 28) if fr else 20)*sl*(1-sm(t,T2+.4,T2+.75))),0,math.radians(s*(8*air)))
        P.tail.rotation_euler=(math.radians(20*air),0,math.radians(18*math.sin(t*22)))
    P.run=run; return P
