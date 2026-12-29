"""Two watches, two heartbeats. Which one is right?  python3 hr.py still <t,..> <pct> [spp] | anim <a> <b> <spp> <part> <parts>"""
import sys,os,time,shutil; ARGV=sys.argv; sys.argv=[ARGV[0]]; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'techlook'))
from pad_parts import *
from soft import woven,cushion,loop
from sdf import _smin
FPS=24; DUR=25.; N_=round(DUR*FPS); e=lambda t,a,b: float(smooth_np((t-a)/(b-a))); mix=lambda a,b,k: np.array(a,float)*(1-k)+np.array(b,float)*k
def names(): return set(s.collection.objects)
n0=names()
m_=nbump(mat('swd',(.018,.040,.115),.42,coat=.25,coat_r=.3),60,.08,.005); th=np.linspace(0,math.pi/2,24); pf=[(-70.,0.)]+[(16+12*math.sin(q),12*(1-math.cos(q))) for q in th]+[(28.,80.)]; SW=mesh('sw_',[(x,y,z) for y,z in pf for x in(-90,90)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pf)-1)],[m_])
lamp((0,-3,1),k=.90); area('wallglow',(6,11,10),(3,26,9),5,420,(1,.62,.32))
def show(E,on): [setattr(o,'hide_render',not on) for o in E.children_recursive]
def group(name):
    "everything made between group(name) and .done() hangs on one empty"
    E=empty(name); q=names()
    def done(): [setattr(o,'parent',E) for o in names()-q-{E} if o.parent is None]; return E
    return done
def far(tgt,az,el,wide,foc=None,fs=.9,dist=55.):
    "a long lens from far away: near and far things keep their size; wide = how much of the desk fits across"
    a_,b_=math.radians(az),math.radians(el); T_=np.array(tgt,float); shoot(T_+dist*np.array((math.sin(a_)*math.cos(b_),-math.cos(a_)*math.cos(b_),math.sin(b_))),T_,20.25*dist/wide,foc or tuple(tgt),fs)
def hop(t,a,b,n,h=.22): u=min(max((t-a)/(b-a),0),1)*n; i=min(int(u),n-1); v=u-i; w=v*v*(3-2*v); return (i+w)/n, h*4*v*(1-v)
INK=mat('ink',(.03,.04,.05),.6); CRM=sm('crm',(.90,.84,.72),.42,.25); FT_=bpy.data.fonts.load(f'{HERE}/../../cover/InterDisplay-Bold.otf'); GAP=mat('gap',(.004,.004,.005),.9); BLK=mat('blk',(.012,.013,.016),.10,coat=1.,coat_r=.03)
def fine(m,lo,hi,sc=3.):
    "a blasted metal or moulded surface: a grain too small to count and a shine that is not the same everywhere"
    k=N(m); co=k.n('ShaderNodeTexCoord').outputs['Object']; k.l(k.ramp(k.n('ShaderNodeTexNoise',{'Vector':co,'Scale':sc,'Detail':5.}).outputs[0],[(.3,(lo,)*3),(.7,(hi,)*3)]),k.b.inputs['Roughness']); return nbump(m,260,.08,.0012)
def word(t,size,m,loc,rx=0,al='CENTER',ex=.0015):
    q=bpy.data.curves.new('wd','FONT'); q.body=t; q.font=FT_; q.size=size; q.align_x=al; q.align_y='CENTER'; q.extrude=ex; q.materials.append(m); o=link(bpy.data.objects.new('wd',q)); o.location=loc; o.rotation_euler=(rx,0,0); return o
def put(o,x,y,z,p=None):
    o.location=(x,y,z)
    if p: o.parent=p
    return o
def glow(n,c,st): m=emis(n,c,st); return m,m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
SHOTS=(0,4.1,8.3,12.8,15.82,17.5,25.)
SLT=mat('slt',(.035,.05,.06),.42,coat=.3); ORG=mat('org',(1.,.17,.012),.42,coat=.3,emit=.12,ecol=(1.,.17,.012)); GLD=mat('gld',(.95,.62,.22),.25,1.); SK=mat('sk',(.88,.84,.76),.6); WL=nbump(mat('wl',(.74,.66,.53),.85),40,.10,.006)
def grain(name,a,b,sc=(1.2,9.,9.)):
    "wood: long soft streaks, two close tones"
    m=mat(name,a,.45,coat=.22,coat_r=.3); k=N(m); co=k.n('ShaderNodeTexCoord').outputs['Object']; mp=k.n('ShaderNodeMapping',{'Vector':co}); mp.inputs['Scale'].default_value=sc; t=k.n('ShaderNodeTexNoise',{'Vector':mp.outputs[0],'Scale':1.6,'Detail':6.}).outputs[0]
    k.l(k.ramp(t,[(.30,a),(.72,b)]),k.b.inputs['Base Color']); return m
