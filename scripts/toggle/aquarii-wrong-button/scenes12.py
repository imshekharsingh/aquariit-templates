"""scenes7.py with more going on: the jump is shown twice, nobody stands still. Pictures for "why do pages jump?": the wrong button, then a row of people with one place not kept."""
exec(open(HERE+POST+'/common.py').read())
PG=('jumpq','misstap','landed','calm'); X2={'jumpq','misstap','shove','kept','landed','calm'}; LENS.update(calm=63,landed=63,jumpq=63,misstap=63,shove=57,kept=57)
XZ=(math.radians(90),0,0)
SCR=[B('scr',(0,.04,0),(PW,.02,PH),glow,b=0)]
LIN=[B('ln',(-.46+w_/2,-.0,z),(w_,.02,.055),mid,'',.0) for w_,z in((.92,.47),(.70,.36))]
BUY=[B('by',(0,-.01,.13),(.92,.03,.24),orange,'orange',.02),W3('Buy',(0,-.04,.125),.15,white,'')]
CAN=[B('cn',(0,-.01,-.19),(.92,.03,.24),glow,'',.02),W3('Cancel',(0,-.04,-.195),.15,dark,'navy')]
ADV=[B('ad',(0,-.02,.36),(.98,.03,.29),glow,'pale',.02),W3('ADVERT',(0,-.05,.355),.15,dark,'navy')]
KEP=[B('ke',(0,-.005,.36),(.98,.02,.29),glow,'',.02)]; TAP=[tor('tp',.105,.022,(-.33,-.09,-.19),XZ,blue,'blue'),cyl('tq',.045,.02,(-.33,-.09,-.19),XZ,blue,'blue')]
SQ=[[B('sq',(sx*.52,0,.02),(.05,1.0,.03),blue,'blue',0) for sx in(-1,1)]+[B('sq',(0,sy*.5,.02),(1.09,.05,.03),blue,'blue',0) for sy in(-1,1)] for _ in range(5)]
XS=(-2.45,-1.22,0,1.22,2.45)
SGN=[B('sg',(0,0,0),(1.25,.08,.62),orange,'orange',.03),W3('ADVERT',(0,-.06,-.01),.27,white,''),B('st',(0,.03,-.72),(.07,.07,.86),dark,'navy',0)]
KPT=[B('kp',(XS[1],-.6,1.55),(1.12,.08,.86),blue,'blue',.03),W3('KEPT',(XS[1],-.67,1.73),.32,white,''),W3('FREE',(XS[1],-.67,1.37),.32,white,''),B('ks',(XS[1],-.57,.57),(.07,.07,1.14),dark,'navy',0)]
STP=[B('sp',(0,0,0),(1.34,.05,.36),orange,'orange',.03),B('sq',(0,-.035,0),(1.26,.03,.28),glow,'',.02),W3('ORDERED',(0,-.06,-.005),.225,orange,'orange')]
# the viewer's own page: things arrive late and push the button down, then the message with the link
BK=[B('bk',(0,-.01,0),(.92,.03,.24),blue,'blue',.02),W3('Book',(0,-.04,-.005),.15,white,'')]
TX=[B('ln',(-.46+w_/2,0,z),(w_,.02,.055),mid,'',.0) for w_,z in((.92,.06),(.70,-.06))]
PIC=[B('pi',(0,-.02,0),(.98,.03,.40),glow,'pale',.02),cyl('su',.075,.03,(.28,-.05,.07),XZ,orange,'orange'),B('hl',(-.17,-.045,-.075),(.42,.02,.15),blue,'blue',.02)]
SAL=[B('sa',(0,-.02,0),(.98,.03,.22),orange,'orange',.02),W3('SALE',(0,-.05,-.005),.14,white,'')]
BUB=[B('bu',(0,0,0),(1.46,.05,.36),blue,'blue',.12),B('sq',(0,-.035,0),(1.38,.03,.28),glow,'',.10),W3('yourwebsite.com',(0,-.06,-.005),.155,dark,'navy')]
BDG=reg(word('SHOP',(0,-.075,2.24),.52,white,(math.pi/2,0,0),ext=.015),'','name')
bpy.context.view_layer.update()
def extra2(n,m):
    for o in MSK: o.hide_render=n not in PG
    C=m['cat']; hide([BDG])
    if not n.startswith('end'): hide(SHOP); hide(NB('pave'),False)
    def man_(o,x,y,d,cat,k=1.45,me=None): put(o,(x,y),d,k,me); C[pi_(o)]=cat
    if n in PG: hide(PHO+SCR+([*BK,*TX,*PIC,*SAL,*BUB] if n=='calm' else LIN+BUY+CAN+ADV+TAP+KEP+STP),False); hide(NB('pave')); look((-1.6,-13.5,5.0),(0,0,1.75),.035)
    if n in('shove','kept'):
        hide(SGN,False); [hide(g,False) for g in SQ]; look((-1.6,-13.5,5.4),(0,0,1.75))
        for i in range(4): man_(DAY[i][0],XS[i],-.6,(.15,-1),'pale',1.75,P[i%2])
        man_(DAY[4][0],-4.2,-.9,(1,-.1),'orange',1.95,O[0])
        if n=='kept': hide(KPT,False)
