from lib import *; from sdf import *
import sdf
def nbump(m,sc,st,d,det=2.):
    k=N(m); k.bump(k.n('ShaderNodeTexNoise',{'Vector':k.n('ShaderNodeTexCoord').outputs['Object'],'Scale':sc,'Detail':det}).outputs[0],st,d); return m
def mats():
    M={}
    M['skin']=mat('skin',(.50,.225,.115),.42,sss=.12,coat=.12,coat_r=.35)
    M['skin2']=mat('skin2',(.86,.47,.33),.40,sss=.15,coat=.15,coat_r=.3)
    for k in('skin','skin2'): M[k].node_tree.nodes['Principled BSDF'].inputs['Subsurface Scale'].default_value=.12
    M['hair']=mat('hair',(.022,.012,.012),.52,coat=.0); M['hair2']=mat('hair2',(.20,.075,.03),.4,coat=.2)
    M['eye']=mat('eye',(.008,.006,.008),.05,coat=1.,coat_r=.02); M['white']=mat('white',(.9,.87,.82),.15,coat=1.)
    M['mouth']=mat('mouth',(.20,.015,.02),.35); M['tongue']=mat('tongue',(.75,.16,.15),.3,coat=.5); M['line']=mat('line',(.13,.035,.025),.5)
    M['blush']=mat('blush',(.85,.25,.18),.5)
    m=M['knit']=mat('knit',(.80,.36,.035),.75,sheen=.4); k=N(m); tc=k.n('ShaderNodeTexCoord').outputs['Object']
    w=k.n('ShaderNodeTexWave',{'Vector':tc,'Scale':4.2,'Distortion':.6,'Detail':1.,'Detail Scale':2.},bands_direction='X'); w2=k.n('ShaderNodeTexWave',{'Vector':tc,'Scale':7.,'Distortion':1.2},bands_direction='Z')
    k.bump(k.math('ADD',w.outputs[1],k.math('MULTIPLY',w2.outputs[1],.5)),.35,.035)
    M['wall']=nbump(mat('wall',(.20,.29,.43),.5),60,.05,.01); M['trim']=mat('trim',(.80,.74,.65),.3,coat=.4,coat_r=.15)
    M['seat']=nbump(mat('seat',(.018,.15,.165),.62,sheen=.5),90,.25,.01); M['cover']=nbump(mat('cover',(.80,.72,.60),.8,sheen=.3),110,.25,.008)
    M['pipe']=mat('pipe',(.75,.30,.10),.5); M['plast']=mat('plast',(.42,.43,.46),.35,coat=.3)
    M['pearl']=mat('pearl',(.86,.86,.86),.16,coat=1.,coat_r=.03); M['sil']=mat('sil',(.33,.36,.41),.5,sss=.1); M['mesh']=mat('mesh',(.03,.03,.035),.4,.8); M['chrome']=mat('chrome',(.85,.86,.88),.12,1)
    M['roar']=mat('roar',(.02,.10,.80),.12,coat=1.,emit=.35,ecol=(.03,.14,1.)); M['anti']=mat('anti',(.92,.93,.97),.1,coat=1.,emit=.25,ecol=(.8,.88,1.)); M['cry']=mat('cry',(.95,.16,.015),.14,coat=1.,emit=.45,ecol=(1.,.16,.01))
    M['tear']=mat('tear',(.45,.78,1.),.04,coat=1.,emit=.25,ecol=(.5,.8,1.),sss=.3); M['water']=mat('water',(.45,.72,.95),.02,trans=1.,ior=1.33); 
    m=bpy.data.materials.new('clear'); m.use_nodes=True; k=N(m); t=k.t; out=t.nodes['Material Output']; t.nodes.remove(t.nodes['Principled BSDF'])
    lw=k.n('ShaderNodeLayerWeight',{'Blend':.3}); f=k.ramp(lw.outputs['Facing'],[(0,(.05,)*3),(.6,(.16,)*3),(1,(.8,)*3)])
    k.l(k.n('ShaderNodeMixShader',{0:f,1:k.n('ShaderNodeBsdfTransparent',{'Color':(.95,.98,1,1)}).outputs[0],2:k.n('ShaderNodeBsdfGlossy',{'Roughness':.02}).outputs[0]}).outputs[0],out.inputs[0]); M['clear']=m
    return M
