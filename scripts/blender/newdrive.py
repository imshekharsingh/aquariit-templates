"""New laptop, or just a new drive?  A laptop, a hard drive with its lid off and the swap, on the teal desk.
python newdrive.py still <t,..> <pct> <spp>   |   python newdrive.py anim <first> <end> <spp> [part parts]"""
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import refurb as rf; from refurb import *
pb=rf.pb; pb.UI=os.path.join(HERE,'gear','nd')
SH=dict(hook=(0,4.),disk=(4.,10.),race=(10.,16.),check=(16.,21.),swap=(21.,27.),send=(27.,30.)); END=30.
T=dict(read=(5.6,7.3,9.0),count=(10.4,15.3),fill=(17.6,18.2),tick=19.3,clicks=(1.1,1.9,2.25),out=(22.1,23.7),put=(23.5,25.1),on=28.,glide=(16.4,18.3))
def e_(t,p): return e(t,*p)
LW,LD=30.,20.4
# ---- the laptop: 30 x 20 cm, hinge at the back
def screen(lo,hi,num=False,ring=True,grey=False,z=1.3):
    "lid standing up; picture level socket (0 = first picture, 1 = second), number socket and the turning ring"
    M=pb.M; S=empty('lid'); a=slab('lb',LW,19.6,.45,1.1,M['alu'],None,.10); a.parent=S; g=slab('lg',LW-.3,19.3,.06,.95,M['glass'],None,.02); g.location=(0,0,.44); g.parent=S
    m,L=pb.wipe('scr_'+lo+hi,lo,hi,emit=.55); m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.22; p=slab('pic',28.6,18.,.004,.5,m,m,0); p.location=(0,.25,.51); p.parent=S; R=V=None
    if ring:
        R=tube('ring',[(4.7*math.cos(q),4.7*math.sin(q),0) for q in np.radians(np.linspace(0,285,90))],.26,pb.mat('ringm',(1,.2,.02),.5,ecol=(1.,.22,.02),emit=1.5) if not grey else pb.mat('ringg',(.35,.42,.45),.5,ecol=(.35,.42,.45),emit=.5)); R.location=(0,-2.2 if num else .25,.62); R['z']=z if num else 1.; R.parent=S
    if num:
        q=pb.mat('num',(0,0,0),.5); k=N(q); uv=k.n('ShaderNodeSeparateXYZ',{0:k.n('ShaderNodeTexCoord').outputs['UV']}); vv=k.n('ShaderNodeValue'); V=vv.outputs[0]; V.default_value=0.
        n=k.math('FLOOR',k.math('ADD',V,.01)); c=k.math('MODULO',n,8.); r=k.math('FLOOR',k.math('DIVIDE',n,8.)); x=k.math('DIVIDE',k.math('ADD',uv.outputs[0],c),8.); y=k.math('DIVIDE',k.math('ADD',uv.outputs[1],k.math('SUBTRACT',5.,r)),6.); im=imgnode(k,'count',k.n('ShaderNodeCombineXYZ',{0:x,1:y}).outputs[0])
        k.b.inputs['Base Color'].default_value=(1,.98,.94,1); k.b.inputs['Emission Color'].default_value=(1,.98,.94,1); k.b.inputs['Emission Strength'].default_value=.7; k.l(im,k.b.inputs['Alpha']); w=slab('numq',8.4,5.25,.002,.01,q,q,0); w.location=(.1,-2.2,.56); w.scale=(1.3,1.3,1); w.parent=S; w.visible_shadow=False
    return S,L,V,R
def laptop(lo='st_d',hi='dk',num=False,ring=True,tilt=16,grey=False):
    M=pb.M; H=empty('lap'); b=slab('base',LW,LD,1.25,1.2,M['alu'],None,.18); b.location=(0,0,.15); b.parent=H; w=slab('well',26.6,9.7,.02,.5,M['inkm'],None,0); w.location=(0,3.6,1.40); w.parent=H
    cap=rbox('k',1.62,1.55,.16,.22,M['ink'],.05); me=cap.data; cap.hide_render=True
    def key_(x,y,sx=1.):
        o=link(bpy.data.objects.new('k',me)); [setattr(o.modifiers.new('b','BEVEL'),a,v) for a,v in()]; o.scale=(sx,1,1); o.location=(x,y,1.42); o.parent=H
    for r in range(4): [key_((c-6.5)*1.88,7.2-r*1.88) for c in range(14)]
    for x,sx in((-11.3,1.9),(-7.6,1.9),(0,6.2),(7.6,1.9),(11.3,1.9)): key_(x,7.2-4*1.88,sx)
    p=slab('pad',9.6,5.6,.02,.5,pb.mat('padm',(.70,.70,.70),.38,1.),None,0); p.location=(0,-6.2,1.395); p.parent=H
    for sx in(-1,1): h=tube('hin',[(sx*10-1.6,9.9,1.35),(sx*10+1.6,9.9,1.35)],.32,M['ink']); h.parent=H
    S,L,V,R=screen(lo,hi,num,ring,grey); S.parent=H; a=math.radians(90-tilt); S.rotation_euler=(a,0,0); S.location=(0,10.1+9.9*math.cos(a),1.5+9.9*math.sin(a)); return H,L,V,R
