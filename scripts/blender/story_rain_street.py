# ---- THE STREET of "Grandpa likes the rain": a narrow old lane at dusk. Lane along y, house fronts at x = +-15, kerbs at +-11, a tram crossing at y = -82.
# Everybody else hides from the rain: that is the street's job in the story. The umbrella's yellow is used nowhere else.
RS=random.Random(11); XF=15.; BG=(.075,.125,.225); STM=[]
def sm(name,col,r=.6,**k): m=mat(name,col,r,**k); STM.append(m); return m
def box_t(c):
    V_=[];ix={}
    for s in [(a,b,d) for a in(-1,1) for b in(-1,1) for d in(-1,1)]:
        for ax in range(3): ix[s,ax]=len(V_); V_.append((s,ax))
    F_=[]
    for ax in range(3):
        u,w=[i for i in range(3) if i!=ax]
        for sg in(-1,1):
            q=[]
            for a,b in((-1,-1),(1,-1),(1,1),(-1,1)): s=[0]*3; s[ax]=sg; s[u]=a; s[w]=b; q.append(ix[tuple(s),ax])
            F_.append(q)
    for ax in range(3):
        u,w=[i for i in range(3) if i!=ax]
        for a in(-1,1):
            for b in(-1,1): s=[0]*3; s[u]=a; s[w]=b; s0=s[:]; s1=s[:]; s0[ax]=-1; s1[ax]=1; F_.append([ix[tuple(s0),u],ix[tuple(s1),u],ix[tuple(s1),w],ix[tuple(s0),w]])
    for s in [(a,b,d) for a in(-1,1) for b in(-1,1) for d in(-1,1)]: F_.append([ix[s,0],ix[s,1],ix[s,2]])
    return V_,F_
TV,TF=box_t(0); TS=np.array([v[0] for v in TV],'f'); TA=np.array([v[1] for v in TV])
class Batch:                                                   # thousands of soft-edged blocks as one mesh per material
    def __init__(s): s.d={}
    def add(s,c,sz,m,ch=.10,R=None):
        h=np.array(sz,'f')/2; c_=min(ch,*(h*.45)); p=TS*(h-c_); p[np.arange(24),TA]=TS[np.arange(24),TA]*h[TA]
        if R is not None: p=p@np.array(R,'f').T
        s.d.setdefault(m.name,(m,[]))[1].append(p+np.array(c,'f'))
    def done(s,par=None):
        import bmesh
        for m,L in s.d.values():
            v=np.concatenate(L); f=[tuple(k*24+i for i in q) for k in range(len(L)) for q in TF]; o=mesh('batch',v,f,[m],smooth=True,sharp=50); b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free()
            if par: o.parent=par
B_=Batch(); _SP={}; BB={}
def ball(name,r,at_,sc,m,par,seg=48):                          # a sphere without the slow operator; the loose small ones of the street share one mesh per material
    if seg not in _SP:
        n,k=seg,seg//2; v=[(0,0,1)]+[(math.sin(math.pi*j/k)*math.cos(2*math.pi*i/n),math.sin(math.pi*j/k)*math.sin(2*math.pi*i/n),math.cos(math.pi*j/k)) for j in range(1,k) for i in range(n)]+[(0,0,-1)]
        f=[(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+(j-1)*n+i,1+j*n+i,1+j*n+(i+1)%n,1+(j-1)*n+(i+1)%n) for j in range(1,k-1) for i in range(n)]+[(1+(k-2)*n+i,len(v)-1,1+(k-2)*n+(i+1)%n) for i in range(n)]; _SP[seg]=(np.array(v,'f'),f)
    v,f=_SP[seg]
    if par is None and LOOSE: BB.setdefault((m.name,seg),(m,[]))[1].append(v*np.array(sc,'f')*r+np.array(tuple(at_),'f')); return None
    o=mesh(name,v*r,f,[m],sharp=180); o.location=at_; o.scale=sc; o.parent=par; return o
