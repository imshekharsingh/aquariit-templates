"""Why a teapot dribbles down its own spout (Turns Out). Moves are timed in state(), the camera in CK, the voice in snd_teapot.py. 1 unit = 1 cm
    python teapot.py still 0,5.3,13.5 30 6      python teapot.py anim 0 528 16 0 8"""
from workbench import *
SAGE=mat('sage',(.27,.40,.27),.78,sheen=.2); bpy.data.objects['table'].data.materials[0]=SAGE; CREAM=mat('cream',(.88,.80,.64),.22,coat=.8,coat_r=.05); FOREST=mat('forest',(.012,.085,.052),.20,coat=.9,coat_r=.05); MARI=mat('mari',(1.,.56,.10),.25,coat=.7)
k=N(CREAM); tc=k.n('ShaderNodeTexCoord').outputs['Object']; n_=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':5.5,'Detail':2.}).outputs[0]; w_=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':.8,'Detail':2.}).outputs[0]      # a stoneware glaze: small brown flecks, a faint cloudiness, a hand-thrown surface
k.l(k.ramp(k.math('ADD',n_,k.math('MULTIPLY',w_,.06)),[(.0,(.90,.82,.66)),(.695,(.84,.75,.58)),(.725,(.34,.20,.09)),(1.,(.30,.17,.08))]),k.b.inputs['Base Color']); k.bump(w_,.10,.12)
FPS_=24; END=22.; e=lambda x,a,b: smooth(x,a,b); S.cycles.transparent_max_bounces=24; S.cycles.max_bounces=9
def tea_(name,dense):
    "tea: you see a little through it, its edge glows, one sharp shine; no bent light, so no noise"
    m=mat(name,(.62,.19,.015),.06,coat=1.,coat_r=.02); t=m.node_tree; k=N(m); o=next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL'); tr=k.n('ShaderNodeBsdfTransparent',{0:(1.,.50,.12,1)}); lw=k.n('ShaderNodeLayerWeight',{0:.5}); a=k.math('ADD',k.math('MULTIPLY',lw.outputs['Facing'],1-dense),dense)
    k.b.inputs['Emission Color'].default_value=(1.,.34,.03,1); k.b.inputs['Emission Strength'].default_value=.10; mx=k.n('ShaderNodeMixShader',{0:a}); k.l(tr.outputs[0],mx.inputs[1]); k.l(k.b.outputs[0],mx.inputs[2]); lp=k.n('ShaderNodeLightPath'); t2=k.n('ShaderNodeBsdfTransparent',{0:(1.,.62,.30,1)}); m2=k.n('ShaderNodeMixShader',{0:lp.outputs['Is Shadow Ray']}); k.l(mx.outputs[0],m2.inputs[1]); k.l(t2.outputs[0],m2.inputs[2]); k.l(m2.outputs[0],o.inputs[0]); return m
def clear_tea(name,density,glow):
    "real clear tea: light bends through it and turns amber with depth, so thin edges are pale and thick middles deep"
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; k=N(m); o=next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL'); b=k.b; b.inputs['Base Color'].default_value=(1,1,1,1); b.inputs['Roughness'].default_value=0.; b.inputs['IOR'].default_value=1.33; b.inputs['Transmission Weight'].default_value=1.
    b.inputs['Emission Color'].default_value=(1.,.36,.03,1); b.inputs['Emission Strength'].default_value=glow
    lp=k.n('ShaderNodeLightPath'); tr=k.n('ShaderNodeBsdfTransparent',{0:(1.,.80,.45,1)}); mx=k.n('ShaderNodeMixShader',{0:lp.outputs['Is Shadow Ray']}); k.l(b.outputs[0],mx.inputs[1]); k.l(tr.outputs[0],mx.inputs[2]); k.l(mx.outputs[0],o.inputs[0]); va=k.n('ShaderNodeVolumeAbsorption',{0:(1.,.70,.10,1),1:density}); k.l(va.outputs[0],o.inputs[1]); return m
