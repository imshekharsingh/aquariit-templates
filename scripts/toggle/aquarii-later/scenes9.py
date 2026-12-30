"""Pictures for "always tap Later?": the phone as a house with one window open."""
exec(open(HERE+POST+'/common.py').read())
X2={'laterq','window','thief','night','homes'}; LENS.update(laterq=63,window=57,thief=57,night=57,homes=57)
XZ=(math.radians(90),0,0); RZ=lambda a: mathutils.Matrix.Rotation(math.radians(a),4,'Z')
SCR=[B('scr',(0,.04,0),(PW,.02,PH),glow,b=0)]
ASK=[W3('Update',(0,-.03,PH/2-.135),.17,dark,'navy'),B('dl',(0,-.01,-.10),(1.06,.03,1.12),glow,'',.03),W3('Your phone',(0,-.04,.27),.135,dark,'navy'),W3('has an update',(0,-.04,.11),.135,dark,'navy'),B('ok',(0,-.03,-.17),(.88,.03,.24),blue,'blue',.02),W3('Update now',(0,-.06,-.175),.13,white,''),B('no',(0,-.03,-.47),(.88,.03,.24),glow,'',.02),W3('Later',(0,-.06,-.475),.14,dark,'navy')]
TAP=[tor('tp',.105,.022,(-.33,-.09,-.47),XZ,blue,'blue'),cyl('tq',.045,.02,(-.33,-.09,-.47),XZ,blue,'blue')]
def tri3(n,p,y0,y1,m,cat):
    bm=bmesh.new(); k=len(p); v=[bm.verts.new((x,y_,z)) for y_ in(y0,y1) for x,z in p]; bm.faces.new(v[:k]); bm.faces.new(v[k:][::-1]); [bm.faces.new((v[i],v[i+k],v[(i+1)%k+k],v[(i+1)%k])) for i in range(k)]
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new(n); bm.to_mesh(me); me.materials.append(m); return reg(link(bpy.data.objects.new(n,me)),cat,n)
def home(x,w=3.0,h=2.45,s=1.,label=None):                      # a small house: door left, window right
    k=w/3.0
    b=[B('hw',(x,.8,h/2),(w,1.6,h),white,'',.02),tri3('hr',[(x-w/2-.18*k,h),(x+w/2+.18*k,h),(x,h+1.05*k)],-.08,1.7,frame,''),B('hd',(x-.72*k,-.03,.72*k),(.72*k,.08,1.44*k),mid,'pale',.02),cyl('hk',.05*k,.05,(x-.48*k,-.09,.70*k),XZ,dark,'navy')]
    wx=x+.62*k; wz=1.32*k; ww=1.05*k; wh=.95*k
    hole=[B('wh',(wx,-.01,wz),(ww,.06,wh),dark,'navy',0),B('wf',(wx,-.03,wz-wh/2-.05*k),(ww+.22*k,.16,.09*k),white,'',.01)]
    sash=[B('wa',(wx,-.06,wz),(ww+.02,.05,wh+.02),mid,'pale',.01),B('wm',(wx,-.10,wz),(.06*k,.03,wh),white,'',0),B('wm',(wx,-.10,wz),(ww,.03,.06*k),white,'',0)]
    return dict(body=b,hole=hole,sash=sash,hx=wx+ww/2,wx=wx,wz=wz,ww=ww,wh=wh)
HM=home(.55); HM['body'].append(W3('YOUR PHONE',(.55,-.04,2.12),.30,dark,'navy')); H3=[home(x,1.75,1.55) for x in(-2.05,0.05,2.15)]; [h['body'].append(W3('WEBSITE',(x,-.04,1.30),.24,dark,'navy')) for h,x in zip(H3,(-2.05,.05,2.15))]; allh=lambda h: h['body']+h['hole']+h['sash']
NEWS=[B('nw',(0,0,0),(1.5,.06,.95),white,'',.02),W3('NEWS',(-.02,-.05,.26),.26,dark,'navy')]+[B('ink',(-.55+w_/2,-.05,z),(w_,.02,.06),dark,'',0) for w_,z in((1.1,.02),(.8,-.14),(1.0,-.30))]
MOON=[cyl('mo',.40,.06,(2.35,2.6,3.90),XZ,glow,'warm'),cyl('mp',.38,.06,(2.16,2.5,4.02),XZ,glow,'sky1')]+[cyl('st',r_,.04,(x_,2.6,z_),XZ,glow,'') for x_,z_,r_ in((-3.1,4.30,.05),(-.35,4.45,.045),(.9,4.20,.05),(1.35,4.55,.04),(3.2,3.0,.045))]
SKY=[B('sky',(0,3.0,3),(18,.05,14),glow,'sky1',0),B('gnd',(0,-3.2,.0005),(18,12.4,.002),glow,'dusk2',0)]
SWI=[B('sw',(-1.62,-1.0,3.40),(2.05,.06,.98),glow,'',.03),W3('Automatic',(-1.62,-1.05,3.64),.27,dark,'navy'),W3('updates',(-1.92,-1.05,3.24),.27,dark,'navy'),B('tr',(-1.02,-1.05,3.25),(.50,.04,.25),mid,'pale',.10),cyl('kb',.10,.05,(-1.14,-1.10,3.25),XZ,glow)]
TICK=[]
for a_,l_,c_ in((-40,.42,(-.20,0)),(38,.85,(.20,.18))): o=box('tk',(0,0,0),(.16,.06,l_),blue,.01); o.matrix_world=TR(c_[0],0,c_[1])@RY(a_); TICK.append(reg(o,'blue','tk'))
bpy.context.view_layer.update()
def extra2(n,m):
    for o in MSK: o.hide_render=n!='laterq'
    C=m['cat']; hide(SHOP); hide(NB('pave'),n=='laterq')
    def man_(o,x,y,d,cat,k=1.45,me=None): put(o,(x,y),d,k,me); C[pi_(o)]=cat
    if n=='laterq': hide(PHO+SCR+ASK+TAP,False); hide(PHO[5:]); look((-1.6,-13.5,5.0),(0,0,1.75),.035)
    else: look((-1.6,-13.5,5.0),(0,0,1.85))
    if n in('window','thief','night'): hide(allh(HM),False)
    if n=='window': man_(DAY[2][0],-2.35,-1.0,(1,-.1),'fake',1.95,P[0]); hide([QB],False)
    if n=='thief': hide(NEWS,False); man_(DAY[2][0],-2.35,-1.0,(1,-.1),'fake',1.95,P[0]); man_(DAY[3][0],-3.9,-1.3,(1,-.1),'fake',1.95,P[1])
    if n=='night':
        hide(MOON+SKY+SWI,False); man_(DAY[2][0],-3.9,-1.0,(1,-.1),'navy',1.95,P[1])
        for o in HM['body'][:2]: C[pi_(o)]='dusk'
        C[pi_(HM['body'][1])]='dusk2'; C[pi_(HM['body'][-1])]=''; [C.__setitem__(pi_(o),'warm') for o in HM['hole'][:1]]
    if n=='homes': [hide(allh(h),False) for h in H3]; hide(TICK,False); [man_(DAY[i][0],x,y,d,c,1.7,O[1] if c=='orange' else P[i%2]) for i,(x,y,d,c) in enumerate(((-1.1,-1.3,(1,-.3),'pale'),(1.15,-1.3,(-1,-.3),'orange')))]
