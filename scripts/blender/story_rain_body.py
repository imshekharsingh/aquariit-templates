# ---- BODY for the street film: weight on planted feet, knees, real shoes, sloping shoulders, sleeves that taper over an elbow, bigger hands
def fuse(parts,m,par,vox=.07,it=5):
    Vs=[];Fs=[]; dg=bpy.context.evaluated_depsgraph_get()
    for o in parts:
        bpy.context.view_layer.update(); e=o.evaluated_get(dg); q=e.to_mesh(); M=o.matrix_basis; k=len(Vs); Vs+=[M@v.co for v in q.vertices]; Fs+=[tuple(k+i for i in f.vertices) for f in q.polygons]; e.to_mesh_clear(); bpy.data.objects.remove(o)
    o=mesh('fused',Vs,Fs,[m]); r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=vox; r.use_smooth_shade=True; r=o.modifiers.new('s','SMOOTH'); r.factor=.5; r.iterations=it; o.parent=par; return o
def shoe(par,m,sole,boot_):                                    # ankle at the origin, toes to +y
    P=[ball('a',1.,(0,1.05,-.42),(.60,.80,.40),m,None,24),ball('a',1.,(0,.45,-.28),(.56,.80,.50),m,None,24),ball('a',1.,(0,-.12,-.28),(.56,.60,.56),m,None,24),lathe('a',[(0,-.4),(.55,-.4),(.60,2.0 if boot_ else .45),(0,2.0 if boot_ else .45)],m=m,seg=24)]
    o=fuse(P,m,par); n=40; pr=lambda a:(.66*math.cos(a)*(1-.12*(math.sin(a)<0)),.55+(1.34 if math.sin(a)>0 else 1.20)*math.sin(a)); V_=[(*pr(2*math.pi*i/n),z) for z in(-.84,-.62) for i in range(n)]; s=mesh('sole',V_,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],[sole]); bev(s,.06); s.parent=par
    if boot_: limb('rim',[(.62*math.cos(a),.62*math.sin(a),2.0) for a in np.linspace(0,2*math.pi,40)],.09,m,par)
    else:
        for z,y in((.02,.72),(-.08,.95)): limb('lace',[(x,y+.02,z+.10-.25*x*x) for x in np.linspace(-.26,.26,7)],.045,sole,par)
class Stand:
    def __init__(s,name,top,legs,foot,skin,hm,w=1.,sc=1.,long=5.,r=1.5,old=True,**face):
        s.E=empty(name); s.E.scale=(sc,)*3; s.w=w; s.long=long
        pr=[(0,long),(1.50,long),(1.70,long+.25),(1.80,long+.9),(1.86,7.4),(1.84,9.0),(1.76,10.1),(1.52,10.95),(1.02,11.6),(.72,12.1),(0,12.2)] if old else [(0,4.3),(2.05,4.3),(2.12,4.6),(1.86,6.6),(1.62,8.4),(1.58,9.6),(1.50,10.5),(1.22,11.2),(.85,11.7),(.62,12.1),(0,12.2)]
        o=lathe('coat',[(a*w,z) for a,z in pr],m=top,seg=96,sharp=70); o.scale=(1,.78,1); o.parent=s.E; o.modifiers.new('s','SUBSURF').render_levels=2
        for v in o.data.vertices:                              # a round back and a small belly for him, a straight back for her
            if old: v.co.y+=.34*math.exp(-((v.co.z-7.4)/1.5)**2)*(v.co.y>0)-.34*math.exp(-((v.co.z-10.2)/1.5)**2)*(v.co.y<0)
        limb('collar',[(.82*math.cos(a),.76*math.sin(a),12.05+.06*math.sin(2*a)) for a in np.linspace(0,2*math.pi,40)],.27,top,s.E)
        sx=1.52*w
        for sg in(-1,1): ball('sh',.60,(sg*(sx-.10),0,10.62),(1.,.95,.95),top,s.E,32)
        s.R=Arm(s.E,(sx,0,10.55),.60,top,skin); s.L=Arm(s.E,(-sx,0,10.55),.60,top,skin); s.F=Face(s.E,14.1,r,skin,hm,**face); s.H=s.F.H
        s.R.pole=V((.55,-1.,-.1)); s.L.pole=V((-.55,-1.,-.1)); s.leg=[]; s.feet=[]; s.legs=[]
        for sg in(-1,1): s.leg.append(limb('leg',[(0,0,i) for i in range(15)],.74,legs,s.E)); f=empty('foot',s.E); shoe(f,foot,mat('sole',(.03,.025,.025),.6),not old); s.feet.append(f)
        s.old=old; s.move=[]
    def walk(s,ph,a):
        k=a/24; 
        for i,sg in enumerate((-1,1)):
            c=(ph/(2*math.pi)+(.5 if sg>0 else 0))%1; st=.60; A_=1.96
            if c<st: u=c/st; y=A_*(1-2*u); z=0.; pt=18*(1-ss(u,0,.18))-34*ss(u,.68,1.); z=.95*ss(u,.68,1.)**1.3
            else: u=(c-st)/(1-st); y=-A_+2*A_*ss(u,0,1); z=.95*(1-ss(u,0,.6))+.75*math.sin(math.pi*u); pt=mix(-34,18,ss(u,0,.9))
            x=sg*mix(.92,.70,k)*s.w; y=y*k+(.25*sg if s.old else -.2*sg)*(1-k); z=.84+z*k; f=s.feet[i]; f.location=(x,y-.25,z-s.E.location.z); f.rotation_euler=(rad(pt*k),0,rad(-sg*9))
            h=V((sg*.70*s.w,-.08,s.long+.9 if s.old else 5.6)); an=V(f.location)+V((0,0,.25 if s.old else 1.2)); L=(h.z-.95)*.5 if s.old else (h.z-1.9)*.5; d=an-h; D=min(d.length,2*L*.998); b=math.sqrt(max(0,L*L-D*D/4)); n=d.normalized(); pv=V((sg*.10,1,0)); pv=(pv-n*pv.dot(n)).normalized(); kn=h+n*D/2+pv*b
            Q=[h.lerp(kn,j/7) if j<=7 else kn.lerp(an,(j-7)/7) for j in range(15)]
            for _ in range(2): Q=[Q[0]]+[(Q[j-1]+2*Q[j]+Q[j+1])/4 for j in range(1,14)]+[Q[-1]]
            for j,(q,p) in enumerate(zip(s.leg[i].data.splines[0].points,Q)): u=j/14; q.co=(*p,1.); q.radius=(mix(1.02,.84,u) if s.old else mix(1.02,.66,u))+.035*math.sin(j*2.1+i)*(j>4)+.05*math.exp(-((j-7)/1.3)**2)+(.06*(j>12) if s.old else 0)
