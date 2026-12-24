"""Is a 20,000 mAh power bank worth it?  A real power bank opens on a teal desk under a warm lamp.
python powerbank.py still <t1,t2,..> <pct> <spp>   |   python powerbank.py anim <first> <end> <spp> [part parts]"""
import sys,os,json; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from lib import *
UI=os.path.join(os.path.dirname(os.path.abspath(__file__)),'gear','pb')
# ---- time line (seconds): shots, and the moments inside them
SH=dict(hook=(0,3.6),cells=(3.6,7.95),heat=(7.95,12.85),fill=(12.85,16.9),day=(16.9,20.1),small=(20.1,23.05),gift=(23.05,26.5),label=(100.,105.4)); END=26.5
T=dict(land=.22,pop=[.80,1.20,1.62,2.05],lid=3.75,wave=[4.95,5.2,5.45,5.7],spin=[6.72,6.92,7.12,7.32],butter=8.7,melt=9.6,fills=[(13.35,13.95),(13.95,14.55),(14.55,15.15)],flop=[16.0],sweep=(16.95,19.9),swap=21.95,bow=24.0,flip=(100.7,101.75),line=(102.9,103.8))
def e(t,a,b): return smooth(t,a,b)
def spring(t,a,w=15,k=6):
    if t<a: return 0.
    u=t-a; return 1-math.exp(-k*u)*math.cos(w*u)
def drop(t,a,h,bounce=.10,d=.26):
    "falls from h and lands at time a, one small bounce"
    if t<a: u=max(0,1-(a-t)/d); return h*(1-u*u)
    u=(t-a)/.22; return h*0+bounce*4*u*(1-u) if u<1 else 0.
CLOCK=None      # {shot: [[film time, scene time], ..]}: the film follows the voice, the shots keep the clock they were drawn on
def clock_from(path):
    global CLOCK
    if os.path.exists(path): CLOCK=json.load(open(path))
def shot_at(t):
    for n,(a,b) in ({k:(v[0][0],v[-1][0]) for k,v in CLOCK.items()} if CLOCK else SH).items():
        if a<=t<b: return n
    return list(CLOCK or SH)[-1]
def scene_time(n,t):
    "film time to the time inside shot n, straight lines between the anchors and on past the ends"
    if not CLOCK: return t
    p=CLOCK[n]; i=next((i for i in range(1,len(p)) if t<p[i][0]),len(p)-1); (a,x),(b,y)=p[i-1],p[i]; return x+(t-a)*(y-x)/(b-a)
# ---- materials
def imgnode(k,f,vec=None):
    im=k.n('ShaderNodeTexImage',{},extension='EXTEND'); im.image=bpy.data.images.load(f'{UI}/{f}.png',check_existing=True)
    if vec: k.l(vec,im.inputs[0])
    return im.outputs[0]
def grain(m,sc=60,st=.12,d=.006):
    k=N(m); tc=k.n('ShaderNodeTexCoord').outputs['Object']; k.bump(k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':sc,'Detail':3.}).outputs[0],st,d); return m
def tmat(n,f,rough=.42,coat=.25,**kw):
    m=mat(n,(1,1,1),rough,coat=coat,coat_r=.2,**kw); k=N(m); k.l(imgnode(k,f),k.b.inputs['Base Color']); return m
def wipe(n,lo,hi,emit=0.,axis=1,steel=False):
    "two pictures, the second one shows below a level that can be animated; returns material and the level socket"
    m=mat(n,(1,1,1),.38,coat=.3,coat_r=.15); k=N(m); uv=k.n('ShaderNodeTexCoord').outputs['UV']; v=k.n('ShaderNodeSeparateXYZ',{0:uv}).outputs[axis]; lv=k.n('ShaderNodeValue'); lv.outputs[0].default_value=1.; L=lv.outputs[0]
    on=k.math('LESS_THAN',v,L); mx=k.n('ShaderNodeMix',data_type='RGBA'); k.l(on,mx.inputs[0]); k.l(imgnode(k,hi),mx.inputs[7])
    if lo: k.l(imgnode(k,lo),mx.inputs[6])
    else: mx.inputs[6].default_value=(.40,.43,.46,1)
    edge=k.math('MULTIPLY',k.math('LESS_THAN',k.math('ABSOLUTE',k.math('SUBTRACT',v,L)),.008),k.math('MULTIPLY',k.math('GREATER_THAN',L,.01),k.math('LESS_THAN',L,.995)))
    k.l(mx.outputs[2],k.b.inputs['Base Color'])
    if steel: k.l(k.math('MULTIPLY',k.math('SUBTRACT',1.,on),.75),k.b.inputs['Metallic'])
    k.l(mx.outputs[2],k.b.inputs['Emission Color']); k.l(k.math('ADD',k.math('MULTIPLY',edge,2.5),emit),k.b.inputs['Emission Strength']); return m,L
def setup():
    global s,M,cam
    s=reset(1080,1920,16); s.view_settings.view_transform='Khronos PBR Neutral'; s.view_settings.look='None'
    M=dict(cream=grain(mat('cream',(.80,.775,.73),.50,coat=.12,coat_r=.4),16,.38,.010),ink=mat('ink',(.012,.020,.028),.38,coat=.4),inkm=grain(mat('inkm',(.016,.026,.034),.6),70,.15,.005),orange=mat('orange',(1.,.15,.01),.4,coat=.35),butter=mat('butter',(1.,.60,.14),.45,coat=.2),
        steel=mat('steel',(.72,.74,.76),.26,1.),gold=mat('gold',(.95,.62,.22),.28,1.),copper=mat('copper',(.95,.36,.13),.28,1.),pcb=mat('pcb',(.004,.050,.055),.35,coat=.5),tape=mat('tape',(.90,.38,.03),.18,coat=1.),red=mat('red',(.75,.02,.01),.4,coat=.3),off=grain(mat('off',(.70,.69,.66),.45,coat=.2),40,.1,.004),wood=grain(mat('wood',(.10,.115,.125),.34,.9),50,.1,.003),glass=mat('glassb',(.004,.008,.012),.08,coat=1.),alu=mat('alu',(.80,.80,.80),.30,1.))
    cam=camera(62)
def desk(col=(.006,.150,.155)):
    mesh('desk',[(-150,-90,0),(150,-90,0),(150,62,0),(-150,62,0)],[(0,1,2,3)],[deskm(col)]); mesh('wall',[(-200,62,-1),(200,62,-1),(200,62,140),(-200,62,140)],[(0,1,2,3)],[mat('wall',(.014,.21,.215),.85)])
def deskm(col):
    m=mat('desk',col,.52,coat=.18,coat_r=.38); k=N(m); tc=k.n('ShaderNodeTexCoord').outputs['Object']; v=k.n('ShaderNodeTexVoronoi',{'Vector':tc,'Scale':7.},feature='SMOOTH_F1').outputs[0]; n_=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':22.,'Detail':3.}).outputs[0]; k.bump(k.math('ADD',v,k.math('MULTIPLY',n_,.5)),.16,.03); g=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':.16,'Detail':4.}).outputs[0]; k.l(k.ramp(g,[(.3,(.46,)*3),(.7,(.60,)*3)]),k.b.inputs['Roughness']); return m
