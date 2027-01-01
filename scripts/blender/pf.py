"""Charger won't click in? The port is full of pocket fluff.  python3 pf.py still <t,..> <pct> [spp] | anim <a> <b> <spp> <part> <parts>"""
import sys,os,time,shutil; ARGV=sys.argv; sys.argv=[ARGV[0]]; HERE_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE_,'techlook'))
_src=open(os.path.join(HERE_,'ey.py')).read().split('SHOTS=(0,2.4')[0]; _av=ARGV; exec(compile(_src,'ey.py','exec')); ARGV=_av                    # lamp, camera and small helpers of the tired eyes film
DUR=27.; N_=round(DUR*FPS); SHOTS=(0,3.1,7.2,13.2,18.6,22.8,27.); [bpy.data.objects.remove(o) for o in list(names()) if o.name.startswith('sw_')]
def bx(w_,d,h,r,m,loc=(0,0,0),b=.02,p=None): o=lib.rbox('b',w_,d,h,r,m,b); o.location=loc; o.parent=p; return o
DEN=woven('den',(.050,.100,.240),(.012,.028,.080),9.); mesh('gr',[(-90,-90,0),(90,-90,0),(90,90,0),(-90,90,0)],[(0,1,2,3)],[DEN])
ALU=mat('alu',(.80,.77,.70),.34,1.); GLS=mat('gls',(.006,.007,.009),.12,coat=1.); ORK=mat('ork',(1.,.17,.012),.42,coat=.4,emit=.06,ecol=(1.,.15,.01)); STL=mat('stl',(.72,.73,.75),.22,1.); GOLD=mat('gold',(.95,.62,.22),.25,1.); LIN=mat('lin',(.10,.10,.11),.35,.8); HOL=mat('hol',(.004,)*3,.9); TNG=mat('tng',(.02,.022,.026),.4)
OUT=rr(0,0,7.,1.36,1.30,24); PRT=rr(0,0,2.05,.74,.74,24); INN=rr(0,0,1.99,.68,.68,24); LEN=28.; CAV=2.9
def up(o,y,p): o.rotation_euler=(math.pi/2,0,0); o.location=(0,y,0); o.parent=p; return o
def low(P): return [(x,y) for x,y in P if y<=1e-6]
def phone(name,cut=False):
    "a phone lying on its back; the middle of its charging port is the origin, the port looks to -y. cut = the upper half sawn away along the port"
    E=empty(name)
    if cut:
        A,B,C=[sorted(low(P),key=lambda q:math.atan2(q[1],q[0])) for P in(OUT,PRT,INN)]; A=[(-7.,0.)]+A+[(7.,0.)] if 0 else A
        ring=lambda a,b: a+b[::-1]; up(plate('hb',ring(A,B),[],0,CAV/2,.03,ALU),CAV/2+.03,E); up(plate('hl',ring(B,C),[],0,CAV/2-.03,0,LIN),CAV/2+.03,E); up(plate('hr',A,[],0,6.,.03,ALU),CAV+6.1,E)
        bx(13.0,9.0,.04,.5,PCB_,(0,CAV+5.2,-.02),.01,E); [bx(w,d,.22,.06,CHP,(x,y,.0),.03,E) for x,y,w,d in((-3.8,5.5,2.4,2.4),(3.6,6.4,3.2,2.),(-.2,7.4,1.6,1.6),(3.2,3.8,1.4,1.))]; bx(4.6,.9,.30,.1,STL,(0,CAV+.55,-.05),.04,E)
    else:
        up(plate('body',OUT,[PRT[::-1]],0,CAV/2,.06,ALU),CAV/2+.06,E); up(plate('rest',OUT,[],0,(LEN-CAV)/2,.06,ALU),CAV+(LEN-CAV)/2+.1,E); up(plate('lin',PRT,[INN[::-1]],0,CAV/2-.05,0,LIN),CAV/2+.06,E); bx(13.6,LEN-.3,.06,1.2,GLS,(0,LEN/2+.2,1.40),.02,E)
        for sx in(-1,1):
            for i in range(5): o=lathe('sp',[(0,.0),(.17,.0),(.17,-.2),(0,-.2)],m=HOL,seg=32); o.rotation_euler=(math.pi/2,0,0); o.location=(sx*(3.0+i*.62),-.008,0); o.parent=E
    bx(2.9,CAV-.7,.26,.08,TNG,(0,.7+(CAV-.7)/2,-.13),.03,E); [bx(.12,1.5,.02,.01,GOLD,(-1.1+i*.2,1.75,.13),0,E) for i in range(12)]; return E
