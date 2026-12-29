# Who is where, what is drawn and where the camera looks, at second t. Times are the spoken words (times.json).
_d=json.load(open('times.json')); TM=_d['TM']; END=_d['end']
def Wd(i,w,n=0): return TM[i]['at']+[x for x in TM[i]['w'] if x[0].startswith(w)][n][1]
def ez(x): x=max(0,min(1,x)); return x*x*(3-2*x)
D1=Wd(0,'and')-.1; BACK=TM[1]['at']-.35; SALE=Wd(1,'then'); D2=Wd(1,'stops')+.25; LIFT=TM[2]['at']-.35; FRONT=TM[3]['at']-.3; SO=Wd(3,'so'); TL=TM[4]['at']-.5; LN=Wd(4,'line')-.25; BK=TM[5]['at']-.5; SEC=Wd(5,'second')-.4; STOP=Wd(5,'stops'); OVER=Wd(5,'takes'); NEXT=TM[6]['at']-.55; OPN2=Wd(6,'still'); ASK=TM[7]['at']-.5
CAMS=dict(front=((-5.2,-15.5,6.6),(.1,-.6,1.55)),top=((-6.6,-15.0,20.5),(-.25,1.7,.2)),cop=((-4.0,-15.0,6.4),(0,-1.9,1.35)),till=((-4.4,-5.2,9.6),(-.05,3.75,.75)),back=((-3.4,-2.6,9.4),(0,6.45,.85)),far=((-11,-33,13.5),(.2,0,5.2)))
KEYS=[(0,'front'),(LIFT,'front'),(LIFT+1.5,'top'),(FRONT,'top'),(FRONT+1.1,'cop'),(TL,'cop'),(TL+1.1,'till'),(BK,'till'),(BK+1.0,'back'),(NEXT,'back'),(NEXT+1.2,'front'),(ASK,'front'),(ASK+1.0,'far'),(99,'far')]
def camera(t):
    for (a,p),(b,q) in zip(KEYS,KEYS[1:]):
        if a<=t<b: k=ez((t-a)/(b-a)); P0,T0=map(Vector,CAMS[p]); P1,T1=map(Vector,CAMS[q]); break
    pos=P0.lerp(P1,k); tg=T0.lerp(T1,k); cam.location=pos; cam.rotation_euler=(tg-pos).to_track_quat('-Z','Y').to_euler()
def put(o,p,d,k=1.,me=None): o.hide_render=False; o.location=(p[0],p[1],.06 if 0<p[1]<D and abs(p[0])<2.2 else 0); o.rotation_euler=(0,0,math.atan2(d[1],d[0])+math.pi/2); o.scale=(k,)*3; o.data=me or o.data
def step(l,t,ph): i=int(t*9+ph*4)%6; return l[i if i<4 else 6-i]
def along(path,s):                                           # a point s metres down a path, and the way it faces
    for a,b in zip(path,path[1:]):
        a,b=Vector(a),Vector(b); L=(b-a).length
        if s<=L: return a+(b-a)*(s/L),(b-a)
        s-=L
    return None,None
