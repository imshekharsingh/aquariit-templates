"""A copy of a shop: the front is only a board, and it falls over."""
exec(open(HERE+POST+'/common.py').read())
CP={'pair','twoaddr','typed','card'}; X2=CP|{'facade','endcopy'}; LENS.update({k:63 for k in CP}); LENS.update(facade=65,endcopy=50); XZ=(math.radians(90),0,0)
def shoe(x,y,z,w):                                             # a trainer from the side: body and white sole
    K=[(-.47,-.09),(-.49,.10),(-.44,.34),(-.36,.36),(-.28,.27),(-.18,.27),(-.08,.37),(.02,.33),(.14,.17),(.32,.12),(.46,.04),(.49,-.09)]; p=[]
    for i in range(len(K)-1):
        a,b,c,d=[Vector(K[min(max(j,0),len(K)-1)]) for j in(i-1,i,i+1,i+2)]
        for q in range(5): v=q/5; p.append(.5*(2*b+(c-a)*v+(2*a-5*b+4*c-d)*v*v+(3*b-a-3*c+d)*v**3))
    p.append(Vector(K[-1])); bm=bmesh.new(); bm.faces.new([bm.verts.new((x+w*q.x,y,z+w*q.y)) for q in p][::-1]); me=bpy.data.meshes.new('sh'); bm.to_mesh(me); me.materials.append(orange)
    return [reg(link(bpy.data.objects.new('sh',me)),'orange','sh'),B('so',(x,y,z-w*.14),(w*1.04,.02,w*.11),glow,'',.01)]
def front(w=2.45):                                             # one shop front, foot on z 0, facing the viewer
    g=[B('fb',(0,0,1.45),(w,.10,2.9),glow,'',.02),B('fs',(0,-.09,2.52),(w-.16,.08,.58),blue,'blue',.02),W3('SHOES',(0,-.15,2.51),.52,white,'')]
    n=6; g+=[B('fa',(-w/2+.08+(i+.5)*(w-.16)/n,-.24,2.06),((w-.16)/n,.34,.10),orange if i%2 else glow,'orange' if i%2 else '',.01) for i in range(n)]
    g+=[B('fd',(.62,-.07,.78),(.80,.06,1.52),mid,'pale',.02),cyl('fk',.05,.05,(.36,-.13,.78),XZ,dark,'navy'),B('fw',(-.42,-.07,1.10),(1.06,.06,.92),mid,'pale',.01)]
    for x in(-.68,-.17): g+=shoe(x,-.13,.90,.44)
    return g
FA,FB=front(),front(); BODY=[B('bd',(0,1.05,1.40),(2.40,1.95,2.8),glow,'',.02)]
PRP=[B('pr',(sx*.8,.55,.75),(.09,.09,1.9),dark,'navy',0) for sx in(-1,1)]
NT=[[B('nt',(0,0,0),(.62,.03,.34),mid,'pale',.01),cyl('nc',.095,.02,(0,-.03,0),XZ,blue,'blue')] for _ in range(3)]
BAG=[B('bg',(0,0,0),(.72,.34,.62),orange,'orange',.12)]
FC=front(); CPS=[FB,FC]
def page(price,pc,adr,ac):                                     # the shop's page, 1.34 wide, 1.74 high
    g=[B('pf',(sx*(PW/2+.03),0,0),(.06,.05,PH+.12),glow,'navy',.015) for sx in(-1,1)]+[B('pf',(0,0,sz*(PH/2+.03)),(PW,.05,.06),glow,'navy',.015) for sz in(-1,1)]+[B('ps',(0,.03,0),(PW,.02,PH),glow,b=0)]
    top=[B('ab',(0,-.01,.655),(1.17,.03,.27),glow,'',.05)]+([W3(adr,(0,-.04,.65),.152,blue if ac=='blue' else orange,ac)] if adr else [])
    body=[B('sg',(0,-.01,.375),(1.10,.03,.24),blue,'blue',.01),W3('SHOES',(0,-.04,.37),.19,white,''),B('ph',(0,-.005,.03),(1.10,.02,.42),mid,'pale',.01)]
    for x in(-.27,.27): body+=shoe(x,-.03,0,.46)
    body+=[W3(price,(-.26,-.03,-.42),.27,orange if pc=='orange' else dark,pc),B('by',(.29,-.01,-.42),(.46,.03,.24),blue,'blue',.02),W3('Buy',(.29,-.04,-.425),.15,white,''),B('ln',(0,-.01,-.65),(1.0,.02,.05),mid,'',0)]
    return g,top,body
