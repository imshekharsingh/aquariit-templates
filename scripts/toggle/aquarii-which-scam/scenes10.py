"""Pictures for the padlock film that opens on two addresses (scenes3.py plus spot, nearer, spell). Run by anim.py (film.json names this file)."""
W3=lambda t,c,size,m,cat,al='CENTER': reg(word(t,c,size,m,(math.pi/2,0,0),al,.02),cat,'bw')
X2={'lockshop','seal','far','twins','addr','endlock','spot','nearer','spell'}; LENS.update(spot=56,nearer=56,spell=56,lockshop=63,seal=57,far=57,twins=55,addr=56)
def setg(g,M_):
    for o in dict.fromkeys(g): o.matrix_world=M_@BASEM[o.pass_index]
SC_=lambda k: mathutils.Matrix.Scale(k,4)
SAL=reg(word('SALE',(0,.25,3.22),1.25,orange,(math.radians(78),0,0),ext=.05),'orange','OPEN'); BDG=reg(word('SHOP',(0,-.075,2.24),.52,white,(math.pi/2,0,0),ext=.015),'','name')
# a pipe that letters travel through
PZ=1.80; PX0,PX1=-.95,6.0
PIP=[cyl('pipe',.72,PX1-PX0,((PX0+PX1)/2,0,PZ),(0,math.pi/2,0),white)]+[cyl('mouth',.59,.03,(x_,0,PZ),(0,math.pi/2,0),dark,'navy') for x_ in(PX0-.01,PX1+.01)]
for x_ in(PX0+.06,.2,1.75,3.3,4.7,PX1-.06): PIP.append(tor('ring',.74,.085,(x_,0,PZ),(0,math.pi/2,0),blue,'blue'))
for x_ in(-.35,2.9,5.3): PIP+=[B('leg',(x_,0,.55),(.18,.5,1.1),frame,b=.02)]
LT=[letter(0,0,0,0,0,'pale' if i%2 else 'orange') for i in range(10)]
SLK=LOCK                                                      # the big padlock, used small
def lockcopy():
    g=[]
    for o in LOCK: c=o.copy(); c.data=o.data; bpy.context.collection.objects.link(c); g.append(reg(c,CAT[o.pass_index],NAME[o.pass_index]))
    return g
LK=[lockcopy() for _ in range(5)]
def pageof(x):
    g=[B('pg3',(x,0,1.95),(1.92,.12,3.3),white,b=.03),B('pgb',(x,-.08,3.32),(1.92,.06,.50),mid,b=.01),W3('https://',(x-.36,-.13,3.31),.34,dark,'navy','LEFT'),B('pic',(x,-.08,2.42),(1.5,.05,.90),mid,b=.01),B('btn',(x,-.09,.78),(1.3,.06,.46),orange,'orange',.03)]
    for i,w_ in enumerate((1.45,1.15)): g.append(B('txt',(x-.75+w_/2,-.08,1.62-i*.26),(w_,.03,.09),dark,b=0))
    return g
PX=(-2.12,0,2.12); PGS=[pageof(x) for x in PX]
# two addresses that differ in one letter; the rest is only a pen line, so it is nobody's address
def barof(z,w,cat,m):
    g=[B('bbar',(0,0,z),(5.5,.14,1.0),white,b=.03),W3('https://',(-1.72,-.10,z-.02),.54,dark,'navy','LEFT')]
    for a_,b_ in((-.05,.55),(.68,2.45)): g.append(B('ink',((a_+b_)/2,-.09,z-.04),(b_-a_,.03,.12),dark,b=0))
    k=[cyl('gls',1.02,.08,(1.45,-.42,z-.05),(math.radians(90),0,0),white),tor('glr',1.03,.10,(1.45,-.46,z-.05),(math.radians(90),0,0),m,cat)]
    L_=[W3(x,(0,-.52,z-.07),.86,(m if h else dark),(cat if h else 'navy')) for h,x in enumerate((w[0],w[1],w[2])) for h in [h==1]]
    bpy.context.view_layer.update(); W_l=[o.dimensions.x for o in L_]; X=1.45-(sum(W_l)+.10)/2
    for o,wl in zip(L_,W_l): o.location.x+=X+wl/2; X+=wl+.05
    k+=L_; return g,k
