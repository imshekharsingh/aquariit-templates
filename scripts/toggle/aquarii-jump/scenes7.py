"""Pictures for "why do pages jump?": the wrong button, then a row of people with one place not kept."""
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
BDG=reg(word('SHOP',(0,-.075,2.24),.52,white,(math.pi/2,0,0),ext=.015),'','name')
bpy.context.view_layer.update()
def extra2(n,m):
    for o in MSK: o.hide_render=n not in PG
    C=m['cat']; hide([BDG])
    if not n.startswith('end'): hide(SHOP); hide(NB('pave'),False)
    def man_(o,x,y,d,cat,k=1.45,me=None): put(o,(x,y),d,k,me); C[pi_(o)]=cat
    if n in PG: hide(PHO+SCR+LIN+BUY+CAN+ADV+TAP+KEP,False); hide(NB('pave')); look((-1.6,-13.5,5.0),(0,0,1.75),.035)
    if n in('shove','kept'):
        hide(SGN,False); [hide(g,False) for g in SQ]; look((-1.6,-13.5,5.4),(0,0,1.75))
        for i in range(4): man_(DAY[i][0],XS[i],-.6,(.15,-1),'pale',1.75,P[i%2])
        man_(DAY[4][0],-4.2,-.9,(1,-.1),'orange',1.95,O[0])
        if n=='kept': hide(KPT,False)
def pose2(n,u,t,k,C,rev,W_,show,walk):
    def stay(l):
        for o in l: rev.pop(pi_(o),None)
    if n in PG:
        M_=phone(.755*(1+.028*min(t,1.5)/1.5 if n!='landed' and n!='calm' else 1.028)); fx=n in('landed','calm')
        if n!='jumpq' and n!='landed': rev.clear()
        j=.95 if n=='jumpq' else -9; q=1 if fx else ez((u-j)/.2); D=TR(0,0,-.32*q)      # 0.95 s: everything slides down
        for o in SCR: o.matrix_world=M_@BASEM[pi_(o)]
        for o in LIN+BUY+CAN: o.matrix_world=M_@D@BASEM[pi_(o)]
        ad=(W_('tap')-.35 if n=='landed' else -9) if fx else j+.05; z=max(0,1-(u-ad)/.25); w=0
        if n=='misstap': e=W_('something')-.05; w=max(0,math.sin((u-e)*8))*math.exp(-1.6*(u-e))*(u>e)
        for o in ADV: o.matrix_world=M_@TR(.9*z*z*(1 if fx else 0),0,.02)@TR(0,0,.36)@SC_(1+.10*w)@TR(0,0,-.36)@BASEM[pi_(o)]; o.hide_render=u<ad
        if n=='misstap' and u>=e: C[pi_(ADV[0])]='orange'
        for o in KEP: o.matrix_world=M_@TR(0,0,.02)@BASEM[pi_(o)]; o.hide_render=not fx
        a,h,zc=(W_('lands')-.45,W_('where')-.05,-.32) if n=='landed' else {'jumpq':(.30,1.25,0),'misstap':(-9,-9,0),'calm':(-9,-9,-.32)}[n]
        r=ez((u-a)/.45); s=1.9-.9*r+.9*max(0,math.sin((u-h)*9))*math.exp(-3*(u-h))*(u>h)
        for o in TAP: o.hide_render=u<a; o.matrix_world=M_@TR(.35*(1-r),0,zc-.18*(1-r))@TR(-.33,0,-.19)@SC_(s)@TR(.33,0,.19)@BASEM[pi_(o)]; C[pi_(o)]='blue' if u<h or fx else 'navy'
        if fx and u>=h: C[pi_(CAN[0])]='pale'
    if n in('shove','kept'):
        X_=DAY[4][0]; Y=-.6
        for i,g in enumerate(SQ): setg(g,TR(XS[i],Y,0))
        if n=='shove':
            b=W_('everyone')-.55; r=ez((u-b)/.7); xa=-4.2+(XS[1]+4.2)*r; pos=[XS[0],XS[1],XS[2],XS[3]]
            for i in range(4):
                o=DAY[i][0]; d=ez((u-b-.28-.10*i)/.35) if i else 0; o.location=Vector((pos[i]+1.22*d,Y,0)); o.rotation_euler=(0,math.radians(9)*math.sin(d*math.pi),o.rotation_euler.z)
                if i and d>.05: C[pi_(SQ[i][0])]='blue'
        else:
            stay(sum(SQ,[])+[DAY[i][0] for i in range(4)]); b=W_('turns')-.35 ; r=ez((u-b)/.75); xa=-4.2+(XS[1]+4.2)*r
            for i,x in enumerate((XS[0],XS[2],XS[3],XS[4])): DAY[i][0].location=Vector((x,Y,0))
            for o in KPT: o.hide_render=u>b+.35
        y=-1.5+(.9)*ez((r-.7)/.3); put(X_,(xa,y),(1,-.1) if 0<r<.97 else (.15,-1),1.95,step(WO,t,0) if 0<r<.97 else O[0]); X_.hide_render=u<b; stay([X_]+SGN)
        setg(SGN,TR(xa+.05,y-.25,3.30)); [setattr(o,'hide_render',u<b) for o in SGN]