def bx(w_,d,h,r,m,loc,b=.02): o=lib.rbox('b',w_,d,h,r,m,b); o.location=loc; return o
def soft_(c,h,r,p,m,res=.045): c=np.array(c,float); q=np.array(h,float)+.2; return sculpt('so',cushion(c,h,r,p),tuple(c-q),tuple(c+q),res,m,None)
FB=woven('cl',(.10,.32,.34),(.04,.15,.17)); PL=woven('pl',(.95,.24,.05),(.55,.10,.02)); RG=woven('rgm',(.80,.72,.58),(.56,.47,.35),7.); LIN=woven('lin',(.86,.80,.70),(.66,.58,.47),10.)
# ---- the purifier (invented): a round body, slots all round, a ring of light on top
RINGS=[]
from mathutils import Matrix
# ---- a tailor's arm: linen over a turned form, a wrist bone you can see, a wooden end where the hand would be
AX=np.array((-9.,-6.5,-4.,-2.,0.,1.2,2.2,3.2,4.0)); AR=np.array((2.25,2.18,2.02,1.80,1.55,1.42,1.36,1.38,1.44)); RAD=lambda x: float(np.interp(x,_ax,_ar))
_ax=np.linspace(-9,4,200); _ar=np.interp(_ax,AX,AR)
for _ in range(30): _ar[1:-1]=(_ar[:-2]+_ar[1:-1]*2+_ar[2:])/4
BX_,BA=2.15,math.radians(38)                                                  # the wrist bone: where along the arm, and how far round towards us
def armf(p):
    r=np.interp(p[:,0],_ax,_ar); d_=(np.hypot(p[:,1]*.97,p[:,2]*1.03)-r)*.94; d_=np.maximum(d_,np.maximum(-9.-p[:,0],p[:,0]-3.55)); c=np.array((BX_,-math.sin(BA)*1.13,math.cos(BA)*1.13)); q=np.sqrt(((p[:,0]-c[0])/1.15)**2+((p[:,1]-c[1]))**2+((p[:,2]-c[2]))**2)-.60
    return _smin(d_,q*.9,.30)
d=group('arm'); sculpt('arm',armf,(-9.1,-2.6,-2.6),(3.7,2.6,2.6),.045,LIN); WOD=grain('wod',(.42,.24,.12),(.60,.38,.20),(1.2,8.,8.))
o=lathe('end',[(0,3.50),(1.30,3.50),(1.37,3.56),(1.37,3.98),(1.24,4.10),(0,4.12)],m=WOD,seg=128,sharp=50); o.rotation_euler=(0,math.pi/2,0)
# a wooden hand in a loose runner's fist, like an artist's jointed model
from sdf import ell,cap,U,off,rbox as sbox
def dirx(a): return np.array((math.cos(a),0,-math.sin(a)))
def phal(p,a,l,r): q=p+dirx(a)*l; return cap(tuple(p),tuple(q),r,r*.93),q
HP=lathe('wr',[(0,4.0),(.80,4.02),(.92,4.22),(.80,4.42),(0,4.46)],m=ORG,seg=96,sharp=60); HP.rotation_euler=(0,math.pi/2,0); dh=group('hand')
sculpt('palm',sbox((5.18,.04,.10),(.62,.70,.16),.36),(4.1,-1.3,-.6),(6.4,1.4,.8),.03,WOD)
for j,(y_,k_) in enumerate(((-.78,.95),(-.27,1.05),(.25,1.0),(.75,.84))):
    P_=np.array((6.02,y_,.10)); R_=.255*(.9+.1*k_)
    for a_,l_ in((38,.66),(118,.56),(196,.36)): f_,P2_=phal(P_,math.radians(a_),l_*k_,R_); q0,q1=np.minimum(P_,P2_)-.4,np.maximum(P_,P2_)+.4; sculpt('ph',f_,tuple(q0),tuple(q1),.022,WOD); P_=P2_