def pose2(n,u,t,k,C,rev,W_,show,walk):
    def stay(l):
        for o in l: rev.pop(pi_(o),None)
    if n in PG:
        fx=n in('landed','calm'); g=ez((u-1.86)/.30) if n=='jumpq' else ez(u/.30); kk,up={'jumpq':(1.04+.02*u-.23*g,-.235+.30*g),'misstap':(.85,.065),'landed':(.85,.065),'calm':(.85-.07*g,.065-.015*g)}[n]; M_=phone(kk*(1+.010*math.sin(t*1.9)),up)@RY(1.1*math.sin(t*1.5))
        if n=='misstap': rev.clear()
        def stamp(a,b):                                          # the damage: the wrong thing is ordered
            z=max(0,1-(u-a)/.14); w=.03*math.sin((u-a-.14)*45)*math.exp(-7*(u-a-.14)) if u>a+.14 else 0
            for o in STP: o.matrix_world=M_@TR(w,-.12-.8*z,.10)@RY(-9+w*40)@SC_(1.02+.9*z*z+.012*math.sin(u*6))@BASEM[pi_(o)]; o.hide_render=not a<=u<b
            stay(STP)
        if n=='calm':
            stay(PHO+SCR+BK+TX+PIC+SAL+BUB); J1=W_('jump')-.62; J2=W_('jump')+.10; J3=W_('message')-.25
            p1=ez((u-J1)/.16); p2=ez((u-J2)/.16); d=.44*p1+.26*p2; M_=M_@TR(.025*sum(math.sin((u-a)*50)*math.exp(-7*(u-a)) for a in(J1,J2) if u>a),0,0)
            for o in SCR+PHO: o.matrix_world=M_@BASEM[pi_(o)]
            pops=((BK,.38-d,-9),(TX,.14-d,-9),(PIC,.30-.26*p2,J1+.16),(SAL,.40,J2+.16))
            for l,zz,a in pops:
                k_=1+.25*max(0,1-(u-a)/.18) if a>0 else 1
                for o in l: o.matrix_world=M_@TR(0,0,zz)@SC_(k_)@BASEM[pi_(o)]; o.hide_render=u<a
            q=ez((u-J3)/.30)
            for o in BUB: o.matrix_world=M_@TR(.10+1.6*(1-q),-.25,-.60+.03*math.sin(t*4))@RY(-4+2*math.sin(t*3))@SC_(1.06)@BASEM[pi_(o)]; o.hide_render=u<J3
            return
        j=.42 if n=='jumpq' else -9; q=1 if fx else ez((u-j)/.2); e2=W_('arrives')-.05 if n=='misstap' else 0; q=(1-ez((u-.45)/.35)+ez((u-e2)/.45)) if n=='misstap' else q; D=TR(0,0,-.32*q)      # 0.95 s: everything slides down
        for o in SCR: o.matrix_world=M_@BASEM[pi_(o)]
        for o in LIN+BUY+CAN: o.matrix_world=M_@D@BASEM[pi_(o)]
        ad=(W_('tap')-.35 if n=='landed' else -9) if fx else (e2 if n=='misstap' and u>.62 else j+.05); z=max(0,1-(u-ad)/.25); w=0
        if n=='misstap': e=W_('this')-.10; w=max(0,math.sin((u-e)*8))*math.exp(-1.3*(u-e))*(u>e)
        for o in ADV: o.matrix_world=M_@TR(.9*z*z*(1 if fx or n=='misstap' and u>.62 else 0),0,.02+.02*math.sin(t*3)*(n=='calm'))@TR(0,0,.36)@SC_(1+.10*w)@TR(0,0,-.36)@BASEM[pi_(o)]; o.hide_render=u<ad
        if n=='misstap' and u>=e: C[pi_(ADV[0])]='orange'
        for o in KEP: o.matrix_world=M_@TR(0,0,.02)@BASEM[pi_(o)]; o.hide_render=not fx
        a,h,zc=(W_('lands')-.45,W_('where')-.05,-.32) if n=='landed' else {'jumpq':(.05,.70,0),'misstap':(-9,-9,0),'calm':(-9,-9,-.32)}[n]
        r=ez((u-a)/(.40 if n=='jumpq' else .45)); s=1.9-.9*r+.9*max(0,math.sin((u-h)*9))*math.exp(-3*(u-h))*(u>h); s=s+.35*max(0,math.sin(t*4.5))**3 if n in('calm','misstap') else s
        stamp(.95,99) if n=='jumpq' else stamp(-1,.38) if n=='misstap' else stamp(9e3,0)
        for o in TAP: o.hide_render=u<a; o.matrix_world=M_@TR(.35*(1-r),0,zc-.18*(1-r))@TR(-.33,0,-.19)@SC_(s)@TR(.33,0,.19)@BASEM[pi_(o)]; C[pi_(o)]='blue' if u<h or fx or (n=='misstap' and .6<u<e2+.3) else 'navy'
        if fx and u>=h: C[pi_(CAN[0])]='pale'
    if n in('shove','kept'):
        X_=DAY[4][0]; Y=-.6
        for i,g in enumerate(SQ): setg(g,TR(XS[i],Y,0))
        SW=lambda i: math.radians(2.6)*math.sin(t*3.4+i*1.7)
        if n=='shove':
            b=W_('everyone')-.50; c0=.05; pos=XS[:4]; w1=ez((u-c0)/1.0); r=ez((u-b)/.32); xa=-4.3+(XS[1]-1.0+4.3)*w1+1.0*r; stay([DAY[i][0] for i in range(4)])
            for i in range(4):                                  # each is hit by the one before, tips over and catches itself
                o=DAY[i][0]; h=b+.14+.27*(i-1); v=u-h; d=ez(v/.30) if i else 0; tip=40*math.exp(-1.9*v)*math.cos(v*5.2)*min(1,v/.12) if i and v>0 else 0
                if i==0 and u>b+.1: tip=-9*math.exp(-3*(u-b-.1))*math.sin((u-b-.1)*8)
                hop=.20*math.sin(math.pi*min(1,v/.34)) if i and v>0 else 0; o.scale=(1.75,)*3; o.data=step(WK,t,i) if i and 0<v<.7 else P[i%2]
                o.matrix_world=TR(pos[i]+1.22*d+.12*tip/40,Y,hop)@RY(tip)@TR(-pos[i],-Y,0)@TR(pos[i],Y,.05*abs(math.sin(t*3.4+i)))@mathutils.Euler((0,SW(i),math.atan2(-1,.15)+math.pi/2)).to_matrix().to_4x4()@SC_(1.75)
        else:
            stay(sum(SQ,[])+[DAY[i][0] for i in range(4)]); b=W_('turns')-.35 ; r=ez((u-b)/.75); xa=-4.2+(XS[1]+4.2)*r
            for i,x in enumerate((XS[0],XS[2],XS[3],XS[4])): DAY[i][0].location=Vector((x,Y,.05*abs(math.sin(t*3.4+i)))); DAY[i][0].rotation_euler.y=SW(i)
            for o in KPT: o.hide_render=u>b+.35; o.location=ST['loc'][pi_(o)]+Vector((0,0,.10*max(0,math.sin(u*5))))
        y=-1.5+(.9)*ez((r-.7)/.3) if n=='kept' else -1.75+1.15*r; mv=(0<r<.97) if n=='kept' else (0<w1<.97 or 0<r<.9); b=c0 if n=='shove' else b; put(X_,(xa,y),(1,-.1) if mv else (.15,-1),1.95,step(WO,t,0) if mv else O[0]); X_.hide_render=u<b; stay([X_]+SGN)
        setg(SGN,TR(xa+.05,y-.25,3.30+.07*math.sin(t*5))@RY(4*math.sin(t*4))); [setattr(o,'hide_render',u<b) for o in SGN]