EARC=(-.10,-.90,-.10)
def ear(c,s=1.,side=-1):
    "outer ear facing -y (side=-1). bowl in the middle where the earbud sits"
    c=np.array(c,float); R=rot('y',12)@rot('x',90)
    Ro=rot('z',side*-14)
    def T(p): return (p-c)@Ro/s*np.array([1,-side,1]) if side<0 else (p-c)@Ro/s*np.array([1,1,1])
    L=rot('y',-14)
    base=ell((0,.05,0),(.27,.10,.38),L); helix=torus((0,-.045,.03),.225,.05,rot('y',-14)@rot('x',90),(1,1.42,1)); lobe=ell((.05,-.02,-.33),(.12,.07,.12))
    bowl=ell((.05,-.10,-.07),(.135,.13,.17)); anti=cap((-.10,-.06,.18),(-.12,-.055,-.12),.045,.035); trag=ell((.19,-.065,-.08),(.055,.05,.085)); groove=torus((0,-.09,.03),.165,.03,rot('y',-14)@rot('x',90),(1,1.4,1))
    body=U(.05,sub(.05,sub(.05,U(.07,base,helix,lobe),groove),bowl),anti,trag)
    return lambda p: body(T(p) if side<0 else T(p)*np.array([1,-1,1]))*s