TEA=clear_tea('tea',2.6,.10); PUD=clear_tea('puddle',4.,.05); POOL=tea_('pool',.86)
# ---------- the pot, drawn round its lip: the lower edge of the spout's mouth is the origin ----------
POT=empty('pot'); LIP=np.array([-11.3,9.3])
def bez(p,t): p=np.array(p,float); t=np.asarray(t)[...,None]; return (1-t)**3*p[0]+3*t*(1-t)**2*p[1]+3*t*t*(1-t)*p[2]+t**3*p[3]
B=[(-3.6,3.2),(-8.6,3.4),(-8.2,7.4),(-11.6,9.9)]; NS=64; T_=np.linspace(0,1,NS); C=bez(B,T_); D_=np.gradient(C,axis=0); D_/=np.linalg.norm(D_,axis=1,keepdims=True); NRM=np.c_[D_[:,1],-D_[:,0]]; NRM*=np.where((NRM[:,1:]>0),-1,1)      # NRM points to the underside
RO=1.95-1.15*T_**.62; RO+=.10*np.exp(-((T_-1)/.035)**2); RI=RO-.20; RI[-1]=RO[-1]-.10
LIP=C[-1]+NRM[-1]*RO[-1]
def P3(xz,y=0.): return (xz[0]-LIP[0],y,xz[1]-LIP[1])
def spout():
    SEG=64; an=np.linspace(0,2*math.pi,SEG,endpoint=False); v=[];f=[]; rings_=[(C[i],NRM[i],RO[i]) for i in range(NS)]+[(C[-1]+D_[-1]*.05,NRM[-1],(RO[-1]+RI[-1])/2)]+[(C[i],NRM[i],RI[i]) for i in range(NS-1,8,-1)]
    for c,n,r in rings_:
        for a in an: q=c+n*r*math.cos(a); v.append(P3(q,r*math.sin(a)))
    for i in range(len(rings_)-1):
        for j in range(SEG): f.append((i*SEG+j,i*SEG+(j+1)%SEG,(i+1)*SEG+(j+1)%SEG,(i+1)*SEG+j))
    o=mesh('spout',v,f,[CREAM],sharp=60); o.parent=POT