def pose(t):
    camera(t); rev={}; op=set()
    show=lambda l,a,d=.35,gap=.06,off=99: [((rev.__setitem__(o.pass_index,ez((t-a-i*gap)/d))),setattr(o,'hide_render',t<a+i*gap or t>=off)) for i,o in enumerate(l)]
    roof=t<LIFT+.25 or t>=NEXT+.45; ex=t<LIFT+.7 or t>=NEXT+.3
    for o in ROOF: o.hide_render=not roof
    down=(D1<=t<BACK) or (D2<=t<NEXT); 
    OPN.hide_render=down or not ex or NEXT<=t<OPN2; DWN.hide_render=(not down) or not ex; RAIL.hide_render=not ex
    dz=max(0,.55-(t-(D1 if t<BACK else D2))*3.2) if down else 0; DWN.location.z=3.22+dz; OPN.location.z=3.22+(max(0,.55-(t-OPN2)*3.2) if t>=OPN2 else 0)
    # the way back to a normal day: the shop is drawn again
    sh=[o for o in OB.values() if NAME[o.pass_index] in('roof','side','fascia','post','sill','pane','door','bar','awn','name','rail','OPEN','floor')]
    if BACK<=t<BACK+2.2:
        for i,o in enumerate(sh): rev[o.pass_index]=ez((t-BACK-.12-i*.028)/.38)
    if t>=NEXT+.3 and t<NEXT+1.4:
        for o in ROOF+[OPN,DWN,RAIL]: rev[o.pass_index]=ez((t-NEXT-.45)/.5)
    show(COP,SO,.3,.045); show(TILL,TL+.35,.3,.08,NEXT+.8); show(ROPE,LN,.25,.05,NEXT+.8)
    show(RK[0]+LED[0],BK+.35,.25,.012,NEXT+.8); show(W0+W[0]+[SW]+W[1],BK+.8,.2,.06,NEXT+.8); show(RK[1]+LED[1],SEC,.25,.014,NEXT+.8); show(X,STOP+.05,.15,.14,NEXT+.8)
    open_=(BACK<=t<SALE+.3) or t>=TL; DOOR.hide_render=BAR.hide_render=open_
    # the crowd
    for m in MEN:
        sw=Vector((math.sin(t*2.2+m['r']*6)*.035,math.sin(t*1.7+m['r2']*6)*.02))
        o=m['o']; o.hide_render=True; e,k,ph=m['e'],m['k'],m['r']
        if t<BACK: 
            put(o,e+sw,-e+Vector((.0,.2)),k,m['st'])
        elif t>=SALE-.2 and t<SO+.2 or (m['cat'] and t<SO+.6 and t>=SALE):
            t0=SALE-.1+m['d']*.07+m['r2']*.55; v=5.2; L=(m['s']-e).length; u=(t-t0)*v/L
            if u>0: put(o,m['s'].lerp(e,min(u,1))+(sw if u>=1 else sw*0),e-m['s'] if u<1 else -e+Vector((math.sin(t*2+ph*6)*.25,.2)),k,step(WO if m['cat'] else WK,t,ph) if u<1 else m['st'])
        elif t>=SO and not m['cat']:
            g=m['g']; L=max(.01,(g-e).length); u=(t-SO-.2-m['r2']*.5)*2.4/L; fx=Vector((1.72 if g.x>0 else -1.72,-1.5))-g
            put(o,e.lerp(g,min(max(u,0),1))+sw*(.6 if u>=1 else 0),(g-e) if 0<u<1 else (fx if u>=1 else -e),k,step(WK,t,ph) if 0<u<1 else m['st'])
    if t>=SO+.6:                                             # orders walk down the free lane and through the door
        a=SO+.6; st_=.62
        for i,m in enumerate(ORD):
            n=(t-a)/.62; j=(i-n)%len(ORD) if t>a+2 else i-n+0; pos=Vector((0.03*math.sin(i*9),-1.2-j*st_)) if j>=0 else None
            if pos is None: j=(i-n)%len(ORD); pos=Vector((.03*math.sin(i*9),-1.2-j*st_))
            w=ez((t-a)/1.0); q=m['e'].lerp(pos,w); 
            if q.y<-8.5: continue
            put(m['o'],q,(pos-m['e']) if w<1 else (0,1),m['k'],step(WO,t,m['r']))
    # a normal day: a few people, one after the other
    for o,i in DAY:
        o.hide_render=True
        if BACK+.5<=t<SALE+.9:
            t0=BACK+.35+i*.42; sx=(-1)**i*(2.2+i*.35); p,d=along([(sx,-5.2+.2*i),(0,-1.0),(0,.9)],(t-t0)*3.0) if t>t0 else (None,None)
            if p is not None: put(o,p,d,1.,step(WO if CAT[o.pass_index] else WK,t,i*.31))
    # the till: a jam, then a line
    PATH=[(-1.75,-2.2),(-1.75,3.65),(.45,3.65),(.55,3.72)]; SL=[(.42,3.62),(-.12,3.62),(-.66,3.62),(-1.2,3.62),(-1.72,3.40),(-1.75,2.85),(-1.75,2.30),(-1.75,1.75),(-1.75,1.2),(-1.75,.65),(-1.75,.1),(-1.75,-.4)]
    rj=random.Random(3); JM=[(.75-abs(rj.gauss(0,.85))*1.05-.05*i,3.55-rj.random()*1.5+(.35 if i%3==0 else 0)) for i in range(12)]
    for i in range(12):                                      # keep them apart
        for _ in range(40):
            x,y=JM[i]
            if all((x-u)**2+(y-v)**2>.34**2 for u,v in JM[:i]) and -1.95<x<.3: break
            JM[i]=(rj.uniform(-1.6,.3),rj.uniform(1.4,3.62))
    n=max(0,(t-LN-.75)/.62); fl=int(n); fr=ez((n-fl)/.6)
    for i,o in enumerate(QUE):
        o.hide_render=True
        if not(TL-.1<=t<NEXT+.6): continue
        jx,jy=JM[i]; w=ez((t-LN+.05-i*.03)/.7); a=(t-TL-.05-i*.06)*3.6; en=[(-.1,-1.5),(0,.6),(jx,min(jy,2.2)),(jx,jy)]
        if w<=0:
            p,d=along(en,a) if a>0 else (Vector(en[0]),Vector((0,1)))
            if p is None: put(o,(jx+math.sin(t*2+i)*.02,jy),(1.2-jx,4-jy),1.,O[i%2])
            else: put(o,p,d,1.,step(WO,t,i*.3))
            continue
        q=i-n if n>0 else i; q=i-fl-fr
        if q>=0: z=min(int(q),10); p=Vector(SL[z]).lerp(Vector(SL[z+1]),q-z); mv=0<fr<1 and n>0; d=(Vector(SL[max(0,z-1 if q==z else z)])-Vector(SL[z+1])) if z else Vector((1,.3))
        else:
            p,d=along([SL[0],(.50,3.2),(.3,2.0),(.1,-1.5)],(-q)*.62*2.2)
            if p is None: continue
            mv=True
        p=Vector((jx,jy)).lerp(p,w); put(o,p,d if w>=1 else p-Vector((jx,jy))+Vector((.01,0)),1.,step(WO,t,i*.3) if mv or w<1 else O[i%2])
    # the owner: at the till, then between the machines
    if t<BK+.3: put(OWN,(.95,4.72),(-.35,-1),1.06,OW[int(t*3)%2 if t>LN+.7 else 1]); 
    else: put(OWN,(0,6.9),(-1,-1.3) if STOP<t<OVER else (-.2,-1),1.06,OW[1])
    OWN.hide_render=not(TL+.3<=t<NEXT+.5)
    rev[OWN.pass_index]=ez((t-TL-.3)/.3)
    # colours that change
    cat={k:v for k,v in CAT.items() if v}
    for k,v in list(cat.items()):
        if v=='led0': cat[k]='blue' if t<STOP and (k+int(t*5))%4 else ''
        if v=='led1': cat[k]='blue' if t>=OVER and (k+int(t*5))%4 else ''
        if v=='wire0': cat[k]='blue' if t<STOP else ''
        if v=='wire1': cat[k]='blue' if t>=OVER else ''
    MO=Wd(3,'most')
    for m in MEN:
        if not m['cat'] and t>=MO+.1+m['r2']*.9: cat[m['o'].pass_index]='pale'
    bpy.context.view_layer.update()
    return dict(t=t,cat=cat,rev={k:round(v,3) for k,v in rev.items() if v<1},pave=[o.pass_index for o in FL],sheet=sheet.pass_index,clean=[k for k,v in NAME.items() if v in('name','TILLw','copyw')])