G1=page('60','navy','shoes.example','blue'); G2=page('19','orange','shoes-sale.example','orange'); G3,G4=[page('19','orange','','orange') for _ in(0,1)]; HL=[[B('hl',(0,.0,.375),(1.19,.02,.33),orange,'orange',.02),B('hl',(0,.005,.03),(1.19,.02,.51),orange,'orange',.02)] for _ in(0,1)]; TYP=[W3('shoes.example'[:i+1],(-.53,-.045,.65),.20,blue,'blue','LEFT') for i in range(13)]
BIGA=[[B('ba',(0,0,0),(1.62,.05,.34),m,c,.05),B('bb',(0,-.035,0),(1.54,.03,.26),glow,'',.04),W3(a_,(0,-.06,-.005),z_,m,c)] for m,c,a_,z_ in((blue,'blue','shoes.example',.19),(orange,'orange','shoes-sale.example',.155))]
AVT=[B('av',(0,0,0),(1.10,.05,.52),orange,'orange',.04),B('aw',(0,-.035,0),(1.02,.03,.44),glow,'',.03),W3('ADVERT',(0,-.06,.09),.15,orange,'orange'),W3('SHOES -70%',(0,-.06,-.10),.14,dark,'navy')]; AVX=[]
for a_ in(28,-28): o=box('ax',(0,0,0),(1.25,.03,.075),orange,.01); o.matrix_world=TR(0,-.11,0)@RY(a_); AVX.append(reg(o,'orange','ax'))
CRD=[B('cd',(0,0,0),(1.40,.05,.86),blue,'blue',.07),B('cc',(-.42,-.035,.08),(.24,.03,.18),orange,'orange',.03),B('cs',(0,-.03,-.20),(1.10,.02,.05),glow,'',0),B('cs',(-.20,-.03,-.31),(.70,.02,.05),glow,'',0),W3('CARD',(.38,-.04,.26),.15,white,'')]
NB_=[[B('nt',(0,0,0),(.42,.02,.23),mid,'pale',.006),cyl('nc',.062,.012,(0,-.018,0),XZ,blue,'blue')] for _ in range(8)]
bpy.context.view_layer.update()
def extra2(n,m):
    for o in MSK: o.hide_render=True
    C=m['cat']; hide(SHOP)
    if n in CP:
        hide(NB('pave')); look((-1.6,-13.5,5.0),(0,0,1.75),.035)
        if n in('pair','twoaddr'): hide(sum(G1+G2+tuple(HL),[]),False)
        if n=='twoaddr': hide(sum(BIGA+list(G3+G4),[]),False)
        if n=='typed': hide(G1[0]+G1[1][:1]+G1[2]+TYP+AVT+AVX,False)
        if n=='card': hide(CRD+sum(NB_,[]),False)
        return
    hide(NB('pave'),False)
    if n=='endcopy':
        hide(FA+BODY+FB+FC,False); look((-1.3,-13.5,5.6),(0,0,1.35))
        for i in range(4): o=DAY[i][0]; put(o,(0,-3),(1,0),1.5,(WO if i%2 else WK)[0]); C[pi_(o)]='orange' if i%2 else 'pale'
        return
    def man_(o,x,y,d,cat,k=1.45,me=None): put(o,(x,y),d,k,me); C[pi_(o)]=cat
    hide(FA+FB+BODY+PRP+BAG+[QB],False); [hide(g,False) for g in NT]; look((-1.3,-13.5,5.2),(-.08,0,1.12))
    man_(DAY[0][0],-.15,-2.0,(1,.55),'pale',1.65,P[0]); man_(DAY[2][0],1.75,1.1,(-.6,-1),'fake',1.65,P[1])