PCB_=nbump(mat('pb_',(.010,.075,.085),.4,coat=.4),60,.05,.002); CHP=mat('ch_',(.02,.021,.025),.4,coat=.3)
def curve(P,n=10):
    "a smooth line through the points"
    P=[np.array(p,float) for p in P]; P=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; o=[]
    for i in range(1,len(P)-2):
        a,b,c,d=P[i-1:i+3]
        for u in np.linspace(0,1,n,endpoint=False): o.append(tuple(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3)))
    return o+[tuple(P[-2])]
def plug(name,way=0):
    "tip at y=0, looking to +y; the metal is 2.6 long"
    E=empty(name); up(plate('ps',rr(0,0,1.88,.58,.56,24),[rr(0,0,1.74,.44,.42,24)[::-1]],0,1.4,.03,STL),-1.43,E); up(plate('pt',rr(0,0,1.74,.44,.42,24),[],0,.9,0,HOL),-1.7,E); up(plate('pg',rr(0,0,2.55,1.05,.8,24),[],0,1.9,.12,ORK),-4.62,E); c=tube('cb',curve([(0,-6.4,0),(.3,-7.6,-.3),(2.2,-9.2,-1.6),(6,-9.6,-3.0),(12,-9.0,-3.9),(20,-8.5,-3.9)] if way else [(0,-6.4,0),(0,-8,-.08),(.25,-10,-.55),(1.,-13,-.95),(2.8,-18,-1.0),(5.4,-26,-1.0)]),.42,ORK,seg=24); c.parent=E; return E
G=np.random.default_rng(5); F1,F2,F3=[mat(n,c,.95,sheen=.8) for n,c in(('f1',(.42,.46,.55)),('f2',(.62,.62,.64)),('f3',(.20,.26,.40)))]; FO=mat('fo',(.95,.22,.05),.9)
def fluff(name,n,s,box=None,L0=1.5,r=.0085):
    "a tuft of fine threads round the origin; s = spread along x, y, z; box = half sizes it may not pass (threads that stick out in front stay free)"
    V=[];F=[];M=[]; k=22
    for m,(q,w) in enumerate(((0,.41),(1,.33),(2,.25),(3,.01))):
        for _ in range(max(1,int(n*w))):
            st=G.normal(0,1,3); st/=np.linalg.norm(st); p=[G.normal(0,1,3)*np.array(s)]; L=G.uniform(.4,1.)*L0
            for a in range(k): st=st+G.normal(0,.42,3); st/=np.linalg.norm(st); p.append(p[-1]+st*L/k)
            p=np.array(p)
            if box is not None: a=p[:,1]>-box[1]; p[a,0]=np.clip(p[a,0],-box[0],box[0]); p[a,2]=np.clip(p[a,2],-box[2],box[2])
            t=np.gradient(p,axis=0); u=np.cross(t,(.3,.5,.8)); u/=np.linalg.norm(u,axis=1)[:,None]+1e-9; v=np.cross(t,u); v/=np.linalg.norm(v,axis=1)[:,None]+1e-9; b=len(V)
            for i in range(k+1): V+=[tuple(p[i]+r*(math.cos(h)*u[i]+math.sin(h)*v[i])) for h in(0,2.094,4.189)]
            for i in range(k): F+=[(b+3*i+j,b+3*i+(j+1)%3,b+3*i+3+(j+1)%3,b+3*i+3+j) for j in range(3)]; M+=[m]*3
    return mesh(name,V,F,[F1,F2,F3,FO],M,sharp=80)