def person(M):
    root=empty('person'); head=empty('phead',root); H={}
    cr=ell((-.10,0,.14),(1.02,.88,.98)); jaw=ell((.24,0,-.44),(.70,.62,.60)); 
    base=U(.55,cr,jaw,ell((.52,0,-.52),(.42,.44,.36)))
    face=U(.22,U(.16,base,ell((1.08,0,-.17),(.19,.155,.15))),cap((.90,0,.12),(1.06,0,-.10),.09,.11))
    face=U(.35,face,ell((.66,.36,-.36),(.24,.22,.22)),ell((.66,-.36,-.36),(.24,.22,.22)))
    neck=cap((-.18,0,-.7),(-.38,0,-1.9),.44,.52)
    skull=U(.10,U(.3,face,neck),ear(EARC),ear((-.10,.90,-.10),1.,1))
    H['skull']=skull
    def mkface(puff=0.,res=.018):
        o=bpy.data.objects.get('face'); 
        if o: bpy.data.objects.remove(o)
        g=skull if puff<.02 else U(.12,skull,*[ell((.66,y*(.44+.10*puff),-.47),(.26+.10*puff,.20+.16*puff,.20+.14*puff)) for y in(-1,1)])
        H['skin']=g; return sculpt('face',g,(-1.35,-1.35,-2.1),(1.4,1.35,1.35),res,M['skin'],head)
    H['mkface']=mkface; mkface()
    cv=inter(.03,ell((.97,0,-.43),(.32,.33,.27)),plane((0,0,1),-.43)); H['cav']=cv
    ex=[sculpt('pmin',inter(.01,sub(.01,off(cv,.012),off(cv,-.012)),off(skull,-.012)),(.4,-.6,-1.),(1.02,.6,-.2),.014,M['mouth'],head),sculpt('ptong',lambda p:U(.10,cap((.72,0,-.60),(1.02,0,-.62),.12),cap((1.02,0,-.62),(1.10,0,-.80),.12,.13))(p*np.array([1,.72,1])),(.4,-.5,-1.1),(1.4,.5,-.3),.014,M['tongue'],head)]
    old=bpy.data.objects['face']; old.name='face0'; sf=sculpt('facesilly',sub(.05,skull,cv),(-1.35,-1.35,-2.1),(1.4,1.35,1.35),.018,M['skin'],head)
    def silly(on): old.hide_render=on; sf.hide_render=not on; [setattr(o,'hide_render',not on) for o in ex]
    H['silly']=silly; silly(False)
    def hairline(p):
        x,y,z=p.T; d=-(-.62*x+.78*z-.02+.10*np.cos(y*2.)-.10*np.exp(-((x+.12)/.22)**2))   # negative = hair side
        return d
    from scipy.spatial import cKDTree
    # hair = a pile of soft round curls sitting on the scalp
    n=230; i_=np.arange(n)+.5; ph=np.arccos(1-2*i_/n); th=np.pi*(1+5**.5)*i_; D_=np.stack([np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)],-1)
    rg=np.random.default_rng(3); cen=np.array([-.12,0,.16])+D_*np.array([1.02,.90,.99])*(1+.045*rg.standard_normal(n))[:,None]
    x,y,z=cen.T; keep=(-.62*x+.78*z>.16)|((x<-.50)&(z>-.62)); keep&=~((np.abs(y)>.62)&(np.abs(x+.06)<.33)&(z<.36)); top=cen[keep&(z>.75)]+np.array([.06,0,.16]); cen=np.r_[cen[keep],top]
    rr=.168+.035*rg.random(len(cen)); T_=cKDTree(cen)
    def ha(p):
        d,j=T_.query(p,k=4); d=d-rr[j]; o=d[:,0]
        for q in range(1,4): o=_s(o,d[:,q],.07)
        return o
    def hair(p): return ha(p)
    _s=sdf._smin
    sculpt('hair',hair,(-1.5,-1.3,-1.0),(1.25,1.3,1.6),.016,M['hair'],head)
    for s in(-1,1):
        e=empty(f'eye{s}',head); e.location=(.80,s*.36,.06); e.rotation_euler=(0,0,s*.36); H[f'eye{s}']=e
        w=sculpt('ew',ell((0,0,0),(.085,.135,.165)),(-.2,-.2,-.2),(.2,.2,.2),.012,M['white'],e)
        p=sculpt('ep',ell((0,0,0),(.05,.085,.105)),(-.15,-.15,-.15),(.15,.15,.15),.008,M['eye'],e); p.location=(.055,0,0); H[f'pup{s}']=p
        g=sculpt('eg',ell((0,0,0),(.014,.018,.021)),(-.05,)*3,(.05,)*3,.005,mat('glint',(1,1,1),.2,emit=2.),p); g.location=(.042,-.026,.030)
        l=sculpt('lid',inter(.01,sub(.004,ell((0,0,0),(.112,.165,.195)),ell((0,0,0),(.092,.142,.172))),plane((0,0,-1),0)),(-.25,)*3,(.25,)*3,.012,M['skin'],e); H[f'lid{s}']=l
        b=tube('brow',[(0,.31*(u-.55),.035-.16*(u-.6)**2) for u in np.linspace(0,1,16)],.038,M['hair'],seg=16,rad=[.45+.55*math.sin(math.pi*min(1,.12+u*.8))for u in np.linspace(0,1,16)]); b.parent=e; b.location=(.075,0,.25); H[f'brow{s}']=b
    H['root'],H['head']=root,head; [onskin(H[f'brow{s}'],skull,head,.012) for s in(-1,1)]; TOR=empty('tor',root); TOR.location=(.05,0,.55); H['tor']=TOR; H['mouth']=None
    # torso
    def body(p):
        q=U(.45,ell((-.55,0,-3.9),(1.25,1.75,1.75)),ell((-.35,0,-5.4),(1.3,1.7,2.2)),cap((-.55,-1.45,-3.1),(.35,-1.95,-5.2),.50,.44),cap((-.55,1.45,-3.1),(.35,1.95,-5.2),.50,.44))(p)
        return q+.012*np.sin(p[:,2]*2.6+2*np.sin(p[:,0]*1.7))
    tor=sculpt('torso',body,(-2.2,-2.8,-7),(1.7,2.8,-1.9),.035,M['knit'],TOR)
    col=torus((-.36,0,-2.02),.55,.15,rot('y',14)); sculpt('collar',lambda p:col(p)+.018*np.sin(38*np.arctan2(p[:,1],p[:,0]+.36)),(-1.3,-1,-2.6),(.6,1,-1.5),.016,M['knit'],TOR)
    H['face']=skull; return H