spout()
def turned(name,prof,m): o=lathe(name,prof,m=m,seg=160,sharp=40); o.parent=POT; o.location=(-LIP[0],0,-LIP[1]); return o
R_=lambda z: 6.1*math.sqrt(max(0,1-((z-5.2)/5.6)**2))**.86
turned('body',[(0,0),(3.5,0),(3.7,.2),(3.55,.55)]+[(R_(z),z) for z in np.linspace(.75,9.75,44)]+[(2.9,10.0),(2.6,10.0),(2.6,9.5),(0,9.5)],CREAM)
turned('band',[(R_(z)+.025,z) for z in np.linspace(2.6,3.5,8)]+[(R_(z)-.1,z) for z in np.linspace(3.5,2.6,8)],FOREST)
turned('lid',[(0,9.9),(3.0,9.9),(3.1,10.1),(2.9,10.45),(1.9,10.95),(.8,11.2),(0,11.2)],FOREST); turned('knob',[(0,11.1),(.45,11.1),(.5,11.5)]+[(.95*math.cos(a),12.2+.85*math.sin(a)) for a in np.linspace(-.9,math.pi/2,16)],MARI)
hb=bez([(4.9,8.0),(11.4,9.9),(11.4,2.0),(5.1,3.0)],np.linspace(0,1,60)); o=tube('handle',[P3(q) for q in hb],.62,CREAM,seg=32); o.parent=POT
# ---------- the cup ----------
CUP=empty('cup'); CX=-4.3; CUP.location=(CX,0,0); cw=lambda z: 2.0+1.75*(z/4.9)**.55
o=lathe('cupw',[(0,.0),(1.9,0),(2.0,.25)]+[(cw(z),z) for z in np.linspace(.4,4.9,26)]+[(cw(4.9)-.09,4.98)]+[(cw(z)-.2,z) for z in np.linspace(4.9,.7,26)]+[(0,.6)],m=FOREST,seg=160,sharp=50); o.parent=CUP
hb=bez([(-3.3,3.9),(-6.3,4.4),(-6.0,.9),(-2.75,1.3)],np.linspace(0,1,40)); o=tube('cuph',[(x,0,z) for x,z in hb],.34,FOREST,seg=24); o.parent=CUP
FILL=lathe('fill',[(0,-.1),(1,-.1),(1,0),(0,0)],m=POOL,seg=128); FILL.parent=CUP
# ---------- the spill ----------
q_=np.random.default_rng(5); PA=np.linspace(0,2*math.pi,96,endpoint=False); PW=1+.10*np.sin(2*PA+.6)+.07*np.sin(3*PA+2)+.04*np.sin(5*PA)
PROF=[(.001,-.02),(1.,-.02),(1.,.02),(.985,.08),(.93,.13),(.82,.16),(.55,.17),(.001,.17)]; SPILL=mesh('spill',[(r*math.cos(a)*w*1.25,r*math.sin(a)*w,z) for r,z in PROF for a,w in zip(PA,PW)],[(i*96+j,i*96+(j+1)%96,(i+1)*96+(j+1)%96,(i+1)*96+j) for i in range(len(PROF)-1) for j in range(96)],[PUD],sharp=180)
# ---------- the tea in the air ----------
LZ=11.6; NP,SD=150,28; UNDER=[C[i]+NRM[i]*RO[i]-LIP for i in range(NS-1,-1,-1)]; INSIDE=lambda r: [C[i]+NRM[i]*max(0,RI[i]-r)-LIP for i in range(NS-20,NS)]
BU,BW=28,18; BV=np.array([(0,0,-1.)]+[(math.sin(a)*math.cos(b),math.sin(a)*math.sin(b),-math.cos(a)) for a in np.linspace(0,math.pi,BW)[1:-1] for b in np.linspace(0,2*math.pi,BU,endpoint=False)]+[(0,0,1.)]); nr=BW-2      # the drop, a unit ball that is hung at the front of the tea
BF=[(0,1+(j+1)%BU,1+j) for j in range(BU)]+[(1+i*BU+j,1+i*BU+(j+1)%BU,1+(i+1)*BU+(j+1)%BU,1+(i+1)*BU+j) for i in range(nr-1) for j in range(BU)]+[(len(BV)-1,1+(nr-1)*BU+j,1+(nr-1)*BU+(j+1)%BU) for j in range(BU)]
class Flow:
    def __init__(s): s.o=mesh('flow',[(0,0,0)]*(NP*SD+len(BV)),[(i*SD+j,i*SD+(j+1)%SD,(i+1)*SD+(j+1)%SD,(i+1)*SD+j) for i in range(NP-1) for j in range(SD)]+[tuple(range(SD)),tuple(reversed(range((NP-1)*SD,NP*SD)))]+[tuple(NP*SD+i for i in f) for f in BF],[TEA],sharp=180); m=s.o.modifiers.new('one','REMESH'); m.mode='VOXEL'; m.voxel_size=.022; m.use_smooth_shade=True; m=s.o.modifiers.new('soft','SMOOTH'); m.factor=.5; m.iterations=34
    def set(s,t,tilt,q,reach,back,thick,start=0.,drop=0.):
        "q: 0 the tea clings and runs back, 1 it jumps clear; reach: how far past the lip the front is (cm); start: where its tail is"
        a=math.radians(tilt); R=lambda p: np.array([p[0]*math.cos(a)-p[1]*math.sin(a),p[0]*math.sin(a)+p[1]*math.cos(a)])
        r0=.15*thick; ins=[R(p) for p in INSIDE(r0*1.25)]
        # clinging: round the lip, back along the underside, then straight down
        un=[R(UNDER[i]+NRM[NS-1-i]*r0*.7) for i in range(NS)]; L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(un,axis=0),axis=1))]; k=[u for u,l in zip(un,L) if l<back]; end=np.array(k[-1]); dr=end-np.array(k[-2]); dr/=np.linalg.norm(dr)
        lipo=R(D_[-1]*r0*1.1+NRM[-1]*0.); w=np.linspace(0,1,26)[1:]; fall=[end+np.array([dr[0]*.55*(1-math.exp(-3*u)),dr[1]*.35*(1-math.exp(-3*u))*(1-u)-(end[1]+LZ)*u**1.35]) for u in w]; A=ins+[lipo]+k+fall
        dirn=R(D_[-1]); land=lambda v: (lambda b: abs(ins[-1][0]+dirn[0]*v*(b+math.sqrt(b*b+196*(LZ-2.2)))/98.))(dirn[1]*v); a_,b_=1.,60.      # it leaves the lip the way the spout points, just fast enough to fall in the middle of the cup
        for _ in range(30): v=(a_+b_)/2; a_,b_=(v,b_) if land(v)<-CX else (a_,v)
        tt=np.linspace(0,(dirn[1]*v+math.sqrt((dirn[1]*v)**2+196*(LZ-1.6)))/98.,70)[1:]; F=ins+[np.array(ins[-1])+np.array([dirn[0]*v*u,dirn[1]*v*u-49.*u*u]) for u in tt]
        def res(p): p=np.array(p); l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; g=np.linspace(0,l[-1],NP); return np.c_[np.interp(g,l,p[:,0]),np.interp(g,l,p[:,1])],l[-1]
        (PA_,la),(PF,lf)=res(A),res(F); P=PA_*(1-q)+PF*q; l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; inl=np.linalg.norm(np.diff(ins,axis=0),axis=1).sum(); hi=min(reach+inl,l[-1]); lo=min(start,hi-.02); g=np.linspace(lo,hi,NP); P=np.c_[np.interp(g,l,P[:,0]),np.interp(g,l,P[:,1])]; w=min(NP//4,max(1,int(.45/(hi-lo+1e-6)*NP)))|1; pad=np.pad(P,((w,w),(0,0)),'reflect',reflect_type='odd'); P=np.stack([np.convolve(pad[:,i],np.ones(w)/w,'same')[w:-w] for i in(0,1)],1)      # the bend round the lip is a soft one
        bump=np.exp(-((g-inl-.35)/.30)**2)*(1-q); fr=np.clip((g-inl)/(l[-1]-inl),0,1)
        rad=r0*(1.15-.35*fr)*(1+(1-q)*(.05*np.sin(2.1*g-13*t)+.03*np.sin(3.3*g-19*t+1)))*(1+.45*bump); rad*=np.sqrt(1-(1-np.clip((hi-g)/.36,0,1))**2)*np.sqrt(np.clip((g-lo)/(1.4 if lo>inl else .12),0,1))+1e-3
        fb=np.exp(-((g-hi+.34)/.30)**2)*(hi<l[-1]-.05)*.35; rad*=1+fb
        d=np.gradient(P,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9; n=np.c_[-d[:,1],d[:,0]]; 
        an=np.linspace(0,2*math.pi,SD,endpoint=False); wide=1+.35*(1-q)*np.clip((g-inl)/1.,0,1)*(g<inl+back)
        X=P[:,None]+n[:,None]*(rad[:,None,None]*np.cos(an)[None,:,None]); Y=(rad*wide)[:,None]*np.sin(an)[None]; V=np.stack([X[...,0],Y,X[...,1]+LZ],-1).reshape(-1,3); c=P[-3]; dv=max(drop,.004)
        B_=BV*dv*(1,1,1.12); B_[:,:2]*=(1-.18*BV[:,2:]); sag=dv*(.5-.45*min(1,max(0,hi-inl-.3)/.7)); B_=B_+(c[0],0,c[1]+LZ-sag); s.o.data.vertices.foreach_set('co',np.vstack([V,B_]).astype('f').ravel()); s.o.data.update(); return P[-1],l[-1]
FL=Flow(); FL2=Flow()      # the stream that clings, and the one that leaps clear
def haze():
    "beyond the table the camera sees the table's own colour, not a grey sky; the light in the room stays the same"
    w=S.world.node_tree; out=next(n for n in w.nodes if n.type=='OUTPUT_WORLD'); old=out.inputs[0].links[0].from_socket; b=w.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value=(.335,.47,.335,1); b.inputs[1].default_value=1.; lp=w.nodes.new('ShaderNodeLightPath'); mx=w.nodes.new('ShaderNodeMixShader'); w.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]); warm=w.nodes.new('ShaderNodeBackground'); warm.inputs[0].default_value=(.95,.86,.66,1); m0=w.nodes.new('ShaderNodeMixShader'); w.links.new(lp.outputs['Is Transmission Ray'],m0.inputs[0]); w.links.new(old,m0.inputs[1]); w.links.new(warm.outputs[0],m0.inputs[2]); w.links.new(m0.outputs[0],mx.inputs[1]);      # what shows through the tea is warm light
    w.links.new(b.outputs[0],mx.inputs[2]); w.links.new(mx.outputs[0],out.inputs[0])