def light(t0=(0,0,0),d=(.62,.46,-.62),p=3.3,k=1.,fill=.50):
    l=bpy.data.lights.new('sun','SUN'); l.energy=p; l.color=(1.,.83,.60); l.angle=.12; o=link(bpy.data.objects.new('sun',l)); o.rotation_mode='QUATERNION'; o.rotation_quaternion=Vector(d).to_track_quat('-Z','Y')
    w=s.world.node_tree.nodes['Background']; w.inputs[0].default_value=(.70,.86,1.,1); w.inputs[1].default_value=fill; t0=np.array(t0,float)
    area('key',tuple(t0+np.array((-16,8,22))*k),tuple(t0),14*k,3600*k*k,(1,.92,.80)); area('rim',tuple(t0+np.array((20,14,9))*k),tuple(t0),9*k,1500*k*k,(1.,.62,.34)); return o
def slab(name,w,d,h,r,side,top=None,b=.12):
    "rounded slab with a picture on its top face"
    o=rbox(name,w,d,h,r,side,b,seg=16)
    if top:
        o.data.materials.append(top); uv=o.data.uv_layers.new(); co=np.array([(o.data.vertices[l.vertex_index].co.x/w+.5,o.data.vertices[l.vertex_index].co.y/d+.5) for l in o.data.loops],'f'); uv.data.foreach_set('uv',co.ravel())
        for p in o.data.polygons:
            if p.normal.z>.9: p.material_index=1
    return o
def tray(name,w,d,h,r,th,mo,mi,b=.10,seg=16):
    "open box with rounded corners"
    def lp(w,d,r,z): return [(sx*(w/2-r)+r*math.cos(math.radians(a0+90*i/seg)),sy*(d/2-r)+r*math.sin(math.radians(a0+90*i/seg)),z) for sx,sy,a0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)) for i in range(seg+1)]
    L=[lp(w,d,r,0),lp(w,d,r,h),lp(w-2*th,d-2*th,r-th,h),lp(w-2*th,d-2*th,r-th,th)]; n=len(L[0]); v=sum(L,[]); f=[tuple(reversed(range(n))),tuple(range(3*n,4*n))]; ix=[0,1]
    for q in range(3):
        for i in range(n): f.append((q*n+i,q*n+(i+1)%n,(q+1)*n+(i+1)%n,(q+1)*n+i)); ix.append(1 if q==2 else 0)
    o=mesh(name,v,f,[mo,mi],ix,sharp=30); bev(o,b,4,40); return o
# ---- the power bank (centimetres): 9.6 x 11.6 x 2.8, four 21700 cells of 5,000 mAh, board at the near end
BW,BD=9.6,11.6; CR_=1.05; CX=lambda i:(i-1.5)*2.24; CY,CZ,BY=1.95,1.28,-3.72
def cellobj(i):
    m,L=wipe(f'cell{i}',None,'cell',steel=True); R=empty('cell'); g=[]
    r=CR_; sg=96; v=[(r*math.sin(a),y,r*math.cos(a)) for y in(-3.45,3.45) for a in np.linspace(-math.pi,math.pi,sg+1)]; f=[(j,j+1,sg+1+j+1,sg+1+j) for j in range(sg)]
    o=mesh('sleeve',v,f,[m],sharp=60); uv=o.data.uv_layers.new(); co=[]
    for l in o.data.loops: q=l.vertex_index; co+=[float(q>sg),1-(q%(sg+1))/sg]
    # picture runs along the cell: u = length, v = round it
    uv.data.foreach_set('uv',co); o.parent=R
    for y,sgn in((3.45,1),(-3.45,-1)):
        c=lathe('cap',[(0,0),(.92,0),(.92,.05),(.86,.10),(.66,.10),(.60,.04),(.42,.04),(.40,.17),(.36,.20),(0,.20)] if sgn>0 else [(0,0),(.92,0),(.92,.05),(.86,.10),(0,.08)],m=M['steel'],seg=64); c.rotation_euler=(-sgn*math.pi/2,0,0); c.location=(0,y,0); c.scale=(CR_/.92,CR_/.92,1); c.parent=R
    return R,L
def cellpos(i): return (CX(i),CY,CZ)      # 0-2 fill phones 1-3, cell 3 sits behind the coil and is the one lost as heat
def lidm():
    m=tmat('lidt','lid',.50,.12); principled(m).inputs['Coat Roughness'].default_value=.4; return grain(m,16,.38,.010)
def lipfix(o):
    "keep only the wall of the inner lip, no floor"
    import bmesh; b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.delete(b,geom=[f for f in b.faces if len(f.verts)>4],context='FACES_ONLY'); b.to_mesh(o.data); b.free()
def dots(H):
    lit=mat('lit',(1,1,1),.4,emit=3.,ecol=(.95,.97,1.))
    for i in range(4):
        for r,z,m in((.085,1.153,M['ink']),(.055,1.156,lit)): q=lathe('dot',[(0,0),(r,0),(r,.002),(0,.002)],m=m,seg=32); q.parent=H; q.location=((i-1.5)*.42,-4.75,z)
