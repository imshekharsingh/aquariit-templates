"""Earbuds and the crying baby, told with water.  python3 tank.py <glass|roar|cry> <pct> <spp> <out.png>"""
from cabin import *; A=sys.argv; TZ=-1.95
WAT=mat('wat',(.55,.86,.99),.0,trans=1.,ior=1.30,emit=.055,ecol=(.10,.52,.90)); TNK=mat('tnk',(.97,.995,1.),.0,trans=1.,ior=1.008); RIMG=mat('rimg',(.86,.97,1.),.06,coat=1.,emit=.22,ecol=(.80,.95,1.)); 
def clear(m,tint):
    "light passes straight through for shadows, so the tray below stays bright"
    k=N(m); out=m.node_tree.nodes['Material Output']; lp=k.n('ShaderNodeLightPath'); k.l(k.n('ShaderNodeMixShader',{0:k.math('MAXIMUM',lp.outputs['Is Shadow Ray'],lp.outputs['Is Diffuse Ray']),1:k.b.outputs[0],2:k.n('ShaderNodeBsdfTransparent',{'Color':(*tint,1)}).outputs[0]}).outputs[0],out.inputs[0]); return m
clear(WAT,(.80,.93,.99)); clear(TNK,(.97,.99,1.)); s.cycles.transmission_bounces=18; s.cycles.max_bounces=20; s.cycles.glossy_bounces=8
FLOOR=mat('floor',(.18,.55,.80),.5); DY=sheen('duck',(1.,.52,.010),.28,.6)
def water(fn,x0,x1,y0,y1,zb,zt,nx=520,ny=60):
    "a block of water whose top follows fn(x,y)"
    X,Y=np.meshgrid(np.linspace(x0,x1,nx),np.linspace(y0,y1,ny),indexing='ij'); Z=zt+fn(X,Y); V=np.stack([X,Y,Z],-1).reshape(-1,3); id_=np.arange(nx*ny).reshape(nx,ny); F=np.stack([id_[:-1,:-1],id_[1:,:-1],id_[1:,1:],id_[:-1,1:]],-1).reshape(-1,4).tolist()
    rim=np.concatenate([id_[:,0],id_[-1,1:],id_[::-1,-1][1:],id_[0,::-1][1:-1]]); b0=len(V); low=V[rim].copy(); low[:,2]=zb; V=np.concatenate([V,low]); m_=len(rim); F+=[(int(rim[(i+1)%m_]),int(rim[i]),b0+i,b0+(i+1)%m_) for i in range(m_)]+[tuple(range(b0,b0+m_))[::-1]]; o=mesh('wtr',V,F,[WAT],sharp=75); return o
def tank(x0,x1,y0,y1,z0,h,th=.06):
    "one thick clear box: the walls stay out of the way, the polished edges catch the light"
    def rr_(a0,a1,b0,b1,r,k=10): return [(cx+r*math.cos(math.radians(q+90*i/k)),cy+r*math.sin(math.radians(q+90*i/k))) for cx,cy,q in((a1-r,b1-r,0),(a0+r,b1-r,90),(a0+r,b0+r,180),(a1-r,b0+r,270)) for i in range(k+1)]
    q=bpy.data.curves.new('tw','CURVE'); q.dimensions='2D'; q.fill_mode='BOTH'; q.extrude=h/2
    for P_ in(rr_(x0-th,x1+th,y0-th,y1+th,.05),rr_(x0,x1,y0,y1,.02)): sp=q.splines.new('POLY'); sp.points.add(len(P_)-1); sp.points.foreach_set('co',[v for x,y in P_ for v in(x,y,0,1)]); sp.use_cyclic_u=True
    q.materials.append(TNK); o=link(bpy.data.objects.new('tw',q)); o.location.z=z0+h/2
    for P_,r in((rr_(x0-th*.5,x1+th*.5,y0-th*.5,y1+th*.5,.035),.017),): tube('trim',[(x,y,z0+h) for x,y in P_],r,RIMG,seg=12,cyc=True); tube('trimb',[(x,y,z0+.012) for x,y in P_],.010,RIMG,seg=8,cyc=True)
    for x,y in((x0-th*.6,y0-th*.6),(x1+th*.6,y0-th*.6),(x0-th*.6,y1+th*.6),(x1+th*.6,y1+th*.6)): tube('tve',[(x,y,z0+.01),(x,y,z0+h+.01)],.013,RIMG,seg=12)