def steam(name,at,w,h):
    "a faint curl of steam: one upright sheet, soft on every side, its pattern climbs"
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; k=N(m); o=next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL'); mp=k.n('ShaderNodeMapping'); k.l(k.n('ShaderNodeTexCoord').outputs['Generated'],mp.inputs[0]); mp.inputs['Scale'].default_value=(1.5,1.,.75)
    n1=k.n('ShaderNodeTexNoise',{'Vector':mp.outputs[0],'Scale':2.6,'Detail':2.,'Distortion':1.1}).outputs[0]; g=k.n('ShaderNodeSeparateXYZ',{0:k.n('ShaderNodeTexCoord').outputs['Generated']}); hump=lambda x: k.math('MULTIPLY',k.math('MULTIPLY',x,k.math('SUBTRACT',1.,x)),4.)
    x_,z_=hump(g.outputs[0]),g.outputs[2]; body=k.math('MULTIPLY',k.math('MULTIPLY',x_,x_),k.math('MULTIPLY',k.math('MULTIPLY',k.math('SUBTRACT',1.,z_),k.math('MINIMUM',k.math('MULTIPLY',z_,6.),1.)),.42)); mr=k.n('ShaderNodeMapRange',{0:n1,1:.44,2:.68}); mr.interpolation_type='SMOOTHSTEP'
    mx=k.n('ShaderNodeMixShader',{0:k.math('MULTIPLY',mr.outputs[0],body)}); k.l(k.n('ShaderNodeBsdfTransparent').outputs[0],mx.inputs[1]); k.l(k.n('ShaderNodeEmission',{0:(.95,.97,.92,1),1:.9}).outputs[0],mx.inputs[2]); k.l(mx.outputs[0],o.inputs[0])
    ob=mesh(name,[(-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h)],[(0,1,2,3)],[m]); ob.location=at; ob.visible_shadow=False; ob.visible_glossy=False; ob.visible_diffuse=False; return ob,mp
