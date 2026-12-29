"""Moves the still scenes for a short film. python anim.py lum|id <post folder> <first> <last> <step>. Reads <post>/times.json (film.py times writes it). Out: /tmp/pf/<post>/{lum,id}/0000.png"""
import sys,os,json,math
MODE,POST=sys.argv[1:3]; A0,A1,AK=map(int,sys.argv[3:6]); HERE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; sys.argv=['x',MODE]
exec(open(HERE+''+POST+'/scenes.py').read().split("os.makedirs(os.environ['BL_OUT']+f'/ps/")[0])
if LUM: s.cycles.samples=6
TJ=json.load(open(f'{HERE}{POST}/times.json')); SC=TJ['scenes']; OUT=os.environ['BL_OUT']+f'/{MODE}'; os.makedirs(OUT,exist_ok=True)
ez=lambda x:(lambda v:v*v*(3-2*v))(max(0,min(1,x)))
def step(l,t,ph): i=int(t*9+ph*4)%6; return l[i if i<4 else 6-i]
def along(path,q):
    for a,b in zip(path,path[1:]):
        a,b=Vector(a),Vector(b); L=(b-a).length
        if q<=L: return a+(b-a)*(q/L),(b-a)
        q-=L
    return None,None
plen=lambda p:sum((Vector(b)-Vector(a)).length for a,b in zip(p,p[1:]))
# pictures that only the films have: two letters with one name, a phone, a password field, an address bar
RX=lambda a:mathutils.Matrix.Rotation(math.radians(a),4,'X'); RY=lambda a:mathutils.Matrix.Rotation(math.radians(a),4,'Y'); TR=lambda *p:mathutils.Matrix.Translation(p)
def named(x,z,k=1.58):
    g,M_4,add=big(x,0,z,k,.06,'pale'); w=reg(word('Your shop',(0,0,0),.46,dark,(0,0,0),ext=.012),'navy','nm'); w.matrix_world=M_4@TR(0,-.06*k-.02,-.31*k)@RX(90); return g,w,M_4,add
