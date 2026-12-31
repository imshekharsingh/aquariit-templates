"""one sneaker, 1 long, toe towards +x, sole on z=0. shoe(side) -> object with .pose(x,y,z,pitch,yaw,flex)"""
from kit import *
def ip(x,xs,ys):
    from scipy.interpolate import PchipInterpolator
    return PchipInterpolator(xs,ys)(x)
X0,X1=-.46,.54
def half(x,side):
    "outline: outer and inner half width at x (a foot is not symmetric)"
    u=(x-X0)/(X1-X0); w=ip(u,[0,.03,.12,.30,.48,.68,.84,.94,.985,1.],[0.,.072,.125,.135,.137,.178,.176,.125,.066,0.]); c=side*ip(u,[0,.35,.7,1.],[0,-.006,.012,.045]); return w,c
def capm(): return mat('sole',(.86,.82,.74),.5)
RD=(.80,.115,.030)
canvas=mat('canvas',RD,.72,sheen=.25); q=N(canvas); tc=q.n('ShaderNodeTexCoord').outputs['Object']; wv=q.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':260.,'Detail':1.}).outputs[0]; q.bump(wv,.18,.004)
lining=mat('lining',(.80,.72,.60),.85); solem=mat('sole',(.88,.84,.76),.48); lace=mat('lace',(.92,.89,.82),.7); cap_=mat('cap',(.89,.86,.79),.42,coat=.15); out_=mat('outsole',(.62,.36,.18),.6)
def tube(name,pts,r,m=None,seg=12):
    "a round string as a mesh"
    P=np.array(pts,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; n=np.cross(T[0],[0,0,1.]); n=n/np.linalg.norm(n) if np.linalg.norm(n)>1e-3 else np.array([1.,0,0]); v=[];f=[]; k=len(P)
    for i in range(k):
        n=n-T[i]*n.dot(T[i]); n/=np.linalg.norm(n); b=np.cross(T[i],n)
        for j in range(seg): a=TAU*j/seg; v.append(P[i]+r*(math.cos(a)*n+math.sin(a)*b))
    for i in range(k-1): f+=[(i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j) for j in range(seg)]
    f+=[tuple(reversed(range(seg))),tuple((k-1)*seg+j for j in range(seg))]; return mesh(name,v,f,[m],sharp=70)
OP=(-.205,.225,.088)      # opening: middle x, half length, half width
def top(x): return ip(x,[X0,-.44,-.40,-.30,-.18,-.04,.08,.20,.32,.42,.50,.54],[.20,.385,.415,.385,.345,.365,.335,.265,.210,.190,.168,.125])
class Shoe:
    def __init__(s,side):
        s.side=side; s.e=empty('shoe'); s.o=[]; s.e.rotation_mode='XYZ'
        zs=.105; nx,nt=200,120; xs=X0+(X1-X0)*(1-np.cos(np.linspace(0.004,math.pi-.004,nx)))/2; v=[];f=[];ix=[]
        for x in xs:
            w,c=half(x,side); w=w*.955; h=float(top(x))-zs
            for j in range(nt):
                a=math.pi*j/(nt-1); ca,sa=math.cos(a),math.sin(a); p=2.7; k=(abs(ca)**p+abs(sa)**p)**(-1/p); tap=1-.24*(k*sa)**2*float(np.clip((.25-x)/.4,0,1))
                y=c+w*k*ca*tap; z=zs+h*k*sa; d=math.sqrt(((x-OP[0])/OP[1])**2+((y-c)/OP[2])**2)
                if k*sa>.45 and d<1.12: z=zs+.045+(z-zs-.045)*float(smooth(d,.95,1.03))
                v.append((x,y,z))
        for i in range(nx-1):
            for j in range(nt-1):
                a=i*nt+j; f.append((a,a+nt,a+nt+1,a+1)); xm=(xs[i]+xs[i+1])/2; w,c=half(xm,side); ym=np.mean([v[q_][1] for q_ in f[-1]]); d=math.sqrt(((xm-OP[0])/OP[1])**2+((ym-c)/OP[2])**2); u_=j/(nt-2)
                ix.append(1 if d<1.05 and .1<u_<.9 else 2 if xm<-.425 else 0)
        s.add(mesh('upper',v,f,[canvas,lining,cap_],ix,sharp=70))
        # a padded edge round the opening
        def surf(x,y0):
            w,c=half(x,side); w=w*.955; h=float(top(x))-zs; best=0
            for a in np.linspace(.2,math.pi-.2,400):
                ca,sa=math.cos(a),math.sin(a); p=2.7; k=(abs(ca)**p+abs(sa)**p)**(-1/p); tap=1-.24*(k*sa)**2*float(np.clip((.25-x)/.4,0,1)); yy=w*k*ca*tap
                if abs(yy-y0)<.0022: best=max(best,zs+h*k*sa)
            return c,best
        cp=[]
        for a in np.linspace(0,TAU,73)[:-1]:
            x=OP[0]+OP[1]*1.0*math.cos(a); y=OP[2]*1.0*math.sin(a); c_,z=surf(x,y); cp.append((x,c_+y,z))
        z=np.array([q_[2] for q_ in cp]); z[z<.2]=np.nan; i_=np.arange(72); ok=~np.isnan(z); z=np.interp(i_,i_[ok],z[ok],period=72); z=sum(np.roll(z,k) for k in range(-3,4))/7; cp=[(q_[0],q_[1],zz-.003) for q_,zz in zip(cp,z)]
        s.add(tube('collar',cp+cp[:2],.0165,canvas,seg=14))
        # sole with a groove line and a warm tread
        n=150; ang=np.linspace(0,math.pi,n//2); xo=X0-.012+(X1-X0+.024)*(1-np.cos(ang))/2; ol=[]
        base=[]
        for sg in(1,-1):
            for x in (xo if sg>0 else xo[::-1][1:-1]):
                xx=min(X1-1e-4,max(X0+1e-4,(x-(X0+X1)/2)/(1+.024)+(X0+X1)/2)); w,c=half(xx,side); base.append((x,c+sg*w))
        B=np.array(base)
        def even(B,k=n):
            C=np.vstack([B,B[:1]]); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]); q=np.linspace(0,L[-1],k,endpoint=False); return np.stack([np.interp(q,L,C[:,0]),np.interp(q,L,C[:,1])],1)
        B=even(B)
        for _ in range(6): B=(np.roll(B,1,0)+2*B+np.roll(B,-1,0))/4
        def edge(g):
            "the outline moved out or in along its own normal"
            E=B.copy(); k=max(1,int(abs(g)/.004))
            for _ in range(k):
                T=np.roll(E,-1,0)-np.roll(E,1,0); T/=np.linalg.norm(T,axis=1)[:,None]; E=E+(g/k)*np.stack([-T[:,1],T[:,0]],1)*ORI
                for _ in range(2): E=(np.roll(E,1,0)+6*E+np.roll(E,-1,0))/8
            return [tuple(q_) for q_ in E]
        ar=np.sum(B[:,0]*np.roll(B[:,1],-1)-np.roll(B[:,0],-1)*B[:,1]); ORI=-1 if ar>0 else 1
        lay=[(0,-.012),(.008,.004),(.030,.010),(.0305,.013),(.078,.014),(.082,.010),(.086,.010),(.090,.014),(.118,.012),(.128,.004),(.130,-.03),(.126,-.075)]
        v=[];f=[];ix=[]
        for z,g in lay:
            e=edge(g); m=len(e)
            for x,y in e: v.append((x,y,z+.018*float(smooth(x,.30,.54))*(1 if z<.05 else .6)+(.018*float(smooth(x,.36,.50)) if z>.10 else 0)))
        for i in range(len(lay)-1): f+=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for j in range(m)]; ix+=[1 if i<2 else 0]*m
        h_=m//2+1; f+=[tuple(reversed(range(m)))]; ix.append(1)
        s.add(mesh('sole',v,f,[solem,out_],ix,sharp=45))
        # tongue
        v=[];f=[]; a_=np.linspace(0,1,22); b_=np.linspace(-1,1,15); c0=half(.05,side)[1]
        for a in a_:
            for b in b_:
                x=.16-.24*a-.05*a*a; z=.283+.075*a+.135*a**2.2-.028*b*b; y=c0+b*(.052+.018*a)*(1-.35*max(0,a-.86)/.14); v.append((x,y,z))
        for i in range(21): f+=[(i*15+j,i*15+j+1,(i+1)*15+j+1,(i+1)*15+j) for j in range(14)]
        t=mesh('tongue',v,f,[canvas],sharp=80); so=t.modifiers.new('s','SOLIDIFY'); so.thickness=.022; so.offset=0; sb=t.modifiers.new('b','SUBSURF'); sb.levels=sb.render_levels=1; s.add(t)
        # laces
        def zt(x): return float(top(x))
        P_=[(.225,.056),(.170,.060),(.112,.064),(.054,.068),(.000,.070)]
        for i,(x,w) in enumerate(P_):
            c=half(x,side)[1]
            def bar(xa,xb,ya,yb,up): 
                k=np.linspace(0,1,13); return [(xa+(xb-xa)*q_,c+ya+(yb-ya)*q_,zt(xa+(xb-xa)*q_)+.006+up*math.sin(math.pi*q_)-.018*abs(2*q_-1)**3) for q_ in k]
            s.add(tube('l',bar(x,x-.0,-w,w,.014),.0105,lace,seg=10))
            if i<4: xn,wn=P_[i+1]; s.add(tube('l',bar(x,xn,-w*.96,wn*.96,.024),.0100,lace,seg=10)); s.add(tube('l',bar(x,xn,w*.96,-wn*.96,.032),.0100,lace,seg=10))
            for sg in(-1,1): 
                r=lathe('e',[(.008,0),(.016,0),(.016,.006),(.008,.006)],seg=20,m=lace); r.data.transform(Matrix.Translation((x,c+sg*(w+.004),zt(x)-.012))); s.add(r)
        c=half(.0,side)[1]; z=zt(.0)+.030; kn=lathe('k',[(.019*math.sin(a),-.017*math.cos(a)) for a in np.linspace(0,math.pi,10)],seg=20,m=lace); kn.data.transform(Matrix.Translation((.0,c,z))); s.add(kn)
        for sg in(-1,1):
            k=np.linspace(0,1,31); lp=[(.0+.055*math.sin(TAU*q_)*.9+.012*q_,c+sg*(.115*math.sin(math.pi*q_)),z+.030*math.sin(math.pi*q_)-.055*math.sin(math.pi*q_)**4) for q_ in k]; s.add(tube('b',lp,.0095,lace,seg=10))
            k=np.linspace(0,1,17); tl=[(.0+.045*q_+.02*math.sin(3*q_),c+sg*(.095*q_),z+.012*math.sin(math.pi*q_)-.085*q_**2) for q_ in k]; s.add(tube('b',tl,.0092,lace,seg=10))
        s.b0=[np.array([p.co for p in o.data.vertices]) for o in s.o]; s.fl=None
    def add(s,o): o.parent=s.e; s.o.append(o)
    def pose(s,x,y,z,pitch=0,yaw=0,flex=0,roll=0,sq=1.):
        "pitch>0: heel up. flex: how much the toe part stays behind"
        s.e.location=(x,y,z); s.e.rotation_euler=(roll,pitch,yaw); s.e.scale=(1,1,sq)
        if s.fl is not None and abs(flex-s.fl)<1e-4: return
        s.fl=flex; x0,r=.25,.205
        for o,b in zip(s.o,s.b0):
            p=b.copy(); d=np.clip((b[:,0]-(x0-r))/(2*r),0,1); 
            if flex:       # smooth bend: integrate the angle along x
                a=-flex*(d*d*(3-2*d)); g=np.linspace(-.6,.8,281); dd=np.clip((g-(x0-r))/(2*r),0,1); ag=-flex*(dd*dd*(3-2*dd)); gx=np.concatenate([[0],np.cumsum(np.cos(ag[:-1])*.005)]); gz=np.concatenate([[0],np.cumsum(-np.sin(ag[:-1])*.005)]); gx+=-.6
                X=np.interp(b[:,0],g,gx); Z=np.interp(b[:,0],g,gz); p[:,0]=X+np.sin(a)*b[:,2]; p[:,2]=Z+np.cos(a)*b[:,2]
            o.data.vertices.foreach_set('co',p.astype('f4').ravel()); o.data.update()