ST1=steam('steam_lip',(-.1,.3,LZ+.75),1.5,1.5); ST2=steam('steam_cup',(CX,1.6,4.9),5.,6.5)
CUTS=[0,3.3,9.6,16.4,END]
SLOW,FAST,BACK=31.,47.,6.2
def state(t):
    n=max(i for i in range(4) if t>=CUTS[i]); vis=lambda o,k:[setattr(x,'hide_render',not k) for x in[o]+list(o.children_recursive)]
    vis(CUP,n!=1); tilt=SLOW; q=0.; reach=99.; thick=1.35; start=0.; sp=0.; fill=0.; on=True; dz=0.
    if n==0: tilt=SLOW+1.5*math.sin(t*1.1); sp=1.2+1.6*e(t,-.8,3.6)
    if n==1: tilt=SLOW-1+2*e(t,3.3,9.6); reach=-.62+.80*e(t,3.3,4.5)+.35*e(t,6.4,7.0)+2.6*max(0,t-6.6)**1.5; sp=0.; thick=1.0+.35*e(t,6.6,7.8); dz=(.05+.27*e(t,4.1,5.6)-.05*e(t,6.8,7.8))*(1+.03*math.sin(6*t))
    if n==2:
        tilt=SLOW+(FAST-SLOW)*e(t,11.7,13.0); thick=1.35+1.5*e(t,11.8,13.1); sp=2.9; fill=e(t,13.1,16.6)*.62; LET=12.65; start=0. if t<LET else 1.6+16*(t-LET)+55*(t-LET)**2; on=start<15.5
    if n==3:
        q=1.; tilt=FAST-(FAST-4.)*e(t,18.0,19.1); thick=2.85; start=0. if t<18.1 else 34*(t-18.1)**1.5; sp=2.9; fill=.62+.23*e(t,16.3,18.4); on=start<16
    POT.rotation_euler=(0,-math.radians(tilt),0); POT.location=(0,0,LZ+2.2*(e(t,18.2,19.4) if n==3 else 0)); FL.set(t,tilt,q,reach,BACK,thick,start,dz); FL.o.hide_render=not on; FL2.o.hide_render=True
    ST1[0].hide_render=n!=1; ST2[0].hide_render=not(n==3 or n==2 and t>13.6); ST1[1].inputs['Location'].default_value=(0,0,-.16*t); ST2[1].inputs['Location'].default_value=(0,t*.03,-.13*t)
    if n==2 and t>LET: FL2.set(t,tilt,1.,-.2+24*(t-LET)+40*(t-LET)**2,BACK,thick); FL2.o.hide_render=False
    SPILL.location=(5.4,0,0); SPILL.scale=(max(.01,sp),max(.01,sp),1); SPILL.hide_render=sp<.05
    z=.7+4.0*fill; FILL.scale=(cw(z)-.21,)*2+(1,); FILL.location=(0,0,z); FILL.hide_render=n==1 or fill<.02
    return n