def port(P,low):
    "USB-C socket: hole through the wall, metal shell, dark inside, tongue"
    y=-BD/2; c=rbox('cut',.98,1.0,.42,.0001,None,0,seg=2); bpy.data.objects.remove(c); c=slab('cut',.98,.42,1.2,.209,M['steel'],None,0); c.rotation_euler=(math.pi/2,0,0); c.location=(0,y+.7,.70); c.parent=P; c.hide_render=True; c.display_type='WIRE'
    b=low.modifiers.new('h','BOOLEAN'); b.object=c; b.operation='DIFFERENCE'; b.solver='EXACT'; low.modifiers.move(1,0); wn=low.modifiers.new('wn','WEIGHTED_NORMAL'); wn.keep_sharp=True; wn.weight=90
    t=tray('sock',.96,.40,.8,.199,.045,M['steel'],M['steel'],.012); t.rotation_euler=(math.pi/2,0,0); t.location=(0,y+.83,.70); t.parent=P; q=slab('tong',.64,.09,.62,.03,M['ink'],None,.01); q.rotation_euler=(math.pi/2,0,0); q.location=(0,y+.80,.70); q.parent=P; q=slab('dk',.87,.31,.02,.15,M['ink'],None,0); q.rotation_euler=(math.pi/2,0,0); q.location=(0,y+.76,.70); q.parent=P
def bank(opened=True):
    P=empty('bank'); C={'root':P}; low=tray('low',BW,BD,1.60,1.15,.20,M['cream'],M['inkm'],.16); low.parent=P; port(P,low); lp_=tray('lip',BW-.16,BD-.16,.66,1.07,.10,M['inkm'],M['inkm'],.02); lp_.parent=P; lp_.location=(0,0,1.0); lp_.data.polygons[1].hide=True; lipfix(lp_)
    H=empty('lid'); H.parent=P; H.location=(0,0,1.65); up=slab('up',BW,BD,1.15,1.15,M['cream'],lidm(),.20); dots(H); C['lid']=H
    if opened:
        up.location=(0,0,.0); up.parent=H; un=tray('un',BW-.3,BD-.3,.4,1.1,.2,M['inkm'],M['inkm'],.04); un.rotation_euler=(math.pi,0,0); un.location=(0,0,.05); un.parent=H
        C['cells']=[]; C['lv']=[]
        for i in range(4): R,L=cellobj(i); R.parent=P; R.location=cellpos(i); C['cells'].append(R); C['lv'].append(L)
        for y,w in((-1.72,.20),(5.50,.08)): q=rbox('rib',9.1,w,1.5,.04,M['inkm'],.03,z0=.2); q.location=(0,y,0); q.parent=P
        for i in(0,2): q=rbox('tab',2.7,.05,.55,.02,M['steel'],.02); q.location=(CX(i)+1.12,-1.60,1.0); q.parent=P
        board(P,C); wires(P)
    else: up.parent=H
    q=rbox('key',.16,1.5,.42,.06,M['cream'],.05); q.location=(BW/2+.01,2.6,.72); q.parent=P
    return C
def board(P,C):
    q=slab('pcb',8.8,3.3,.14,.25,M['pcb'],tmat('pcbt','pcb',.34,.5),.03); q.location=(0,BY,.98); q.parent=P; z=1.12; cx=2.5
    def put(o,x,y,zz=z): o.location=(x,BY+y,zz); o.parent=P; return o
    fer=grain(mat('fer',(.60,.60,.58),.55,.1),40,.12,.004)
    glow=mat('coil',(.95,.36,.13),.3,.9,ecol=(1.,.16,.01),emit=0.); C['glow']=principled(glow).inputs['Emission Strength']
    put(lathe('dr0',[(0,0),(1.02,0),(1.05,.04),(1.05,.16),(1.0,.2),(0,.2)],m=fer,seg=96),cx,.05); [put(lathe('wind',[(.55,-.05),(.88,-.05),(.93,-.03),(.945,0),(.93,.03),(.88,.05),(.55,.05)],m=glow,seg=96,sharp=80),cx,.05,z+.255+i*.10) for i in range(7)]
    put(lathe('dr1',[(0,0),(1.0,0),(1.05,.05),(1.05,.13),(1.0,.17),(0,.17)],m=fer,seg=96),cx,.05,z+.92); C['pan']=(cx,BY+.05,z+1.09)
    def chip(w,x,y,n,f):
        put(slab('chip',w,w,.20,.05,M['ink'],tmat('chipt'+f,f,.55,0.),.03),x,y)
        for a in np.linspace(-w*.39,w*.39,n):
            for sx in(-1,1): put(rbox('pin',.16,.07,.08,.02,M['steel'],.01),x+sx*(w/2+.07),y+a); put(rbox('pin',.07,.16,.08,.02,M['steel'],.01),x+a,y+sx*(w/2+.07))
    chip(1.15,-.75,.27,7,'chip'); chip(.8,-2.6,.0,5,'chip')
    for x in(-3.95,-3.35): put(lathe('cap',[(0,0),(.26,0),(.28,.05),(.26,.10),(.28,.16),(.28,.66),(.23,.72),(0,.72)],m=M['alu'],seg=48),x,.95); put(rbox('capk',.22,.48,.01,.05,M['ink'],0),x-.12,.95,z+.722)
    g=np.random.default_rng(4); tan=mat('tan',(.62,.40,.20),.45,coat=.2)
    spots=[(-4.0,.2),(-4.0,-.15),(-4.0,-.5),(-3.55,.2),(-3.55,-.15),(-3.55,-.5),(-1.95,.75),(-1.95,.4),(-1.95,.05),(-2.7,-.75),(-2.3,-.75),(.35,.9),(.35,.55),(.35,.2),(.35,-.15),(.9,-1.15),(1.35,-1.25),(-3.2,-1.15),(-2.7,-1.15),(3.9,-.9),(3.9,-.55),(3.9,-1.25)]
    for i,(x,y) in enumerate(spots): put(rbox('smd',.26,.15,.12,.02,tan if i%3 else M['ink'],.01),x,y); [put(rbox('smp',.07,.16,.125,.02,M['steel'],.01),x+q*.12,y) for q in(-1,1)]