def duck(loc,k=.3,yaw=0,tilt=0):
    r=empty('duck'); r.location=loc; r.scale=(k,)*3; r.rotation_euler=(math.radians(tilt),math.radians(tilt*.5),math.radians(yaw))
    body=U(.22,ell((0,0,.05),(1.25,.92,.62)),ell((-1.05,0,.42),(.42,.50,.28)),ell((.62,0,.95),(.62,.60,.60))); f=U(.05,body,ell((-.15,.86,.18),(.62,.16,.34)),ell((-.15,-.86,.18),(.62,.16,.34)))
    sculpt('dk',f,(-1.7,-1.2,-.7),(1.5,1.2,1.7),.03,DY,r); sculpt('bk',U(.05,ell((1.27,0,.90),(.27,.27,.075)),ell((1.22,0,.80),(.20,.20,.05))),(.8,-.4,.6),(1.7,.4,1.1),.012,RM,r)
    for q in(-1,1): o=lib.ball('ey',.085,KM) if hasattr(lib,'ball') else sculpt('ey',ell((1.06,q*.34,1.12),(.09,.09,.12)),(.8,q*.34-.2,.9),(1.3,q*.34+.2,1.35),.01,KM,r)
    return r
def bud2():
    "our own earbud: a pebble of a body, matte below and gloss on top, a hair-thin orange seam, and an angled nozzle with a soft hollow tip over a metal mesh"
    r=empty('bud2'); GL_=sheen('bgl',(.030,.034,.045),.10,1.); MB=nbump(mat('bmb',(.34,.37,.41),.55,coat=.10,coat_r=.4),140,.05,.0015); SL=mat('bsl',(.80,.83,.85),.38,sss=.35,coat=.35,coat_r=.25); DK_=mat('bhole',(.012,.013,.016),.6); GO=mat('bgo',(.95,.66,.28),.2,1.)
    ms=mat('bmesh',(.62,.62,.64),.38,.6); k=N(ms); v=k.n('ShaderNodeTexVoronoi',{'Vector':k.n('ShaderNodeTexCoord').outputs['Object'],'Scale':26.}); f=k.ramp(v.outputs['Distance'],[(.0,(.01,)*3),(.30,(.015,)*3),(.42,(.62,)*3),(1,(.80,)*3)]); k.l(f,k.b.inputs['Base Color'])
    A=np.array((-.30,-.02,-.42)); d=np.array((-.60,-.10,-.79)); d/=np.linalg.norm(d); B_=A+d*.62
    body=U(.34,ell((.06,0,.10),(.98,.84,.62)),ell((-.34,.05,-.12),(.62,.62,.50)),cap(A,B_,.44,.33)); cut=lambda p:p[:,2]-.30
    sculpt('bB',lambda p:np.maximum(body(p),cut(p)+.012),(-1.5,-1.1,-1.5),(1.3,1.1,.5),.020,MB,r); sculpt('bA',lambda p:np.maximum(body(p),-cut(p)+.012),(-1.3,-1.1,.2),(1.3,1.1,.95),.016,GL_,r); sculpt('bS',lambda p:np.maximum(body(p)+.022,np.abs(cut(p))-.05),(-1.3,-1.1,.2),(1.3,1.1,.45),.016,RM,r)
    T=empty('btip'); T.parent=r; T.rotation_mode='QUATERNION'; T.rotation_quaternion=Vector(-d).to_track_quat('Z','Y'); T.location=A+d*.66      # local -z runs out of the nozzle
    lathe('bT',[(.34,.12),(.52,.14),(.66,.10),(.725,.0),(.715,-.12),(.64,-.34),(.53,-.54),(.45,-.635),(.40,-.66),(.355,-.65),(.325,-.60),(.31,-.30),(.34,.12)],seg=200,m=SL,sharp=70).parent=T; lathe('bG',[(.32,-.40),(.0,-.43)],seg=100,m=ms).parent=T; lathe('bGr',[(.32,-.37),(.32,-.45),(.285,-.45),(.285,-.37)],seg=100,m=GO,sharp=40).parent=T
    for x,y,rz in((.62,-.34,20),(-.44,-.40,-20)):                    # two microphone slots in the gloss half
        z=max(z for z in np.linspace(.3,.9,200) if body(np.array([[x,y,z]]))[0]<0); g_=np.array([(body(np.array([[x,y,z]])+e_*.004)[0]-body(np.array([[x,y,z]])-e_*.004)[0]) for e_ in np.eye(3)]); g_/=np.linalg.norm(g_); q_=Vector(g_).to_track_quat('Z','Y')
        for n_,w_,h_,m_,dz in(('bMr',.27,.115,GO,.000),('bMh',.225,.075,DK_,.006)): o=lib.rbox(n_,w_,h_,.02,h_*.48,m_,.006,6); o.parent=r; o.location=np.array((x,y,z))+g_*(dz-.006); o.rotation_mode='QUATERNION'; o.rotation_quaternion=q_
    m=mat('bmic',(1.,.17,.012),.4,emit=1.2,ecol=(1.,.2,.02)); z=max(z for z in np.linspace(.3,.9,200) if body(np.array([[.12,-.30,z]]))[0]<0); o=lathe('bL',[(0,.018),(.04,.016),(.05,0)],seg=40,m=m); o.parent=r; o.location=(.12,-.30,z-.004); o.rotation_euler=(math.radians(18),0,0); return r