P1=phone('p1'); P2=phone('p2'); PC=phone('pc',True); G1,G2=plug('g1'),plug('g2',1)
T1=fluff('t1',1250,(.95,.30,.28),(1.93,.55,.62)); T1.parent=P1                                              # what sits in the mouth of the port
CR=[fluff('cr',330,(.45,.24,.20),None,1.0) for _ in range(4)]                                                    # single tufts, as they come from a pocket
PET=fluff('pet',1300,(.62,.50,.42),None,1.5)
CLIP=empty('clip'); _c=tube('cl',curve([(-.55,-9.,0),(-.55,-4.2,0),(0,-3.5,0),(.55,-4.2,0),(.55,-10.2,0),(0,-10.9,0),(-1.,-10.2,0),(-1.,-3.6,0),(-.55,-2.4,0),(-.2,-1.2,0),(0,0,0)],12),.13,STL,seg=16); _c.parent=CLIP
EYE=empty('eye'); BLK=mat('bk',(.004,.004,.005),.06,coat=1.); WH=mat('wh',(.9,.9,.88),.3); E_=[]
for sx in(-1,1):
    o=lathe('ey',[(.21*math.cos(a),.21*math.sin(a)) for a in np.linspace(-math.pi/2,math.pi/2,24)],m=BLK,seg=48); o.location=(sx*.36,-1.42,.30); o.parent=EYE; E_.append(o)
BAT,BATE=glow('bat',(1.,.13,.006),1.2); BOX=mat('bxm',(.75,.75,.72),.5,emit=.35,ecol=(.75,.75,.72))
def battery(P):
    "on the screen: an outline and a level"
    E=empty('bt'); E.parent=P; E.location=(0,5.3,1.475); b=plate('bo',rr(0,0,3.0,1.5,.5),[rr(0,0,2.72,1.22,.32)[::-1]],0,.006,0,BOX); b.parent=E; bx(.32,1.1,.012,.14,BOX,(3.35,0,0),0,E); l=bx(1.,.98,.012,.16,BAT,(0,0,0),0,E); return l