def wires(P):
    for m,x0,x1 in(('red',3.95,4.05),('ink',-1.95,-1.95)):
        q=cable([(x0,-1.75,1.72),(x0,-2.05,1.80),(x1,-2.35,1.55),(x1,-2.5,1.22)],.095,M[m]); q.parent=P; q=lathe('sold',[(0,0),(.17,0),(.13,.09),(.05,.15),(0,.15)],m=M['steel'],seg=32); q.location=(x1,-2.52,1.12); q.parent=P
def principled(m): return m.node_tree.nodes['Principled BSDF']
# ---- other things on the desk
PW,PH=6.2,12.9
def gloss(m): b=principled(m); b.inputs['Coat Weight'].default_value=1.; b.inputs['Coat Roughness'].default_value=.03; b.inputs['Coat IOR'].default_value=1.75
def phone(lo=None,hi=None,n=0,screens=None):
    R=empty('phone'); G=empty('pg'); G.parent=R; G.rotation_euler=(math.pi/2,0,0); G.location=(0,.35,PH/2); L=None
    o=rbox('body',PW,PH,.72,1.0,M['alu'],.16,seg=18); o.parent=G; o=rbox('gl',PW-.16,PH-.16,.05,.93,M['glass'],.02,seg=18); o.parent=G; o.location=(0,0,.70)
    def face(m,z):
        o=slab('scr',PW-.62,PH-.62,.012,.74,m,m,0); o.parent=G; o.location=(0,0,z); return o
    if screens: 
        fs=[]
        for i in range(screens): m=mat(f'ck{i}',(0,0,0),.25,coat=.5); k=N(m); q=imgnode(k,f'c{i}'); k.l(q,k.b.inputs['Base Color']); k.l(q,k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value=.55; gloss(m); fs.append(face(m,.75))
        return R,fs
    m,L=wipe(f'ph{n}',lo,hi,emit=.45); gloss(m); face(m,.75); 
    for y,l in((2.6,.9),(1.2,1.5)): o=rbox('btn',.10,l,.22,.05,M['alu'],.03); o.parent=G; o.location=(PW/2+.02,y,.24)
    return R,L
def butter(loc):
    "a cold square pat whose edges soften first, sinking into a thin glossy pool that finds the edge and drips; returns fn(q), q 0 cold .. 1 melted"
    na,nr=144,46; A=np.linspace(0,2*np.pi,na,endpoint=False); F=[(j*na+i,(j+1)*na+i,(j+1)*na+(i+1)%na,j*na+(i+1)%na) for j in range(nr-1) for i in range(na)]+[(na*nr,i,(i+1)%na) for i in range(na)]
    pm=mat('pat',(.98,.76,.34),.42,sss=.6,coat=.25,coat_r=.25); b=principled(pm); b.inputs['Subsurface Radius'].default_value=(.5,.32,.12); b.inputs['Subsurface Scale'].default_value=.22; grain(pm,16,.10,.012)
    lm=mat('liq',(1.,.70,.17),.16,sss=.35,coat=1.,coat_r=.04,emit=.10,ecol=(1.,.55,.08)); principled(lm).inputs['Subsurface Scale'].default_value=.10
    v=[(math.cos(A[i%na])*(j+1),math.sin(A[i%na])*(j+1),0) for j in range(nr) for i in range(na)]+[(0,0,0)]
    P=mesh('pat',v,F,[pm],sharp=180); L=mesh('pool',v,F,[lm],sharp=180); P.location=L.location=loc
    dr=np.clip(np.exp(-((A-4.05)/.16)**2)+.72*np.exp(-((A-5.1)/.13)**2)+.45*np.exp(-((A-3.2)/.14)**2)+.5*np.exp(-((A-.9)/.15)**2)+.35*np.exp(-((A-2.2)/.12)**2),0,1); u=np.linspace(0,1,nr)[:,None]; ones=np.ones(na)
    def put(o,r,z,x0=0,y0=0): o.data.vertices.foreach_set('co',np.concatenate([np.stack([x0+r*np.cos(A),y0+r*np.sin(A),z],-1).reshape(-1,3),[[x0,y0,float(z[0].mean())]]]).astype('f').ravel()); o.data.update()
    def fn(q):
        k=smooth(q,0,1); n=11-7.2*smooth(q,0,.6); w,d=.66*(1-.22*k),.56*(1-.20*k); h=.50*(1-.66*k); e_=.045+.20*smooth(q,0,.7); e_=min(e_,h*.8); c,sn=np.abs(np.cos(A-.35)),np.abs(np.sin(A-.35)); Rb=1/((c/w)**n+(sn/d)**n)**(1/n)
        # flat top, rounded edge, straight side
        a=np.clip((u-.5)/.25,0,1)*np.pi/2; r=np.where(u<.5,(Rb-e_)*u/.5,Rb-e_+e_*np.sin(a)); z=np.where(u<.75,h-e_+e_*np.cos(a),(h-e_)*(1-(u-.75)/.25)); z=z+.012*np.cos(2*A+1)*np.sin(np.pi*u)*k; put(P,r*ones,z*ones+.02*smooth(q,0,.3),.10*k,.05*k)
        g=smooth(q,.10,.72); lim=1.045; R_=.45+g*(.70+.10*np.sin(2*A+.5)+.06*np.sin(5*A)); over=np.clip(R_-lim,0,None); top=np.minimum(R_,lim); dl=dr*1.15*smooth(q,.48,1.)+.05*smooth(q,.45,.7); t_=.045+.02*g
        s=np.clip(u/.72,0,1); fl=np.clip((u-.72)/.28,0,1); on=smooth(q,.40,.55)
        r=top*s+.045*np.sin(np.pi*np.minimum(fl*1.15,1))*on*(.4+dr); z=t_*np.sqrt(np.clip(1-s**6,0,1))*(1-on)+on*(t_*(1-.55*s**6))-fl*(dl*on+(1-on)*0.)-fl*0; z=np.where(u>.72,z*1.,z); put(L,r,z*ones+.004)
        L.hide_render=q<.08
    return P,L,fn
def cable(P,r=.17,m=None): 
    from scipy.interpolate import CubicSpline
    P=np.array(P,float); c=CubicSpline(np.arange(len(P)),P); return tube('cable',c(np.linspace(0,len(P)-1,400)),r,m or braid(),seg=20)
def braid():
    if 'braid' in M: return M['braid']
    m=mat('braid',(.62,.61,.58),.7,sheen=.4); k=N(m); uv=k.n('ShaderNodeTexCoord').outputs['UV']; sp=k.n('ShaderNodeSeparateXYZ',{0:uv}); a=k.math('MULTIPLY',sp.outputs[0],900.); b=k.math('MULTIPLY',sp.outputs[1],50.3); w=k.math('MULTIPLY',k.math('SINE',k.math('ADD',a,b)),k.math('SINE',k.math('SUBTRACT',a,b))); k.l(k.ramp(k.math('ADD',k.math('MULTIPLY',w,.5),.5),[(.1,(.30,.30,.29)),(.6,(.70,.69,.66))]),k.b.inputs['Base Color']); k.bump(w,.5,.02); M['braid']=m; return m
def plug(loc,rz=0):
    R=empty('plug'); a=slab('pb',1.12,1.9,.60,.29,M['off'],None,.12); a.parent=R; a.location=(0,-1.25,-.31); b=slab('pt',.82,.8,.26,.12,M['steel'],None,.04); b.parent=R; b.location=(0,-.1,-.13); c=lathe('st',[(0,0),(.27,0),(.22,.9),(0,.9)],m=M['off'],seg=32); c.parent=R; c.rotation_euler=(math.pi/2,0,0); c.location=(0,-2.1,0); R.location=loc; R.rotation_euler=(0,0,rz); return R
def screw(x,y,k=1.,tilt=(0,0,0),z=0): 
    o=lathe('screw',[(0,0),(.16,0),(.18,.06),(.18,.55),(.36,.60),(.40,.68),(.38,.78),(.22,.84),(0,.84)],seg=48,m=M['steel']); o.location=(x,y,z); o.scale=(k,)*3; o.rotation_euler=tilt; b=rbox('slot',.44,.07,.05,.02,M['ink'],0); b.parent=o; b.location=(0,0,.80); return o
def driver(loc,rz,k=1.):
    R=empty('drv'); h=lathe('h',[(0,0),(.55,0),(.62,.1),(.62,.5),(.5,.7),(.62,.9),(.66,1.6),(.6,3.6),(.42,4.1),(.36,4.2),(0,4.2)],m=M['ink'],seg=12,sharp=40); h.parent=R; h2=lathe('sh',[(0,4.2),(.16,4.2),(.16,8.6),(.08,9.0),(0,9.0)],m=M['steel'],seg=24); h2.parent=R; R.location=loc; R.rotation_euler=(math.pi/2,0,rz); R.scale=(k,)*3; return R
def desklamp(loc,k=1.):
    R=empty('lamp'); sh=lathe('shade',[(1.2,3.6),(3.6,0),(3.75,0),(1.3,3.75),(0,3.9),(0,3.6)],m=M['off'],seg=96,sharp=40); g=lathe('blb',[(0,-.2),(.9,0),(1.3,.9),(.8,2.),(0,2.4)],m=mat('bulb',(1,.8,.5),.5,emit=14.,ecol=(1.,.70,.36)),seg=48)
    H=empty('head'); H.parent=R; H.location=(0,0,17); H.rotation_euler=(math.radians(28),math.radians(-24),0)
    for q in(sh,g): q.parent=H
    for a,b in(((0,3,.6),(4.5,4,11)),((4.5,4,11),(.4,.2,20))): q=tube('arm',[a,b],.22,M['steel']); q.parent=R
    q=lathe('foot',[(0,0),(3.,0),(3.1,.2),(3.0,.7),(0,.9)],m=M['off'],seg=96); q.parent=R; q.location=(0,3,0); R.location=loc; R.scale=(k,)*3; return R
def dock(loc):
    o=rbox('dock',20.5,3.4,1.1,.4,M['wood'],.2,seg=12); o.location=loc; return o
def strip(name,P,W,w,m,th=.05):
    P=np.asarray(P,float); W=np.broadcast_to(np.asarray(W,float),P.shape); v=np.concatenate([P-W*w/2,P+W*w/2]); n=len(P); o=mesh(name,v,[(i,i+1,n+i+1,n+i) for i in range(n-1)],[m],sharp=180); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=th; q.offset=0; return o
def bow(loc,k=1.):
    R=empty('bow'); m=mat('satin',(.86,.075,.006),.42,coat=.12)
    for sg in(-1,1):
        t=np.linspace(0,1,60); a=t*2*np.pi; x=sg*(2.35*(1-np.cos(a))/2*1.25); z=.35+1.15*np.sin(a)*(.35+.65*(1-np.cos(a))/2)+.75*(1-np.cos(a))/2; y=.25*np.sin(a)*sg; wd=1.0+.75*(1-np.cos(a))/2; W=np.array([(0,1,0)]*60); v=np.stack([x,y,z],1); o=strip('loop',v,W*(wd[:,None]),1.,m); o.parent=R; o.rotation_euler=(0,0,sg*.28)
        t=np.linspace(0,1,40); tl=np.stack([sg*(.2+2.5*t),-1.9*t-.1,.30*(1-t)+.35*np.sin(t*5)*(1-t)+.10],1); o=strip('tail',tl,(np.array((.60,.80*sg,0))),1.1,m); o.parent=R
    kn=slab('kn',1.1,1.35,.85,.35,m,None,.25); kn.parent=R; kn.location=(0,0,.05); R.location=loc; R.scale=(k,)*3; return R
def soda(loc):
    R=empty('can'); r=3.25; v=[(r*math.sin(a),-r*math.cos(a),z) for z in(1.0,10.6) for a in np.linspace(-math.pi,math.pi,129)]; o=mesh('lab',v,[(j,j+1,129+j+1,129+j) for j in range(128)],[tmat('cant','can',.28,.6,metal=0)],sharp=60); uv=o.data.uv_layers.new(); co=[]
    for l in o.data.loops: q=l.vertex_index; co+=[(q%129)/128,float(q>128)]
    uv.data.foreach_set('uv',co); o.parent=R
    for p in([(0,.35),(2.3,.35),(2.45,0),(2.6,0),(3.05,.5),(3.25,1.0),(0,1.0)],[(3.25,10.6),(3.2,10.9),(2.72,11.9),(2.78,12.1),(2.7,12.2),(2.55,12.1),(2.5,11.8),(0,11.8),(0,10.6)]): q=lathe('al',p,m=M['alu'],seg=128); q.parent=R
    q=slab('tab',.95,1.7,.10,.42,M['alu'],None,.03); q.parent=R; q.location=(0,.1,11.9); R.location=loc; return R
# ---- shots. each returns fn(t) that places everything for one moment
KEYS=[]
UP=dict(hook=.05,cells=.135,heat=.19,fill=.07,day=.05,small=.05,gift=.08,label=.10)      # lifts the picture so the words sit on clear desk
def shoot(pos,tgt,lens=62,foc=None,D=.6,roll=0):
    cam.data.lens=lens; aim(cam,pos,tgt,roll); d=cam.data.dof; d.use_dof=True; d.focus_distance=(Vector(pos)-Vector(foc if foc is not None else tgt)).length; d.aperture_fstop=lens/1000/D
def row(y=13.6,z=1.1):
    "four phones on a dark metal rail"
    dock((0,y+.6,0)); out=[]
    for i in range(4):
        H=empty('tilt'); H.location=((i-1.5)*4.5,y+.9,z); H.rotation_euler=(0,0,0); R,L=phone(f's{i+1}_lo',f's{i+1}_hi',i+1); R.parent=H; R.rotation_euler=(0,0,math.radians(-12)); out.append((H,L))
    return out
def off(ph):
    for _,l in ph: l.default_value=0.
def lean(H,a): H.rotation_euler=(math.radians(-a),0,0)
def bg(x=-12,y=34): desklamp((x,y,0),1.15)
def s_hook():
    desk(); light(k=1.2); C=bank(False); ph=row(11.5); bg(); off(ph)
    sc=[(screw(-7.4,-5.2,1.),0.,1.),(screw(-6.6,-7.2,1.,(math.pi/2,0,1),.4),.4,.7)]
    pk=spline([0,.6,1.7,3.6],[(-7.,-36,23.5),(-6.5,-37,23.5),(-4.9,-44.,24),(-3.6,-45.8,24.2)]); tk=spline([0,.6,1.7,3.6],[(0,1.2,3.0),(0,1.5,3.2),(-.1,3.2,4.5),(-.1,3.5,4.6)])
    def f(t):
        C['root'].location=(0,0,drop(t,T['land'],8.,.45)); C['root'].rotation_euler=(math.radians(-6*max(0,1-t/T['land'])),0,0)
        for i,(H,l) in enumerate(ph): q=spring(t,T['pop'][i],11,6.5); lean(H,86-86*q+7*min(1,q))
        shoot(pk(t),tk(t),62,(0,-2,2.5),.60-.15*e(t,.8,1.9),-4+1.5*e(t,.6,2.4))
        for o,z0,h in sc: u=t-T['land']; o.location.z=z0+(h*math.sin(u/.26*math.pi) if 0<u<.26 else 0)
        return [C['root'],cam]+[o for o,_,_ in sc]+[H for H,_ in ph],[]
    return f
def nolid(C):
    for o in C['lid'].children: o.hide_render=True
def s_cells():
    desk(); light(k=1.); C=bank(); bg(-12,40); [screw(x,y,.9,r,z) for x,y,r,z in((-7.4,-5.2,(0,0,0),0),(-6.6,-7.2,(math.pi/2,0,1.),.36))]
    pk=spline([3.6,5.,7.95],[(-4.6,-24,21),(-3.6,-21.5,23),(-2.4,-20.2,23.4)]); tk=spline([3.6,5.,7.95],[(.3,.3,1.5),(.35,.1,1.3),(.35,.0,1.2)])
    def f(t):
        a=T['lid']; q=e(t,a,a+.95); H=C['lid']; H.location=(-1.5*q*q,9.*q*q*q,1.65+15*q*q); H.rotation_euler=(.55*q,0,0)
        for i,c in enumerate(C['cells']): x,y,z=cellpos(i); u=t-T['wave'][i]; h=1.15*math.sin(min(u/.44,1)*math.pi) if 0<u<.44 else .14*math.sin((u-.44)/.18*math.pi) if .44<u<.62 else 0; v=e(t,T['spin'][i],T['spin'][i]+.42); c.location=(x,y,z+h+.42*math.sin(math.pi*v)); c.rotation_euler=(0,2*math.pi*v,0)
        shoot(pk(t),tk(t),57,(0,.5,2.2),.5,-6); return [cam,C['lid']]+C['cells'],[]
    return f
def s_heat():
    desk(); light(k=.8); C=bank(); nolid(C); bg(-12,40); x,y,z=C['pan']; P,L,fn=butter((x,y,z)); hot=bpy.data.lights.new('hot','POINT'); hot.color=(1,.30,.08); hot.shadow_soft_size=.4; h=link(bpy.data.objects.new('hot',hot)); h.location=(x-.3,y-1.7,z-.1)
    pk=spline([7.95,9.6,12.85],[(-3.4,-18.5,12.8),(-2.4,-16.,10.6),(-1.5,-15.2,10.2)]); tk=spline([7.95,9.6,12.85],[(1.2,-1.6,1.6),(1.75,-2.35,1.75),(1.8,-2.35,1.75)])
    def f(t):
        q=max(0,min(1,(t-T['melt'])/2.9)); fn(q); P.location=(x,y,z+drop(t,T['butter'],4.5,.12)); g=e(t,T['melt']-.4,T['melt']+1.2); C['glow'].default_value=.22*g; hot.energy=5*g
        for i,V in enumerate(C['lv']): V.default_value=1-e(t,T['melt']+.1,T['melt']+2.7) if i==3 else 1.
        shoot(pk(t),tk(t),55,(x-.2,y-.5,z),.40,-5); return [cam,P],[C['glow'],hot]+C['lv']
    return f
def s_fill():
    desk(); light((0,4,0),k=1.2); C=bank(); nolid(C); ph=row(9.6); bg(-14,38); lv=[l for _,l in ph]
    pk=spline([12.85,16.9],[(-3.4,-41,19.5),(-1.6,-41.5,19.2)]); tk=spline([12.85,16.9],[(-.45,3.,4.9),(-.2,3.,4.9)])
    def f(t):
        C['lv'][3].default_value=0.
        for i,(H,l) in enumerate(ph):
            hop=0; a=7
            if i<3: q=e(t,*T['fills'][i]); l.default_value=q*1.001; C['lv'][i].default_value=1-q; u=(t-T['fills'][i][1]+.05)/.3; hop=.6*math.sin(math.pi*u) if 0<u<1 else 0
            else: l.default_value=0.; u=t-T['flop'][0]; a=7+81*min(1,max(0,u/.5))**2.2; a-=8*math.sin(math.pi*min(1,(u-.5)/.22)) if u>.5 else 0; hop=-.75*min(1,max(0,u/.5))
            H.location.z=1.1+hop; lean(H,a)
        shoot(pk(t),tk(t),56,(0,7.,6),.50,-2.5); return [cam]+[H for H,_ in ph],lv+C['lv']
    return f
def s_day():
    desk(); sun=light(k=1.,p=3.6); C=bank(False); C['root'].location=(2.0,-2.6,0); C['root'].rotation_euler=(0,0,math.radians(-14)); R,fs=phone(screens=15); H=empty('t'); H.location=(-2.4,6.6,.0); R.parent=H; H.rotation_euler=(math.radians(-14),0,math.radians(8)); sup=rbox('sup',3.4,2.2,3.0,.3,M['wood'],.12); sup.location=(-2.4,8.6,0)
    w_=math.radians(-14); c,s_=math.cos(w_),math.sin(w_); at=lambda x,y,z: (2.0+x*c-y*s_,-2.6+x*s_+y*c,z); plug(at(-BW/2,1.2,.70),w_-math.pi/2); cable([at(-BW/2-2.2,1.2,.70),at(-BW/2-3.6,1.3,.45),(-7.6,1.6,.2),(-7.0,4.6,.2),(-4.6,5.4,.25),(-2.9,6.0,.4)]); bg(9,30)
    g=lathe('mug',[(0,0),(2.6,0),(2.9,.3),(2.9,5.8),(2.75,5.9),(2.6,5.8),(2.6,.5),(0,.5)],m=M['off'],seg=96); g.location=(7.6,8.5,0); co=lathe('cof',[(0,4.9),(2.62,4.9),(2.62,4.8),(0,4.8)],m=mat('cof',(.05,.015,.005),.15,coat=1.),seg=64); co.parent=g
    a0,a1=T['sweep']; w=s.world.node_tree.nodes['Background']; col=spline([0,.35,.75,1],[(1.,.80,.60),(1.,.95,.86),(1.,.66,.36),(.60,.72,1.)]); pw=spline([0,.35,.75,1],[2.8,3.4,2.8,1.5]); ar=[(o.data,o.data.energy) for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='AREA']
    def f(t):
        q=min(1,max(0,(t-a0)/(a1-a0))); q=.7*q+.3*q*q*(3-2*q); az=math.radians(200-220*q); sun.rotation_quaternion=Vector((-math.cos(az)*1.0,.30,-(.34+.75*math.sin(math.pi*q)))).to_track_quat('-Z','Y'); sun.data.color=tuple(col(q)); sun.data.energy=float(pw(q)); w.inputs[1].default_value=.52-.12*e(q,.7,1)
        for d,en in ar: d.energy=en*(1-.30*e(q,.75,1))
        i=min(14,int(q*14.99))
        for k_,o in enumerate(fs): o.hide_render=k_!=i
        shoot((-5.+2.6*e(t,*SH['day']),-39,24),(.9,.8,4.0),59,(-1.5,1.5,5),.45,-4); return [cam,sun],[sun.data,w.inputs[1]]+[d for d,_ in ar]
    return f
def smallbank():
    P=empty('sb'); a=slab('lo',5.2,BD,1.5,1.05,M['cream'],None,.16); b=slab('mid',5.04,BD-.16,.2,1.0,M['inkm'],None,0); b.location=(0,0,1.43); c=slab('hi',5.2,BD,1.05,1.05,M['cream'],grain(tmat('l10','lid10',.5,.12),16,.38,.010),.2); c.location=(0,0,1.55)
    H=empty('dh'); H.location=(0,0,1.45); dots(H); d=slab('sk',.96,.40,.02,.199,M['ink'],None,0); d.rotation_euler=(math.pi/2,0,0); d.location=(0,-BD/2-.002,.70); r=tray('sr',1.02,.46,.05,.23,.05,M['steel'],M['ink'],.01); r.rotation_euler=(math.pi/2,0,0); r.location=(0,-BD/2+.045,.70)
    for q in(a,b,c,H,d,r): q.parent=P
    return P
def s_small():
    desk(); light(k=1.); C=bank(False); K=C['root']; S_=smallbank(); bg(-11,33); R,L=phone('s1_lo','s1_hi',1); R.location=(1.2,10.6,0); R.rotation_euler=(math.radians(-11),0,math.radians(-9)); rbox('st',3,2,2.6,.3,M['wood'],.1).location=(1.2,12.8,0); screw(-8.2,-5.2,1.)
    def f(t):
        q=e(t,T['swap']-.55,T['swap']-.02); K.location=(-3.1*q,.0,0); K.rotation_euler=(0,0,math.radians(4*q)); S_.location=(5.0,-.3,drop(t,T['swap'],26,.35,.40)); S_.rotation_euler=(0,0,math.radians(-5)); L.default_value=1.
        shoot((-4.4+1.8*e(t,*SH['small']),-35,23.5),(.35,1.4,3.4),47,(0,-1,3),.5,-4); return [cam,K,S_],[]
    return f
def s_gift():
    desk(); light(k=1.); bg(-11,32); C=bank(False); K=C['root']; m=mat('sat2',(.86,.075,.006),.42,coat=.12); w,h=BW/2+.05,2.83; q=[(-w,0,.02),(-w,0,h-.45),(-w+.10,0,h-.12),(-w+.35,0,h),(w-.35,0,h),(w-.10,0,h-.12),(w,0,h-.45),(w,0,.02)]; rb=strip('rib',q,(0,1,0),1.2,m); rb.location=(0,4.0,0); rb.parent=K
    bw=bow((0,4.0,2.8),1.2); bw.parent=K; K.rotation_euler=(0,0,math.radians(-9)); screw(-7.6,-4.5)
    def f(t):
        u=t-T['bow']; bw.location=(0,4.0,2.8+drop(t,T['bow'],24,.4,.42)); sq=1-.35*math.exp(-7*u)*math.cos(16*u) if u>0 else 1.; bw.scale=(1.2*(2-sq),1.2*(2-sq),1.2*sq); K.scale=(1,1,1-.05*math.exp(-9*u)*math.cos(18*u) if u>0 else 1)
        shoot((-6+2.2*e(t,*SH['gift']),-31.5,22),(.1,1.6,3.2),60,(0,-1,3),.55,-5); return [cam,bw,K],[]
    return f
def s_label():
    "the bank rolls over and the number on its back gets underlined"
    desk(); light(k=1.); bg(-12,34); C=bank(False); K=C['root']; J=empty('j'); K.parent=J; K.location=(0,0,-1.4); screw(7.6,-6.,.9); screw(6.6,-7.4,.9,(math.pi/2,0,1.),.36)
    q=slab('bk',8.6,7.0,.03,.3,M['cream'],tmat('backt','back',.5,.12),0); q.parent=K; q.rotation_euler=(0,math.pi,0); q.location=(0,.6,.012)
    for sx in(-1,1):
        for y in(-4.9,4.9): o=lathe('ft',[(0,0),(.42,0),(.40,.10),(0,.12)],m=M['ink'],seg=48); o.rotation_euler=(math.pi,0,0); o.location=(sx*3.8,y,.01); o.parent=K
    u=rbox('ul',7.0,.26,.03,.12,M['orange'],.01); U=empty('U'); U.parent=K; U.location=(3.85,-.96,-.03); u.parent=U; u.location=(-3.5,0,0)
    a,b=T['flip']; c0,c1=SH['label']; pk=spline([c0,c0+2.4,c1],[(-5.4,-37,28),(-3.6,-29,28),(-2.2,-24.5,26.)]); tk=spline([c0,c0+2.4,c1],[(0,.9,3.4),(0,.3,2.5),(0,-.1,2.2)])
    def f(t):
        q=e(t,a,b); v=(t-b)/.2; J.location=(0,0,1.4+4.3*math.sin(math.pi*min(1,max(0,(t-a)/(b-a))))+(.12*math.sin(math.pi*v) if 0<v<1 else 0)); J.rotation_euler=(0,math.pi*q,math.radians(-5)); U.scale=(max(.001,e(t,*T['line'])),1,1); shoot(pk(t),tk(t),56,(0,-1,2.8),.45,-3); return [cam,J,U],[]
    return f
# ---- baking and rendering, one shot at a time so nothing smears across a cut
def bake(f,frames):
    lo,hi=min(frames),max(frames)+1; pat=None
    for fr in range(lo-1,hi+1):
        ob,so=f(max(0,fr)/FPS)
        for o in ob: [o.keyframe_insert(p,frame=fr) for p in('location','rotation_quaternion' if o.rotation_mode=='QUATERNION' else 'rotation_euler','scale')]
        cam.data.dof.keyframe_insert('focus_distance',frame=fr)
        for q in so:
            if isinstance(q,bpy.types.NodeSocket): q.keyframe_insert('default_value',frame=fr)
            else: q.keyframe_insert('energy',frame=fr); q.keyframe_insert('color',frame=fr)
def run(frames,out,pct,spp):
    frames=list(frames); by={}
    for fr in frames: by.setdefault(shot_at(fr/FPS),[]).append(fr)
    os.makedirs(out,exist_ok=True)
    for n,fs in by.items():
        fs=[x for x in fs if not os.path.exists(f'{out}/f{x:04d}.png')]
        if not fs: continue
        t=time.time(); setup(); g=globals()['s_'+n](); f=lambda t,g=g,n=n: g(scene_time(n,t)); cam.data.shift_y=-UP[n]; bake(f,fs); s.render.resolution_percentage=pct; s.cycles.samples=spp; s.render.use_motion_blur=True; s.render.motion_blur_shutter=.4; print('built',n,round(time.time()-t,1),flush=True)
        for x in fs:
            t=time.time(); s.frame_set(x); a=[bool(o.hide_render) for o in bpy.data.objects]; f(x/FPS) if n in('heat','day') else None; s.render.filepath=f'{out}/f{x:04d}.png'; bpy.ops.render.render(write_still=True); print('FR',x,round(time.time()-t,1),flush=True)
if __name__=='__main__':
    clock_from(os.path.splitext(os.path.abspath(__file__))[0]+'.clock.json'); a=sys.argv[1:]; base=os.environ.get('BL_OUT','/tmp/w')
    if a[0]=='still': shutil.rmtree(f'{base}/still',ignore_errors=True); run([round(float(x)*FPS) for x in a[1].split(',')],f'{base}/still',int(a[2]),int(a[3]))
    else: p,n=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); run(range(int(a[1])+p,int(a[2]),n),f'{base}/fr_powerbank',int(os.environ.get('BL_PCT','100')),int(a[3]))
