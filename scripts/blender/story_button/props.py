# props and what is on screen at each time
from PIL import Image, ImageDraw, ImageFont, ImageFilter
def srgb(c): return tuple(int(255*(12.92*x if x<.0031308 else 1.055*x**(1/2.4)-.055)) for x in c)
def paperbase(w,h,col,seed,spots=30):
    g=R(seed); a=np.ones((h,w,3),'f')*np.array(col,'f'); 
    for s,k in((1.2,.030),(7,.022),(60,.05),(200,.05)):
        n=np.asarray(Image.fromarray((g.random((max(2,int(h/s)),max(2,int(w/s))))*255).astype('uint8')).resize((w,h),Image.BICUBIC),'f')/255-.5; a*=(1+k*n[...,None])
    yy,xx=np.mgrid[0:h,0:w]; e=np.minimum(np.minimum(xx,w-xx),np.minimum(yy,h-yy)); a*=(1-.16*np.exp(-e/60.))[...,None]**np.array([.6,1,1.7]); return a
def save(a,n): 
    os.makedirs(TEX,exist_ok=True); s=np.clip(a,0,1); s=np.where(s<.0031308,s*12.92,1.055*s**(1/2.4)-.055); Image.fromarray((s*255).astype('uint8')).save(f'{TEX}/{n}.png'); return f'{TEX}/{n}.png'
def imgmat(name,path,rough=.85,h=None):
    m=N(name); i=m.n('TexImage',{0:m.n('UVMap').outputs[0]}); i.image=bpy.data.images.load(path); m.l(i.outputs[0],'Base Color'); m.b.inputs['Roughness'].default_value=rough; m.b.inputs['Specular IOR Level'].default_value=.2
    n=m.n('TexNoise',{0:m.n('TexCoord').outputs['Object'],'Scale':14.,'Detail':6.}).outputs[0]; m.l(m.n('Bump',{'Strength':.5,'Distance':.012,'Height':n}).outputs[0],'Normal'); return m.m
def slip(name,w,h,th,mat,fn,nx=50,ny=60,rad=.12):
    X=np.linspace(-w/2,w/2,nx); Y=np.linspace(-h/2,h/2,ny); P=[];U=[]
    for y in Y:
        d=max(0,abs(y)-(h/2-rad)); s=(w/2-(rad-math.sqrt(max(0,rad*rad-d*d))))/(w/2)
        for x in X: P.append((x*s,y,fn(x*s,y))); U.append((x*s/w+.5,y/h+.5))
    f=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]; o=obj(name,P,f,mat,U); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=th; m.offset=1; m=o.modifiers.new('b','BEVEL'); m.width=th*.3; m.segments=2; m.limit_method='ANGLE'; m.angle_limit=1.; return o