(BA,GA),(BB,GB)=barof(3.45,('sh','o','p'),'blue',blue),barof(1.15,('sh','0','p'),'orange',orange)
# two addresses as large as the picture allows: a padlock and nearly the same word
def bigbar(z,w):
    g=[B('bbg',(0,0,z),(6.0,.16,1.92),white,b=.05),W3('https://',(-1.02,-.13,z+.62),.46,dark,'navy','LEFT'),B('ink',(1.35,-.12,z+.60),(1.5,.03,.11),dark,b=0)]
    L_=[W3(c,(0,-.14,z-.33),1.72,dark,'navy') for c in w]; bpy.context.view_layer.update(); X=-.98
    for o in L_: o.location.x+=X+o.dimensions.x/2; X+=o.dimensions.x+.09
    return g+L_
BGA=bigbar(3.42,'shop'); BGB=bigbar(1.18,'sh0p'); RNG=tor('rng',.70,.10,(0,-.42,0),(math.radians(90),0,0),orange,'orange')
# one address in big letters, checked one by one
SPB=B('spb',(0,0,2.05),(5.7,.16,1.9),white,b=.05); SPL=[W3(c,(x_,-.14,1.98),1.75,dark,'navy') for c,x_ in zip('sh0p',(-.95,.02,1.02,2.02))]
bpy.context.view_layer.update()
# a phone in front of the camera: the shop is what it shows, everything around it stays paper
glow=mat('blank',(1,1,1),.9,emit=1.2,ecol=(1,1,1)); PW,PH=1.22,1.62
PHO=[B('phf',(sx*(PW/2+.03),0,0),(.06,.05,PH+.12),glow,'navy',.015) for sx in(-1,1)]+[B('phf',(0,0,sz*(PH/2+.03)),(PW,.05,.06),glow,'navy',.015) for sz in(-1,1)]
PHO+=[B('phb',(0,0,PH/2-.13),(PW,.03,.26),glow,b=0),W3('https://',(-.36,-.03,PH/2-.135),.18,dark,'navy','LEFT'),B('ink',(.45,-.025,PH/2-.14),(.16,.01,.035),dark,b=0)]
MSK=[box('msk',c,d,glow,0) for c,d in(((-3.05-PW/2,.01,0),(6,.02,12)),((3.05+PW/2,.01,0),(6,.02,12)),((0,.01,3.05+PH/2),(PW+.3,.02,6)),((0,.01,-3.05-PH/2),(PW+.3,.02,6)))]
for o in MSK: o.pass_index=sheet.pass_index; o.hide_render=True
bpy.context.view_layer.update()
MB={o.name:o.matrix_world.copy() for o in MSK}
def extra2(n,m):
    for o in MSK: o.hide_render=n!='lockshop'
    C=m['cat']; m['clean']=m['clean']+[k for k,v in NAME.items() if v in('OPEN',)][-1:]
    if n in('seal','far','twins','addr'): hide(SHOP); hide(NB('pave'),False)
    def man_(o,x,y,d,cat,k=1.45,me=None): put(o,(x,y),d,k,me); C[pi_(o)]=cat
    if n=='lockshop':
        hide(NB('name')); hide([OPN]); hide([SAL,BDG]+LK[0]+PHO+LK[4],False)
        for i,(x,y,c) in enumerate(((-2.1,-3.0,0),(.9,-4.6,1),(2.7,-2.6,0),(-.9,-4.2,1))): man_(DAY[i][0],x,y,(-x*.3,1),'orange' if c else 'pale',1.,(O if c else P)[i%2])
        look((-5.2,-15.5,6.6),(.1,-.3,1.9),.035)
    if n in('seal','far'):
        hide(PIP+LK[0],False); setg(LK[0],TR(1.0,-.95,.55)@SC_(.54)); [hide(g,False) for g in LT]
        man_(DAY[0][0],-2.6,-.2,(1,-.2),'pale',2.2,P[1]); man_(DAY[2][0],2.45,-1.9,(-.45,1),'fake',1.85,P[0]); man_(DAY[3][0],7.35,-.5,(-1,-.3),'pale',2.2,P[1]); hide([QB],False)
        look((-1.6,-13.5,5.0),(.1,0,1.75)) if n=='seal' else look((4.0,-13.5,5.0),(5.55,0,1.9))
    if n=='twins':
        for g in PGS+LK[:3]: hide(g,False)
        for g,x in zip(LK,PX): setg(g,TR(x-.64,-.18,3.13)@SC_(.135))
        for i,x in ((0,PX[0]),(2,PX[2])): man_(DAY[i][0],x+.2,.75,(0,-1),'fake',1.7,P[i%2])
        look((-1.6,-13.5,5.2),(0,0,2.2))
    if n=='addr':
        hide(BA+BB+GA+GB+LK[0]+LK[1],False); setg(LK[0],TR(-2.25,-.22,3.12)@SC_(.21)); setg(LK[1],TR(-2.25,-.22,.82)@SC_(.21)); look((-1.4,-13.5,4.6),(0,0,2.2))
    if n in('spot','nearer'):
        hide(SHOP); hide(NB('pave'),False); hide(BGA+BGB+LK[0]+LK[1],False); setg(LK[0],TR(-2.02,-.25,2.72)@SC_(.46)); setg(LK[1],TR(-2.02,-.25,.48)@SC_(.46)); look((-1.2,-13.5,4.6),(0,0,2.3)); hide([QB] if n=='spot' else [],False)
    if n=='spell':
        hide(SHOP); hide(NB('pave'),False); hide([SPB]+SPL+LK[0],False); setg(LK[0],TR(-2.12,-.25,1.42)@SC_(.42)); look((-1.4,-13.5,4.6),(0,0,2.2)); man_(DAY[0][0],1.0,.7,(0,-1),'fake',1.9,P[0]); man_(DAY[2][0],-2.0,-1.9,(.7,.5),'pale',1.5,P[1])
    if n=='endlock': hide(NB('name')); hide([BDG],False); hide(LK[0],False); setg(LK[0],TR(-3.2,-3.1,.02)@SC_(.74)); cam.data.lens=82