# ---- the hard drive, 7 x 10 x 1 cm, lid off
PC=np.array((0.,1.45)); PV=np.array((2.25,-3.15)); AL=4.35; D_=PC-PV; DD=float(np.hypot(*D_)); BA=math.atan2(D_[1],D_[0]); OM=2*math.pi*.42
def armang(r): return BA+math.acos((AL*AL+DD*DD-r*r)/(2*AL*DD))
def headat(r): a=armang(r); return PV+AL*np.array((math.cos(a),math.sin(a)))
def hdd():
    M=pb.M; H=empty('hdd'); al=grain(pb.mat('cast',(.46,.48,.50),.42,1.),30,.12,.004); f=tray('hb',7.,10.,.95,.35,.17,al,pb.mat('hin_',(.055,.065,.07),.45,.6),.05); f.parent=H
    m=pb.mat('plat',(.90,.90,.89),.16,1.,aniso=.6); P=empty('pl'); P.parent=H; P.location=(*PC,.62); a=lathe('pd',[(.95,0),(3.24,0),(3.25,.01),(3.25,.07),(3.24,.08),(.95,.08)],m=m,seg=256); a.parent=P
    h=lathe('hub',[(0,-.4),(.98,-.4),(.98,.16),(.92,.20),(.52,.20),(.50,.15),(0,.15)],m=M['steel'],seg=96); h.parent=P
    for i in range(6): c=lathe('hs',[(0,.19),(.10,.19),(.10,.24),(.05,.24),(.04,.215),(0,.215)],m=M['ink'],seg=20); q=math.radians(i*60); c.location=(.72*math.cos(q),.72*math.sin(q),0); c.parent=P
    A=empty('arm'); A.parent=H; A.location=(*PV,.70); hb=lathe('ah',[(0,-.35),(.62,-.35),(.62,.14),(.56,.18),(.22,.18),(.20,.13),(0,.13)],m=M['steel'],seg=72); hb.parent=A
    v=[(.2,.52,0),(1.6,.34,0),(3.2,.15,0),(AL-.12,.08,0),(AL-.12,-.08,0),(3.2,-.15,0),(1.6,-.34,0),(.2,-.52,0)]; n=len(v); ar=mesh('ab',v+[(x,y,.09) for x,y,_ in v],[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],[M['alu']],smooth=False); bev(ar,.02); ar.parent=A; ar.location=(0,0,.06)
    hd=rbox('hd',.26,.22,.07,.03,M['ink'],.015); hd.location=(AL,0,.035); hd.parent=A
    k=rbox('coil',1.5,1.25,.12,.3,M['copper'],.04); k.location=(-1.05,0,0); k.parent=A
    mg=slab('mag',2.3,1.7,.22,.5,M['steel'],None,.05); mg.location=(2.0,-4.0,.80); mg.scale=(.9,.62,1); mg.parent=H
    b=slab('ram',2.6,2.3,.06,.12,M['pcb'],None,.01); b.location=(-1.7,-3.4,.30); b.parent=H; c=slab('chip',1.2,1.2,.12,.05,M['ink'],None,.02); c.location=(-1.8,-3.3,.36); c.parent=H
    for x,y in((-3.05,4.55),(3.05,4.55),(-3.05,-4.55),(3.1,-1.4),(-3.1,-1.6)): o=lathe('sc',[(0,.9),(.17,.9),(.17,.98),(.08,.98),(.07,.94),(0,.94)],m=M['ink'],seg=24); o.location=(x,y,0); o.parent=H
    return H,P,A
def ssd():
    H=empty('ssd'); b=slab('sb',7.,10.,.7,.35,grain(pb.mat('sbm',(.020,.030,.036),.45,.7),40,.1,.003),None,.06); b.parent=H; l=slab('sl',5.6,6.4,.01,.25,pb.M['orange'],tmat('lss','l_ssd',.45,.2),0); l.location=(0,.6,.70); l.parent=H; return H
def arrow():
    "the mouse pointer, lying on the screen"
    v=[(0,0),(0,-1.9),(.45,-1.5),(.78,-2.2),(1.1,-2.05),(.8,-1.38),(1.38,-1.35)]; n=len(v); o=mesh('ar',[(x,y,0) for x,y in v]+[(x,y,.06) for x,y in v],[tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],[pb.mat('arw',(1,.98,.94),.5,ecol=(1.,.98,.94),emit=.9)],smooth=False); return o