def onskin(o,skin,head,lift=.0):
    "drop a line's points onto the skin (head space), so nothing floats beside the face"
    bpy.context.view_layer.update(); A=np.array(head.matrix_world.inverted()@o.matrix_world); B=np.linalg.inv(A); P=o.data.splines[0].points
    q=np.array([p.co[:3] for p in P])@A[:3,:3].T+A[:3,3]
    for _ in range(14):
        e=.004; d=skin(q); g=np.stack([skin(q+np.eye(3)[i]*e)-skin(q-np.eye(3)[i]*e) for i in range(3)],1); g/=np.linalg.norm(g,axis=1,keepdims=True)+1e-9; q=q-(d-lift)[:,None]*g*.8
    q=q@B[:3,:3].T+B[:3,3]
    for p,c in zip(P,q): p.co=(*c,1)
def smile(H,M,kind,name='pmouth'):
    o=bpy.data.objects.get(name); 
    if o: bpy.data.objects.remove(o)
    X=lambda y:.965-.55*y*y
    P={'flat':[(y,-.56+.0*y) for y in(-.27,0,.27)],'smile':[(-.30,-.43),(-.17,-.54),(0,-.58),(.17,-.54),(.30,-.43)],'frown':[(-.22,-.63),(-.1,-.565),(0,-.55),(.1,-.565),(.22,-.63)]}[kind]; P=[(X(y),y,z) for y,z in P]
    ts=np.linspace(0,1,len(P)); f=spline(ts,P); Q=np.array([f(t) for t in np.linspace(0,1,24)])
    lo,hi=np.full(24,.4),np.full(24,1.5)      # sit the line exactly on the skin
    for _ in range(24):
        m_=(lo+hi)/2; d=H['skin'](np.c_[m_,Q[:,1:]]); lo=np.where(d<0,m_,lo); hi=np.where(d<0,hi,m_)
    Q[:,0]=lo-.004; o=tube(name,Q,.021,M['line'],seg=12); o.parent=H['head']; return o