# --- 2. the tailor's card
CW,CH=4.5,5.3; px=230; a=paperbase(int(CW*px),int(CH*px),(.74,.60,.41),1); im=Image.new('L',(a.shape[1],a.shape[0]),0); dr=ImageDraw.Draw(im)
f1=ImageFont.truetype(FNT+'IMFeENrm28P.ttf',int(.66*px)); f2=ImageFont.truetype(FNT+'IMFeENrm28P.ttf',int(.60*px)); W,H=im.size
dr.text((W/2,H*.665),'One to match.',font=f1,fill=255,anchor='mm'); dr.text((W/2,H*.835),'No charge.',font=f2,fill=255,anchor='mm'); q=int(.17*px); dr.rounded_rectangle((q,q,W-q,H-q),20,outline=200,width=4)
k=np.asarray(im.filter(ImageFilter.GaussianBlur(1.3)),'f')/255; g=R(3); n=np.asarray(Image.fromarray((g.random((H//5,W//5))*255).astype('uint8')).resize((W,H),Image.BICUBIC),'f')/255; k=np.clip((k-.5+.25*(n-.5))*4+.5,0,1)*(.86+.14*n)
a=a*(1-k[...,None])+np.array((.035,.020,.012))*k[...,None]; cm=imgmat('card',save(a,'card'))
CARD=slip('card',CW,CH,.075,cm,lambda x,y:.03*math.sin(x*1.1+.5)+.06*max(0,x*.35+y*.25-.8)**2,rad=.22); CB=button('cb',BR,.36,horn('horncb',*H1,4),4,.135,.40,.30,.13); sewn(CB,.40,.36,.13,cot,44,NEAT,.055); CB.parent=CARD; CB.location=(0,1.12,.13); CB.rotation_euler=(0,0,.2)
# --- 3a. snow: every flake falls, sits on the fibres, and melts at its own moment
def flakes(n,seed):
    g=R(seed); V=[];F=[]; nv=0; ID=[]; CE=[]; TA=[]; import bmesh; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=1,radius=1); iv=np.array([v.co[:] for v in bm.verts]); jf=[[v.index for v in f.verts] for f in bm.faces]; bm.free()
    def add(q,fs):
        nonlocal nv
        V.append(np.asarray(q)); F.extend([[nv+i for i in f] for f in fs]); ID.append(np.full(len(q),len(CE)-1)); nv+=len(q)
    def flake(p,tilt,k,late=0.):
        CE.append(np.array(p,float)); TA.append(late); body(np.array(p,float),tilt,k)
    def body(p,tilt,k,star=None):
        rm=np.array(Euler((g.normal(0,tilt),g.normal(0,tilt),g.uniform(0,6.3))).to_matrix())
        if star or (star is None and g.random()<.34):
            r=.115*k; w=r*.10; b=g.uniform(.4,.7)
            for a in range(6):
                th=a*math.pi/3; bars=[(0,0,r,0)]+[(r*q,0,r*q+r*.30*b*math.cos(s),r*.30*b*math.sin(s)) for q in(.42,.68) for s in(1.05,-1.05)]
                for x0,y0,x1,y1 in bars:
                    d=np.array([x1-x0,y1-y0]); d=d/np.linalg.norm(d)*w*.5; q=np.array([(x0-d[1],y0+d[0],-w*.3),(x0+d[1],y0-d[0],-w*.3),(x1+d[1]*.5,y1-d[0]*.5,-w*.2),(x1-d[1]*.5,y1+d[0]*.5,-w*.2),(x0,y0,w*.4),(x1,y1,w*.25)])
                    c,s=math.cos(th),math.sin(th); q[:,:2]=q[:,:2]@np.array([[c,s],[-s,c]]); add(q@rm.T+p,((0,1,5,4),(1,2,5),(2,3,5),(3,0,4,5)))
        else:
            for _ in range(int(g.integers(5,12)*min(2.2,k))): add(iv*g.uniform(.012,.034)*min(1.3,k)*g.uniform(.5,1.5,3)+p+g.normal(0,.055*k,3)*np.array([1,1,.4])+[0,0,.02],jf)
            for _ in range(g.integers(1,4)): body(p+g.normal(0,.05*k,3)*np.array([1,1,.5])+[0,0,.03],.8,k*.6,True)
    from scipy.ndimage import gaussian_filter as Gf
    def place(sh,n,ylim,xlim,s2):
        P=sh.P[:,:sh.P.shape[1]-16]; m=P.shape[1]; Nz=sh.N[:,:m,2]; ok=(P[...,1]>ylim[0])&(P[...,1]<ylim[1])&(P[...,0]>xlim[0])&(P[...,0]<xlim[1])&(Nz>.5)
        r2=R(s2); a=Gf(r2.standard_normal(ok.shape),16); a/=a.std(); b=Gf(r2.standard_normal(ok.shape),5); b/=b.std()            # drifts, and thick spots in the drifts
        z=P[...,2]; hol=Gf(z,14)-z; hol/=hol.std()                                                                             # lies in the hollows, the seams and the folds
        w=np.exp(1.25*a+.75*b+.55*np.clip(hol,-2,3))*ok*(Nz**3); w=w.ravel()/w.sum(); idx=g.choice(w.size,n,p=w)
        for q in idx:
            i,j=np.unravel_index(q,ok.shape); p=P[i,j]
            if math.hypot(p[0]-.25,p[1]+.12)<1.85: continue
            k=min(2.3,.42+.42*g.gamma(1.5,.62)); flake(p+sh.N[i,j]*g.uniform(.04,.10),.45,k)
    place(left,int(n*.62),(-6,15),(-6,2.6),1); place(right,int(n*.15),(-6,3),(4.8,10),2); place(lap,int(n*.32),(1.5,15),(4.6,12),3)
    for b in(B1,B0,B2):       # banked up along one side of the dark rims
        a0=g.uniform(1.6,2.6)
        for _ in range(26): a=a0+g.normal(0,.55); r=g.choice([1.02,1.30],p=[.6,.4])+g.normal(0,.05); flake(np.array(b.matrix_basis@Vector((r*math.cos(a),r*math.sin(a),.36 if r<1.2 else .20))),.3,g.uniform(.4,1.0),.35)
    for _ in range(9): a=2.0+g.normal(0,.45); r=1.42+g.normal(0,.05); flake(np.array(RED.matrix_basis@Vector((r*math.cos(a-RZ),r*math.sin(a-RZ),.52))),.2,g.uniform(.45,.85),.35)
    m=pbr('snow',(.93,.95,.97),.45,Subsurface_Weight=.6,Coat_Weight=.3); m.b.inputs['Subsurface Radius'].default_value=(.1,.12,.15); V=np.concatenate(V); o=obj('snow',V,F,m,smooth=False)
    n=len(CE); k=g.random(n); ta=np.maximum(k**.55,np.array(TA)); order=g.random(n); return o,V.astype('f'),np.concatenate(ID),np.array(CE,'f'),ta,order,g.normal(0,1,(n,2)).astype('f')
SNOW=flakes(1500,12)
# --- 3b. a white rose on the lapel, two leaves, a pearl pin
def ball(name,loc,r,mat):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=20,radius=r,location=loc); o=bpy.context.object; o.name=name; o.data.materials.append(getattr(mat,'m',mat)); o.data.shade_smooth(); return o
def rose(sc):
    """thin petals that let the light through: a warm heart, torn soft edges, no two alike. One outer petal is its own object and falls."""
    pm=N('petal'); at=pm.n('Attribute',attribute_name='pt'); at=pm.n('SeparateXYZ',{0:at.outputs['Vector']}); along,edge,rn=at.outputs
    col=pm.ramp(along,[(0.,(.60,.52,.30)),(.30,(.80,.74,.60)),(.75,(.88,.84,.77)),(.96,(.86,.80,.70)),(1.,(.70,.58,.42))]); tn=pm.n('MapRange',{0:rn,3:.90,4:1.06}).outputs[0]
    col=pm.n('HueSaturation',{'Value':tn,'Color':col}).outputs[0]; pm.l(col,'Base Color'); pm.b.inputs['Roughness'].default_value=.62; pm.b.inputs['Specular IOR Level'].default_value=.22; pm.b.inputs['Sheen Weight'].default_value=.35; pm.b.inputs['Sheen Roughness'].default_value=.4
    ve=pm.n('CombineXYZ',{0:pm.n('Math',{0:edge,1:26.},operation='MULTIPLY').outputs[0],1:pm.n('Math',{0:along,1:2.2},operation='MULTIPLY').outputs[0],2:pm.n('Math',{0:rn,1:40.},operation='MULTIPLY').outputs[0]}).outputs[0]
    vn=pm.n('TexNoise',{0:ve,'Scale':1.,'Detail':3.}).outputs[0]; bp=pm.n('Bump',{'Strength':.55,'Distance':.02,'Height':vn}).outputs[0]; pm.l(bp,'Normal')
    tl=pm.n('BsdfTranslucent',{'Color':pm.n('Mix',{0:1.,6:col,7:(1.,.93,.78,1)},data_type='RGBA',blend_type='MULTIPLY').outputs[2],'Normal':bp}); mx=pm.n('MixShader',{0:.42,1:pm.b.outputs[0],2:tl.outputs[0]}); pm.t.links.new(mx.outputs[0],pm.t.nodes['Material Output'].inputs[0])
    g=R(8); nu,nw=22,25; n=42; parts=[]
    fz1=lambda x,q: math.sin(x*3.1+q)+.6*math.sin(x*6.7+q*2.3)+.35*math.sin(x*13.+q*1.7)
    for k in range(n):
        o=k/(n-1); az=k*2.39996+g.normal(0,.20); L=(.55+.92*o**.85)*g.uniform(.93,1.07); op=math.radians(3+79*o**1.18+g.normal(0,4)); wd=math.radians(mix(128,52,o**.7))*g.uniform(.9,1.1); r0=.012+.15*o; q=g.uniform(0,6.3); cur=g.uniform(.5,1.5); notch=g.uniform(-.25,.25); V=[];A=[]
        for a in np.linspace(0,1,nu):
            for b in np.linspace(-1,1,nw):
                top=1-.36*abs(b)**2.8-.035*math.exp(-((b-notch)/.16)**2)+.014*fz1(b*2,q); aa=a*top+.02; roll=max(0,a-.66); tilt=op*a**.75+cur*2.6*o*roll**1.3
                rr=r0+L*aa*math.sin(tilt)+.09*math.sin(math.pi*a)*(1-o*.6)+.13*math.sin(math.pi*min(a,1))*(1-o); z=L*aa*math.cos(tilt*.94)*(1-.10*o)+.30*(1-o)-.012*k*o-.10*o*roll*cur*(1.2+b*b)
                cup=.10*o*(b*b)*math.sin(math.pi*a*.8); th=az+b*wd*(.30+.70*math.sin(math.pi*min(.90,a*.74+.09)))*(1-.22*a*o); ruff=(.030*fz1(b*2.4+k,q)*a**3+.012*fz1(b*7,q*1.3)*a**6)*(.35+.65*o)
                V.append((rr*math.cos(th),rr*math.sin(th),z+ruff+cup)); A.append((a,b,k/n))
        parts.append((V,A))
    F=[(i*nw+j,i*nw+j+1,(i+1)*nw+j+1,(i+1)*nw+j) for i in range(nu-1) for j in range(nw-1)]
    def mk(name,ks):
        V=[];A=[];FF=[]
        for k in ks: FF+=[tuple(len(V)+i for i in f) for f in F]; V+=parts[k][0]; A+=parts[k][1]
        o=obj(name,V,FF,pm); t=o.data.attributes.new('pt','FLOAT_VECTOR','POINT'); t.data.foreach_set('vector',np.array(A,'f').ravel()); m=o.modifiers.new('ss','SUBSURF'); m.levels=m.render_levels=1; return o
    fall=min(range(28,n),key=lambda k:abs(((k*2.39996+math.pi/2+.9+math.pi)%(2*math.pi))-math.pi)); o=mk('rose',[k for k in range(n) if k!=fall]); pet=mk('petal',[fall]); o.scale=pet.scale=(sc,)*3
    lf=N('leaf'); t=lf.n('TexNoise',{0:lf.n('TexCoord').outputs['Object'],'Scale':3.}).outputs[0]; lf.l(lf.ramp(t,[(.3,(.030,.046,.020)),(.7,(.065,.088,.038))]),'Base Color'); lf.b.inputs['Roughness'].default_value=.5
    for an,L in((-118,2.0),(-62,1.8),(165,1.5)):
        V=[]
        for a in np.linspace(0,1,24):
            w=.42*L*math.sin(math.pi*a**.8)**.9+.004; w*=1+.07*abs(math.sin(a*40))
            for b in np.linspace(-1,1,13): V.append((L*a,w*b,.22*abs(b)*w+.25*math.sin(a*2.6)*.5-.02*math.sin(a*36-abs(b)*3)*abs(b)))
        q=obj('leaf',V,[(i*13+j,i*13+j+1,(i+1)*13+j+1,(i+1)*13+j) for i in range(23) for j in range(12)],lf); m=q.modifiers.new('s','SOLIDIFY'); m.thickness=.016; q.parent=o; q.location=(.5*math.cos(math.radians(an)),.5*math.sin(math.radians(an)),-.02); q.rotation_euler=(0,.05,math.radians(an))
    return o,pet,[fadeable(pm.m),fadeable(lf.m)]
FX,FY=5.95,5.2; FLOC=Vector((FX,FY,surf(FX,FY,lap)+.34)); FROT=Euler((math.radians(16),math.radians(-11),.4)); FLOWER,PETAL,FALPHA=rose(1.12)
steel=pbr('steel',(.72,.70,.67),.16,Metallic=1.)
def rod(name,a,b,r,mat,tip=.5,eye=False):
    a,b=Vector(a),Vector(b); L=(b-a).length; o=obj(name,*lathe([(r*.5,0),(r,r),(r,L-tip),(r*.55,L-tip*.35),(r*.05,L)],24),mat); o.location=a; o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler(); return o
pearl=pbr('pearl',(.85,.78,.68),.18,Coat_Weight=.6,Sheen_Weight=.2)
# --- 3c. age: pills, a short tired nap, a patch
def pills(n,seed):
    g=R(seed); cs=[]; key=[]
    for k in range(n):
        sh=left if g.random()<.66 else (lap if g.random()<.62 else right)
        while 1:
            i,j=g.integers(60,440),g.integers(0,sh.P.shape[1]-18); i=min(i,sh.P.shape[0]-1); p=sh.P[i,j]
            if -8<p[0]<12 and -6<p[1]<13 and sh.N[i,j,2]>.6 and math.hypot(p[0]-.3,p[1]+.1)>2.1: break
        r=.036+.085*g.random()**2.0; sq=g.uniform(.6,1.,3)*np.array([1.2,1.2,.75]); c=p+sh.N[i,j]*(r*.55+.03); kk=g.random()
        for q in range(16):
            s=np.linspace(0,1,12); w=g.uniform(2,5,3)*2; ph=g.uniform(0,6.3,3); rr=r*g.uniform(.45,1.05); v=np.stack([np.sin(w[a]*s+ph[a]) for a in range(3)],-1); v/=np.linalg.norm(v,axis=1,keepdims=True)+.15; cs.append(c+v*rr*sq); key.append(kk)
    return Grow(hair('pills',cs,.0044,fz2),key=key)
WEAR=[pills(950,5),Grow(fuzz(left,'fzO',70,fz2,31,ylim=(-7,13),L=(.10,.30),lift=.055,rad=.0024,keep=lambda P:P[...,0]>-8),1),Grow(fuzz(lap,'fzO2',55,fz2,32,ylim=(-7,13),L=(.10,.30),lift=.055,rad=.0024),2),Grow(fuzz(right,'fzO3',55,fz2,33,ylim=(-7,8),L=(.10,.30),lift=.055,rad=.0024,keep=lambda P:P[...,0]<11),3)]
def patch(cx,cy,w,h,rot):
    n=70; s=np.linspace(-1.12,1.12,n); P=np.zeros((n,n,3)); U=np.zeros((n,n,2)); c,q=math.cos(rot),math.sin(rot)
    for i,b in enumerate(s):
        for j,a in enumerate(s):
            e=max(abs(a),abs(b)); aa=np.clip(a,-1,1); bb=np.clip(b,-1,1); k=1-.10*(abs(aa*bb))**6; x=aa*w/2*k+.035*math.sin(bb*5); y=bb*h/2*k+.03*math.sin(aa*6); X,Yy=cx+c*x-q*y,cy+q*x+c*y
            ed=min(w/2-abs(x),h/2-abs(y)); z=surf(X,Yy)+.10+.05*math.exp(-((ed-.12)/.12)**2)-.05*math.exp(-((ed-.24)/.05)**2) if e<=1 else surf(X,Yy)-.04; P[i,j]=(X,Yy,z); U[i,j]=(x/16+.2,y/16+.7)
    sh=Sheet('patch',P,U,W3); B=Bag(); k=0; m=.20
    for (x0,y0),(x1,y1) in(((-1,-1),(1,-1)),((1,-1),(1,1)),((1,1),(-1,1)),((-1,1),(-1,-1))):
        A=np.array([x0*(w/2-m),y0*(h/2-m)]); D=np.array([x1*(w/2-m),y1*(h/2-m)]); L=np.linalg.norm(D-A); u=(D-A)/L; nrm=np.array([u[1],-u[0]])
        for t0 in np.arange(.08,L-.1,.27):
            a=A+u*t0+R(k).normal(0,.018,2); b=a+nrm*.36+u*.10; a=a-nrm*.06; tr=lambda p:(cx+c*p[0]-q*p[1],cy+q*p[0]+c*p[1]); a=tr(a); b=tr(b); za=surf(*a)+.13; zb=surf(*b)+.02
            B.add(yarn([(*a,za-.12),(*a,za+.03),((a[0]+b[0])/2,(a[1]+b[1])/2,za+.045),(*b,zb+.05),(*b,zb-.1)],.032,k,nf=7,stray=2)); k+=1
    o=B.make('patchst',cot); n=len(o.data.curves); return sh.o,Grow(o,key=np.arange(n)/n,soft=.02),Grow(fuzz(sh,'fzPa',330,fzp,41,ylim=(-20,20),L=(.08,.26),lift=.06),4)
_s=surf; surf=lambda x,y,sh=None:_s(x,y,right); PATCH=patch(5.98,-3.80,1.95,2.05,.09); surf=_s; PALPHA=fadeable(W3)
# --- 4. a child's sewing: loose dark ends, needle, tin, thimble, squared paper
B=Bag(); z0=surf(0,0)
for k,(dx,dy,L) in enumerate(((.30,.16,1.35),(-.30,.24,-1.0),(.26,-.22,.85),(-.22,-.18,-.7))): B.add(yarn([(dx*.5,dy*.5,z0-.1),(dx,dy,z0+.2),(dx+.35*L,dy+.12*L,z0+.44),(dx+.75*L,dy-.18*L,z0+.16),(dx+L,dy+.05*L,z0+.12)],  .062,60+k,nf=11,stray=9))
STUB=B.make('stub',cot)
bras=N('brass'); t=bras.n('TexNoise',{0:bras.n('TexCoord').outputs['Object'],'Scale':3.,'Detail':6.}).outputs[0]; bras.l(bras.ramp(t,[(.3,(.50,.30,.10)),(.7,(.78,.54,.24))]),'Base Color'); bras.b.inputs['Metallic'].default_value=1.; bras.l(bras.n('MapRange',{0:t,1:.3,2:.7,3:.22,4:.42}).outputs[0],'Roughness')
def thimble(loc):
    o=obj('thimble',*lathe(rnd([(.98,0),(1.06,.02),(1.06,.16),(.96,.20),(.80,1.55),(.55,1.95),(.02,2.02)],[.03,.05,.05,.05,.35,.3],6),128),bras); V=o.data.vertices
    vor=bras; d=N('dim'); d.t.nodes.remove(d.b); 
    g=R(1); P=[];F=[]; o.location=loc; o.rotation_euler=(.05,.03,0)
    m=bpy.data.materials.new('thimm'); m2=N('thim'); uv=m2.n('TexCoord').outputs['Object']; s=m2.n('SeparateXYZ',{0:uv}); an=m2.n('Math',{0:s.outputs[1],1:s.outputs[0]},operation='ARCTAN2').outputs[0]
    cu=m2.n('CombineXYZ',{0:m2.n('Math',{0:an,1:34/6.2832},operation='MULTIPLY').outputs[0],1:m2.n('Math',{0:s.outputs[2],1:5.6},operation='MULTIPLY').outputs[0]}).outputs[0]; vo=m2.n('TexVoronoi',{0:cu,'Scale':1.,'Randomness':0.},voronoi_dimensions='2D').outputs[0]
    dimp=m2.n('MapRange',{0:vo,1:.12,2:.42,3:0.,4:1.}).outputs[0]; band=m2.n('MapRange',{0:s.outputs[2],1:.36,2:.40,3:1.,4:0.}).outputs[0]; hh=m2.n('Math',{0:dimp,1:band},operation='MAXIMUM').outputs[0]
    m2.l(m2.n('Bump',{'Strength':1.,'Distance':.05,'Height':hh}).outputs[0],'Normal'); m2.b.inputs['Base Color'].default_value=(.74,.62,.46,1); m2.b.inputs['Metallic'].default_value=1.; m2.b.inputs['Roughness'].default_value=.27; o.data.materials.clear(); o.data.materials.append(m2.m); return o
TH0=Vector((-3.9,-4.9,surf(-3.9,-4.9)+.05)); THIM=thimble(TH0)
wood=N('wood'); t=wood.n('TexNoise',{0:wood.n('Mapping',{0:wood.n('TexCoord').outputs['Object'],3:(6.,6.,.6)}).outputs[0],'Scale':1.5,'Detail':5.}).outputs[0]; wood.l(wood.ramp(t,[(.3,(.32,.16,.065)),(.7,(.55,.33,.16))]),'Base Color'); wood.b.inputs['Roughness'].default_value=.5
def spool(loc,rot,mat,sc=1.,seed=1):
    o=obj('spool',*lathe(rnd([(.25,0),(1.0,0),(1.0,.22),(.62,.48),(.62,2.0),(1.0,2.26),(1.0,2.48),(.25,2.48)],[.02,.06,.1,.1,.1,.1,.06],4),64),wood); a=np.linspace(0,2*np.pi*34,34*40); h=.5+1.48*np.abs(((a/(2*np.pi*17))%2)-1); q=np.stack([(.80+.02*np.sin(a*.37))*np.cos(a),(.80+.02*np.sin(a*.37))*np.sin(a),h],-1)
    w=hair('wind',[q],.05,mat); w.parent=o; c=obj('core',*lathe([(.79,.45),(.79,2.03)],48),pbr('corem',(.6,.48,.32) if mat is cream else (.03,.022,.016),.8)); c.parent=o; o.location=loc; o.rotation_euler=rot; o.scale=(sc,)*3; return o
def tin(loc,rz):
    m=N('tin'); m.b.inputs['Base Color'].default_value=(.42,.25,.09,1); m.b.inputs['Roughness'].default_value=.38; m.b.inputs['Coat Weight'].default_value=.35; m.b.inputs['Metallic'].default_value=.0
    s=m.n('SeparateXYZ',{0:m.n('TexCoord').outputs['Object']}); an=m.n('Math',{0:m.n('Math',{0:s.outputs[1],1:s.outputs[0]},operation='ARCTAN2').outputs[0],1:22/6.2832},operation='MULTIPLY').outputs[0]
    vo=m.n('TexVoronoi',{0:m.n('CombineXYZ',{0:an,1:m.n('Math',{0:s.outputs[2],1:1.36},operation='MULTIPLY').outputs[0]}).outputs[0],'Scale':1.,'Randomness':0.},voronoi_dimensions='2D').outputs[0]
    dots=m.n('MapRange',{0:vo,1:.20,2:.23,3:1.,4:0.}).outputs[0]; rim=m.n('MapRange',{0:s.outputs[2],1:1.33,2:1.37}).outputs[0]
    cc=m.n('Mix',{0:dots,6:(.24,.115,.035,1),7:(.62,.50,.32,1)},data_type='RGBA').outputs[2]; m.l(m.n('Mix',{0:rim,6:cc,7:(.62,.52,.38,1)},data_type='RGBA').outputs[2],'Base Color'); m.l(rim,'Metallic')
    o=obj('tin',*lathe(rnd([(.05,0),(2.6,0),(2.6,1.35),(2.68,1.42),(2.6,1.5),(2.5,1.42),(2.5,.12),(.05,.12)],[.12,.05,.04,.04,.04,.04,.1],4),128),[m]); ins=pbr('tinin',(.62,.50,.34),.3,Metallic=.9); 
    kids=[spool((-.75,.75,.95),(math.radians(90),0,.5),cream,.72),spool((.95,-.1,.95),(math.radians(90),0,-.9),cot,.70,2)]
    for k,(x,y,z,r) in enumerate(((-.9,-1.0,.25,.4),(.1,-1.5,.35,1.),(-1.6,-.4,.3,2.))): b=button('tb%d'%k,.8,.22,horn('ht%d'%k,(.30,.20,.11),(.42,.30,.17),(.55,.42,.26),20+k) if k!=1 else horn('ht1',*H1,3),2 if k==0 else 4,.10,.26,.18,.07); b.location=(x,y,z); b.rotation_euler=(.25*r,-.2,r); kids.append(b)
    lid=obj('lid',*lathe(rnd([(.05,.42),(2.55,.42),(2.72,.36),(2.76,0),(2.70,0),(2.66,.30),(.05,.36)],[.15,.1,.02,.02,.05,.1],4),128),[m]); lid.location=(-3.3,2.6,.9); lid.rotation_euler=(math.radians(-6),math.radians(24),0); bpy.data.objects.remove(lid)
    for q in kids: q.parent=o
    o.location=loc; o.rotation_euler=(0,0,rz); return o
TIN0=Vector((-4.5,6.1,surf(-3.6,6.0)+.12)); TIN=tin(TIN0,.3)
NW,NH=4.5,4.7; px=230; W,H=int(NW*px),int(NH*px); a=paperbase(W,H,(.80,.74,.62),9); g=R(2)
gr=Image.new('L',(W,H),0); dr=ImageDraw.Draw(gr); st=.5*px
for k in range(1,12): dr.line((k*st-20,0,k*st-20,H),fill=150,width=3); dr.line((0,k*st-30,W,k*st-30),fill=150,width=3)
k=np.asarray(gr.filter(ImageFilter.GaussianBlur(1)),'f')/255; a=a*(1-k[...,None]*.55)+np.array((.33,.36,.40))*k[...,None]*.55
def crayon(W,H,lines,U,seed):
    """a child's own letters: every stroke is drawn, pressed unevenly, and the wax only catches the high grain of the paper"""
    from scipy.ndimage import gaussian_filter as Gf
    g=R(seed); L={'i':(.16,[[(.06,.60),(.10,.30),(.08,0)],[(.07,.84),(.12,.88),(.09,.83)]]),'f':(.52,[[(.56,.90),(.42,1.04),(.26,.92),(.24,.5),(.26,-.03)],[(0,.52),(.25,.55),(.50,.60)]]),'x':(.50,[[(.02,.62),(.25,.32),(.50,.0)],[(.50,.66),(.24,.30),(0,-.03)]]),
     'e':(.50,[[(.06,.30),(.28,.33),(.48,.40),(.40,.62),(.18,.62),(.02,.32),(.12,.05),(.32,-.02),(.52,.12)]]),'d':(.52,[[(.46,.50),(.28,.62),(.05,.46),(.03,.18),(.20,.0),(.40,.10),(.50,.30)],[(.50,1.08),(.49,.5),(.55,-.02)]]),'t':(.44,[[(.22,.92),(.20,.45),(.22,.10),(.36,.0),(.46,.08)],[(0,.60),(.22,.62),(.46,.68)]]),
     'p':(.52,[[(.05,.62),(.08,.1),(.03,-.42)],[(.06,.45),(.24,.64),(.48,.52),(.50,.22),(.30,.02),(.07,.12)]]),'a':(.52,[[(.46,.52),(.26,.64),(.04,.44),(.04,.14),(.22,-.02),(.42,.12),(.48,.40)],[(.48,.62),(.47,.25),(.58,-.02)]])}
    a=np.zeros((H,W),'f'); im=None
    for txt,x,y in lines:
        for q in txt:
            if q==' ': x+=.36*U; continue
            w,st=L[q]; sc=g.uniform(.90,1.14)*U; r=g.normal(0,.07); oy=y+g.normal(0,.05)
            for p in st:
                p=np.array(p)+g.normal(0,.020,(len(p),2)); c=smoothpath(np.c_[p*sc,np.zeros(len(p))],.012)[:,:2]; c=c@np.array([[math.cos(r),math.sin(r)],[-math.sin(r),math.cos(r)]]); im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); n=len(c); ph=g.uniform(0,6.3); pr=g.uniform(.82,1.)
                for k,(cx,cy) in enumerate(c): 
                    rr=px*(.072+.010*math.sin(k*.09+ph)+.006*g.normal())*(.75+.25*min(1,k/6,(n-k)/5)); X=(x+cx)*px; Y=(oy-cy)*px; d.ellipse((X-rr,Y-rr,X+rr,Y+rr),fill=int(255*pr*(.90+.10*math.sin(k*.05+ph*2))))
                a=1-(1-a)*(1-.95*np.asarray(im,'f')/255)
            x+=w*sc+.17*U
    a=Gf(a,3.2); n=Gf(g.standard_normal((H,W)),1.5); n/=n.std(); m=Gf(g.standard_normal((H,W)),4.5); m/=m.std(); gr=.40+.16*n+.11*m; return np.clip((a*1.28-gr)*3.4,0,1)*(a>.08)*(.95+.04*n).clip(0,1)
k=crayon(W,H,[('i fixed',.55,1.90),('it papa',.45,3.38)],.90,6)[...,None]; a=a*(1-k)+np.array((.018,.055,.24))*k; nm=imgmat('note',save(a,'note'))
NOTE=slip('note',NW,NH,.018,nm,lambda x,y:.05*math.sin(x*1.3+y*.5)+.10*max(0,-x*.4-y*.4-.75)**2+.12*max(0,x*.45-y*.3-.8)**2+.05*math.cos(y*1.15)-.04*math.exp(-(x*3)**2),rad=.03)
CP=(-4.45,.35); zc=max(surf(CP[0]+a,CP[1]+b) for a in(-2,-1,0,1,2) for b in(-2,-1,0,1,2)); CARD.location=(*CP,zc+.11); CARD.rotation_euler=(0,0,math.radians(5)); NOTE.location=(CP[0]-.02,CP[1]+.25,zc+.13); NOTE.rotation_euler=(0,0,math.radians(5))
px0,py0=CP[0]+.1,CP[1]+2.25; NPIN=[rod('pin',(px0-.75,py0+.10,zc+.25),(px0+.85,py0-.12,zc+.10),.028,steel,.3),ball('pinh',(px0-.80,py0+.107,zc+.26),.13,pearl)]
# the needle: 4.6 long, tip at the far end, eye 0.25 from the back
NLEN=4.6; NEED=rod('needle',(0,0,0),(0,0,NLEN),.078,pbr('needle',(.80,.77,.72),.24,Metallic=1.),1.3); EYE=.22
# the note as he kept it: yellow, creased where it was folded twice, soft at the corners
im=np.asarray(Image.open(f'{TEX}/note.png').convert('RGB'),'f')/255; im=np.where(im<.04045,im/12.92,((im+.055)/1.055)**2.4); H,W=im.shape[:2]; g=R(21); yy,xx=np.mgrid[0:H,0:W].astype('f'); nz=lambda s,q:np.asarray(Image.fromarray((R(q).random((max(2,H//s),max(2,W//s)))*255).astype('uint8')).resize((W,H),Image.BICUBIC),'f')/255-.5
ink=np.clip((.42-im[...,0])/.34,0,1)[...,None]; im=im*.93+.02; im=im*np.array((.97,.86,.62))*(1+.32*nz(260,1)+.16*nz(60,2))[...,None]**np.array((.6,1.,1.6))
e=np.minimum(np.minimum(xx,W-xx),np.minimum(yy,H-yy)); im*=(1-.30*np.exp(-e/70.)*(1+1.2*nz(90,3)))[...,None]**np.array((.7,1.,1.5))
for d in(np.abs(xx-W*.51-10*nz(120,4)),np.abs(yy-H*.485-10*nz(120,5))):       # worn white on the fold, dirt beside it
    k=np.exp(-(d/5.)**2)*(.55+.9*nz(9,6)).clip(0,1); im=im*(1-.22*np.exp(-(d/26.)**2))[...,None]; im=im*(1-k[...,None]*.7)+np.array((.84,.74,.54))*k[...,None]*.7
r=np.hypot(xx-W*.74,yy-H*.80)/px; im*=(1-.20*np.exp(-((r-.75)/.05)**2)-.07*(r<.75))[...,None]**np.array((.6,1,1.6))        # the ring of a cup
im=im*(1-ink)+np.array((.055,.085,.20))*(1+.25*nz(9,8))[...,None]*ink; om=imgmat('oldnote',save(im,'oldnote')); nx,ny=56,60; X,Y=np.meshgrid(np.linspace(-NW/2,NW/2,nx),np.linspace(-NH/2,NH/2,ny)); c=np.minimum(NW/2-abs(X),NH/2-abs(Y)); q=np.hypot(NW/2-abs(X),NH/2-abs(Y)); X=X*(1-.035*np.exp(-(q/.25)**2)); Y=Y*(1-.035*np.exp(-(q/.25)**2))+.012*np.sin(X*5.)
OZ=.10-.09*np.exp(-np.abs(X-.045)/.35)+.13*np.clip(1-np.abs(Y-.07)/.9,0,1)*0+.075*np.exp(-np.abs(Y-.07)/.30)+.10*np.clip((X-1.1)/1.1,0,1)**2*np.clip(-Y/2,0,1)+.07*np.clip(-Y-1.5,0,1)**1.5
OXY=np.stack([X,Y],-1); OLDN=obj('oldnote',np.stack([X,Y,OZ],-1).reshape(-1,3),[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)],om,np.stack([(X/NW+.5),(Y/NH+.5)],-1).reshape(-1,2)); m=OLDN.modifiers.new('s','SOLIDIFY'); m.thickness=.018; m.offset=1; OLDL=None
def oldnote(cx,cy,rot):       # it lies on the cloth, its left side under the lapel
    c,q=math.cos(rot),math.sin(rot); x=cx+c*OXY[...,0]-q*OXY[...,1]; y=cy+q*OXY[...,0]+c*OXY[...,1]; z=fold(x,y)+OZ+.05; me=OLDN.data; me.vertices.foreach_set('co',np.stack([x,y,z],-1).astype('f').ravel()); me.update()
# a few wool hairs always end up on the button
_g=R(77); _c=[]
for k in range(16):
    a=_g.uniform(0,6.3); r=_g.uniform(.75,1.5); s=np.linspace(-.5,.5,10); th=_g.uniform(0,6.3); L=_g.uniform(.15,.5); be=_g.normal(0,1.2); q=np.array([r*math.cos(a),r*math.sin(a)])[None]+L*np.stack([np.cos(th+be*s)*s,np.sin(th+be*s)*s+.1*be*s*s],-1); rr=np.hypot(q[:,0],q[:,1]); z=np.interp(rr,[0,1.16,1.36,1.56,1.7,1.8],[.33,.35,.485,.51,.45,.4])+.006
    _c.append(np.stack([q[:,0],q[:,1],z],-1))
_h=hair('lint',_c,.0022,fz); _h.parent=RED; LINT=_h
LINT=Grow(_h,6)