def s_hook():
    "the pointer clicks an app three times and nothing answers"
    scene(); light(k=1.9); H,L,V,R=laptop('st_d','dk'); L.default_value=0.; H.rotation_euler=(0,0,.20); A=arrow(); A.parent=R.parent; R.location=(0,1.3,.62)
    def f(t):
        R.rotation_euler=(0,0,-5.2*t); u=e(t,.1,.95); A.location=(5.5-5.4*u,-1.-5.0*u,.60); k=1-.22*sum(math.exp(-((t-a)/.07)**2) for a in T['clicks']); A.scale=(1.35*k,1.35*k,1)
        shoot((-5+4*e(t,*SH['hook']),-84,40),(1.4,1.5,7.8),60,(0,8,10),.7,-3); return [cam_(),R,A],[]
    return f
def s_disk():
    scene(); light(k=.8); sb=pb.area('soft',(-1.5,17,15),(0,1.5,.6),15,800,(1.,.93,.84),11); H,P,A=hdd(); H.rotation_euler=(0,0,-.12); RR=(2.75,1.75,2.35); G=[]; E=[]
    for i,(r,t0) in enumerate(zip(RR,T['read'])):
        h=headat(r)-PC; a=math.atan2(h[1],h[0])-OM*t0; w=.85/r; q=np.linspace(-w/2,w/2,24); v=[((r+s_)*math.cos(a+x),(r+s_)*math.sin(a+x),.084) for s_ in(-.13,.13) for x in q]; m=pb.mat(f'bit{i}',(1,.20,.02),.4,ecol=(1.,.25,.03),emit=.25); o=mesh('bit',v,[(j,j+1,24+j+1,24+j) for j in range(23)],[m]); o.parent=P; E.append(principled(m).inputs['Emission Strength'])
    ts=[4.]+[x for t0 in T['read'] for x in(t0-.95,t0-.65,t0+.12)]+[10.]; rs=[1.3]+[x for i,r in enumerate(RR) for x in((RR[i-1] if i else 1.3),r,r)]+[RR[-1]]; rk=spline(ts,rs)
    def f(t):
        P.rotation_euler=(0,0,OM*t); A.rotation_euler=(0,0,armang(float(rk(t))))
        for x,t0 in zip(E,T['read']): x.default_value=.25+2.2*e(t,t0-.05,t0+.1)
        u=e(t,*SH['disk']); shoot((-5+3.5*u,-19.5+1.5*u,19.5-1.*u),(.3,.2,.5),62,(0,.4,.7),.30,-5); return [cam_(),P,A],E
    return f
def s_race():
    "only the two screens, one above the other, both started at the same moment"
    scene(); light(k=2.2); Q=[]
    for lo,hi,z,g in(('st_h','dk_h',33.6,True),('st_s','dk_s',12.,False)): S,L,V,R=screen(lo,hi,True,True,g); S.rotation_euler=(math.radians(84),0,0); S.location=(0,6 if g else 4,z); Q.append((L,V,R,47 if g else 16))
    a,b=T['count']; r=(b-a)/47
    def f(t):
        n=max(0,(t-a)/r); q=[]
        for L,V,R,lim in Q: V.default_value=min(lim,n); d=e(t,a+lim*r,a+lim*r+.3); L.default_value=d; R.rotation_euler=(0,0,-5.2*t); k=max(.001,1-d)*R['z']; R.scale=(k,)*3; q+=[V,L]
        shoot((-7+5*e(t,*SH['race']),-104,34),(0,4,20),60,(0,4,20),.8,-1.5); return [cam_()]+[x[2] for x in Q],q
    return f
def s_check():
    "the whole laptop first, then one slow glide to the lines that matter: HDD, then SSD"
    scene(); light(k=1.9); H,L,V,R=laptop('tm_b','tm_g',ring=False); L.default_value=1.; H.rotation_euler=(0,0,-.10); g=T['glide']
    def f(t):
        L.default_value=1-.545*e(t,*T['fill'])-.455*e(t,T['tick'],T['tick']+.45); u=e(t,*g); x=.35*(t-SH['check'][0])
        p=np.array((5-x,-90,43))*(1-u)+np.array((3.-x,-69,34))*u; q=np.array((1.2,1.5,7.8))*(1-u)+np.array((1.5,8.,8.6))*u; shoot(tuple(p),tuple(q),60,(0,12,11),.6,2*(1-u)); return [cam_()],[L]
    return f