def baby(M,s=.86):
    root=empty('baby'); head=empty('bhead',root); head.scale=(s,)*3; H={'root':root,'head':head}
    cr=ell((-.05,0,.12),(1.0,.98,.92)); ck=[ell((.52,y,-.30),(.42,.42,.38)) for y in(-.42,.42)]
    base=U(.35,cr,ell((.25,0,-.38),(.72,.80,.55)),*ck); nose=ell((1.02,0,-.10),(.12,.13,.10))
    f=U(.08,base,nose); ears=[U(.05,sub(.06,ell((-.05,y,-.05),(.20,.12,.25)),ell((-.0,y*1.09,-.05),(.11,.09,.15)))) for y in(-.98,.98)]
    f=U(.08,f,*ears); H['f']=f
    def mk(open_,wide=.34,laugh=False):
        for n in('bface','bmin','btong','bgum'):
            o=bpy.data.objects.get(n)
            if o: bpy.data.objects.remove(o)
        c=(.92,0,-.42-.10*open_); cav=ell(c,(.42,wide,.06+.27*open_)); 
        if laugh: c=(.93,0,-.30); cav=inter(.03,ell(c,(.42,wide*1.15,.10+.36*open_)),plane((0,0,1),-.30))
        g=sub(.05,f,cav); sculpt('bface',g,(-1.25,-1.3,-1.1),(1.3,1.3,1.25),.018,M['skin2'],head)
        sculpt('bmin',inter(.01,sub(.01,off(cav,.015),off(cav,-.012)),off(f,-.012)),(.3,-.6,-1.1),(1.05,.6,0),.016,M['mouth'],head)
        o=bpy.data.objects['bmin']; 
        sculpt('btong',inter(.05,ell((.80,0,(-.56-.24*open_) if not laugh else -.36-.24*open_),(.24,wide*.66,.11),rot('y',-10)),off(f,-.03)),(.4,-.5,-1.2),(1.2,.5,-.3),.014,M['tongue'],head)
    H['mk']=mk
    for s_ in(-1,1):
        e=empty(f'beye{s_}',head); e.location=(.86,s_*.40,.12); e.rotation_euler=(0,0,s_*.42); H[f'eye{s_}']=e
        sh=tube('shut',[(0,.34*(u-.5),.045-.32*(u-.5)**2) for u in np.linspace(0,1,18)],.026,M['line'],seg=12); sh.parent=e; H[f'shut{s_}']=sh
        o=sculpt('open',ell((0,0,0),(.05,.095,.12)),(-.2,)*3,(.2,)*3,.01,M['eye'],e); H[f'open{s_}']=o; o.hide_render=True
        b=tube('bbrow',[(0,.24*(u-.5),.03-.12*(u-.5)**2) for u in np.linspace(0,1,14)],.022,M['hair2'],seg=12); b.parent=e; b.location=(.035,0,.22); H[f'brow{s_}']=b
        onskin(sh,f,head,.004); onskin(b,f,head,.004); t=sculpt('tear',U(.06,ell((0,0,0),(.05,.075,.085)),cap((0,0,.03),(-.02,0,.16),.05,.008)),(-.15,-.15,-.15),(.15,.15,.25),.008,M['tear'],head); t.location=(.945,s_*.52,-.13); H[f'tear{s_}']=t
    def lock(P,r0,r1):
        P=np.array(P,float); g=spline(np.linspace(0,1,len(P)),P); Q=np.array([g(t) for t in np.linspace(0,1,14)]); r=np.linspace(0,1,14); r=r0+(r1-r0)*r**1.3
        return [cap(Q[i],Q[i+1],r[i],r[i+1]) for i in range(13)]
    LK=lock([(-.22,0,.94),(-.05,.0,1.16),(.26,-.04,1.34),(.56,-.06,1.27),(.60,-.06,1.08)],.24,.035)+lock([(-.28,.12,.92),(-.30,.10,1.18),(-.08,.12,1.42),(.16,.12,1.44)],.20,.03)+lock([(-.30,-.14,.92),(-.46,-.16,1.12),(-.50,-.18,1.32),(-.36,-.18,1.46)],.17,.025)
    sculpt('btuft',U(.10,*LK,ell((-.22,0,.90),(.42,.40,.16))),(-.9,-.7,.6),(.9,.7,1.6),.014,M['hair2'],head)
    sculpt('bbody',U(.3,ell((-.15,0,-1.75),(.72,.85,.95)),torus((-.05,0,-.86),.42,.12)),(-1.1,-1.1,-2.8),(1,1.1,-.6),.03,M['cover'],root)
    # hands over the seat edge (own root so the head can bob)
    hd=empty('bhands',root); H['hands']=hd
    for y in(-.78,.78):
        fs=[cap((-.02,y+d,.09),(.24-.03*abs(k-1.4),y+d*1.16,-.03),.098,.094) for k,d in enumerate((-.225,-.075,.075,.225))]+[cap((-.10,y-np.sign(y)*.20,.08),(.10,y-np.sign(y)*.40,.03),.09,.085)]
        sculpt('hand',U(.035,ell((-.14,y,.10),(.24,.28,.15)),*fs),(-.6,y-.6,-.4),(.6,y+.6,.4),.012,M['skin2'],hd)
        cu=torus((-.36,y,.07),.17,.09,rot('y',90)); sculpt('cuff',U(.12,cu,cap((-.44,y,.02),(-1.0,y*.8,-.6),.24,.3)),(-1.5,y-.7,-1.1),(-.1,y+.7,.5),.02,M['cover'],hd)
    return H
def earbud(M):
    "stem along -z, tip toward +y (into the ear), outer face toward -y. units: head about .22 across at scale .16"
    r=empty('bud')
    body=ell((0,.05,0),(.72,.62,.66)); lobe=ell((.18,.52,.05),(.46,.50,.46)); st=cap((-.12,-.12,-.35),(-.22,-.18,-1.95),.245,.225)
    f=U(.55,U(.45,body,lobe),st); f=inter(.22,f,plane((0,-1,.05),.44))
    slot=rbox((.05,-.46,.30),(.20,.10,.055),.05,rot('y',-18)); stemflat=rbox((-.18,-.41,-1.15),(.10,.035,.34),.03,rot('y',-3.5))
    g=sub(.015,sub(.03,f,stemflat),slot); sculpt('budbody',g,(-1,-1,-2.4),(1,1.3,1),.014,M['pearl'],r)
    sculpt('budslot',rbox((.05,-.40,.30),(.20,.03,.055),.025,rot('y',-18)),(-.4,-.6,0),(.5,-.2,.6),.01,M['mesh'],r)
    R=rot('z',-18)@rot('x',-90)
    tip=lathe('budtip',[(.12,.30),(.20,.28),(.36,.34),(.45,.48),(.47,.60),(.42,.74),(.32,.84),(.20,.88),(.15,.86),(.14,.74),(.12,.74)],m=M['sil'],sharp=60); neck=lathe('budneck',[(0,-.1),(.22,-.1),(.20,.34),(.14,.36),(.14,.72),(0,.72)],m=M['mesh'],sharp=40)
    e=empty('tipe',r); e.location=(.28,.78,.05); e.rotation_euler=(math.radians(-90),0,math.radians(-18)); tip.parent=e; neck.parent=e
    c=lathe('budcap',[(0,-.30),(.10,-.29),(.19,-.22),(.228,-.10),(.232,.02),(0,.02)],m=M['chrome'],sharp=50); c.parent=r; c.location=(-.225,-.185,-1.95); c.rotation_euler=(-.037,.062,0); return r