for A_,B_,r_ in(((4.75,-.86,-.06),(5.45,-1.20,-.30),.27),((5.45,-1.20,-.30),(6.10,-1.16,-.52),.245)): A_,B_=np.array(A_),np.array(B_); sculpt('th',cap(tuple(A_),tuple(B_),r_,r_*.94),tuple(np.minimum(A_,B_)-.4),tuple(np.maximum(A_,B_)+.4),.022,WOD)
HD=dh(); HD.scale=(1.36,1.5,1.5); HD.location=(4.42-4.62*1.36,-.05,-.1)
RM=tube('mark',[(.30*math.cos(a),.30*math.sin(a),0) for a in np.linspace(0,2*math.pi,48,endpoint=False)],.035,ORG,seg=12,cyc=True); RM.location=(BX_,-math.sin(BA)*1.745,math.cos(BA)*1.745); RM.rotation_euler=(BA,0,0)
# ---- the watch: a round case on a band that is drawn afresh for every tightness
STR1=nbump(mat('st1',(.86,.80,.69),.46,coat=.2),120,.08,.002); STR2=nbump(mat('st2',(.95,.20,.03),.46,coat=.2),120,.08,.002)
HRT,_=glow('hrt',(1.,.055,.012),1.6); NUM,_=glow('num',(1.,.95,.86),1.25); LGT,LST=glow('lgt',(.05,1.,.22),5.)
def heart():
    v=[]; n=48
    for k in range(n): a=k/n*2*math.pi; v.append((.0118*16*math.sin(a)**3,.0118*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a)),0))
    return mesh('heart',v,[tuple(range(n))],[HRT],smooth=False)
