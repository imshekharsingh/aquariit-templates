"""Tech reel: why earbuds hush a plane's roar but not a crying baby.
   python3 roar.py still <pose,..> <pct> [spp]      python3 roar.py anim 0 N spp part parts  -> $BL_OUT/fr_*/f0000.png"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from roar_world import *; import lib; from roar_macro import macro
import time
s=lib.reset(1080,1920,8); M=mats(); sc=s.collection; Zv=np.array([0,0,1.]); S01=smooth_np
def clampw(s_,a,b): return np.clip(s_/a,0,1)*np.clip((1-s_)/b,0,1)
# ---- cabin set
C=cabin(M); C['tray'].location.z=-4.6; P=person(M); PX=-1.72; P['root'].location=(PX,0,0); FL=smile(P,M,'flat'); SM=smile(P,M,'smile','pmsmile'); FR=smile(P,M,'frown','pmfrown')
B=baby(M); BR=B['root']; BR.rotation_euler=(0,0,math.pi)
bud=earbud(M); bud.scale=(.20,)*3; bud.parent=P['head']; bud.location=(EARC[0]+.06,EARC[1]-.07,EARC[2]-.06)
EX=np.array([PX+EARC[0]+.02,EARC[1]-.24,EARC[2]+.03])
RP=[(-.15,9.0,2.0),(-.1,4.5,2.7),(-.3,1.2,2.95),(-1.0,-1.0,2.75),(-1.95,-2.0,1.75),(-2.05,-1.75,.55),tuple(EX)]
KP=[(1.74,0,.16),(1.05,-.5,-.10),(.25,-1.1,-.62),(-.65,-1.7,-1.02),(-1.42,-2.0,-.98),(-1.76,-1.75,-.52),tuple(EX)]
LG=dict(key=area('key',(-1.5,-7,5.5),(0,0,0),5,520,(1,.86,.70)),read=area('read',(.6,-1.6,5.2),(.3,0,-1),1.2,120,(1,.72,.42)),win=area('win',(.6,3.4,2.6),(0,-2,-.6),2.2,420,(1,.45,.20),3.2),rim=area('rim',(-4.5,1.6,4.5),(-1.5,0,0),1.6,160,(.35,.55,1.)),out=area('out',(3,2,9),(1,9.5,1),6,1800,(1,.65,.45)))
CAB=list(sc.objects); MOUTH={}; BABY=[o for o in BR.children_recursive if o.type in('MESH','CURVE') and not o.name.startswith(('bface','bmin','btong'))]; TRAY=[o for o in CAB if o.name.startswith(('tray','glass','water'))]
def babymouth(o,laugh=False):
    "mouth shapes are sculpted once each and swapped"
    q=(round(max(0,min(1,o))*8)/8,laugh)
    for k,v in MOUTH.items():
        for x in v: x.hide_render=True
    if q not in MOUTH:
        n=set(bpy.data.objects); 
        for x in ('bface','bmin','btong'):
            if x in bpy.data.objects: bpy.data.objects[x].name='keep'
        B['mk'](q[0],.34 if not laugh else .42,laugh); MOUTH[q]=[x for x in bpy.data.objects if x not in n]
    for x in MOUTH[q]: x.hide_render=False
    CUR['m']=MOUTH[q]
CUR={'m':[]}
# ---- macro set
G=macro(M); TILT=54; G['root'].rotation_euler=(0,math.radians(-TILT),0); RT=np.array(Matrix.Rotation(math.radians(-TILT),3,'Y'))
bgm=mat('bg',(.035,.085,.17),.7); mesh('bg',[(-30,9,-30),(30,9,-30),(30,9,30),(-30,9,30)],[(0,1,2,3)],[bgm])
area('mk',(-3,-6,5),(0,0,-.5),4,480,(1,.88,.74)); area('mr',(4.5,1.5,2),(0,0,-.5),2,200,(1,.45,.20)); area('mt',(-4,3,3),(0,0,-1),2,200,(.35,.55,1)); area('mb',(2.5,5,2),(1.2,9,.5),2,260,(1,.42,.2))
MAC=[o for o in sc.objects if o not in CAB]
BEAD={k:beads(k,M[k],340) for k in('roar','anti','cry')}
cam=camera(60); w=s.world.node_tree.nodes['Background']
def use(cab):
    for o in MAC: o.hide_render=cab
    for o in CAB: o.hide_render=not cab
    for v in MOUTH.values():
        for o in v: o.hide_render=True
    for o in LIDS.values(): o.hide_render=True
    if cab: w.inputs[0].default_value=(.10,.14,.26,1); w.inputs[1].default_value=.55
    else: w.inputs[0].default_value=(.12,.18,.34,1); w.inputs[1].default_value=.6
def strings(**k):
    "k: roar/anti/cry -> list of (points, radius)"
    for n,o in BEAD.items():
        L=k.get(n) or []; p=np.concatenate([a for a,_ in L]) if L else np.zeros((0,3)); r=np.concatenate([np.full(len(a),b) if np.ndim(b)==0 else b for a,b in L]) if L else np.zeros(0); place(o,p,r)
def roarstr(ph,a0=0.,a1=1.,amp=.27,calm=0.):
    p,u=even(RP,lambda s_,l:Zv*(amp*clampw(s_,.05,.16)*(1-calm*S01((s_-.55)/.3))*np.sin(l*3.1-ph))[:,None],.066,a0,a1); return p,.066
def crystr(t,a0=0.,a1=1.,amp=.36,laugh=False):
    if laugh: f=lambda s_,l:Zv*(.16*clampw(s_,.08,.2)*np.sin(l*4.4-t*5))[:,None]
    else: f=lambda s_,l:Zv*(amp*clampw(s_,.10,.22)*zig(l,t*1.6))[:,None]
    p,u=even(KP,f,.062,a0,a1); return p,.062
LIDS={}
def lidset(q,lids):
    "an eyelid that hugs the eyeball at every angle: the shape is cut fresh for each angle and kept"
    P[f'lid{q}'].hide_render=True; c=round(min(1.,lids)*24)/24
    for k,o in LIDS.items():
        if k[0]==q: o.hide_render=True
    a=math.radians(-62+c*70); pu=P[f'pup{q}']; pu.children[0].location.z=.030 if lids<.12 else min(.030,-.125*math.tan(a)-.040-pu.location.z)      # the glint stays under the lid
    if lids<.12: return
    if (q,c) not in LIDS:
        LIDS[q,c]=sculpt('lidx',inter(.012,ell((0,0,0),(.108,.160,.190)),plane((-math.sin(a),0,-math.cos(a)),0)),(-.25,)*3,(.25,)*3,.009,M['skin'],P[f'eye{q}'])
    LIDS[q,c].hide_render=False
def cabpose(baby_up=1.,mouth=1.,laugh=False,shake=0.,look=(0,0),lids=.5,brow=0.,pm='flat',silly=False,lean=0.,bt=0.,tears=True,fan=0.,tilt=0.,pturn=-.12,bturn=.18):
    gone=baby_up<.02; BR.location=(2.72,0,.74-3.0*(1-baby_up)); B['hands'].location=(.89,0,-.955)
    B['head'].location=(.0,0,.03*math.sin(bt*9)); B['head'].rotation_euler=(.03*math.sin(bt*7),-.10*mouth*(0 if laugh else 1)+.03*math.sin(bt*11),.03*math.sin(bt*5)+bturn); babymouth(mouth,laugh)
    for q in(-1,1):
        B[f'tear{q}'].hide_render=not tears; B[f'open{q}'].hide_render=True; B[f'shut{q}'].hide_render=False
        e=P[f'eye{q}']; pu=P[f'pup{q}']; cross=.055 if silly else 0.; yy,zz=look[0]*.036-q*cross,look[1]*.06; pu.location=(.085*math.sqrt(1-(yy/.135)**2-(zz/.165)**2)-.028,yy,zz)     # always on the front of the eye
        lidset(q,lids)
        P[f'brow{q}'].location=(.075*0+P['b0'][q][0],P['b0'][q][1],P['b0'][q][2]+brow*.10)
    for o in BABY:
        if gone or not o.name.startswith(('tear','open')): o.hide_render=gone
    if gone: [setattr(o,'hide_render',True) for o in CUR['m']]
    P['silly'](silly); FL.hide_render=silly or pm!='flat'; SM.hide_render=silly or pm!='smile'; FR.hide_render=silly or pm!='frown'; P['head'].rotation_euler=(0,tilt,pturn); P['root'].location=(PX+lean,0,0); C['fan'].rotation_euler=(0,0,fan)
    bpy.context.view_layer.update(); e_=P['head'].matrix_world@Vector((EARC[0]+.02,EARC[1]-.24,EARC[2]+.03)); RP[-1]=KP[-1]=tuple(e_); KP[0]=tuple(B['head'].matrix_world@Vector((1.0,0,-.50)))
P['b0']={q:tuple(P[f'brow{q}'].location) for q in(-1,1)}
Xv=np.array([1.,0,0]); R1,R2=.085,.072
def macpose(kind,t,a_in=1.,a_anti=1.,a_mix=1.,sync=1.,hit=1.,lag=.55,open_=1.):
    "a_in / a_mix / a_anti: how far each string has grown (0..1). sync 0 = the opposite has not cancelled yet"
    ph=t*7.; X=lambda p:p@RT.T
    vent=X(np.array([[-.42,-.02,.98]]))[0]; O=[vent+np.array(d) for d in((-.10,-.7,-5.2),(-.22,-.7,-2.8),(-.42,-.5,-1.1),(.10,-.02,-.02))]
    base=[(.46,-.10,-.10),(1.4,-.12,-.23),(2.8,-.14,-.42),(4.0,-.16,-.53)]; leak=[(-.75,-.45,2.75),(.10,-.34,1.62),(.72,-.24,.55),(1.35,-.16,-.17),(2.8,-.14,-.42),(4.0,-.16,-.53)]; fin=lambda s_,k:np.clip((1-s_)/k,0,1)
    gb,gl=bez(base)[0],bez(leak)[0]; xb=lambda l:gb(l)[:,0]; xl=lambda l:gl(l)[:,0]; roar=kind=='roar'
    # the wave is a function of the distance into the ear, so the leak and its opposite mirror each other exactly
    f=(lambda x,k=0.:np.sin(x*5.6-ph)) if roar else (lambda x,k=0.:zig(x*1.05,t*1.6-k)); am=.40 if roar else .40; q=lambda x:S01((x-2.7)/.7)*(sync if roar else 0.); col='roar' if roar else 'cry'
    out,_=even(O,(lambda s_,l:Xv*(.26*fin(s_,.22)*np.sin(l*3.6-ph))[:,None]) if roar else (lambda s_,l:Xv*(.30*fin(s_,.22)*zig(l,t*1.6))[:,None]),R1,0.,max(a_in,.01))
    a,ua=even(leak,lambda s_,l:Zv*(am*(.62+.38*S01((xl(l)-.6)/.8))*np.clip(s_/.03,0,1)*fin(s_,.05)*(1-q(xl(l)))*f(xl(l)))[:,None],R2,0.,max(a_mix,.01))
    b,ub=even(base,lambda s_,l:Zv*(-am*np.clip((xb(l)-.46)/.35,0,1)*(1-(S01((xb(l)-2.7)/.7) if roar else 0.))*f(xb(l),lag))[:,None],R2,0.,max((.86 if roar else .72)*a_anti,.005))
    ra=np.full(len(a),R2); rb=np.full(len(b),R2)
    if roar: ra=R2*(1-sync*S01((a[:,0]-2.95)/.6)); rb=R2*(1-S01((b[:,0]-2.95)/.5))
    S_={col:([(out,R1)] if a_in>.01 else [])+([(X(a),ra)] if a_mix>.01 else [])}
    if a_anti>.03: S_['anti']=[(X(b+np.array([0,-.09,0])),rb)]
    strings(**S_); d=.06*math.sin(t*22)*(1-sync)*e(a_mix,.9,1.) if roar else (.11*math.sin(t*41)+.06*math.sin(t*67))*hit
    G['front'].location=(-3.2*open_**2,-4.5*open_,-1.6*open_**2); G['front'].rotation_euler=(.5*open_,0,-.7*open_); [setattr(o,'hide_render',open_>.99) for o in G['front'].children_recursive]
    G['drum'].location=(4.15+d,0,-.545); G['mv'].location=(0,0,(.035*math.sin(ph) if kind=='roar' else .045*math.sin(t*33))*min(1,a_anti))
MC=((1.8,-15.6,2.0),(.78,0,.50),61)
def look(p,t,l): cam.data.lens=l; aim(cam,p,t)
FPS=24; CUT,SKIP=13.35,.55; DUR=27.2-SKIP; N_=round(DUR*FPS)      # the pause after 'fades away' is cut out
def e(t,a,b): return float(S01((t-a)/(b-a)))
def pop(t,a,d=.55):
    "rise with one soft overshoot"
    x=(t-a)/d; return 0. if x<=0 else 1-math.exp(-5.2*x)*math.cos(6.6*x)
def mixv(a,b,k): return tuple(float(x+(y-x)*k) for x,y in zip(a,b))
def camera_move(A,B_,k,t,sh=0.):
    p,q,l=mixv(A[0],B_[0],k),mixv(A[1],B_[1],k),A[2]+(B_[2]-A[2])*k; d=np.array([math.sin(t*1.7)*.02+sh*math.sin(t*53),0,math.cos(t*1.3)*.02+sh*math.sin(t*61)]); look(tuple(np.array(p)+d),tuple(np.array(q)+d*.6),l)
def cryopen(t): return .72+.28*math.sin(t*8.5)*math.sin(t*2.3+1)
def blink(t,*T): return max([0.]+[1-abs(t-x)/.09 for x in T if abs(t-x)<.09])
W0=((.30,-18,.85),(.42,0,.42),56); WINV=((1.9,-9,2.6),(.35,4,2.35),52); EARV=((-3.3,-8.2,.75),(-1.72,-.2,.10),62)
MB=((1.8,-15.6,1.7),(.80,0,.22),61); MB2=((1.5,-13.9,1.6),(.80,0,.32),61)
MC1=((2.3,-15.6,2.6),(1.42,0,1.30),93); MC2=((2.2,-15.6,2.6),(1.46,0,1.38),99); MC3=((2.2,-15.6,2.4),(1.30,0,1.12),86)
CR=((-1.6,-6.6,.9),(1.72,0,.20),43); CR2=((-1.3,-6.0,.8),(1.86,0,.24),43)
FA=((1.5,-8.6,.0),(-1.28,0,-.66),57); FA2=((1.2,-7.8,-.05),(-1.30,0,-.60),57)
END=((.45,-16.8,.8),(.45,0,.38),56); END2=((.45,-13.9,.75),(.52,0,.18),53)
def frame(t):
    if t>=CUT: t+=SKIP
    fan=t*3.2; C['cloudmap'].inputs['Location'].default_value=(t*.022,0,0); hide=lambda v:[setattr(o,'hide_render',v) for o in TRAY]
    buzz=.006*math.sin(t*47); C['glass'].rotation_euler=(.010*math.sin(t*31),.012*math.sin(t*37),0); C['water'].rotation_euler=(.03*math.sin(t*9),.035*math.sin(t*11),0)
    ph=t*7.
    if t<4.0:      # hook: the roar alone, then the baby pops up
        use(True); u=pop(t,.45); j=e(t,.55,.75); st=j*(1-e(t,1.15,1.6))
        cabpose(baby_up=u,mouth=cryopen(t) if t>.55 else .5,bt=t,fan=fan,lids=.52-.50*st-.10*e(t,1.3,1.8)+.5*blink(t,2.3,3.5)+buzz,look=(.25+.75*j,.1),brow=.15+.75*st-.25*e(t,1.3,1.7),pm='flat' if t<.7 else 'frown',tilt=.03*math.sin(t*1.1)-.05*st,pturn=-.12+.05*st)
        strings(roar=[roarstr(ph)],cry=[crystr(t,0.,e(t,.55,1.15)*.999+.001)] if t>.55 else []); camera_move(W0,((.45,-16.6,.8),(.45,0,.38),56),e(t,0,4.0),t); hide(False)
    elif t<7.2:    # follow the roar from the engine to the ear
        use(True); cabpose(baby_up=0.,bt=0,fan=fan,lids=.48+.5*blink(t,6.1),look=(.1,.1),brow=.05,pturn=-.10,tilt=.02*math.sin(t)); strings(roar=[roarstr(ph)]); camera_move(WINV,EARV,e(t,4.9,7.15),t)
    elif t<13.9:   # inside: listen, answer, cancel
        use(False); macpose('roar',t,open_=e(t,7.35,8.15),a_in=e(t,7.3,8.0),a_mix=e(t,7.5,8.75),a_anti=e(t,8.95,10.0) if t>8.95 else 0.,sync=e(t,11.0,12.3)); camera_move(MB,MC1,e(t,8.7,11.0),t) if t<11 else camera_move(MC1,MC2,(t-11)/2.4,t)
    elif t<16.25:  # the cry
        use(True); cabpose(baby_up=1.,mouth=cryopen(t),bt=t*1.1,fan=fan); strings(cry=[crystr(t,amp=.46)]); camera_move(CR,CR2,e(t,13.9,16.3),t); hide(True)
    elif t<19.35:  # the answer is always late
        use(False); macpose('cry',t,a_in=1.,a_mix=e(t,16.25,16.95),a_anti=e(t,17.0,17.6) if t>17.0 else 0.,hit=e(t,16.85,17.05)*(1+.5*e(t,18.2,18.5)),lag=.75+.35*math.sin((t-17)*3.1)); camera_move(MB,MC3,e(t,16.35,18.3),t,.010*e(t,18.2,18.5))
    elif t<21.25:  # so it gets through
        use(True); hide(True); j=e(t,19.4,19.65); sh=.035*math.sin(t*38)*j*(1-.6*e(t,20.3,21.2)); cabpose(baby_up=1.,mouth=cryopen(t),bt=t,fan=fan,lids=.30+.68*j,look=(.6,0),brow=-.55*j,pm='frown',tilt=sh+.10*j,pturn=-.34+sh); strings(cry=[crystr(t,amp=.42)]); camera_move(FA,FA2,e(t,19.35,21.3),t,.008)
    elif t<24.1:   # verdict: calm for the flight, not for the baby
        use(True); hide(False); u=pop(t,22.85); st=e(t,22.95,23.1); cabpose(baby_up=u,mouth=cryopen(t),bt=t,fan=fan,lids=.98*(1-st)+.12*st,look=(.2+.8*st,0),brow=.1+.8*st*(1-e(t,23.4,23.8)),pm='smile' if t<22.98 else 'frown',tilt=.035*math.sin(t*1.8)*(1-st),pturn=-.12)
        strings(roar=[(lambda p,r:(p,r*(1-S01((np.linspace(0,1,len(p))-.62)/.25))))(*roarstr(ph,calm=1.))],cry=[crystr(t,0.,e(t,22.95,23.45)*.999+.001)] if t>22.95 else []); camera_move(W0,((.45,-16.8,.8),(.45,0,.38),56),e(t,21.25,24.1),t)
    else:          # that one's still on you
        use(True); hide(False); sil=t>25.15; h=e(t,25.0,25.35); la=t>25.62; F=25.35
        cabpose(baby_up=1.,mouth=(.75+.25*math.sin(t*15)) if la else (cryopen(t) if t<25.3 else .25),laugh=la,bt=t*(1.25 if la else 1.) if (t<25.3 or la) else 25.3,tears=t<25.7,silly=sil,lids=.0 if sil else .3+.4*blink(t,24.7),brow=.95*h+.12*math.sin(t*9)*h,look=(1.-.4*h,0),lean=.25*h,pturn=-.12-.30*h,bturn=.18+.62*e(t,25.5,25.85),tilt=.07*math.sin((t-25.1)*7)*h,pm='flat',fan=fan)
        RQ=[(lambda p,r:(p,r*(1-S01((np.linspace(0,1,len(p))-.62)/.25))))(*roarstr(ph,calm=1.))]
        if t<F: strings(roar=RQ,cry=[crystr(t)])
        else:      # the cry falls out of the air
            p,r=crystr(F); k=np.arange(len(p)); d=np.maximum(0,t-F-.10*np.abs(np.sin(k*2.4))-.12*k/len(p)); p=p-Zv*(4.9*2.2*d**2)[:,None]; strings(roar=RQ,cry=[(p,r*(p[:,2]>-6))])
        camera_move(END,END2,e(t,24.1,27.2),t)
def shot(path,pct,spp): s.render.resolution_percentage=pct; s.cycles.samples=spp; s.render.filepath=path; q=time.time(); bpy.ops.render.render(write_still=True); return time.time()-q
if __name__=='__main__':
    A=sys.argv; O=os.environ.get('BL_OUT','/tmp')
    if A[1]=='still':
        for x in A[2].split(','): frame(float(x)); print('ST',x,round(shot(f'{O}/s_{x}.png',int(A[3]),int(A[4]) if len(A)>4 else 8),1),flush=True)
    else:
        a,b,spp=int(A[2]),int(A[3]),int(A[4]); part,parts=(int(A[5]),int(A[6])) if len(A)>6 else (0,1); d=f'{O}/fr_roar'; os.makedirs(d,exist_ok=True); pc=int(os.environ.get('BL_PCT',100)); step=int(os.environ.get('BL_STEP',1))
        for f in range(a,min(b,N_),step):
            if f//step%parts!=part or os.path.exists(f'{d}/f{f:04d}.png'): continue
            frame(f/FPS); s.frame_set(f); print('FR',f,round(shot(f'{d}/f{f:04d}.png',pc,spp),2),flush=True)