L1=battery(P1); BT1=L1.parent; LC=BAT.node_tree.nodes['Principled BSDF'].inputs
def level(k,c): L1.scale.x=max(.3,5.0*k); L1.location.x=-2.5+L1.scale.x/2; LC['Base Color'].default_value=LC['Emission Color'].default_value=(*c,1)
area('front',(-6,-9,11),(0,0,1.5),5,320,(1,.93,.84))
def vis(o,on): o.hide_render=not on; [setattr(c,'hide_render',not on) for c in o.children_recursive]
def back(t,a,b,o=1.15): x=min(1,max(0,(t-a)/(b-a))); return 1+(o+1)*(x-1)**3+o*(x-1)**2
Z0=1.45
def frame(t):
    i=min(sum(t>=x-1e-6 for x in SHOTS)-1,len(SHOTS)-2); tl=t-SHOTS[i]; q=e(tl,-.4,SHOTS[i+1]-SHOTS[i]); on={0:(P1,G1,T1),1:(P1,P2,G1,G2,T1),2:(PC,G1,*CR),3:(P1,T1,PET),4:(P1,T1,CLIP),5:(P1,G1,PET,EYE)}[i]
    for o in(P1,P2,PC,G1,G2,T1,PET,EYE,CLIP,*CR): vis(o,False)
    for o in on: vis(o,True)
    P1.location=(0,0,Z0); P1.rotation_euler=(0,0,0); T1.location=(0,.40,0); T1.scale=(1,1,1); T1.rotation_euler=(0,0,0); G1.rotation_euler=(0,0,0); level(.09,(1.,.13,.006)); EYE.scale=(1,1,1)
    if i==0:                                                      # push, spring back, push again
        ph=(tl+.42)%1.02; k=e(ph,0,.36); b_=e(ph,.42,.62)+.12*math.sin(9*max(0,ph-.55))*math.exp(-7*max(0,ph-.55)); d=k*(1-b_); hit=max(0,min(1,(d-.45)/.55)); G1.location=(.10*(1-d),-2.35+1.95*d,Z0+.10*(1-d)); G1.rotation_euler=(math.radians(-1.5*(1-d)),0,math.radians(7*(1-d))); P1.location=(0,.10*hit,Z0)
        T1.scale=(1+.03*hit,1-.45*hit,1); T1.location=(0,.40+.28*hit,0); far(mix((.5,-1.9,1.3),(.2,-1.2,1.4),q),mix(-24,-14,q),mix(31,27,q),mix(10.4,9.2,q),(0,-.4,1.6),3.)
    elif i==1:                                                    # one all the way in, one with metal still showing
        vis(BT1,False); P2.location=(3.4,8.6,Z0+2.96); G2.location=(3.4,8.6+2.75-.15*(1-e(tl,0,.25)),Z0+2.96); P1.location=(-.3,0,Z0); G1.location=(-.3,1.0,Z0); T1.location=(0,.95,0); T1.scale=(1,.5,1)
        k=e(tl,1.5,2.8); P2.location.y+=10*e(tl,1.3,2.5); G2.location.y+=10*e(tl,1.3,2.5); far(mix((.2,3.,3.),(-.3,-.9,1.4),k),mix(-22,-38,k),mix(38,44,k),mix(15.5,8.4,k),tuple(mix((1.2,2,3.),(-.3,-.9,1.6),k)),3.)
    elif i==2:                                                    # from above, sawn open: tuft after tuft comes in, each push packs it to the back
        PC.location=(0,0,Z0); T_=2.0; n=min(int(tl/T_),2); u=tl-n*T_; psh=e(u,.75,1.25)*(1-e(u,1.45,1.95)); back_=[2.35,1.95,1.55,1.1]; G1.location=(0,-2.7+(back_[n]+2.35)*psh,Z0)
        for j,c in enumerate(CR):
            if j<n: y,sq=back_[0]-.40*j*1.+.12,.55
            elif j==n: a=e(u,.0,.6); f=e(u,.98,1.25); y=mix(-3.2,.25,a)*(1-f)+(back_[n]+.12)*f; sq=1-.45*f
            else: vis(c,False); continue
            z=Z0+.05+(2.6*(1-e(u,.0,.6)) if j==n else 0); c.location=((.9*math.sin(2.2*j+1)*(1-(1 if j<n else e(u,.9,1.25)))),float(y),z); c.scale=(1+.9*(1-sq),sq,1); c.rotation_euler=(0,0,.5*(1-e(u,0,.6)) if j==n else 0)
        far(mix((.1,.2,1.4),(.0,.7,1.4),q),mix(-14,-6,q),mix(50,56,q),mix(9.6,8.4,q),(0,.3,1.5),3.)
    elif i==3:                                                    # switched off, port down, a few gentle taps on the soft ground; the LOOSE fluff comes out, a little stays
        TL=55; tp=[1.5,2.2,2.9,3.6]; hop=0
        for x in tp: u=tl-x; hop+=.8*math.sin(math.pi*min(1,max(0,(u+.42)/.42)))
        tn=e(tl,.0,1.0); r=math.radians(TL*tn); P1.rotation_euler=(r,0,0); base=1.36*math.cos(r)+.02; P1.location=(0,0,max(Z0,base)*(1-tn)+tn*(base+.55)+hop); n=sum(tl>=x for x in tp); out=[0,.12,.34,.62,1.][n]; prev=[0,0,.12,.34,.62][n]; u=tl-(tp[n-1] if n else 0); o_=prev+(out-prev)*e(u,0,.2) if n else 0
        vis(BT1,tl<.44); T1.location=(0,.40-.85*o_,0); T1.scale=(1,1+.25*o_,1); done=tl>=tp[3]+.12
        if done: a=tl-tp[3]-.12; vis(PET,True); T1.location=(0,.66,0); T1.scale=(.85,.42,.9); PET.location=(0,-1.1-.5*e(a,0,.4),max(.55,1.2-9*a*a)); PET.scale=(1.08,.95,.72+.28*e(a,.1,.7)); PET.rotation_euler=(0,0,.3*e(a,0,1.)); P1.location.z+=1.4*e(a,.2,1.2)
        else: vis(PET,False)
        far(mix((0,1.,2.6),(0,-.6,1.9),e(tl,.3,1.3)),mix(-20,-12,q),mix(24,6,e(tl,.0,1.1)),mix(14.,9.6,e(tl,.2,1.3)),(0,-.6,1.4),2.6)
    elif i==4:                                                    # some is still in there: a paper clip comes near, shakes its head and goes away again
        T1.location=(0,.66,0); T1.scale=(.85,.42,.9); vis(BT1,False); k=e(tl,-.2,.9)*(1-e(tl,2.5,3.5)); sh=.16*math.sin(15*(tl-1.1))*bell(tl,1.1,2.3,.2); CLIP.location=(.5,-3.6-7.*(1-k),Z0+.1); CLIP.rotation_euler=(0,0,sh+math.radians(10)); far(mix((.6,-2.1,1.1),(.4,-1.5,1.2),q),mix(-26,-18,q),mix(34,30,q),mix(11.4,10.,q),(0,-.4,1.6),3.)
    else:                                                         # click; and the fluff looks on
        vis(T1,False); k=back(tl,.35,.72,.5); G1.location=(1.6,-2.6+5.35*min(1,k)+2.,Z0); P1.location=(1.6,2.,Z0); level(.09+.85*e(tl,.8,4.),tuple(mix((1.,.13,.006),(.10,.62,.42),e(tl,.8,1.6)))); PET.location=(-3.2,-3.6,.62+.10*abs(math.sin(5*tl))*bell(tl,2.0,3.3,.2)); PET.rotation_euler=(0,0,math.radians(-14)+.10*math.sin(1.5*tl)); PET.scale=(1.35,)*3; EYE.location=PET.location; EYE.rotation_euler=PET.rotation_euler
        bl=1-.92*(bell(tl,1.35,1.55,.07)+bell(tl,3.6,3.8,.07)); EYE.scale=(1.35,1.35,1.35); [setattr(x,'scale',(1,1,max(.08,bl))) for x in E_]
        w=e(tl,1.0,2.4); far(mix((1.2,2.,1.6),(-1.2,-1.6,1.4),w),mix(-20,-12,q),mix(33,28,w),mix(17.,11.5,w),tuple(mix((1.6,.5,1.5),(-3.,-4.4,.9),w)),3.)
bell=lambda t,a,b,f=.12: e(t,a,a+f)*(1-e(t,b-f,b))
if __name__=='__main__':
    a=ARGV; pct=int(os.environ.get('BL_PCT','100')); out=os.environ.get('BL_OUT','/tmp/bl')
    if a[1]=='still': D=out+'/zstill'; shutil.rmtree(D,ignore_errors=True); F=[float(x) for x in a[2].split(',')]; pct=int(a[3]); spp=int(a[4]) if len(a)>4 else 8; jobs=[(x,f'{D}/t{x:06.2f}.png') for x in F]
    else: D=out+'/fr_pf'; spp=int(a[4]); jobs=[(f/FPS,f'{D}/f{f:04d}.png') for f in range(int(a[2])+int(a[5]),min(int(a[3]),N_),int(a[6]))]
    os.makedirs(D,exist_ok=True); s.render.resolution_x,s.render.resolution_y=1080,1920; s.render.resolution_percentage=pct; s.cycles.samples=spp
    for t,p in jobs:
        if os.path.exists(p): continue
        t0=time.time(); s.frame_set(round(t*FPS)); frame(t); s.render.filepath=p; bpy.ops.render.render(write_still=True); print('FR',p[-9:-4],round(time.time()-t0,2),flush=True)