# camera: position, aim, lens, focus, softness, roll (it looks from +y, so the pot is at the left and the cup at the right)
CK={0:[(0,(-1.,52,20.),(3.5,0,13.0),45,(2.,1.,11.),.5,1),(3.3,(-2.,49,18.),(2.9,0,12.7),46,(1.,1.,11.),.5,0)],      # the whole pot from the first frame, so nobody takes the spout for a pipe
 1:[(3.3,(-6.0,15.,10.4),(.7,0,12.0),72,(0,.4,11.4),.22,-3),(6.4,(-4.5,14.,9.6),(.7,0,11.95),70,(0,.4,11.2),.22,-1),(9.6,(-3.,21.,9.6),(2.0,0,11.2),52,(1.,.5,11.),.3,0)],
 2:[(9.6,(-3.,50.,18.),(1.7,0,14.2),40,(0,1.,10.),.5,-1),(12.4,(-4.,49.,17.),(1.5,0,14.3),40,(0,1.,10.),.5,0),(16.4,(-5.,48.,17.),(1.4,0,14.3),40,(-2,1.,8.),.5,1)],      # far enough back that the pot stays below the words
 3:[(16.4,(-5.,48.,17.),(1.4,0,14.3),40,(-2,1.,8.),.5,1),(END,(-4.,46.,17.),(1.2,0,14.0),41,(-2,1.,7.),.5,0)]}
KS={n:[spline([k[0] for k in K],[np.ravel(k[i]) for k in K]) for i in range(1,7)] for n,K in CK.items()}
def camera_(t,n): p,g,l,f,a,r=[k(t) for k in KS[n]]; view(p,g,float(l[0]),f,float(a[0]),float(r[0]))
MOV=[POT,SPILL,FILL,CAM]
def frame(f,pct,spp,path_):
    for o in MOV+[cd]: o.animation_data_clear()
    S.frame_set(f); T=f/FPS_; n=max(i for i in range(4) if T>=CUTS[i]-1e-6)
    for d in(-1,1):
        g=f+d*.25; t=max(CUTS[n],min(CUTS[n+1]-1e-3,T+d*.25/FPS_)); state(t); camera_(t,n)
        for o in MOV: key(o,g,'location'); key(o,g,'rotation_quaternion' if o.rotation_mode=='QUATERNION' else 'rotation_euler')
        cd.dof.keyframe_insert('focus_distance',frame=g); cd.dof.keyframe_insert('aperture_fstop',frame=g); cd.keyframe_insert('lens',frame=g)
    S.frame_set(f); state(max(CUTS[n],T)); S.render.resolution_percentage=pct; S.cycles.samples=spp; S.render.filepath=path_; q=time.time(); bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-q,1),flush=True)
if __name__=='__main__':
    light(); bg.inputs[0].default_value=(.86,.92,.90,1); haze(); bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'; S.render.use_motion_blur=True; S.render.motion_blur_shutter=.3
    a=sys.argv[1:]; base=os.environ.get('BL_OUT','/tmp/w')
    if a[0]=='still': fr=[round(float(x)*FPS_) for x in a[1].split(',')]; pct,spp,o=int(a[2]),int(a[3]),f'{base}/still'
    else: p,m=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); fr=range(int(a[1])+p,int(a[2]),m); pct,spp,o=int(os.environ.get('BL_PCT','100')),int(a[3]),f'{base}/fr_teapot'
    os.makedirs(o,exist_ok=True)
    for f in fr:
        path_=f'{o}/f{f:04d}.png'
        if not os.path.exists(path_): frame(f,pct,spp,path_)