def pose2(n,u,t,k,C,rev,W_,show,walk):
    def stay(l):
        for o in l: rev.pop(pi_(o),None)
    def at(up,x,sc): return TR(*cam.location)@cam.rotation_euler.to_matrix().to_4x4()@TR(x,up,-4)@RX(-90)@SC_(sc)
    def sh(a,k_=1.): return k_*math.sin((u-a)*42)*math.exp(-6*(u-a)) if u>a else 0
    if n in('pair','twoaddr'):
        Z=.555; ML=at(.065,-.41,Z)@RY(.9*math.sin(t*1.6)); q=1 if n=='twoaddr' else ez((u-W_('copy')+.45)/.40); MR=at(.065-.0,-.41+.82*q,Z)@TR(0,-.10*(q<1),0)@RY(7*math.sin(math.pi*q)+.9*math.sin(t*1.8+1)); g1,g2=sum(G1,[]),sum(G2,[]); setg(g1,ML); setg(g2,MR); stay(g1+g2)
        if n=='pair':
            [setattr(o,'hide_render',q<=0) for o in g2]
            nm,ph,lo=W_('name')-.12,W_('photos')-.12,W_('lower')-.10          # each thing lights up on both pages as it is named
            for G,M,H in((G1,ML,HL[0]),(G2,MR,HL[1])):
                for k_,(a,b,ix,c) in enumerate(((nm,ph,(0,1),(0,.375)),(ph,lo,(2,3,4,5,6),(0,.03)))):
                    on=a<=u<b; p=1+(.10+.07*abs(math.sin((u-a)*7)))*min(1,max(0,(u-a)/.10)) if on else 1; T=M@TR(c[0],-.07*on,c[1])@SC_(p)@TR(-c[0],0,-c[1])
                    for i in ix: o=G[2][i]; o.matrix_world=T@BASEM[pi_(o)]
                    h=H[k_]; h.matrix_world=T@BASEM[pi_(h)]; h.hide_render=not on; rev.pop(pi_(h),None)
            v=min(1,max(0,(u-lo)/.26)); z=.9*(1-v**2)+.10*abs(math.sin((u-lo-.26)*14))*math.exp(-6*(u-lo-.26))*(v>=1); p=1+.7*(1-v)+.22*(v>=1)*(1+.3*math.sin(u*8)); o=G2[2][7]; o.matrix_world=MR@TR(-.26,-.08,-.42+z)@SC_(p)@TR(.26,0,.42)@BASEM[pi_(o)]; o.hide_render=u<lo
        else:
            [setattr(o,'hide_render',True) for o in sum(HL,[])]; a=W_('copy')-.10; o=G2[2][7]; o.matrix_world=MR@TR(-.26,-.03,-.42)@SC_(1.22)@TR(.26,0,.42)@BASEM[pi_(o)]
            for i,g in enumerate((G3,G4)):                     # and more copies slide out behind the first
                g=sum(g,[]); q=ez((u-a-.32*i)/.30); setg(g,MR@TR(0,.10+.10*i,.145*(i+1)*q)@RY((-3.5,3)[i]*q+sh(a+.32*i+.28,2.5))); stay(g); [setattr(o,'hide_render',q<=0) for o in g]
            a=W_('they')-.10
            for i,(g,M,x) in enumerate(zip(BIGA,(ML,MR),(-.44,.44))):     # the address comes forward from each page
                q=ez((u-a-.35*i)/.35); M2=at(.065+.60*.67*(1-q)+(.20-.42*i)*q,x*(1-q),.60*(.66+.72*q))@RY((-3,4)[i]*q+sh(a+.35+.35*i,5)+1.2*math.sin(t*2.3+i)); setg(g,M2@TR(0,-.35,0)); stay(g); [setattr(o,'hide_render',u<a+.35*i) for o in g]
        return
    if n=='typed':
        M=at(.065,0,.85*(1+.008*math.sin(t*1.9)))@RY(1.0*math.sin(t*1.5)); setg(G1[0]+G1[1][:1]+G1[2],M); stay(sum(G1,[])+TYP+AVT+AVX); a=W_('type')-.15; st=.075; i=int((u-a)/st) if u>a else -1; e=a+13*st
        for j,o in enumerate(TYP): o.matrix_world=M@BASEM[pi_(o)]; o.hide_render=j!=min(i,12)
        for j,o in enumerate(G1[2]): v=u-e-.04*j; k_=min(1,max(0,v/.16)); o.matrix_world=M@TR(0,0,-.10*(1-ez(k_)))@BASEM[pi_(o)]; o.hide_render=v<0
        b=W_('don')-.25; x_=W_('advert')-.05; q=ez((u-b)/.28); d=max(0,u-x_-.45); MV=M@TR(.12+1.5*(1-q),-.35,-.15-1.0*d-7*d*d)@RY(-6+2.5*math.sin(t*3)+sh(x_,6)+70*d)@SC_(1.12)
        setg(AVT+AVX,MV); [setattr(o,'hide_render',u<b) for o in AVT]; [setattr(o,'hide_render',u<x_) for o in AVX]
        return
    if n=='card':
        q=ez(u/.30); a=W_('money')-.75; M=at(.06+.02*math.sin(t*2.2),1.2*(1-q),.98)@RY(-7+3*math.sin(t*1.8)+sh(.30,3)); setg(CRD,M); stay(CRD+sum(NB_,[]))
        for i,g in enumerate(NB_):                             # the money comes back
            v=(u-a-.16*i)/.55; k_=ez(v); s_=(-1,1)[i%2]; x=s_*1.35*(1-k_)+(-.42+.12*i); z=.62*(1-k_)*math.cos(i*1.9)+.10*math.sin(math.pi*k_)+(.02*(i%3)); setg(g,M@TR(x,-.10-.022*i,z+.02)@RY(s_*140*(1-k_)+(i*37%41)-20+2*math.sin(t*3+i))@SC_(1.12)); [setattr(o,'hide_render',v<0) for o in g]
        return
    if n=='endcopy':
        OPN.hide_render=True; setg(FA+BODY,TR(0,0,0)); stay(FA+BODY+FB+FC); a=W_('copied')-.55; b=W_('message')-.30
        for i,(g,x) in enumerate(zip(CPS,(-2.72,2.72))):       # two copies stand up beside the real shop, and go down again
            up=ez((u-a-.28*i)/.30); f=min(1,max(0,(u-b-.25*i)/.36))**2; bn=.05*abs(math.sin((u-b-.25*i-.36)*16))*math.exp(-6*(u-b-.25*i-.36)) if u>b+.25*i+.36 else 0
            an=88*(1-up)+88*(f-bn)*(up>=1); setg(g,TR(x,.25,0)@RX(-an+sh(a+.28*i+.30,4))); [setattr(o,'hide_render',u<a+.28*i) for o in g]
        for i in range(4):
            o=DAY[i][0]; s0=-1.0+i*.95; pth=[Vector(((-4.4,4.4)[i%2],-2.9-.3*(i//2))),Vector((.55,-2.2)),Vector((.62,-.35))]; L=plen(pth); q=(u-s0)*2.1; walk(o,pth,min(max(q,0),L-.01),i*.3,WO if i%2 else WK); o.scale=(1.5,)*3; o.hide_render=q<0 or q>L-.05; stay([o])
        return
    XA,XB=-1.62,1.42; f0=.42; q=min(1,max(0,(u-f0)/.42))**2; b=.05*math.exp(-6*(u-f0-.42))*abs(math.sin((u-f0-.42)*16)) if u>f0+.42 else 0
    setg(FA+BODY,TR(XA,0,0)); wob=1.2*math.sin(u*22)*(u>f0-.35)*(u<f0); setg(FB,TR(XB,0,0)@RX(-(88*(q-b)+wob)+0)); setg(PRP,TR(XB,0,0)@RX(-20)); stay(FA+FB+BODY+PRP+BAG+[QB,DAY[0][0],DAY[2][0]])
    for i,g in enumerate(NT):                                  # the payment goes in at the wrong door
        a=-.22+i*.13; v=max(0,min(1,(u-a)/.32)); p=Vector((.15,-2.1,1.75)).lerp(Vector((XB+.55,-.25,.95)),v); setg(g,TR(p.x,p.y,p.z+.55*math.sin(math.pi*v))@RY(-14+30*v)@SC_(1-.25*v)); stay(g); [setattr(o,'hide_render',u<a or v>=1) for o in g]
    th=DAY[2][0]; w=max(0,u-f0-.55); mv=u>f0+.75; th.hide_render=u<f0; x=XB+.35+(1.6*max(0,u-f0-.75)); th.data=step(WK,t,0) if mv else P[1]; th.location=(x,1.0,.08*abs(math.sin(t*9))*mv); th.rotation_euler.z=math.radians(80) if mv else math.radians(-14)
    setg(BAG,TR(x-.55 if not mv else x-.50,.85,.36+.55*mv+.05*math.sin(t*9)*mv)); [setattr(o,'hide_render',u<f0) for o in BAG]; [setattr(o,'hide_render',u>f0+.2) for o in PRP]
    c=f0+.55; QB.hide_render=u<c; QB.scale=(.6,)*3; QB.location=(-.15,-2.0,2.95+.5*max(0,1-(u-c)/.22)**2+.05*math.sin(u*6)); C[pi_(QB)]='orange'; DAY[0][0].rotation_euler.y=math.radians(2)*math.sin(t*4)