class Watch:
    W=.80; TH=.17
    def __init__(k,strap,name):
        d=group(name); k.n=132; F=[]; m_=4; n=k.n
        for i in range(n-1): F+=[(i*8+a,i*8+(a+1)%8,(i+1)*8+(a+1)%8,(i+1)*8+a) for a in range(8)]
        F+=[tuple(range(8))[::-1],tuple((n-1)*8+a for a in range(8))]; k.band=mesh('band',np.zeros((n*8,3)).tolist(),F,[strap],sharp=50); k.tail=mesh('tail',np.zeros((n*8,3)).tolist(),F,[strap],sharp=50); k.keep=mesh('keep',np.zeros((n*8,3)).tolist(),F,[strap],sharp=50)
        k.holes=[lathe('ho',[(0,0),(.085,0),(.085,.012),(0,.012)],m=GAP,seg=24) for _ in range(7)]
        b=group('case'); lathe('bd',[(0,-.10),(1.02,-.10),(1.20,.04),(1.24,.20),(1.22,.34),(1.14,.44),(1.06,.44),(1.04,.39),(0,.39)],m=SLT,seg=160,sharp=60); lathe('bz',[(1.07,.42),(1.15,.42),(1.13,.47),(1.08,.47)],m=STEEL,seg=160); lathe('gs',[(0,.38),(1.05,.38),(1.05,.415),(0,.415)],m=BLK,seg=128)
        for sy in(-1,1): bx(1.62,.62,.26,.10,SLT,(0,sy*1.02,.0),.05)
        q=lathe('cw',[(0,0),(.17,0),(.17,.16),(.14,.20),(0,.20)],m=ORG,seg=48); q.rotation_euler=(0,math.pi/2,0); q.location=(1.21,0,.20); lathe('sn',[(0,0),(.62,0),(.56,-.10),(0,-.12)][::-1],m=BLK,seg=64).location=(0,0,-.09); k.led=[]
        for a in range(4): q=lathe('led',[(0,0),(.10,0),(.10,-.02),(0,-.02)][::-1],m=LGT,seg=24); q.location=(.28*math.cos(a*math.pi/2+.785),.28*math.sin(a*math.pi/2+.785),-.205); k.led.append(q)
        k.num=word('121',.86,NUM,(0,-.16,.420),0,ex=.0); k.h=heart(); k.h.location=(0,.52,.421); k.case=b()
        c=group('buck'); [bx(.13,.62,.12,.05,STEEL,(sx*.86,0,0),.02) for sx in(-1,1)]; [bx(1.84,.12,.12,.05,STEEL,(0,sy*.30,0),.02) for sy in(-1,1)]; bx(.09,.66,.08,.03,STEEL,(0,.0,.09),.02); k.bk=c(); k.E=d()
    def strip(k,o,a0,a1,R,w_,th,lift):
        "a band from angle a0 to a1 (0 = up, + = towards us), R(a) = its inner radius"
        A=np.linspace(a0,a1,k.n); r=np.array([R(a) for a in A])+lift(A); s_=np.sin(A); c_=np.cos(A); b=.035
        pr=[(-w_+b,0),(w_-b,0),(w_,b),(w_,th-b),(w_-b,th),(-w_+b,th),(-w_,th-b),(-w_,b)]; V=np.stack([np.stack((np.full(k.n,x),-(r+z)*s_,(r+z)*c_),1) for x,z in pr],1); o.data.vertices.foreach_set('co',V.astype(np.float32).ravel()); o.data.update()
    def set(k,x,gap=0.,notch=0.,roll=0.,text=None,beat=0.,shift=(0,0,0),yaw=0.,tilt=0.,hz=None):
        """x = along the arm; gap = how loose; notch 0..1 = the strap pulled in one hole; roll = turned round the arm"""
        r0=RAD(x)/.985; g=gap; R=lambda a: r0+.02+g*(1+math.cos(a-math.pi))*.5+ .10*math.exp(-((abs(a)-.0)/.55)**4)*0
        BA_=math.radians(238); k.strip(k.band,.50,2*math.pi-.50,R,k.W,k.TH,lambda A:0*A); st=.145*notch
        k.strip(k.tail,BA_-math.radians(62)-st,BA_+.02,R,k.W-.05,k.TH*.8,lambda A:k.TH+.02+.10*np.clip((BA_-A)/.6-.75,0,1)**2); k.strip(k.keep,BA_-.62,BA_-.50,R,k.W-.01,.05,lambda A:k.TH*1.8+.03+0*A)
        for j,o in enumerate(k.holes): a=BA_-.10-j*.145-st+.145; rr_=R(a)+k.TH*1.8+.022; o.location=(0,-rr_*math.sin(a),rr_*math.cos(a)); o.rotation_euler=(a,0,0); o.hide_render=a<BA_-math.radians(60)-st or a>BA_-.02
        a=BA_-.10; rr_=R(a)+k.TH*1.8+.03; k.bk.location=(0,-rr_*math.sin(a),rr_*math.cos(a)); k.bk.rotation_euler=(a,0,0)
        k.case.location=(0,0,R(0)+.11); k.h.scale=(1+.16*beat,)*3
        if text is not None and k.num.data.body!=text: k.num.data.body=text
        k.E.matrix_world=ARM_M@Matrix.Translation((x+shift[0],shift[1],shift[2]-g*.5*0))@Matrix.Rotation(roll,4,'X')@Matrix.Rotation(yaw,4,'Z')@Matrix.Rotation(tilt,4,'Y')
ARM=d(); ARM_M=Matrix(); WA=Watch(STR1,'wa'); WB=Watch(STR2,'wb')
# ---- two pegs as wide as fingers, and a small camera that has seen everything
def peg(m):
    d=group('peg'); f=np.linspace(0,math.pi/2,14); lathe('pg',[(0,0),(.24,.02),(.26,.10)]+[(.27*math.cos(a)+.0,2.1+.27*math.sin(a)) for a in f],m=m,seg=64,sharp=60); lathe('pr',[(.272,.55),(.285,.57),(.285,.63),(.272,.65)],m=ORG,seg=64); return d()