LOOSE=True; CX=4.; WINS=[]
# colours: dusky plaster, dark wood, warm light more apricot than yellow
PL=[sm('pl%d'%i,c,.8) for i,c in enumerate(((.20,.22,.32),(.30,.22,.25),(.13,.19,.33),(.27,.27,.35),(.22,.14,.22)))]
for m in PL+[]: k=N(m); v=k.n('ShaderNodeNewGeometry').outputs['Position']; k.bump(k.n('ShaderNodeTexNoise',{'Vector':v,'Scale':1.6,'Detail':5.}).outputs[0],.35,.12); z=k.n('ShaderNodeSeparateXYZ',{0:v}).outputs[2]; c=tuple(k.b.inputs['Base Color'].default_value)[:3]; u=k.math('ADD',k.math('MULTIPLY',z,.07),k.math('MULTIPLY',k.n('ShaderNodeTexNoise',{'Vector':v,'Scale':.35,'Detail':5.}).outputs[0],1.3)); k.l(k.ramp(u,[(.45,tuple(x*.42 for x in c)),(1.,c)]),k.b.inputs['Base Color'])
trim=sm('trim',(.28,.30,.38),.6); stone=sm('stone',(.20,.21,.25),.35); wood=[sm('w%d'%i,c,.4) for i,c in enumerate(((.05,.065,.12),(.13,.05,.05),(.10,.075,.07)))]; iron=sm('iron',(.02,.022,.03),.35); glass=sm('glass',(.03,.045,.08),.08); tile=sm('tile',(.085,.075,.105),.35); soil=sm('soil',(.05,.03,.025),.9)
warm=[sm('warm%d'%i,(.5,.2,.08),.8,emit=e,ecol=c) for i,(e,c) in enumerate(((.95,(1,.36,.10)),(.6,(1,.30,.09)),(1.25,(1,.42,.14))))]; curt=sm('curt',(.5,.25,.15),.9,emit=.28,ecol=(1,.25,.07)); aw1=sm('aw1',(.11,.15,.27),.5); aw2=sm('aw2',(.42,.43,.50),.5); pot=sm('pot',(.28,.10,.06),.5); leafm=sm('leaf',(.045,.075,.10),.5); flo=[sm('fl%d'%i,c,.6) for i,c in enumerate(((.55,.13,.16),(.62,.45,.52),(.45,.22,.42)))]
bulb=sm('bulb',(1,.7,.4),.5,emit=5.,ecol=(1,.50,.2)); pole=mat('pole',(.05,.06,.07),.6)
def wl(loc,e,r=.6,col=(1,.55,.28)): L=bpy.data.lights.new('w','POINT'); L.energy=e; L.shadow_soft_size=r; L.color=col; o=link(bpy.data.objects.new('w',L)); o.location=loc; return o
DRIP=[]; PIPES=[]
def house(sg,y0,w,fl,pi,kind):
    P=PL[pi]; wd=wood[pi%3]; H0=19.; FH=14.; H=H0+FH*fl
    def a(u,o,z,su,so,sz,m,ch=.10): B_.add((sg*(XF-o),y0+u,z),(so,su,sz),m,ch)          # u along the front, o out of it
    nw=max(2,int(w//8.5)); pw=w/nw; ww=4.4; wh=7.6
    def window(u,z,lit,sh=True):
        if lit is None: WINS.append((sg,y0+u,z))
        a(u,-.95,z,ww+.2,.1,wh+.2,warm[lit] if lit is not None else glass,.02)
        if lit is not None:
            for q in(-1,1): a(u+q*ww*.36,-.80,z,ww*.24,.12,wh,curt,.04)
        for q in(-1,1): a(u+q*ww/2,-.45,z,.36,.5,wh,trim); a(u,-.45,z+q*wh/2,ww+.36,.5,.36,trim)
        a(u,-.5,z,.2,.3,wh,trim,.05); a(u,-.5,z+1.,ww,.3,.2,trim,.05); a(u,.35,z-wh/2-.35,ww+1.5,1.5,.45,trim); a(u,.22,z+wh/2+.6,ww+1.2,.6,.7,trim)
        if sh:
            for q in(-1,1):
                su=u+q*(ww/2+1.25); a(su,.22,z,2.0,.28,wh+.3,wd)
                for i in range(9): a(su,.42,z-wh/2+.6+i*.8,1.5,.16,.55,wd,.06)
    for f in range(fl):                                         # upper floors with real window holes
        z=H0+f*FH; zc=z+6.6; a(w/2,-1,z+1.35,w,2,2.9,P); a(w/2,-1,z+12.3,w,2,3.6,P)
        for i in range(nw+1):
            l=0 if i==0 else (i-.5)*pw+ww/2; r=w if i==nw else (i+.5)*pw-ww/2; a((l+r)/2,-1,zc,r-l,2,wh+.2,P,.02)
        for i in range(nw):
            lit=RS.choice((None,0,1,None,0)); window((i+.5)*pw,zc,lit)
            if RS.random()<.4:
                a((i+.5)*pw,1.25,zc-wh/2+.1,ww+.6,1.1,1.1,wd)
                for j in range(9): ball('bl',RS.uniform(.35,.6),(sg*(XF-1.25-RS.uniform(-.3,.5)),y0+(i+.5)*pw-ww/2+.3+j*.5,zc-wh/2+.9+RS.uniform(0,.4)),(1,1,.9),RS.choice((leafm,leafm,flo[pi%3])),None,10)
    a(w/2,.3,H0-.2,w,1.0,.9,trim); a(w/2,.5,H+.3,w,1.6,1.0,trim); a(w/2,-9,H/2,w,14,H,P,.02)
    n=int(w/1.5); R=Euler((0,rad(sg*-42),0)).to_matrix()
    for j in range(7):                                          # roof tiles, row on row
        for i in range(n): B_.add((sg*(XF-1.4+j*1.45),y0+(i+.5)*w/n,H+1.2+j*1.3+RS.uniform(-.05,.05)),(2.3,w/n-.08,.28),tile,.1,R)
    B_.add((sg*(XF+7),y0+w*.3,H+12),(2.6,3.2,8),P); B_.add((sg*(XF+7),y0+w*.3,H+16.2),(3.1,3.7,.6),trim)
    tube('gut',[(sg*(XF-2.0),y0+.1,H+.95),(sg*(XF-2.0),y0+w-.1,H+.95)],.42,iron,10); px,py=sg*(XF-.75),y0+.7
    tube('pipe',[(sg*(XF-2.0),py,H+.8),(sg*(XF-1.6),py,H-.6),(px,py,H-2),(px,py,1.9),(sg*(XF-1.3),py,1.1),(sg*(XF-1.9),py,.9)],.40,iron,12); PIPES.append((sg*(XF-2.0),py)); [B_.add((px,py,z),(1.1,1.1,.4),iron) for z in(5,17,30,H-4)]
    a(w/2,.15,1.1,w,.7,2.2,stone)
    # ground floor
    if kind=='shop':
        a(w/2,-1,17.3,w,2,3.4,P); a(w*.34,-3,9,w*.56,.1,12.6,warm[2],.02); gw=w*.56
        for q in(-1,1): a(w*.34+q*gw/2,0,9,.7,1.,12.8,wd)
        for q in(-.17,.17): a(w*.34+q*gw,-.1,9,.3,.5,12.6,wd)
        a(w*.34,0,15.6,gw+.7,1.1,1.0,wd); a(w*.34,0,2.6,gw+.7,1.1,1.2,wd); a(w*.34,.0,12.4,gw,.4,.3,wd)
        for z in(4.2,7.4): 
            a(w*.34,-1.7,z,gw-.6,1.4,.25,wd)
            for j in range(int(gw/1.5)): r=RS.uniform(.4,.62); ball('loaf',r,(sg*(XF+1.5),y0+w*.34-gw/2+1.+j*1.45,z+.1+r*.6),(1,1.25,.75),pot if RS.random()<.5 else trim,None,12)
        a(w*.79,-.3,8,5.4,.5,15.6,wd); a(w*.79,.0,10,3.6,.2,8.,warm[0],.05); a(w*.79,.12,10,.25,.25,8,wd); a(w*.79,.12,10,3.6,.25,.25,wd); a(w*.79,.8,1.0,6.,2.,.9,stone); ball('knob',.2,(sg*(XF-.25),y0+w*.79-2.1,7),(1,1,1),trim,None,12)
        a(w*.79,2.2,16.7,7.4,4.6,.45,tile,.15)
        for u in(w*.03,w*.645,w*.95): a(u,-.6,9,w*.06,1.4,15.,P)
        m_=int(gw/1.5)+2; R=Euler((0,rad(sg*28),0)).to_matrix(); ds=(gw+3)/m_
        for i in range(m_):                                     # striped awning, scalloped edge
            u=w*.34-gw/2-1.5+(i+.5)*ds; B_.add((sg*(XF-3.0),y0+u,15.4),(6.6,ds,.22),(aw1,aw2)[i%2],.08,R); B_.add((sg*(XF-5.85),y0+u,13.3),(.16,ds*.96,1.5),(aw1,aw2)[i%2],.07); ball('sc',ds*.47,(sg*(XF-5.85),y0+u,12.6),(.18,1,.9),(aw1,aw2)[i%2],None,12); DRIP.append((sg*(XF-5.95),y0+u))
        for q in(-1,1): tube('arm',[(sg*XF,y0+w*.34+q*gw*.5,11.5),(sg*(XF-5.7),y0+w*.34+q*gw*.5,13.7)],.11,iron,8)
        q=area('shop',(sg*(XF-.6),y0+w*.34,9.5),(0,y0+w*.34,3),11,5200,(1,.56,.28)); q.visible_camera=False; q.visible_glossy=False
        for j in range(5):                                      # buckets of flowers, pulled in under the awning
            u=w*.34-gw/2+1.2+j*gw/5.2; c=(sg*(XF-2.1),y0+u); lathe('bucket',[(0,.6),(.62,.6),(.85,2.3),(.7,2.3),(0,2.0)],m=(iron,pot,trim)[j%3],seg=20).location=(*c,0)
            for i in range(13): an=RS.uniform(0,6.3); r=RS.uniform(0,.85); ball('bl',RS.uniform(.22,.36),(c[0]+r*math.cos(an),c[1]+r*math.sin(an),2.5+RS.uniform(.1,1.3)*(1.2-r)),(1,1,.85),flo[j%3] if i%3 else leafm,None,10)
    else:
        du=w*.27; a(w/2,-1,17.6,w,2,2.9,P); a(du,-1.2,8.6,5.6,.4,15,wd)
        for q in(-1,1):
            a(du+q*3.1,.1,8.6,.8,1.1,15.4,trim)
            for z in(4.6,10.6): a(du+q*1.25,-.9,z,1.9,.3,4.6,wd,.15)
        a(du,.1,16.5,7.2,1.3,.9,trim); a(du,-.9,14.6,4.6,.1,1.7,warm[1],.03); a(du,2.3,17.6,8.4,5.,.45,tile,.15); a(du,1.0,.9,6.6,3.,.8,stone); a(du,.3,1.6,5.6,1.8,.8,stone)
        for q in(-1,1): tube('brk',[(sg*XF,y0+du+q*3.6,14.2),(sg*(XF-4),y0+du+q*3.6,17.3)],.16,iron,8)
        wu=w*.72; a((du+2.8+wu-ww/2)/2,-1,8.9,wu-ww/2-du-2.8,2,15.,P,.02); a((wu+ww/2+w)/2,-1,8.9,w-wu-ww/2,2,15.,P,.02); a((du-2.8)/2,-1,8.9,du-2.8,2,15.,P,.02); a(wu,-1,3.4,ww+.2,2,3.8,P,.02); a(wu,-1,14.9,ww+.2,2,2.9,P,.02); window(wu,9.4,0)
        lu=w*.5; x=sg*(XF-2.6); tube('la',[(sg*XF,y0+lu,15.2),(sg*(XF-1.4),y0+lu,15.9),(x,y0+lu,15.3)],.13,iron,8); ball('bulb',.55,(x,y0+lu,13.5),(1,1,1.25),bulb,None,20); B_.add((x,y0+lu,14.9),(1.7,1.7,.3),iron); B_.add((x,y0+lu,12.4),(1.1,1.1,.25),iron)
        for p in(-1,1):
            for q in(-1,1): tube('lb',[(x+p*.75,y0+lu+q*.75,14.8),(x+p*.5,y0+lu+q*.5,12.5)],.06,iron,6)
        wl((sg*(XF-3.4),y0+lu,13.2),2600,1.); LAMPS.append((sg*(XF-3.4),y0+lu))
LAMPS=[]
KR=['shop','door','door','shop','door','shop','door','door','shop','door','door','shop']; KL=['door','shop','door','door','shop','door','shop','door','door','shop','door','door']
for sg,K_,y,w_ in((1,KR,-62.,(25,20,22,26)),(-1,KL,-62.,(21,26,20,23))):
    for i,kd in enumerate(K_):
        if 90<y<138: y=138.                                     # the second cross street, for the tram of the last picture
        house(sg,y,w_[i%4],2+(i*7+(sg>0))%3%2,(i*2+(sg>0)*1+i//5)%5,kd); y+=w_[i%4]
# the cross street and what stands behind it
for i in range(-4,5): 
    x=i*24.; m=PL[(i*3)%5]; h=40+((i*5)%4)*5; B_.add((x,-112,h/2),(23.4,12,h),m,.2)
    for a_ in range(3):
        for b_ in range(3): l=RS.random()<.5; B_.add((x-7+a_*7,-105.95,10+b_*12),(4.3,.3,7.5),warm[a_%2] if l else glass,.05); B_.add((x-7+a_*7,-105.7,5.7+b_*12),(5.4,.8,.5),trim)
    B_.add((x,-105.5,h),(24,2,1.1),trim); R=Euler((rad(-40),0,0)).to_matrix(); B_.add((x,-111,h+5),(24,16,.6),tile,.1,R)
B_.add((CX,-124,40),(13,13,80),PL[3],.2); B_.add((CX,-117,70),(15,2,1.2),trim); q=lathe('roof',[(0,0),(10.5,0),(0,26)],m=tile,seg=4,a0=45,a1=405); q.location=(CX,-124,80)
q=lathe('clock',[(0,0),(4.6,0),(4.6,.5),(0,.5)],m=sm('clockf',(.9,.7,.5),.6,emit=1.3,ecol=(1,.66,.42)),seg=40); q.rotation_euler=(math.pi/2,0,math.pi); q.location=(CX,-117.3,62); [B_.add((CX+dx,-116.6,62+dz),s_,iron,.05) for dx,dz,s_ in((0,1.5,(.5,.2,3.4)),(1.1,0,(2.4,.2,.5)))]
# ground: domed wet stones in running water; where the lane sags they go under and a puddle stands
def dip(x,y): return max(0,math.sin(x*.33+1.1)*math.sin(y*.17+.6)+.35*math.sin(x*.8+y*.31)-.42,1.25-math.hypot((x-.6)/5.2,(y-15.5)/4.4))*(0. if 21<y<44 else 1.)
def stones():
    th=[(0,0)]; RI=((.93,.70),(.80,.95),(.45,1.06)); n=12; Vs=[];Fs=[]; r=np.random.RandomState(3); y=-62.; row=0
    while y<205:
        x=-10.9+(row%2)*.8-.8
        while x<11:
            w_=r.uniform(1.35,1.85); l=r.uniform(1.12,1.3)
            x0=max(x,-10.95); x1=min(x+w_,10.95); cx=(x0+x1)/2; hw=(x1-x0)/2-.07; x+=w_
            if hw<.2: continue
            cy=y+r.uniform(-.06,.06); z0=.05-.34*min(1,dip(cx,cy))-.20*max(0,(abs(cx)-8.9)/2)+r.uniform(-.03,.05); k0=len(Vs); tx,ty=r.uniform(-.06,.06,2)
            for s_,h in((1.,-.35),)+RI:
                for i in range(n): a=2*math.pi*(i+.5)/n; c,s=math.cos(a),math.sin(a); e=.45; px=hw*s_*math.copysign(abs(c)**e,c); py=(l/2-.03)*s_*math.copysign(abs(s)**e,s); Vs.append((cx+px,cy+py,z0+(h-.95)*.28+px*tx+py*ty))
            Vs.append((cx,cy,z0+.14*.28)); 
            for j in range(3): Fs+=[(k0+j*n+i,k0+j*n+(i+1)%n,k0+(j+1)*n+(i+1)%n,k0+(j+1)*n+i) for i in range(n)]
            Fs+=[(k0+3*n+i,k0+3*n+(i+1)%n,k0+4*n) for i in range(n)]
        y+=1.27; row+=1
    m=sm('cob',(.11,.125,.165),.15,spec=.8); k=N(m); g=k.n('ShaderNodeNewGeometry'); k.bump(k.n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':3.5,'Detail':5.}).outputs[0],.35,.07); k.l(k.ramp(g.outputs['Random Per Island'],[(0,(.030,.036,.060)),(.6,(.060,.068,.098)),(1,(.10,.09,.105))]),k.b.inputs['Base Color']); return mesh('cobbles',Vs,Fs,[m],sharp=80)
stones()
slab=sm('slab',(.15,.16,.20),.3); k=N(slab); k.bump(k.n('ShaderNodeTexNoise',{'Vector':k.n('ShaderNodeNewGeometry').outputs['Position'],'Scale':2.5,'Detail':5.}).outputs[0],.3,.08)
for sg in(-1,1):
    y=-62.
    while y<205: w_=RS.uniform(3.4,4.6); B_.add((sg*13.3,y+w_/2,.25),(3.9,w_-.1,.7+RS.uniform(-.03,.03)),slab,.1); B_.add((sg*11.25,y+w_/2,.27),(.6,w_-.06,.78),stone,.14); y+=w_
for y in(-76.5,-86.5,126.5,116.5): 
    for d in(0,1.0): B_.add((0,y-d,.02),(220,.35,.14),iron,.03)
# the tram: everybody inside is dry
TR=empty('tram'); tb=Batch(); tc1=sm('tram1',(.30,.055,.07),.25,coat=.6); tc2=sm('tram2',(.62,.55,.52),.3,coat=.5)
tb.add((0,0,6),(74,10.5,8),tc1,1.2); tb.add((0,0,10.4),(74.3,10.8,.8),tc2,.3); tb.add((0,0,22),(74,10.5,3.4),tc2,1.3); tb.add((0,0,24.2),(60,7,1.6),iron,.5); tb.add((0,0,2),(66,9,2.6),iron,.5); tb.add((0,0,15.5),(72.4,9.4,9.5),warm[0],.3)
for i in range(13): tb.add((-36+i*6,0,15.5),(.9,10.5,10),tc2,.2)
for i in range(11): h=RS.uniform(11.6,13.4); ball('ph',1.1,(-33+i*6+RS.uniform(-1,1),4.8,h),(1,.3,1.15),iron,TR,14); ball('pb',1.9,(-33+i*6,4.8,h-2.9),(1,.2,1.1),iron,TR,14)
tb.done(TR)
for s_ in(-1,1): ball('hl',.8,(37.1,s_*3.2,6),(.4,1,1),bulb,TR,16)
q=wl((0,8,13),9000,4.); q.parent=TR; q=wl((-24,8,13),9000,4.); q.parent=TR; tube('wire',[(-120,-82,37),(120,-82,37)],.12,iron,6); tube('wire',[(-120,121,37),(120,121,37)],.12,iron,6); tube('pan',[(4,0,25),(8,0,31),(4,0,36.6)],.2,iron,6).parent=TR
for y,z in((-40,36),(10,35),(75,36)): tube('str',[(-XF,y,z),(-7,y,z-1.8),(0,y,z-2.3),(7,y,z-1.8),(XF,y,z)],.07,iron,6)
# a hanging sign, swinging
SIGN=empty('sign'); SIGN.location=(-10.9,-15,17.5); tube('arm',[(-15,-15,17.7),(-9.6,-15,17.7)],.14,iron,8); q=rbox('sg',.35,4.,3.2,.5,wood[1],0,2); q.parent=SIGN; q.location=(0,0,-4.4); [setattr(tube('ch',[(0,d,0),(0,d,-1.3)],.05,iron,6),'parent',SIGN) for d in(-1.3,1.3)]; q=tube('pretz',[(.24,1.0*math.sin(a)*(1+.1*math.cos(3*a)),-2.9+.85*math.cos(a)) for a in np.linspace(0,2*math.pi,30)],.17,trim,8); q.parent=SIGN
# the cat, dry on a step under a porch
CATM=sm('catm',(.34,.32,.35),.9,sheen=.5); CATW=sm('catw',(.6,.58,.57),.9,sheen=.5); CAT=empty('cat'); CAT.scale=(1.15,)*3; wl((-12.2,-18.6,6.5),260,.6)
q=lathe('catb',[(0,0),(1.0,0),(1.12,.5),(.98,1.4),(.66,2.3),(.42,2.8),(0,2.9)],m=CATM,seg=32); q.parent=CAT; q.scale=(.86,1.05,1); CH=empty('ch',CAT); CH.location=(0,.35,3.2); ball('h',.74,(0,0,0),(1.05,.92,.9),CATM,CH,32); ball('mz',.30,(0,.60,-.20),(1.1,.6,.75),CATW,CH,20); ball('chest',.55,(0,.62,1.35),(.85,.8,1.6),CATW,CAT,20)
for s_ in(-1,1): q=lathe('ear',[(0,0),(.30,0),(0,.62)],m=CATM,seg=16); q.parent=CH; q.location=(s_*.42,0,.45); q.rotation_euler=(0,rad(s_*14),0); ball('ce',.10,(s_*.28,.64,.06),(1,.5,1.2),eye,CH,14); ball('paw',.28,(s_*.33,1.0,.16),(.9,1.3,.7),CATW,CAT,16)
TAIL=limb('tail',[(.7,-.6,.25),(1.4,-.1,.22),(1.5,.8,.22),(.9,1.3,.22),(.3,1.4,.24)],.20,CATM,CAT)
# the others: coats, no faces close enough to read, dark umbrellas or none
SK=sm('sk',(.42,.23,.14),.6)
OLEG=[]; OHEAD=[]
def other(x,y,col,turn,um=True,hat=None,h=.95):
    E=empty('other'); E.location=(x,y,.55 if abs(x)>11 else 0); E.rotation_euler=(0,0,rad(turn)); E.scale=(h,)*3; m=sm('oc',col,.9,sheen=.3); q=lathe('coat',[(0,3.6),(1.95,3.6),(1.9,6),(1.75,9),(1.62,10.6),(1.1,11.6),(.5,12),(0,12)],m=m,seg=40); q.scale=(1,.75,1); q.parent=E
    LG=[]; OLEG.append(LG)
    for s_ in(-1,1): g=empty('ol',E); g.location=(s_*.75,0,4.4); limb('l',[(0,0,0),(0,0,-3.9)],.6,iron,g); ball('sh',.62,(0,.35,-4.05),(.85,1.5,.6),iron,g,16); LG.append(g)
    HQ=empty('hq',E); HQ.location=(0,0,12.3); OHEAD.append(HQ)
    ball('hd',1.45,(0,0,13.5),(.95,.95,1.05),SK,E,24); ball('hr',1.55,(0,-.25,13.9),(1,1,.95),hat or iron,E,24); ball('ns',.2,(0,1.45,13.3),(1,1,1),SK,E,10)
    for s_ in(-1,1): ball('oe',.15,(s_*.5,1.32,13.6),(1,.5,1.2),eye,E,10)
    for c in list(E.children):
        if c.name.split('.')[0] in('hd','hr','ns','oe'): c.parent=HQ; c.location.z-=12.3
    if um:
        limb('a',[(1.5,0,10.6),(2.1,.6,8.8),(1.1,1.7,9.6)],.55,m,E); ball('f',.5,(1.0,1.85,9.9),(1,1,1),SK,E,14); um_=sm('ou',(.035,.045,.085),.35); P_=[(4.4*math.sin(a),3*math.cos(a)-.7) for a in np.linspace(0,1.33,9)]; q=lathe('uc',[*[(r,z) for r,z in P_],*[(r,z-.08) for r,z in P_[::-1]]],m=um_,seg=8,sharp=20); q.parent=E; q.location=(.6,1.2,15.4); limb('us',[(1.0,1.8,9),(.6,1.2,18)],.1,iron,E)
    else:
        for s_ in(-1,1): limb('a',[(s_*1.5,0,10.6),(s_*2.0,.5,8.6),(s_*.5,1.6,8.3)],.52,m,E)
    return E
OT=[other(-5.5,-44,(.16,.13,.22),186),other(7.5,-57,(.13,.17,.27),0),other(11.9,-14,(.085,.075,.14),-50,False,sm('hatA',(.20,.10,.10),.9))]
HW=min((w for w in WINS if w[0]==1 and w[2]<40),key=lambda w:abs(w[1]-82)); HOME=mat('home',(.3,.1,.03),.8,emit=0.,ecol=(1,.42,.14)); q=rbox('home',.1,4.5,7.7,.02,HOME,0,2); q.location=(HW[0]*(XF+.7),HW[1],HW[2]-3.85)
B_.done(); LOOSE=False
for (q,seg),(m,L) in BB.items(): f=_SP[seg][1]; k=len(L[0]); mesh('balls',np.concatenate(L),[tuple(i*k+j for j in p) for i in range(len(L)) for p in f],[m],sharp=180).visible_glossy=m.name!='bulb'
# everything further away sinks into the blue of the rain
for m in STM:
    k=N(m); o_=m.node_tree.nodes['Material Output']; d_=k.n('ShaderNodeCameraData').outputs['View Distance']; f_=k.n('ShaderNodeMapRange',{0:d_,1:38.,2:230.,3:0.,4:.86},interpolation_type='SMOOTHSTEP').outputs[0]; em=k.n('ShaderNodeEmission',{0:(*[c*1.5 for c in BG],1)}); mx=k.n('ShaderNodeMixShader',{0:f_}); k.l(k.b.outputs[0],mx.inputs[1]); k.l(em.outputs[0],mx.inputs[2]); k.l(mx.outputs[0],o_.inputs[0])
gm=mat('plain',(.030,.042,.070),.07); mesh('ground',[(-300,-300,0),(300,-300,0),(300,400,0),(-300,400,0)],[(0,1,2,3)],[gm])
W=S.world.node_tree.nodes['Background']; W.inputs[0].default_value=(.27,.40,.66,1); NTW=S.world.node_tree; lp=NTW.nodes.new('ShaderNodeLightPath'); b2=NTW.nodes.new('ShaderNodeBackground'); b2.inputs[0].default_value=(*[c*1.5 for c in BG],1); ms=NTW.nodes.new('ShaderNodeMixShader'); NTW.links.new(lp.outputs['Is Camera Ray'],ms.inputs[0]); NTW.links.new(W.outputs[0],ms.inputs[1]); NTW.links.new(b2.outputs[0],ms.inputs[2]); NTW.links.new(ms.outputs[0],NTW.nodes['World Output'].inputs[0])
def street(t):                                                 # what the street does by itself
    SIGN.rotation_euler=(0,rad(6*math.sin(t*2.1)),0); TR.location=(mix(-62,75,lin(t,-.6,3.2)),-81.5,0) if t<10 else (mix(66,-58,lin(t,16.0,19.0)),121,0); TR.rotation_euler=(0,0,0 if t<10 else math.pi)
    CAT.location=(-13.,-20.4,1.45); CAT.rotation_euler=(0,0,rad(35)); CH.rotation_euler=(rad(8+6*math.sin(t*1.1)),0,rad(-25+20*ss(t,1,1.6)))
    for i,v in((0,-6.5),(1,5.5)):
        E=OT[i]; on=t<5.2
        for c in E.children_recursive: c.hide_render=not on
        E.location.y=(-44,-57)[i]+v*t; E.location.z=.14*abs(math.sin(t*6.4+i)); [setattr(g,'rotation_euler',(rad(s_*24*math.sin(t*6.4+i)),0,0)) for g,s_ in zip(OLEG[i],(-1,1))]
    for o in S.objects:
        if o.name.startswith("clock"): o.hide_render=True
        elif o.type=="LIGHT" and o.name.startswith("w"): o.visible_glossy=t<5.2 or o.parent is not None
    HOME.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.3*ss(t,17.5,17.65)