def arm_to2(s,b,sag=(0,0,0),how='rest',thumb=(0,1,0),elbow=None,eu=0.):
    A_,B2=V(s.sh),V(b); d=B2-A_; L=getattr(s,'len',2.42); D=d.length; L=max(L,D/2*1.004); n=d/D; h=math.sqrt(max(0,L*L-D*D/4)); pv=V(s.pole)+V((0,0,-.9*max(0,1-abs(d.z)/3.5)))
    if elbow is not None and eu>0: pv=pv.normalized().lerp((V(elbow)-A_.lerp(B2,.5)).normalized(),eu)
    pv=(pv-n*pv.dot(n)).normalized(); E_2=A_.lerp(B2,.5)+pv*h; P=[A_.lerp(E_2,i/7) if i<=7 else E_2.lerp(B2,(i-7)/7) for i in range(15)]
    for _ in range(2): P=[P[0]]+[(P[i-1]+P[i]*2+P[i+1])/4 for i in range(1,14)]+[P[-1]]
    d=(B2-P[-3]).normalized(); s.c.location=B2-d*.05; s.c.rotation_quaternion=d.to_track_quat('Z','Y'); s.c.scale=(.86,)*3; s.P=P; bend=h/L
    for i,(q,p) in enumerate(zip(s.o.data.splines[0].points,P)): u=i/14; q.co=(*p,1.); q.radius=mix(1.06,.78,u)+.10*math.exp(-((i-7)/1.4)**2)*bend+.05*math.sin(i*2.4)*(3<i<13)*(.4+bend)+.10*math.exp(-((i-12)/1.2)**2)
    hd_=getattr(s,'hdir',None); s.hand.put(B2+d*(.40 if how=='fist' else .06),hd_ or d,how,thumb)
Arm.to=arm_to2
_gr0=bpy.data.meshes.new
def drape(p,c):                                                # cloth lies on the thigh that comes forward instead of letting it through
    for L in p.leg:
        q=L.data.splines[0].points; P=np.array([tuple(a.co)[:3] for a in q],'f'); r=np.array([a.radius for a in q],'f')*.74
        best=np.full(len(c),9e9,'f'); N_=np.zeros_like(c); rr=np.zeros(len(c),'f')
        for i in range(len(P)-1):
            s_=P[i+1]-P[i]; f=np.clip(((c-P[i])@s_)/(s_@s_+1e-9),0,1); n=P[i]+f[:,None]*s_; d=np.linalg.norm(c-n,axis=1); k=d<best; best[k]=d[k]; N_[k]=n[k]; rr[k]=r[i]
        R_=rr+.20; w=c-N_; out=np.where(c[:,1]>=0,1.,-1.); dx=np.abs(w[:,0]); need=N_[:,1]+out*np.sqrt(np.maximum(0,R_**2-dx**2)); k=(dx<R_)&(c[:,2]<6.6)&(np.hypot(c[:,0],c[:,1])>.9); c[k,1]=np.where(out[k]>0,np.maximum(c[k,1],need[k]),np.minimum(c[k,1],need[k]))
    return c