P1,P2=peg(WOD),peg(WOD)
d=group('eye'); lathe('ef',[(0,0),(.95,0),(1.05,.08),(1.0,.20),(.32,.34),(.24,.5),(.22,1.2),(0,1.2)],m=CRM,seg=96,sharp=50); b=group('ball'); f=np.linspace(-math.pi/2,math.pi/2,40); lathe('eb',[(1.0*math.cos(a),1.0*math.sin(a)) for a in f],m=CRM,seg=96)
q=lathe('ey',[(0,.80),(.70,.80),(.74,.86),(.70,1.0),(.60,1.02),(.56,.95),(0,.95)],m=BLK,seg=96); q.rotation_euler=(math.pi/2,0,0); q=lathe('ln',[(0,.90),(.30,.92),(.34,1.0),(.20,1.06),(0,1.08)],m=mat('lns',(.01,.02,.06),.03,coat=1.,coat_r=.01),seg=64); q.rotation_euler=(math.pi/2,0,0)
RED,RDS=glow('red',(1.,.03,.01),0.); q=lathe('rl',[(0,0),(.055,0),(.055,.03),(0,.03)],m=RED,seg=24); q.rotation_euler=(math.pi/2,0,0); q.location=(.42,-.96,0); BALL=b(); BALL.location=(0,0,1.95); EYE=d()
ALL=(ARM,WA.E,WB.E,P1,P2,EYE); H0=2.9
def arm(z=0.,r=0.,y=0.,tw=0.):
    "the arm hangs in from the left; r turns it about the elbow, far out of the picture"
    global ARM_M; ARM_M=Matrix.Translation((-9,y,H0+z))@Matrix.Rotation(-r,4,'Y')@Matrix.Rotation(tw,4,'X')@Matrix.Translation((9,0,0)); ARM.matrix_world=ARM_M