def pose2(n,u,t,k,C,rev,W_,show,walk):
    def stay(l):
        for o in l: rev.pop(pi_(o),None)
    def sash(h,q):                                              # 1 = wide open, hinged on its right side
        for o in h['sash']: o.matrix_world=TR(h['hx'],-.06,0)@RZ(78*q)@TR(-h['hx'],.06,0)@BASEM[pi_(o)]
    if n=='laterq':
        M_=phone(.755*(1+.028*min(u,1.6)/1.6))
        for o in SCR+ASK: o.matrix_world=M_@BASEM[pi_(o)]
        r=ez((u-.35)/.4); h=.95; s=1.9-.9*r+.9*max(0,math.sin((u-h)*9))*math.exp(-3*(u-h))*(u>h)
        for o in TAP: o.hide_render=u<.35; o.matrix_world=M_@TR(.35*(1-r),0,-.18*(1-r))@TR(-.33,0,-.47)@SC_(s)@TR(.33,0,.47)@BASEM[pi_(o)]; C[pi_(o)]='blue' if u<h else 'navy'
        if u>=h: C[pi_(ASK[6])]='orange'
    if n=='window':
        b=W_('window')-.3; sash(HM,1+.05*math.sin(t*5)); C[pi_(HM['sash'][0])]='orange'
        f=W_('found')-.15; QB.hide_render=u<f; rev.pop(pi_(QB),None); QB.scale=(.7,)*3; QB.location=(-2.35,-1.0,3.45+.5*max(0,1-(u-f)/.25)**2); C[pi_(QB)]='orange'
    if n=='thief':
        stay(allh(HM)+[DAY[2][0]]); sash(HM,1+.05*math.sin(t*5)); C[pi_(HM['sash'][0])]='orange'
        a=W_('news')-.35; z=max(0,1-(u-a)/.3); setg(NEWS,TR(-1.75,-1.3,3.55+.5*z*z)@RY(-4)); [setattr(o,'hide_render',u<a or u>W_('later')-.1) for o in NEWS]; stay(NEWS)
        g=W_('thieves')-.1
        for o,x0,x1,d in((DAY[2][0],-2.35,.75,0),(DAY[3][0],-4.4,-.45,.25)):
            q=max(0,(u-g-d)*1.75); L=x1-x0; walk(o,[Vector((x0,-1.0-.3*(d>0))),Vector((x1,-.75-.3*(d>0)))],min(max(q,.01),L-.01),d,WK); o.scale=(1.95,)*3; C[pi_(o)]='fake'; stay([o]); o.hide_render=d>0 and u<g+d
            if q>=L-.01: o.data=P[0]; o.rotation_euler.z=math.atan2(1,.3)+math.pi/2
    if n=='night':
        rev.clear(); c=W_('closes')-.15; q=1-ez((u-c)/.65); sash(HM,q); C[pi_(HM['sash'][0])]='warm'
        w=ez((u-W_('automatic')-.05)/.25); SWI[4].location=ST['loc'][pi_(SWI[4])]+Vector((.24*w,0,0)); C[pi_(SWI[3])]='blue' if w>.5 else 'pale'
        o=DAY[2][0]; a=c-1.55; x0,x1=-3.9,-.10; L=x1-x0; v=L/1.95; d=(u-a)*v
        if u<c+.75: walk(o,[Vector((x0,-1.0)),Vector((x1,-1.0))],min(max(d,.01),L-.01),0,WK)       # he gets there as it shuts
        else: walk(o,[Vector((x1,-1.0)),Vector((x0-1,-1.25))],max(.01,(u-c-.75)*2.3),0,WK)            # and has to turn away
        if L-.01<=d and u<c+.75: o.data=P[0]
        o.scale=(1.95,)*3; C[pi_(o)]='navy'; o.hide_render=o.hide_render or u<a
    if n=='homes':
        for i,h in enumerate(H3): q=1-ez((u-W_('updates')-.05-i*.22)/.4); sash(h,q); C[pi_(h['sash'][0])]='orange' if q>.08 else 'blue'
        [setattr(o,'hide_render',True) for o in TICK]