def under():
    "the laptop on its lid with the bottom panel off: battery, fan, board and the bay for the drive"
    M=pb.M; H=empty('un'); a=slab('lidd',LW,19.6,.5,1.1,M['alu'],None,.1); a.parent=H; f=tray('ub',LW,LD,1.4,1.2,.35,M['alu'],M['inkm'],.10); f.location=(0,0,.55); f.parent=H; z=.92
    def put(o,x,y,zz=0): o.location=(x,y,z+zz); o.parent=H; return o
    for i in range(3): put(slab('bt',5.6,7.2,.62,.3,M['ink'],None,.10),-11.2+i*5.85,-5.7)
    put(slab('mb',17.,8.2,.12,.3,M['pcb'],tmat('mbt','board',.35,.5),.02),-1.2,4.9); put(slab('cp',3.2,3.2,.3,.15,M['copper'],None,.05),1.6,5.2,.14); put(slab('ic',2.0,2.0,.2,.08,M['ink'],None,.03),-4.6,5.6,.14); put(slab('ic',1.6,2.6,.2,.08,M['ink'],None,.03),-7.2,3.2,.14)
    c=tube('hp',[(1.6,5.2,z+.52),(4.5,6.6,z+.52),(8.,7.6,z+.52),(11.5,7.4,z+.52)],.24,M['copper'],16); c.parent=H
    put(lathe('fan',[(2.55,0),(2.85,0),(2.85,.6),(2.55,.6)],m=M['steel'],seg=96),10.6,3.9); put(lathe('fh',[(0,.1),(.9,.1),(.9,.5),(0,.5)],m=M['ink'],seg=48),10.6,3.9)
    for i in range(17): q=i*2*math.pi/17; o=rbox('bl',1.5,.07,.4,.02,M['ink'],0); put(o,10.6+1.65*math.cos(q),3.9+1.65*math.sin(q),.1); o.rotation_euler=(0,0,q+.5)
    put(slab('bay',7.5,10.4,.03,.3,pb.mat('baym',(.13,.15,.16),.4,.8),None,0),9.6,-4.7+.2); put(rbox('sata',4.2,.5,.55,.08,M['ink'],.03),9.6,.95); return H
def lid_():
    "the drive as you hold it, closed"
    M=pb.M; H=empty('hc'); b=slab('hcb',7.,10.,.95,.35,grain(pb.mat('cast2',(.52,.54,.56),.38,1.),30,.1,.003),None,.07); b.parent=H; l=slab('hl',5.6,6.4,.01,.25,M['cream'],tmat('lhd','l_hdd',.5,.1),0); l.location=(0,.6,.95); l.parent=H; return H
BAY=np.array((9.6,-4.5,.98))
def s_swap():
    scene(); light(k=1.9); U=under(); A=lid_(); B=ssd()
    def f(t):
        u=e_(t,T['out']); A.location=(BAY[0]+22*max(0,u-.2)**1.5,BAY[1]-2*u,BAY[2]+7*math.sin(math.pi*min(1,u*.8))); A.rotation_euler=(0,.16*math.sin(math.pi*u),0)
        v=1-e_(t,T['put']); B.location=(BAY[0]+22*max(0,v-.2)**1.5,BAY[1]-3*v,BAY[2]+6*math.sin(math.pi*min(1,v*.8))); B.rotation_euler=(0,.16*math.sin(math.pi*v),0)
        shoot((-1+3*e(t,*SH['swap']),-52,62),(4.2,-1.5,1.),60,(6,-4,1.5),.6,-3); return [cam_(),A,B],[]
    return f
def s_send():
    scene(); light(k=1.9); H,L,V,R=laptop(); H.rotation_euler=(0,0,.20)
    def f(t):
        d=e(t,T['on'],T['on']+.3); L.default_value=d; R.scale=(max(.001,1-d),)*3; R.rotation_euler=(0,0,-5.2*t); shoot((3-2*e(t,*SH['send']),-90,43),(1.6,1.5,7.8),60,(0,8,10),.7,3); return [cam_(),R],[L]
    return f
pb.UP.update({k:.08 for k in SH}); pb.UP.update(disk=.115,check=.15); pb.SH=SH; pb.T=T; rf.SH=SH; rf.T=T
for n_ in SH: setattr(pb,'s_'+n_,globals()['s_'+n_])
if __name__=='__main__':
    pb.clock_from(os.path.splitext(os.path.abspath(__file__))[0]+'.clock.json'); a=sys.argv[1:]; base=os.environ.get('BL_OUT','/tmp/w7')
    if a[0]=='still': shutil.rmtree(f'{base}/still',ignore_errors=True); run([round(float(x)*FPS) for x in a[1].split(',')],f'{base}/still',int(a[2]),int(a[3]))
    else: p,n=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); run(range(int(a[1])+p,int(a[2]),n),f'{base}/fr_newdrive',int(os.environ.get('BL_PCT','100')),int(a[3]))