def hopf(t,f): u=(t*f)%1; return 4*u*(1-u)
def frame(t):
    i=min(sum(t>=x-1e-6 for x in SHOTS)-1,len(SHOTS)-2); tl=t-SHOTS[i]; L=SHOTS[i+1]-SHOTS[i]; q=e(tl,-.3,L); on={0:(ARM,WA.E,WB.E),1:(ARM,WA.E),2:(ARM,WB.E),3:(ARM,WB.E,P1,P2),4:(ARM,WB.E),5:(ARM,WA.E,EYE)}[i]
    for E in ALL: show(E,E in on)
    RM.hide_render=i!=3; RDS.default_value=0; LST.default_value=5.; F_=2.5; bt=lambda bpm: max(0,math.sin(2*math.pi*bpm/60*t))**6
    if i==0:
        h=hopf(t,F_); arm(.30*h-.12,.020*math.sin(2*math.pi*F_*t),0,.03*math.sin(math.pi*F_*t)); n=int(t*F_); lh=hopf(t-.07,F_); num=('148','156','149','163','152','168','158','171','160','174','165')[n%11]
        WB.set(-.98,0,.8,.0,'121',bt(121)); WA.set(1.68+.08*math.sin(math.pi*F_*t),.42,0,.16*math.sin(math.pi*F_*(t-.05)),num,bt(200),(0,0,.40*lh),.13*math.sin(math.pi*F_*t),.08*math.cos(math.pi*F_*t))
        far((2.30,-.5,3.1),mix(-14,-8,q),mix(39,36,q),mix(10.2,9.8,q),(0,-1.2,4.6),3.5)
    elif i==1:
        f=1.25; h=hopf(t,f); k=e(tl,1.5,2.0); arm(.16*h*k,0); LST.default_value=40; WA.set(.6,.62,0,.05*math.sin(math.pi*f*t)*k,('148','163','151','172','155','169')[int(t*f)%6],bt(150),(0,0,.52*hopf(t-.10,f)*k+.02),.05*math.sin(5*t)*k,-.06*k*math.sin(math.pi*f*t))
        far((mix(.75,.6,q),-.4,4.40),mix(30,20,q),mix(mix(7,9,q),34,e(tl,2.0,3.1)),mix(4.7,4.4,q),(.6,-1.0,4.5),2.6)
    elif i==2:                                                    # still: 3 %; then the whole arm sets off and it is 6 %
        k=e(tl,2.75,3.05); z=e(tl,2.7,3.35); lh=hopf(t,F_); arm((.42*lh-.15)*k,.045*math.sin(2*math.pi*F_*t)*k,0,.07*math.sin(math.pi*F_*t)*k); n_=0 if tl<2.05 else 1 if tl<3.3 else 2
        WB.set(-.6,0,.8,.10,('121','3%','6%')[n_],bt(121 if n_<2 else 150)); w_=1+.22*math.sin(math.pi*min(1,max(0,(tl-2.05)/.35)))+.22*math.sin(math.pi*min(1,max(0,(tl-3.3)/.35))); WB.num.scale=(w_*(1.12 if n_<2 else 1.3) if n_ else 1.,)*3
        far((mix(-.55,1.5,z),-.35,mix(4.5,3.5,z)),mix(mix(-8,-3,q),-6,z),mix(mix(52,47,q),40,z),mix(mix(4.7,4.2,q),8.6,z),(-.6,-.8,4.9),3.)
    elif i==3:
        arm(); k=e(tl,1.2,2.05); WB.set(mix(1.75,-.42,k),.10*math.sin(math.pi*k),0,.0+.25*math.sin(math.pi*k)*0,'121',bt(121)); WB.num.scale=(1,)*3
        for P,x,t0 in((P1,1.32,1.55),(P2,.74,1.77)): u=float(np.clip((tl-t0)/.32,0,1)); b_=.10*math.exp(-9*max(0,tl-t0-.32))*abs(math.sin(16*max(0,tl-t0-.32))); g_=H0+RAD(x)+.20; P.matrix_world=Matrix.Translation((x,-1.15-2.6*(1-u)**2,g_+.10+b_+2.2*(1-u)**2))@Matrix.Rotation(math.radians(-90+8),4,'X')@Matrix.Translation((0,0,-1.0)); show(P,tl>t0)
        far((mix(.75,.35,q),-.4,3.65),mix(10,3,q),mix(46,43,q),mix(6.0,5.5,q),(.2,-1.2,4.4),3.)
    elif i==4:
        arm(); k=e(tl,.55,1.05); WB.set(-.42,.12*(1-k),k,math.radians(-190),'121',0); far((-.42,-.6,3.9),mix(-10,-3,q),mix(40,37,q),mix(3.9,3.6,q),(-.42,-1.5,4.3),3.)
    else:
        a=e(tl,.25,.5)*(1-e(tl,2.0,2.5)); f=2.6; arm(.55*math.sin(2*math.pi*f*tl)*a*.6,.05*math.sin(2*math.pi*f*tl)*a,.25*math.cos(2*math.pi*f*tl)*a,.35*math.sin(math.pi*f*tl)*a); s_=e(tl,.45,2.1); WA.set(.3+1.55*s_+.18*math.sin(9*tl)*a,.46,0,.35*math.sin(math.pi*f*tl-.8)*a+1.0*s_,'157' if int(tl*2)%2 else '163',bt(140),(0,0,.36*abs(math.sin(math.pi*f*tl-.5))*a),.16*math.sin(8*tl)*a,.0)
        z=e(tl,3.55,4.15); y_=e(tl,4.55,5.15); EYE.location=(-.7,5.4,mix(-3.5,2.0,z)); EYE.scale=(1.5,)*3; BALL.rotation_euler=(math.radians(4)*y_,0,mix(-1.1,.18,y_)); RDS.default_value=3*(tl>5.2)*(math.sin(2*math.pi*1.4*(tl-5.2))>-.2); show(EYE,z>0)
        far((mix(2.0,2.2,q),0,3.2),mix(-12,-8,q),mix(24,20,q),mix(10.8,10.5,q),(.6,-.6 if tl<4 else mix(-.6,3.5,e(tl,4.1,4.7)),3.8),2.8)
if __name__=='__main__':
    a=ARGV; pct=int(os.environ.get('BL_PCT','100')); out=os.environ.get('BL_OUT','/tmp/bl')
    if a[1]=='still': D=out+'/zstill'; shutil.rmtree(D,ignore_errors=True); F=[float(x) for x in a[2].split(',')]; pct=int(a[3]); spp=int(a[4]) if len(a)>4 else 8; jobs=[(x,f'{D}/t{x:06.2f}.png') for x in F]
    else: D=out+'/fr_hr'; spp=int(a[4]); jobs=[(f/FPS,f'{D}/f{f:04d}.png') for f in range(int(a[2])+int(a[5]),min(int(a[3]),N_),int(a[6]))]
    os.makedirs(D,exist_ok=True); s.render.resolution_x,s.render.resolution_y=1080,1920; s.render.resolution_percentage=pct; s.cycles.samples=spp
    for t,p in jobs:
        if os.path.exists(p): continue
        t0=time.time(); s.frame_set(round(t*FPS)); frame(t); s.render.filepath=p; bpy.ops.render.render(write_still=True); print('FR',p[-9:-4],round(time.time()-t0,2),flush=True)