FK_,FKN,_,_=named(-1.5,1.95); RL,RLN,_mr,_ar=named(1.5,1.95)
RL=list(RL); SEAL=[cyl('seal',.33,.09,(0,0,0),(0,0,0),blue,'blue')]; SEAL[0].matrix_world=_mr@TR(0,-.13,.12)@RX(90)
for c_,d_,a_ in (((-.062,-.125,.060),(.12,.03,.045),40),((.036,-.125,.096),(.24,.03,.045),-48)): SEAL.append(_ar(c_,d_,math.radians(a_),white,''))
QB=reg(word('?',(0,-.4,3.75),1.5,orange,(math.radians(82),0,0),ext=.04),'orange','q'); QR=reg(word('?',(1.12,6.7,2.55),1.15,orange,(math.radians(50),0,math.radians(-12)),ext=.04),'orange','q')
PHB=[B('ph',(-1.65,-.2,1.95),(1.95,.2,3.7),frame,b=.16),B('phs',(-1.65,-.31,1.98),(1.72,.04,3.2),white,b=.06)]
def arc(R_,x,z,m,cat):
    cu=bpy.data.curves.new('arc','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.075; cu.bevel_resolution=4; sp=cu.splines.new('POLY'); sp.points.add(16)
    for i,q in enumerate(sp.points): a=math.radians(45+90*i/16); q.co=(x+R_*math.cos(a),-.38,z+R_*math.sin(a),1)
    cu.materials.append(m); return reg(link(bpy.data.objects.new('arc',cu)),cat,'arc')
WIF=[cyl('dot',.11,.08,(-1.65,-.37,1.62),(math.radians(90),0,0),blue,'blue')]+[arc(R_,-1.65,1.5,blue,'blue') for R_ in(.42,.72,1.02)]; SLH=box('sl',(0,0,0),(.13,.06,2.0),orange,.01); SLH.matrix_world=TR(-1.65,-.48,1.98)@RY(42); reg(SLH,'orange','slash')
PGE=[B('pg',(-1.65,-.36,3.28),(1.5,.05,.3),mid,b=.01),B('pg',(-1.65,-.36,2.55),(1.5,.05,.9),mid,b=.01)]+[B('pg',(-1.65-.75+w_/2,-.36,1.88-i*.22),(w_,.05,.09),dark,b=0) for i,w_ in enumerate((1.45,1.2,1.35))]+[B('pg',(-1.65,-.36,.95),(1.3,.05,.36),orange,'orange',.02)]
PWF=[B('pwf',(0,-.70,1.15),(2.1,.08,.62),white)]+[cyl('pwd',.12,.05,(-.66+i*.44,-.77,1.15),(math.radians(90),0,0),dark) for i in range(4)]
BARN=[B('bbar',(0,-.2,4.75),(4.3,.12,.72),white),B('bico',(-1.8,-.3,4.75),(.2,.05,.2),orange,'orange',.03)]; NSC=reg(word('Not secure',(.2,-.29,4.75),.68,orange,(math.pi/2,0,0),ext=.02),'orange','bw'); YWS=reg(word('yourwebsite.com',(.0,-.29,4.75),.54,blue,(math.pi/2,0,0),ext=.02),'blue','bw')
XL=[]
ZERO=reg(word('0 orders',(1.05,4.15,2.05),.74,orange,(math.radians(62),0,math.radians(-14)),ext=.02),'orange','bw'); ZERO.name='zero'
rf=random.Random(11); FULL=[]
for _ in range(9000):                                        # so many fakes that nobody gets to the counter
    x_,y_=rf.uniform(-1.95,1.95),rf.uniform(2.6,3.7)
    if len(FULL)<60 and all((x_-u)**2+(y_-v)**2>.29**2 for u,v in FULL): FULL.append((x_,y_))
LENS.update(two=60,trays=58,phone=50,pwd=56,lapse=57)
def extra(n,m):                                              # what stands in the film-only scenes
    C=m['cat']; m['clean']=m['clean']+[k for k,v in NAME.items() if v in('nm','bw')]
    if n in('two','trays'): hide(SHOP+NB('pave')); hide(FK_+[FKN]+RL+[RLN],False)
    if n=='two':
        hide(NB('pave'),False); hide([QB],False); put(DAY[0][0],(-2.0,-2.3),(.35,1),1.35,P[0]); C[pi_(DAY[0][0])]='fake'; put(OWN,(1.95,-2.3),(-.3,-1),1.35,OW[1]); look((-1.6,-13.5,4.6),(0,0,1.95),.0)
    if n=='trays':
        hide(SEAL+MAIL2[:12],False); look((-1.6,-13.5,4.9),(0,0,1.75),.0)
        for o in FK_+[FKN]+RL+[RLN]+SEAL: o.location.z+=1.05
    if n=='phone':
        hide(SHOP); hide(PHB+WIF+[SLH]+PGE+BIGC,False); look((-3.4,-13.5,4.8),(0,0,1.9),.0)
        for o in BIGC: l=o.location.copy(); o.scale=(.68,)*3; o.location=Vector((1.65,0,2.05))+(l-Vector((.35,0,1.95)))*.68
    if n=='pwd':
        hide(SHOP); hide(LOCK+PWF,False); hide(LOCK[1:3]); look((-3.6,-13,5.6),(0,0,1.7),.0)
        for i,(x,y) in enumerate(((-2.0,-1.7),(-.5,-2.3),(1.9,-1.8),(1.0,-2.6))): put(DAY[i][0],(x,y),(-x*.3,1),1.15,P[(0,3,0,1)[i]]); C[pi_(DAY[i][0])]='fake'
    if n=='lapse':
        hide([OPN,DWN],False); hide(BL2+XL,False); look((-5.2,-15.5,6.6),(.1,-.3,1.75),-.02)
        for o in dict.fromkeys(BL2+XL): o.matrix_world=TR(-2.1,-3.3,.05)@mathutils.Matrix.Scale(.62,4)@o.matrix_world
    if n=='fakeline':
        hide(QUE+ROPE); hide([ZERO],False); put(QUE[9],(-.35,2.12),(.2,1),1.08,O[0]); C[pi_(QUE[9])]='orange'
        for i,(x,y) in enumerate(FULL): o=MEN[i]['o']; put(o,(x,y),(1.1-x,4.6-y),1.,P[(0,1,3)[i%3]]); C[pi_(o)]='fake'
    if n=='fake':
        cam.data.shift_y=-.012
        for i,(x,y) in enumerate(((-2.6,-3.75),(-.5,-4.2),(1.7,-4.0))): put(QUE[i],(x,y),(-x*.3,1),1.05,O[i%2])
    if n=='slow': hide([DAY[4][0],DAY[5][0]])
    if n=='near': cam.data.shift_y=-.03
    if n=='lock': hide(BARN+[NSC,YWS],False); cam.data.lens=47; look2((-4.2,-13,5.4),(0,0,2.35))
    if n=='racksok': hide([QR],False)
pi_=lambda o:o.pass_index
def look2(p_,t_): cam.location=p_; cam.rotation_euler=(Vector(t_)-Vector(p_)).to_track_quat('-Z','Y').to_euler()
for a_ in(48,-48):
    o=box('xl',(0,0,0),(.32,.06,3.3),orange,.01); o.matrix_world=_m@TR(0,-.34,0)@RY(a_); XL.append(reg(o,'orange','xl'))
PIC=json.load(open(f'{HERE}{POST}/film.json')).get('pictures'); NEW2=bool(PIC)     # a film may bring its own pictures
if NEW2: exec(open(HERE+POST+'/'+PIC).read())
bpy.context.view_layer.update()
for o in OB.values(): o.hide_render=False
bpy.context.view_layer.update()
BASEM={k:o.matrix_world.copy() for k,o in OB.items()}; ST={}
def begin(k):                                                # set the scene once, remember where everything stands
    for i,o in OB.items(): o.matrix_world=BASEM[i].copy()
    bpy.context.view_layer.update(); m=scene(SC[k]['scene']); extra(SC[k]['scene'],m); (extra2(SC[k]['scene'],m) if NEW2 else 0); bpy.context.view_layer.update()
    ST.update(k=k,m=m,loc={i:o.location.copy() for i,o in OB.items()},rot={i:o.rotation_euler.copy() for i,o in OB.items()},vis=[i for i,o in OB.items() if not o.hide_render],me={i:o.data for i,o in OB.items()},cam=cam.location.copy(),crot=cam.rotation_euler.to_quaternion(),lens=cam.data.lens,mw={i:o.matrix_world.copy() for i,o in OB.items()})
    f=cam.matrix_world.to_quaternion()@Vector((0,0,-1)); ST['fwd']=f
def pose(t):
    k=max(i for i,q in enumerate(SC) if q['from']<=t+1e-6 or i==0)
    if ST.get('k')!=k: begin(k)
    S=SC[k]; n=S['scene']; u=t-S['from']; dur=S['to']-S['from']; C=dict(ST['m']['cat']); rev={}; vis=set(ST['vis']); pi=lambda o:o.pass_index
    W_=lambda w,j=0: [q for q in S['w'] if q[0].startswith(w)][j][1]-S['from']
    for i,o in OB.items(): o.hide_render=i not in vis; o.location=ST['loc'][i]
    cam.location=ST['cam']+ST['fwd']*(ez(u/max(dur,.1))*.55); cam.rotation_euler=ST['crot'].to_euler(); cam.data.lens=ST['lens']
    def show(l,a,d=.35,gap=.04):                              # drawn from second a on
        for i,o in enumerate(l):
            if u<a+i*gap: o.hide_render=True
            else: rev[pi(o)]=ez((u-a-i*gap)/d)
    def wait(o,ph): i=pi(o); o.location=ST['loc'][i]+Vector((math.sin(t*2.2+ph*6)*.035,math.sin(t*1.7+ph*9)*.02,0))
    def walk(o,path,q,ph,l):
        p,d=along(path,q)
        if p is None: o.hide_render=True
        else: put(o,p,d,1.,step(l,t,ph))
    men=[m['o'] for m in MEN if pi(m['o']) in vis]+[o for o in QUE if pi(o) in vis]+[o for o,i in DAY if pi(o) in vis]
    for j,o in enumerate(men): wait(o,(j*.37)%1)
    # everything that is new is drawn first; the very first picture stands from the start
    if k: 
        props=[o for i,o in OB.items() if i in vis and i!=pi(sheet) and o not in FL and o not in men]
        for j,o in enumerate(props): rev[pi(o)]=ez((u-.02+(.2 if NEW2 else 0)-j*(.2 if NEW2 else .35)/len(props))/.38)
        for j,o in enumerate(men): rev[pi(o)]=ez((u-(.05 if NEW2 else .25)-(j%23)*.012)/.3)
    if n=='near':                                            # drawn at once, the picture is never empty
        for j,o in enumerate(props): rev[pi(o)]=ez((u+.24)/.38)
        for j,o in enumerate(men): rev[pi(o)]=ez((u+.12)/.3)
    if n=='road':                                            # the shop stays from the scene before, the view glides on
        for o in props+men:
            if o not in(OPN,DAY[2][0]): rev.pop(pi(o),None)
        rev[pi(OPN)]=ez((u+.1)/.35); q=ez(u/.8); p2=Vector((-3.4,-21.5,7.2)); r2=(Vector((0,-4.2,1.2))-p2).to_track_quat('-Z','Y')
        cam.location=p2.lerp(cam.location,q); cam.rotation_euler=r2.slerp(ST['crot'],q).to_euler(); cam.data.lens=44+(ST['lens']-44)*q
    if n in('slow','endfast'): 
        for h,v in((CL[2],1.6),(CL[3],.14)): h.rotation_euler=(math.radians(-10),ST['rot'][pi(h)][1]+t*v,0)
    if n=='slow':                                            # step back: the customers stand far away
        a=W_('it')+.1; q=ez((u-a)/1.0); p2=Vector((-3.4,-21.5,7.2)); r2=(Vector((0,-4.2,1.2))-p2).to_track_quat('-Z','Y')
        cam.location=cam.location.lerp(p2,q); cam.rotation_euler=ST['crot'].slerp(r2,q).to_euler(); cam.data.lens=ST['lens']+(44-ST['lens'])*q
        for i,(x,y,c_) in enumerate(((-1.7,-10.9,0),(1.5,-11.6,1),(-2.2,-8.0,0),(2.6,-8.4,1))):
            o=QUE[i]; put(o,(x,y),(-x*.1,1),1.,(O if c_ else P)[0]); C[pi(o)]='orange' if c_ else 'pale'; wait0=u<a+.55; o.hide_render=wait0; rev[pi(o)]=ez((u-a-.55-i*.06)/.3)
    if n=='two':
        a=W_('write')-.15; rev[pi(FKN)]=ez((u-a)/.95); FKN.hide_render=u<a; b=W_('proof')-.1; z=max(0,1-(u-b)/.25); QB.hide_render=u<b; QB.location=ST['loc'][pi(QB)]+Vector((0,0,2.0*z*z)); rev.pop(pi(QB),None)
        if u>a: o=DAY[0][0]; o.location=o.location+Vector((.10*math.sin(t*9)*(u<a+1.),0,0))
    if n=='trays':
        a=W_('signature')-.15; z=max(0,1-(u-a)/.25)
        for o in SEAL: o.hide_render=u<a; o.location=ST['loc'][pi(o)]+Vector((0,-4*z*z,1.5*z*z)); rev.pop(pi(o),None)
        def fall(l,b,e):
            f=min(1,max(0,u-b)/.38); 
            for o in l: o.location=o.location+Vector((0,0,-e*f*f))
        fall(FK_+[FKN],W_('asks'),1.72); fall(RL+[RLN]+SEAL,W_('usually')-.1,1.55)
    if n=='phone':
        a,b=W_('off')-.05,W_('open')-.05; c=b+.45; show([SLH],a,.25)
        for o in WIF:
            if u>=a+.2: C[pi(o)]=''
            if u>=b: o.hide_render=True
        if u>=b: SLH.hide_render=True
        for i,o in enumerate(PGE): e=b+.1 if i==0 else c+.42*i; o.hide_render=u<e; rev[pi(o)]=ez((u-e)/.3)
        q=int(max(0,u-c)*2.5); BIGC[2].rotation_euler=(0,q*math.pi/6,0); BIGC[3].rotation_euler=(0,math.radians(118)+q*math.pi/72,0)
    if n=='pwd':
        v=(u-.25)%.75; q=int(v/.1) if u>.25 else 0; sh=math.sin(v*42)*.10*(v>.45) if u>.25 else 0
        for i,o in enumerate(PWF[1:]): o.hide_render=q<=i or u<.25; rev.pop(pi(o),None)
        for o in LOCK+PWF: o.location=ST['loc'][pi(o)]+Vector((sh,0,0))
        for o in PWF[1:]:
            if v>.45: C[pi(o)]='orange'
    if n=='lapse':
        a=W_('website')+.05; b=W_('email')-.05; z=max(0,1-(u-a)/.2); OPN.hide_render=u>=a; DWN.hide_render=u<a; DWN.location=ST['loc'][pi(DWN)]+Vector((0,0,.5*z)); rev.pop(pi(DWN),None); show(XL,b,.2,.12)
        if u>=b: C[pi(BL2[0])]=''
    if n=='racksok':
        a=W_('when')+.1; z=max(0,1-(u-a)/.25); QR.hide_render=u<a; QR.location=ST['loc'][pi(QR)]+Vector((0,0,1.6*z*z)); rev.pop(pi(QR),None)
    if n=='lock': 
        a=W_('fix')+.05; NSC.hide_render=BARN[1].hide_render=u>=a+.2; YWS.hide_render=u<a+.2; rev[pi(YWS)]=ez((u-a-.2)/.3)
    if n=='road':
        b=W_('website')+.15; v0=11/max(.5,b-.1)              # the click runs there, and back towards us
        for i in range(5):
            o=DAY[i][0]; p=ST['loc'][pi(o)].to_2d(); q=u*v0*(1 if i in(1,4) else .3); 
            if i in(1,4) and u>b-.1: walk(o,[(.35 if i==1 else -.35,-1.1),p-Vector((0,2)) if i==4 else (-1.0,-12)],(u-b+.1)*4.2,i*.3,WO)
            else: walk(o,[p,(0,-.9)] if i in(1,4) else [p,(0,-.8),(0,.8)],min(q,(p-Vector((0,-.9))).length-.01) if i in(1,4) else q,i*.3,WO if i in(1,4) else WK)
    if n=='clock':
        a=W_('count')-.1; q=int(max(0,u-a)*2.5); BIGC[2].rotation_euler=(0,q*math.pi/6,0); BIGC[3].rotation_euler=(0,math.radians(118)+q*math.pi/72,0)
    if n=='near':
        g=[FARC[i:i+9] for i in range(0,27,9)]; a=W_('copies')-.1; nr=W_('near')-.2
        for j in range(3): show(g[j],a+j*.28,.3,.02)
        far=[(-1.2,-9.4),(.6,-10.2),(.8,-9.2),(2.6,-9.6),(-1.4,-7.4),(1.6,-7.2)]
        for i in range(6):
            o=DAY[i][0]; e=ST['loc'][pi(o)].to_2d()-Vector((.4 if i==3 else 0,0)); s_=Vector(far[i]); q=(u-nr-i*.08)*2.; L=(e-s_).length
            if q<=0: put(o,s_+Vector((math.sin(t*2+i)*.03,0)),(-.1*s_.x,1),1.,(P+O)[i%4] if i not in(1,4) else O[0])
            elif q<L: walk(o,[s_,e],q,i*.3,WO if i in(1,4) else WK)
            else: ST['near']=1; put(o,e,(-1 if i==3 else .2,1) if i!=5 else (-.5,1),1.,P[i%4] if i not in(1,4) else O[0])
    if n=='fake':
        a=W_('arent')-.35
        for j,m in enumerate(MEN):
            if C.get(pi(m['o']))=='fake' and u<a+m['r2']*1.1: C[pi(m['o'])]='pale'
    if n=='hundred':
        a=W_('in')+.35; g=[MEN[i]['o'] for i in range(100) if C.get(pi(MEN[i]['o']))=='fake']
        for j,o in enumerate(g):
            if u<a+j*.045: C[pi(o)]='pale'
    if n=='fakeline': 
        a=W_('buy')-.1; z=max(0,1-(u-a)/.25); o=QUE[9]; ZERO.hide_render=u<a; ZERO.location=ST['loc'][pi(ZERO)]+Vector((0,0,1.4*z*z)); rev.pop(pi(ZERO),None)
        if u<a: o.location=ST['loc'][pi(o)]+Vector((.28*math.sin(u*3.6),.10*math.sin(u*7.2),0)); o.data=step(WO,t,.2)      # looks for a way in, finds none
        else: walk(o,[o.location.to_2d(),(0,.4),(0,-1.4)],(u-a)*.8,.2,WO)
    if n in('gate','endfake'):
        if n=='gate': show(GATE,max(.3,W_('gate')-.5),.3,.05)
        a=(W_('people')-.3) if n=='gate' else .3; pa=[(1.9,-6.2),(.35,-3.6),(0,-2.3),(0,-.6),(0,.9)]; L=plen(pa)
        for i in range(5):
            o=DAY[i][0]
            if n=='endfake': break
            sp=[3.9,2.7,1.9,1.0,.0][i]
            q=sp+max(0,u-a)*1.35; j=q%(L+.4); l=WO if C.get(pi(o))=='orange' else WK
            if u>a: walk(o,pa,j,i*.3,l)
            else: walk(o,pa,sp,i*.3,l); o.data=(O if l is WO else P)[0]; wait0=0
        if n=='gate':                                        # the fakes push at the fence and are sent back
            for j,m in enumerate(MEN):
                o=m['o']
                if C.get(pi(o))=='fake' and u>a: o.location=o.location+Vector((0,.16*max(0,math.sin((t+m['r'])*4.2)),0))
    if n in('mail','mailgood'):
        l=MAIL if n=='mail' else MAIL2; L=[l[12+i:15+i] for i in range(0,27,3)]; keep=4 if n=='mail' else 1; a0=.5
        for j,g in enumerate(L):
            if j<keep: continue
            a=a0+(j-keep)*(.42 if n=='mail' else .34); z=max(0,1-(u-a)/.38); 
            for o in g: o.hide_render=u<a; o.location=ST['loc'][pi(o)]+Vector((0,0,3.6*z*z+(.0))); rev.pop(pi(o),None)
    if n=='unsigned':
        a=W_('needs')-.1; z=max(0,1-(u-a)/.25); QM[0].hide_render=u<a; QM[0].location=ST['loc'][pi(QM[0])]+Vector((0,-3*z*z,2.2*z*z)); rev.pop(pi(QM[0]),None)
    if n=='signed':
        a=W_('signature')-.15; z=max(0,1-(u-a)/.25); g=list(dict.fromkeys(BL2[3:]))
        for o in g: o.hide_render=u<a; o.location=ST['loc'][pi(o)]+Vector((0,-4*z*z,2.0*z*z)); rev.pop(pi(o),None)
    if n=='lock':
        a=W_('fix')+.05; LOCK[3].location=ST['loc'][pi(LOCK[3])]+Vector((0,0,.55*(1-ez((u-a)/.22))))
        if u<a: C[pi(LOCK[0])]='orange'
    if n=='cal':
        dy=[CALN[4+i*4+j] for j in range(4) for i in range(5)]; tg=2*5+3; a=.35; r=W_('address')-.35; q=int((u-a)/max(.1,(r-a))*tg)
        for i,o in enumerate(dy): C[pi(o)]='pale' if i<min(q,tg) else ('orange' if i==tg and q>=tg else '')
        show([CALN[-1]],r,.4)
    if n=='racksok':
        a=W_('backup')-.45; g=RK[1]+LED[1]+W[1]; show(g,a,.25,.012)
        for i,v in CAT.items():
            if v=='led0' and (i+int(t*5))%4==0: C[i]=''
            if v=='led1' and (u<a+.9 or (i+int(t*5))%4==0): C[i]=''
    if n in('check','endcheck'):
        for o in MAG: o.location=ST['loc'][pi(o)]+(Vector((math.sin(t*1.25)*.95-.6,math.cos(t*1.25)*1.0-1.2,0)) if n=='check' else Vector((math.sin(u*1.4)*.8-.6,0,math.sin(u*2.1)*.2)))
        if n=='check':
            for i,v in CAT.items():
                if v in('led0','led1') and (i+int(t*5))%4==0: C[i]=''
    if NEW2 and n in X2: pose2(n,u,t,k,C,rev,W_,show,walk)
    if n.startswith('end'):                                  # a normal day: people keep coming in
        pa=[[(-3.6,-5.0),(-.2,-1.6),(0,.9)],[(3.6,-4.6),(.3,-1.4),(0,.9)]]
        for i in range(7):
            o=DAY[i][0]; p=pa[i%2]; L=plen(p); l=WO if C.get(pi(o))=='orange' else WK; walk(o,p,(u*1.25+i*L/7*1.0+.6*(i%2))%(L+.3),i*.29,l); rev.pop(pi(o),None)
    bpy.context.view_layer.update()
    return dict(ST['m'],t=t,cat=C,rev={i:round(v,3) for i,v in rev.items() if v<1})
for f in range(A0,min(A1,TJ['frames']),AK):
    p=f'{OUT}/{f:04d}.png'
    if os.path.exists(p): continue
    m=pose(f/12); s.render.filepath=p[:-4]+'_.png'; bpy.ops.render.render(write_still=True)
    if not LUM: json.dump(m,open(p[:-4]+'.json','w'))
    os.rename(p[:-4]+'_.png',p)