def cabin(mood='cry'):
    lightset(3.0,(.30,-.62,-.62),(0,0,-1)); o=lib.rbox('tray',5.4,4.4,.13,.34,sheen('trayo',(.80,.70,.57),.42,.2),.05); o.location=(-1.5,-.1,TZ-.13); nbump(o.data.materials[0],70,.12,.004)
    seatback(1.95); B=babytop((3.05,-.12,.62)); B['hands'].location=(.83,0,-.56); B['head'].rotation_euler=(.14,-.04,.30); wall(2.6,-12,60,[3.05,-3.2],1.45,1.3,1.75); skycard(); skyside()
    if mood=='sleep': B['mk'](.02,.16); B['head'].rotation_euler=(.30,.10,.30); [setattr(B[f'tear{q}'],'hide_render',True) for q in(-1,1)]; [setattr(B[f'shut{q}'],'rotation_euler',(math.pi,0,0)) for q in(-1,1)]
    return B
X0,X1,Y0,Y1=-2.70,.95,-.62,.52; XB=-.72; HW=.50; LAM=.56
def wv(kind,t=0.,quiet=1.):
    def f(X,Y):
        s_=(X1-X)+.12*(Y+.05)**2; past=1/(1+np.exp((X-XB+.02)/.10)); edge_=np.clip(s_/.3,0,1); edge_=edge_*edge_*(3-2*edge_)
        if kind=='roar': return edge_*.062*np.sin(2*np.pi*(s_/LAM-t*1.6))*(1-.97*past*quiet)
        g=np.random.default_rng(5); K=np.cumsum(g.uniform(.20,.62,30)); H=g.uniform(.25,1.,30)*g.choice([1,1,-.7],30); W_=g.uniform(.07,.13,30); q=s_+t; a=sum(h*np.exp(-((q+.10*np.sin(4*Y+j)-k)/w_)**2) for j,(k,h,w_) in enumerate(zip(K,H,W_)))*.17; b=.012*np.sin(13*q+6*Y)+.010*np.sin(9*Y-8*q+1)
        return edge_*(a+b-.02)*(1-.30*past)
    return f
if __name__=='__main__':
    k=A[1]; cabin('cry' if k=='cry' else 'sleep')
    if k=='glass': glass((-2.0,-.1,TZ),1.55); shoot((-6.3,-1.8,.55),(.2,-.10,-.35),46,(-2.,-.1,TZ+1.),.24)
    else:
        z0=TZ+.01; tank(X0,X1,Y0,Y1,z0,.74); fl_=lib.rbox('tf',X1-X0,Y1-Y0,.012,.01,FLOOR,.003); fl_.location=((X0+X1)/2,(Y0+Y1)/2,z0+.002); W_=wv(k,.15); water(W_,X0+.004,X1-.004,Y0+.004,Y1-.004,z0+.02,z0+HW)
        b=bud2(); b.scale=(.27,)*3; b.rotation_euler=(math.radians(8),math.radians(48),math.radians(12)); b.location=(XB,-.05,z0+HW+.42)
        dx=-1.90; dz=float(W_(np.array([[dx]]),np.array([[-.05]]))[0,0]); duck((dx,-.05,z0+HW+.03+dz),.25,205,0 if k=='roar' else 17)
        shoot((-7.6,-3.3,3.3),(-.10,-.16,-.80),48,(-1.5,-.1,TZ+.7),.16)
    s.render.resolution_percentage=int(A[2]); s.cycles.samples=int(A[3]); s.render.filepath=A[4]; bpy.ops.render.render(write_still=True); print('OK')