def pose2(n,u,t,k,C,rev,W_,show,walk):
    def stay(l):
        for o in l: rev.pop(pi_(o),None)
    if n=='lockshop':
        for i in range(4):
            o=DAY[i][0]; p0=ST['loc'][pi_(o)].to_2d(); e=Vector((.75*(-1 if i%2 else 1)*(.6+.3*i),-1.6-.35*i)); L=(e-p0).length; walk(o,[p0,e],min(u*.95,L-.01),i*.3,WO if C[pi_(o)]=='orange' else WK)
            if u*.95>=L-.01: o.data=(O if C[pi_(o)]=='orange' else P)[i%2]
        b=W_('so')-.15; q=ez((u-b)/.85); T_=Vector((.1,-.3,1.9)); cam.location=T_+(cam.location-T_)*(1+1.15*(1-q)); v=u>=b+.8
        M_=TR(*cam.location)@cam.rotation_euler.to_matrix().to_4x4()@TR(0,.06-.18*q,-4)@RX(-90)@SC_(.755+.035*ez(u/2.2)+2.7*q*q)
        for o in PHO: o.matrix_world=M_@BASEM[pi_(o)]; o.hide_render=v
        for o in MSK: o.matrix_world=M_@MB[o.name]; o.hide_render=v
        w=max(0,math.sin((u-W_('padlock'))*12))*math.exp(-3*(u-W_('padlock')))*(u>W_('padlock')); setg(LK[4],M_@TR(-.48,-.05,PH/2-.225)@SC_(.060*(1+.9*w))); [setattr(o,'hide_render',v) for o in LK[4]]
        if u>=W_('https'): C[pi_(PHO[5])]='blue'
        z=max(0,1-(u-b-.55)/.28); setg(LK[0],TR(0,-1.05,.12+1.6*z*z)@SC_(.58)); [setattr(o,'hide_render',u<b+.55) for o in LK[0]]
    if n in('seal','far'):
        if n=='far':
            stay([o for o in PIP+LK[0]+sum(LT,[])]+[DAY[0][0],DAY[2][0]]); q=ez((u-.05)/1.0); a=Vector((-1.6,-13.5,5.0)); cam.location=a.lerp(cam.location,q); ta=(Vector((.1,0,1.75))-a).to_track_quat('-Z','Y'); cam.rotation_euler=ta.slerp(ST['crot'],q).to_euler()
        T0=t if n=='seal' else t; sp=1.3; per=.85
        for i,g in enumerate(LT):                              # in on the left, out on the right
            d=((T0/per+i)%10)*sp; x=PX0-1.45+d; 
            vis=x<PX0+.3 and x>PX0-1.4 or x>PX1-.25
            for o in g: o.hide_render=not vis; rev.pop(pi_(o),None)
            z=PZ; y=-.35 if x<PX0-.5 else -.35*max(0,(PX0-x)/.5); r=0
            if x>PX1+.15: f=x-PX1-.15; z=max(.35,PZ-.9*f*f); r=20*min(1,f)
            if x>PX1+1.1:
                for o in g: o.hide_render=True
            setg(g,TR(x,y,z)@RY(r)@mathutils.Matrix.Rotation(math.radians(0),4,'Z')@SC_(.82))
        if n=='seal':
            b=W_('nobody')-.1; QB.hide_render=u<b; rev.pop(pi_(QB),None); QB.scale=(.62,)*3; QB.location=(2.5,-1.9,3.45+1.2*max(0,1-(u-b)/.25)**2)
            o=DAY[2][0]; w=W_('nobody')-.9; o.hide_render=u<w; rev[pi_(o)]=ez((u-w)/.35)
            if u>b: o.location=o.location+Vector((.05*math.sin(t*5),0,0))
        else:
            b=W_('who')-.1; QB.hide_render=u<b; rev.pop(pi_(QB),None); QB.scale=(.8,)*3; QB.location=(7.35,-.6,3.55+1.2*max(0,1-(u-b)/.25)**2)
            if u>=b: C[pi_(DAY[3][0])]='fake'
    if n=='twins':
        a=W_('scam')+.15
        for i in(0,2):
            o=DAY[i][0]; q=ez((u-a-i*.12)/.5); o.location=Vector((PX[i]+.15*(1 if i else -1),0.75,1.2+1.55*q)); rev.pop(pi_(o),None); o.hide_render=u<a+i*.12
            if u>a+.3+i*.12: C[pi_(PGS[i][3])]='fake'
    if n=='addr':
        a=W_('letter')-.15
        for g,b in((GA,a),(GB,a+.32)):
            z=max(0,1-(u-b)/.25)
            for o in g: o.hide_render=u<b; o.location=ST['loc'][pi_(o)]+Vector((1.2*z*z,-.5*z*z,0)); rev.pop(pi_(o),None)
    if n in('spot','nearer'):
        A_,B_=(BGA,LK[0],2.72),(BGB,LK[1],.48); hop=lambda a: .15*math.sin(math.pi*min(1,max(0,(u-a)/.28)))
        def shift(q_,dz,dx=0):
            for o in q_[0]: o.location=ST['loc'][pi_(o)]+Vector((dx,0,dz))
            setg(q_[1],TR(-2.02+dx,-.25,q_[2]+dz)@SC_(.46))
        if n=='spot':
            shift(A_,hop(.12)+hop(1.12)); shift(B_,hop(.62)+hop(1.62)); k_=ez((u-.46)/.26)-ez((u-.96)/.26)+ez((u-1.46)/.26)-ez((u-1.89)/.26); QB.scale=(1.0,)*3; QB.location=(2.42,-1.0,3.0-2.24*k_+.5*math.sin(math.pi*min(1,max(0,k_))))
        else:
            stay(BGA+BGB+LK[0]+LK[1]); b=W_('second')-.10; c=W_('its')-.05; w=W_('zero')-.12; oA,oB=BGA[5],BGB[5]; P0=ST['loc'][pi_(oB)]; B1=lambda a,d: math.sin(math.pi*min(1,max(0,(u-a)/d)))
            shift(A_,0); shift(B_,.18*B1(b,.34)); C[pi_(oA)]='blue' if u>c else 'navy'
            if u>b+.05: C[pi_(oB)]='orange'
            e=1+.30*ez((u-b)/.22)+.12*B1(w,.5); oB.scale=(e,)*3; oB.location=P0+Vector((0,-.35*ez((u-b)/.22),.18*B1(b,.34)+.10*ez((u-b)/.22)+.16*B1(c,.26)+.16*B1(c+.34,.26)+.22*B1(w,.5)))
            oB.rotation_euler=(oB.rotation_euler[0],.10*math.sin(u*9)*(u>b),math.tau*ez((u-w)/.5))
    if n=='spell':
        a=W_('address')-.1; e_=W_('before')+.05; dt=(e_-.25-a)/3; stay(LK[0])
        for i,o in enumerate(SPL):
            s_=a+i*dt; h_=math.sin(math.pi*min(1,max(0,(u-s_)/.32))); o.location=ST['loc'][pi_(o)]+Vector((0,-.1*h_,.34*h_))
            if u>s_+.05: C[pi_(o)]='orange' if i==2 else 'blue'
            if i==2 and u>s_+.32: o.location=o.location+Vector((.07*math.sin((u-s_)*30)*math.exp(-2.2*(u-s_-.32)),0,0))
        o=DAY[0][0]; z=ST['loc'][pi_(o)]; q=ez((u-.35)/.35); r_=max(0,u-a-2*dt-.30); o.location=Vector((z.x+.10*math.sin(u*5)+9*r_*r_,z.y,max(z.z,z.z-.9+2.5*q-14*r_*r_))); rev.pop(pi_(o),None); o.hide_render=u<.35
        o=DAY[2][0]; o.location=ST['loc'][pi_(o)]+Vector((.05*math.sin(u*3),0,.04*abs(math.sin(u*3))))