def cabin(M):
    C={}
    y=2.35
    # wall panel with a rounded window opening
    c=bpy.data.curves.new('wall','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=.10; c.bevel_depth=.05; c.bevel_resolution=4
    def se(cx,cz,a,b,n=2.7,k=120):
        t=np.linspace(0,2*np.pi,k+1)[:-1]; return [(cx+a*np.sign(np.cos(q))*abs(np.cos(q))**(2/n),cz+b*np.sign(np.sin(q))*abs(np.sin(q))**(2/n)) for q in t]
    def add(P): s=c.splines.new('POLY'); s.points.add(len(P)-1); s.points.foreach_set('co',[q for x,z in P for q in(x,z,0,1)]); s.use_cyclic_u=True
    WX,WZ,WA,WB=.30,2.45,1.42,1.90; WINS=[WX,WX-6.2,WX+6.2]
    add([(-14,-9),(14,-9),(14,5.9),(-14,5.9)]); [add(se(x,WZ,WA,WB)) for x in WINS]
    c.materials.append(M['wall']); o=link(bpy.data.objects.new('wall',c)); o.rotation_euler=(math.pi/2,0,0); o.location=(0,y,0)
    for x in WINS:      # frame: outer lip + deep funnel
        rings=[(1.16,-.17),(1.13,-.24),(1.07,-.25),(1.0,-.20),(.93,.15),(.88,.42),(.86,.46),(.84,.46)]; K=120; v=[];f=[]
        for k_,d in rings: v+=[(px,y+d,pz) for px,pz in se(x,WZ,WA*k_+.0,WB*(1+(k_-1)*WA/WB),k=K)]
        for i in range(len(rings)-1): f+=[(i*K+j,i*K+(j+1)%K,(i+1)*K+(j+1)%K,(i+1)*K+j) for j in range(K)]
        mesh('frame',v,f,[M['trim']],sharp=60)
    # shade pulled a little way down
    # ceiling cove + bin
    prof=[(5.9,y+.2),(5.8,y-.15),(5.75,y-.5),(5.4,y-1.1),(5.35,y-1.6),(5.6,y-2.1),(6.6,y-2.4),(8,y-2.45)]
    f_=spline(np.linspace(0,1,len(prof)),prof); Z=[f_(q) for q in np.linspace(0,1,50)]; v=[(x,p[1],p[0]) for x in(-14,14) for p in Z]; mesh('bin',v,[(i,i+1,51+i,50+i) for i in range(49)],[M['trim']],sharp=60)
    for x0,nm in((-3.35,'seatA'),(1.95,'seatB'),(8.6,'seatC')):
        r=empty(nm); r.location=(x0,0,0); C[nm]=r
        sculpt(nm+'b',U(.10,rbox((0,0,-5.3),(.48,1.65,4.0),.38,rot('y',4)),rbox((-.02,0,-1.1),(.44,1.30,.85),.36,rot('y',4))),(-1.2,-2.1,-9),(1.2,2.1,.2),.045,M['seat'],r)
        sculpt(nm+'c',inter(.03,off(rbox((-.02,0,-1.1),(.44,1.30,.85),.36,rot('y',4)),.035),plane((0,0,-1),1.55)),(-.9,-1.6,-1.7),(.9,1.6,.1),.022,M['cover'],r)
        for s in(-1,):
            pass
    # tray + glass on the seat ahead
    tr=empty('tray'); C['tray']=tr; tr.location=(.55,-.35,-3.35)
    o=rbox_('trayt',2.0,2.5,.12,.22,M['plast'],.045); o.parent=tr
    o=rbox_('trayr',1.72,2.2,.03,.16,mat('trayin',(.30,.31,.34),.5),.012,z0=.115); o.parent=tr
    g=lathe('glass',[(0,.0),(.30,.0),(.325,.03),(.40,.98),(.385,1.0),(.37,.98),(.30,.07),(0,.06)],m=M['clear'],sharp=50); g.parent=tr; g.location=(.25,-.35,.15)
    wt=lathe('water',[(0,.075),(.292,.075),(.340,.60),(.335,.615),(0,.61)],m=M['water'],sharp=40); wt.parent=g; C['water']=wt; C['glass']=g
    # outside: sky card, wing, engine
    m=bpy.data.materials.new('sky'); m.use_nodes=True; k=N(m); t=k.t; out=t.nodes['Material Output']; t.nodes.remove(t.nodes['Principled BSDF'])
    g=k.n('ShaderNodeSeparateXYZ',{0:k.n('ShaderNodeTexCoord').outputs['Generated']}).outputs[2]
    col=k.ramp(g,[(0,(.10,.05,.16)),(.30,(.75,.20,.12)),(.42,(1.,.42,.14)),(.52,(.75,.38,.40)),(.68,(.12,.17,.46)),(1,(.015,.03,.16))])
    tc=k.n('ShaderNodeMapping',{'Vector':k.n('ShaderNodeTexCoord').outputs['Object'],'Scale':(.05,1,.22)}); C['cloudmap']=tc
    nz=k.n('ShaderNodeTexNoise',{'Vector':tc.outputs[0],'Scale':1.6,'Detail':5.}).outputs[0]; cl=k.ramp(nz,[(.52,(0,0,0)),(.68,(1,1,1))]); mx=k.n('ShaderNodeMix',data_type='RGBA'); k.l(k.math('MULTIPLY',cl,.55),mx.inputs[0]); k.l(col,mx.inputs[6]); mx.inputs[7].default_value=(1.,.62,.46,1)
    k.l(k.n('ShaderNodeEmission',{'Color':mx.outputs[2],'Strength':1.5}).outputs[0],out.inputs[0]); sk=mesh('sky',[(-60,45,-22),(60,45,-22),(60,45,30),(-60,45,30)],[(0,1,2,3)],[m]); 
    al=mat('alu',(.50,.54,.62),.3,.85); dk=mat('dk',(.03,.035,.05),.4,.5); nac=mat('nac',(.72,.74,.80),.22,.2,coat=1.)
    en=empty('engine'); C['engine']=en; en.location=(-.15,10.5,2.0); en.rotation_mode='QUATERNION'; en.rotation_quaternion=Vector((.62,-1,-.03)).to_track_quat('Z','Y'); en.scale=(1.0,)*3; fan=empty('fan',en); C['fan']=fan
    o=lathe('nacelle',[(1.35,1.2),(1.44,1.45),(1.56,1.52),(1.70,1.40),(1.86,.7),(1.88,-.4),(1.70,-1.8),(1.35,-2.6),(1.30,-2.6),(1.30,0)],m=nac,sharp=60); o.parent=en
    o=lathe('lip',[(1.33,1.18),(1.42,1.47),(1.56,1.55),(1.72,1.42),(1.70,1.38),(1.56,1.50),(1.44,1.42),(1.35,1.18)],m=M['chrome'],sharp=60); o.parent=en
    v=[];fc=[]
    for b in range(18):
        a0=b*2*math.pi/18
        for i,rr in enumerate(np.linspace(.3,1.30,8)):
            tw=.75-.45*i/7; w=.13+.13*i/7
            for sgn in(-1,1): a=a0+sgn*w/rr*.62*math.cos(tw)+.18*(i/7)**2; v.append((rr*math.cos(a),rr*math.sin(a),.75+sgn*w*math.sin(tw)*1.2))
            if i: q=len(v); fc.append((q-4,q-3,q-1,q-2))
    o=mesh('blades',v,fc,[al],sharp=60); o.parent=fan
    o=lathe('spin',[(0,1.32),(.10,1.28),(.24,1.05),(.33,.72),(0,.72)],m=dk,sharp=50); o.parent=fan
    sw=tube('swirl',[((.05+.22*q)*math.cos(q*7),(.05+.22*q)*math.sin(q*7),1.31-.50*q) for q in np.linspace(0,1,40)],.022,M['white']); sw.parent=fan
    lathe('back_',[(0,.2),(1.32,.2),(1.32,.1),(0,.1)],m=dk).parent=en
    wv=[]
    sec=lambda cx,yy,zz,ch,th:[(cx+ch*a,yy,zz+th*b) for a,b in((.5,0),(.42,.5),(.1,.9),(-.2,.75),(-.5,.05),(-.2,-.35),(.2,-.45),(.45,-.3))]
    S_=[sec(-6.5,9.5,3.7,7.,.5),sec(-1.5,24,5.2,3.4,.30),sec(1.5,34,6.4,1.7,.16),sec(1.9,35,8.2,.9,.10)]
    for q in S_: wv+=q
    mesh('wing',wv,[(i*8+j,i*8+(j+1)%8,(i+1)*8+(j+1)%8,(i+1)*8+j) for i in range(3) for j in range(8)],[nac],sharp=40)
    return C
def rbox_(n,w,d,h,r,m,b,z0=0):
    import lib; return lib.rbox(n,w,d,h,r,m,b,10,z0)
def beads(name,m,n,r=.06,seg=24):
    "n instanced spheres; set positions/radii each frame with place()"
    import bmesh; b=bmesh.new(); bmesh.ops.create_uvsphere(b,u_segments=seg,v_segments=seg//2,radius=1.); me=bpy.data.meshes.new(name); b.to_mesh(me); b.free(); me.shade_smooth(); me.materials.append(m)
    return [link(bpy.data.objects.new(f'{name}{i}',me)) for i in range(n)]
def place(B,P,R):
    for i,o in enumerate(B):
        if i<len(P) and R[i]>1e-3: o.hide_render=False; o.location=P[i]; o.scale=(R[i],)*3
        else: o.hide_render=True

def smooth_np(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def bez(P):
    P=np.array(P,float); f=spline(np.linspace(0,1,len(P)),P); from scipy.interpolate import CubicSpline
    c=CubicSpline(np.linspace(0,1,len(P)),P,axis=0); q=c(np.linspace(0,1,1500)); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]
    g=lambda s_: np.stack([np.interp(s_,L,q[:,i]) for i in range(3)],-1); return g,L[-1]
def cryfn(u):
    "restless signal: jumps in height and spacing, never repeats"
    u=np.asarray(u,float); return np.clip(.62*np.sin(u*5.1+1.7*np.sin(u*1.3))+.55*np.sin(u*8.7+2.1*np.sin(u*2.1+1))+.35*np.sin(u*13.3+u*u*.05),-1.25,1.25)

def even(path,fn,r0,smin=0.,smax=1.,gap=1.92,nmax=400):
    "beads spaced evenly along the DISPLACED curve. fn(s,l) -> offset vector (n,3); s 0..1, l distance along the path"
    g,L=bez(path); u=np.linspace(smin,smax,2600); q=g(u*L)+fn(u,u*L); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]
    n=max(1,min(nmax,int(round(d[-1]/(gap*r0))))); t=(np.arange(n)+1)*d[-1]/n; return np.stack([np.interp(t,d,q[:,i]) for i in range(3)],-1),np.interp(t,d,u)
def zig(l,t,seed=0):
    "jagged cry: corners at uneven distances with uneven heights, all drifting and re-drawn as it goes"
    rnd=np.random.default_rng(5+seed); step=.20+.24*rnd.random(60); x=np.r_[0,np.cumsum(step)]; per=x[-1]; h=(.35+.75*rnd.random(60))*np.where(np.arange(60)%2,1,-1); h=np.r_[h,h[0]]
    k=np.mod(np.asarray(l,float)-t,per); return np.interp(k,x,h)*(1+.35*np.sin(t*5.3+np.asarray(l)*2.1))
