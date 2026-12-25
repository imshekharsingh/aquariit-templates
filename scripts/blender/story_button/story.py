# the film: light, camera and what happens when. All times in seconds.
from scipy.interpolate import PchipInterpolator
def spring(t,a,d,over=.06):   # 0 -> 1 in d seconds, goes a little past, settles once
    if t<=a: return 0.
    u=(t-a)/d
    if u<1: return (1+over)*(1-(1-u)**3) if over==0 else 1+over*math.sin(math.pi*min(1,max(0,(u-.72)/.28))) if u>.72 else ss(u,-.12,.72)*(1)-0*over
    return 1.
def track(K):
    t=[k[0] for k in K]; f=PchipInterpolator(t,np.array([np.hstack([np.ravel(v) for v in k[1:]]) for k in K],float)); return lambda x:f(min(max(x,t[0]),t[-1]))
# ------------------------------------------------------------------ years: the coat's life, 8.3 .. 16.0; played backwards for the jump back
YA,YB=8.3,16.0
SN0,SN1,ME0,ME1=8.45,9.75,10.25,11.05          # flakes arrive / melt
FL0,FL1,FO0,FO1=10.95,11.75,12.60,13.10       # flower arrives, flower gone
WO0,WO1,PA0,PA1=13.10,14.15,14.35,15.15       # wool wears, the patch is sewn on (calmer, client 24 Dec: one change at a time)
RW0,RW1=16.35,19.05                             # the rewind
RK=PchipInterpolator([RW0,RW0+.35,RW0+1.45,RW0+2.05,RW1],[YB,15.55,13.45,11.0,YA])
def tau(t): return t if t<RW0 else (float(RK(t)) if t<RW1 else 0.)
def years(y,back):
    old=ss(y,WO0,WO1) if y>1 else 0.
    if y==99: old=1.
    for o in OLD: o.default_value=old
    for k,g in enumerate(WEAR): g.set(old)
    pa=1. if y==99 else ss(y,PA0,PA0+.18); PALPHA.default_value=pa; PATCH[0].hide_render=pa<=0; PATCH[2].set(pa); PATCH[1].set(1. if y==99 else min(1,max(0,(y-PA0-.15)/(PA1-PA0-.15))))
    # snow
    o,V,ID,CE,ta,od,dr=SNOW; on=SN0-.5<y<ME1+.05; o.hide_render=not on
    if on:
        a=SN0+ta*(SN1-SN0); u=np.clip((a-y)/.5,0,1.2); me=ME0+od*(ME1-ME0-.35); s=1-np.clip((y-me)/.35,0,1); s=s*s*(3-2*s); s=s*(u<1)*np.clip((1-u)*5,0,1)
        d=np.array(CAMY,'f')-CE; d/=np.linalg.norm(d,axis=1,keepdims=True); far=np.clip((np.hypot(CE[:,0]-.25,CE[:,1]+.12)-3.2)/2,0,1); off=d*(u*9)[:,None]; off[:,:2]+=dr*(.35*np.sin(u*4)*far)[:,None]; off[:,1]+=.9*u*far; off[:,2]-=.05*(1-s)*(y>ME0)
        q=(V-CE[ID])*s[ID][:,None]+CE[ID]+off[ID]; o.data.vertices.foreach_set('co',q.astype('f').ravel()); o.data.update()
    # flower
    on=FL0<y<FO1; show(FLOWER,on); PETAL.hide_render=not on
    if on:
        u=(y-FL0)/(FL1-FL0); k=1-ss(u,0,.86); b=.10*math.sin(math.pi*min(1,max(0,(u-.62)/.38))); d=(Vector(CAMY)-FLOC).normalized(); L=FLOC+d*(7.*k)+Vector((1.6*k,1.2*k,.10*k-b*.5)); r=Euler((FROT.x+.5*k+.05*b,FROT.y+.4*k,FROT.z+.9*k)); FLOWER.location=L; FLOWER.rotation_euler=r; PETAL.location=L; PETAL.rotation_euler=r
        for f in FALPHA: f.default_value=1-ss(y,FO0,FO1)
# ------------------------------------------------------------------ sewing
TH0_,NOTE0=TH0.copy(),NOTE.location.copy()
UN0,UN1,CU1,LI0,LI1=18.85,19.45,19.75,19.60,20.25    # the thread loosens, is drawn out, the button lifts away
TI0,TH_0=19.75,20.15                                  # tin, thimble slide in
BK0,BK1=20.95,21.45                                   # button put down again
CE0,CE1=21.45,22.05                                   # middle stitches run in
N0,N1,N2,N3=22.00,22.60,23.05,23.32                   # needle comes up / swings over / goes down
TG0,TG1=23.42,24.12                                   # pulled tight and crooked
PARK=Vector((-4.0,.75,0))-Vector((.25,-.12,0))
def bez(a,b,c,n): u=np.linspace(0,1,n)[:,None]; return (1-u)**2*a+2*u*(1-u)*b+u*u*c
def redat(t):
    if t<LI0 or t>=TG1: redpose(); return
    up=ss(t,LI0,LI1); ba=ss(t,BK0,BK1); k=up*(1-ba)                  # 0 on its place, 1 parked by the tin
    zp=surf(PARK.x+.25,PARK.y-.12)+.10-Z00-.30; lift=1.5*math.sin(math.pi*up)*(up<1)+1.3*math.sin(math.pi*ba)*(ba<1)
    lo=1. if t>BK0 else 0.; tg=0.
    if t>TG0: u=(t-TG0)/(TG1-TG0); tg=ss(u,0,.5); lo=1-tg-.55*math.sin(math.pi*min(1,max(0,(u-.42)/.58)))*(u<1)*.5
    redpose(PARK.x*k,PARK.y*k,zp*k+.16*lo*(1-k)+lift,(mix(4+7*lo,1,k)+14*math.sin(math.pi*up)-9*math.sin(math.pi*ba),mix(-5-5*lo,2,k)+6*math.sin(math.pi*up)),.9*k)
RL=lambda p:np.array(RED.matrix_basis@Vector(p))
def sewing(t):
    full=t<UN0 or t>=TG1; RT.hide_render=not full; TAIL.hide_render=not(t<UN0 or t>=TG1+.25); DYN.hide_render=True; NEED.hide_render=True; B=Bag(); W=None
    M=np.array(RED.matrix_basis)
    def put(bag):
        for c,r in zip(bag.c,bag.r): B.c.append(np.asarray(c)@M[:3,:3].T+M[:3,3]); B.r.append(r)
    if UN0<=t<CU1:
        lam=ss(t,UN0,UN1); n=len(RST); c=[(ss(t,UN0+.25+.030*k,CU1-.30+.030*k),1.) for k in range(n)]; put(threadbag(lam,c)); B.add((lambda b:(b.c,b.r))(tailbag(1-ss(t,UN0,UN1))))
    if CE0<=t<TG1:
        lam=.62*(1-ss(t,TG0,TG0+.3)); d=(CE1-CE0)/11; c=[(0.,min(1,max(0,(t-CE0-k*d)/(d*3)))) for k in range(9)]+[(0,1)]; put(threadbag(max(lam,1e-3),c,skip=(9,)))
    if t>=TG0+.1: B.add((lambda b:(b.c,b.r))(tailbag(ss(t,TG0+.1,TG1+.25)))) if t<TG1+.25 else None
    if N0<=t<TG1:
        fin=np.array([RL(p) for p in RST[9]])[::-1]; w0=fin[1].copy(); w0[2]=surf(w0[0],w0[1])+.02; hole=fin[-2]                        # from the wool to the hole
        d1=np.array((-.05,.75,.66)); d1/=np.linalg.norm(d1); d2=np.array((.34,-.42,-.84)); d2/=np.linalg.norm(d2)
        a1=ss(t,N0,N1); a2=ss(t,N1,N2); a3=ss(t,N2-.05,N3)
        tip1=w0+d1*mix(-.3,NLEN+.55,a1); m1=tip1-d1*NLEN*.5; m2=hole-d2*(NLEN*.5+.45); m3=hole+d2*(NLEN*.5+.9)
        q1=Vector(d1).to_track_quat('Z','Y'); qm=Vector((-.93,.25,.28)).to_track_quat('Z','Y'); q2=Vector(d2).to_track_quat('Z','Y')
        q=q1.slerp(qm,min(1,a2*2)) if a2<.5 else qm.slerp(q2,a2*2-1); mid=mix(m1,m2,a2)+np.array((.2,-.2,1.5))*math.sin(math.pi*a2); 
        if a3>0: mid=mix(m2,m3,a3) if a2>=1 else mid
        dv=np.array(q@Vector((0,0,1))); NEED.location=mid-dv*NLEN*.5; NEED.rotation_euler=q.to_euler(); NEED.hide_render=a3>=1 or a1<=0
        eye=mid-dv*(NLEN*.5-EYE); n=len(fin); out=np.array((1.15,-1.25,0.)); under=w0-np.array((0,0,.6))
        top=np.array((*((w0+hole)/2)[:2],w0[2]))+np.array((2.2,2.3,2.9)); loose=np.vstack([under,bez(w0,top,hole,n-2),fin[-1]])
        if a3<=0 or eye[2]>hole[2]+.05:
            sag=1.3*a2*(1-.3*a3); c=(w0+eye)/2+out*.55*a2*(1-a3*.3)+np.array((0,0,-.2+sag*.6)); cur=np.vstack([under,bez(w0,c,eye,n-1)])
            if a3>0: cur=mix(cur,np.vstack([under,bez(w0,top,hole,n-1)]),ss(a3,.0,.45))
        else: cur=loose
        if t>=TG0: k=ss(t,TG0,TG0+.42); cur=mix(loose,fin,k)
        if a1>0.18: B.add(yarn(cur,.088,22,nf=24,fr=.0085,ns=11))
    if B.c: setdyn(DYN,B); DYN.hide_render=False
# ------------------------------------------------------------------ props that come and go
CI0,CI1,CO0,CO1=4.25,5.35,7.35,8.25; NI0,NI1=24.02,24.85; GO0,GO1=26.42,27.35; ON0,ON1=27.35,28.20; TX0,TX1=29.40,29.80
CARD0,CARDR=CARD.location.copy(),CARD.rotation_euler.z

OX,OY,OR=7.40,.30,math.radians(-20)
def slide(t,a,b): u=(t-a)/(b-a); return ss(u,0,.80)+.028*math.sin(math.pi*min(1,max(0,(u-.66)/.34)))*(0<u<1)
def story(t):
    end=t>=(GO0+GO1)/2; y=tau(t)
    if t>=GO0: y=99 if t>=GO1 else mix(WO0,PA1+.05,ss(t,GO0+.05,GO1))        # it grows old again under our eyes
    years(y,RW0<=t<RW1); LINT.set(1. if t<UN0 else 0.)
    redat(t); sewing(t); show(STUB,LI0-.1<t<BK1)
    show(CARD,CI0<t<CO1); u=slide(t,CI0,CI1); v=ss(t,CO0-.10,CO1); go=v*v*(3-2*v)*.4+v*.6; CARD.location=CARD0+Vector((-7.6*(1-u)-8.*go,-.7*(1-u)-.8*go,.05*math.sin(math.pi*min(1,max(0,u))))); CARD.rotation_euler.z=CARDR+.16*(1-u)+.10*go
    k=slide(t,TI0,TI0+.95); g=ss(t,GO0-.35,GO0+.55); show(TIN,TI0<t<GO0+.55); TIN.location=TIN0+Vector((-6.*(1-k)-7*g,3.4*(1-k)+3.*g,0)); TIN.rotation_euler.z=.3+.5*(1-k)
    k=slide(t,TH_0,TH_0+.8); show(THIM,TH_0<t<GO0+.55); THIM.location=TH0+Vector((-5.*(1-k)-6*g,-1.5*(1-k)-2*g,0)); THIM.rotation_euler.z=-1.2*(1-k)
    show([NOTE]+NPIN,NI0<t<GO0+1.); g2=ss(t,GO0-.25,GO0+.95); u=slide(t,NI0,NI1); NOTE.location=NOTE0+Vector((-8.5*(1-u)-6.5*g2,-1.2*(1-u)-.8*g2,0)); NOTE.rotation_euler.z=math.radians(5)+.22*(1-u)
    for o in NPIN: o.hide_render=True
    OLDN.hide_render=t<ON0-.05
    if t>=ON0-.05: k=slide(t,ON0,ON1); oldnote(OX-.35*(1-k),OY+5.0*(1-k),OR+.30*(1-k))
# ------------------------------------------------------------------ light
def lamp(name,size):
    l=bpy.data.lights.new(name,'AREA'); l.shape='DISK'; l.size=size; o=bpy.data.objects.new(name,l); C.link(o); return o
KEY,FILL,RIM=lamp('key',3.),lamp('fill',22),lamp('rim',7); wd=bpy.data.worlds.new('w'); S.world=wd; wd.use_nodes=True; BG=wd.node_tree.nodes['Background'].inputs
def aim(o,loc,to): o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
#   t      azim elev  W      colour            fill W  colour           rim W  colour          world
HON=(145,28.5,6300,(1.,.79,.55),1500,(.96,.86,.76),1700,(1.,.74,.50),.10)          # his lamp: honey
WIN=(138,38,5600,(1.,.955,.885),2000,(1.,.96,.90),1000,(1.,.95,.88),.14)            # winter: grey, high, thin
SPR=(150,38,6900,(1.,.92,.78),1900,(.95,.95,.92),1500,(1.,.86,.66),.13)             # a clear morning
GRY=(132,33,5700,(1.,.925,.82),1650,(1.,.94,.86),1000,(1.,.92,.82),.13)            # late, grey
GOL=(168,27,7700,(1.,.685,.365),1500,(1.,.86,.68),2300,(1.,.64,.34),.10)              # that afternoon
EVE=(142,27,6000,(1.,.76,.50),1450,(.98,.86,.74),1700,(1.,.72,.46),.10)
LT=track([(0,*HON),(8.0,*HON),(9.2,*WIN),(10.6,*WIN),(11.5,*SPR),(12.6,*SPR),(13.8,*GRY),(RW0-.05,*GRY),(RW0+1.3,(GRY[0]+GOL[0])/2+8,31,7600,(1.,.80,.58),1700,(.94,.88,.80),1800,(1.,.77,.55),.12),(RW1+.2,*GOL),(26.25,*GOL),(27.5,*EVE),(DUR,*EVE)])
def light(t):
    q=LT(t); a,e=math.radians(q[0]),math.radians(q[1]); d=18.8; KEY.data.energy=q[2]*DIM(t); KEY.data.color=q[3:6]; aim(KEY,(1+d*math.cos(e)*math.cos(a),.5+d*math.cos(e)*math.sin(a),d*math.sin(e)),(1,.5,0))
    FILL.data.energy=q[6]*DIM(t); FILL.data.color=q[7:10]; aim(FILL,(6,-22,26),(0,0,0)); RIM.data.energy=q[10]*DIM(t); RIM.data.color=q[11:14]; aim(RIM,(16,26,7),(1,3,0)); BG[0].default_value=(.22,.19,.17,1); BG[1].default_value=q[14]
DIM=lambda t: 1-.30*math.exp(-((t-12.85)/.30)**2)-.38*math.exp(-((t-26.88)/.34)**2)      # two slow dips cover the changes that have no cause on screen
# ------------------------------------------------------------------ camera: one slow move
cd=bpy.data.cameras.new('c'); CAM=bpy.data.objects.new('c',cd); C.link(CAM); S.camera=CAM; cd.sensor_fit='VERTICAL'; cd.sensor_height=36; cd.lens=62; cd.dof.use_dof=True
#      t     target x,y      dist elev azim roll blur
CK=track([(0.0,.43,2.95,21.3,47.3,-8.6,8.4,.60),(3.6,.42,2.15,21.1,47.4,-8.8,8.2,.60),(5.3,-2.20,.62,31.6,58.5,-5,3.6,.60),(7.6,-2.10,.62,31.0,59,-5,3.6,.60),(9.3,2.75,1.35,34.8,54.5,-7,5,.60),(16.9,2.85,1.40,33.0,54,-8.5,5.2,.60),(18.7,1.3,1.25,30.0,53.5,-9,5.4,.58),(20.3,-1.45,.95,28.2,52.5,-9.5,5.6,.56),(22.4,-.62,.65,26.6,52,-10,5.8,.54),(23.8,-.75,.55,26.0,51.5,-10,5.8,.54),(24.95,-2.3,.55,31.2,57.5,-6,4,.56),(26.25,-2.1,.55,31.2,57.5,-6,4,.56),(27.85,4.05,1.05,39.0,57,-5,3.5,.50),(DUR,4.12,1.05,37.8,57,-6,4,.50)])
def cam(t):
    x,y,d,el,az,ro,D=CK(t); e=math.radians(el); z=math.radians(az); T=Vector((x,y,0)); CAM.location=T+Vector((d*math.cos(e)*math.sin(z),-d*math.cos(e)*math.cos(z),d*math.sin(e)))
    q=(T-CAM.location).to_track_quat('-Z','Y'); CAM.rotation_euler=(q.to_matrix()@Matrix.Rotation(math.radians(ro),3,'Z')).to_euler()
    f=Vector((0,0,Z00+.7)); f=Vector((0,SP*.8,f.z)).lerp(f,ss(t,.4,2.6)); f=f.lerp(Vector((3.2,.6,f.z)),ss(t,26.8,27.9)); cd.dof.focus_distance=(f-CAM.location).dot((T-CAM.location).normalized()); cd.dof.aperture_fstop=cd.lens/1000/D
cam(9.5); CAMY=tuple(CAM.location)
def show(o,on):
    for q in (o if isinstance(o,(list,tuple)) else [o]):
        q.hide_render=not on
        for c in q.children_recursive: c.hide_render=not on
def pose(t): cam(t); light(t); story(t)
# ------------------------------------------------------------------ the last line, set over the finished frame
TY=838
def title(path,t):
    "the opening line (who this is about, for a viewer with the sound off) and the last line, set over the finished frame"
    a=1-ss(t,3.3,3.65); o=ss(t,TX0,TX1)
    if a<=0 and o<=0 or E_('TITLE',1)==0: return
    im=Image.open(path).convert('RGB'); k=im.width/1080; m=Image.new('L',im.size,0); d=ImageDraw.Draw(m)
    f=ImageFont.truetype(FNT+'CormorantGaramond_wght.ttf',(84 if a>0 else 80)*k); f.set_variation_by_axes([600]); say=lambda x,L: [d.text((x*k,y*k),w,font=f,fill=255,anchor='mm') for y,w in L]
    if a>0:                                                                          # between the last right button and the wrong one
        o=a; say(540,((TY-46,'For years, he wore a coat'),(TY+46,'with the wrong button.')))      # still, while the coat slides slowly under it
    else: say(722,((290,'Best coat'),(376,'he ever'),(462,'owned.')))                # on the clear cloth of the lapel, off the seam, the buttons and the app's own buttons
    dark=lambda r,g,q: m.filter(ImageFilter.GaussianBlur(r*k)).point(lambda v:int(min(255,v*g)*q*o))
    if a>0: im.paste((18,10,5),(0,0),dark(60,3.4,.62))                               # a wide quiet shade: the wool behind it is patterned
    im.paste((18,10,5),(0,int(3*k)),dark(16,1.6,.55)); im.paste((250,236,210),(0,0),m.point(lambda v:int(v*o))); im.save(path)
# ------------------------------------------------------------------ render
E_=lambda k,d:type(d)(os.environ.get(k,d))
S.render.engine='CYCLES'; c=S.cycles; c.device='CPU'; c.use_adaptive_sampling=E_('AD',.0)>0; c.adaptive_threshold=E_('AD',.0) or .01; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.denoising_prefilter=E_('PF','ACCURATE'); c.max_bounces=E_('MB',4); c.diffuse_bounces=E_('DB',2); c.glossy_bounces=2; c.transmission_bounces=3; c.transparent_max_bounces=8
c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=5; c.blur_glossy=.5; c.use_light_tree=False; S.cycles_curves.shape='RIBBONS'; S.cycles_curves.subdivisions=2; S.render.use_persistent_data=False
if os.environ.get('TH'): S.render.threads_mode='FIXED'; S.render.threads=int(os.environ['TH'])
S.render.resolution_x=int(os.environ.get('BL_W') or 1080); S.render.resolution_y=int(os.environ.get('BL_H') or 1920); S.render.resolution_percentage=int(os.environ.get('BL_PCT','100')); S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=.35; S.render.image_settings.file_format='PNG'
MOVERS=[CARD,NOTE,TIN,THIM,RED,FLOWER,PETAL]; S.render.motion_blur_shutter=.3
# film time -> story time: the two long holds are a little shorter, the way back to the old coat a little slower
FILM=33.  # s on screen: 792 frames
WARP=PchipInterpolator([0,2.75,5.5,6.95,11.2,14.85,15.45,20.25,25.20,29.30,31.1,FILM],[0,2.75,5.5,7.20,11.45,15.10,16.30,21.25,26.20,28.20,30.1,DUR])
def shot(t,path,spp):
    t=float(WARP(t))
    # things that slide fast get a short, real blur (only them, and only in those frames)
    where=lambda:[(o.location.copy(),o.rotation_euler.copy()) for o in MOVERS]
    story(t-1/FPS); A=where(); story(t+1/FPS); B=where(); pose(t); mv=[(o,a,b) for o,a,b in zip(MOVERS,A,B) if not o.hide_render and .16<(a[0]-b[0]).length<4. and not(o is RED and not DYN.hide_render)]
    S.frame_set(1); S.render.use_motion_blur=bool(mv) and E_('BLUR',1)>0
    if S.render.use_motion_blur:
        for o,a,b in mv:
            for f,q in((0,a),(1,(o.location.copy(),o.rotation_euler.copy())),(2,b)): o.location,o.rotation_euler=q; o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
        S.frame_set(1)
    c.samples=spp; c.seed=int(round(t*FPS)) if E_('SEED',0) else 0; S.render.filepath=path; bpy.ops.render.render(write_still=True)
    for o,_,_ in mv: o.animation_data_clear()
    title(path,t)
if __name__=='__main__' and len(sys.argv)>2:
    a=sys.argv[1:]; os.makedirs(OUT,exist_ok=True)
    if a[0]=='stills':
        for t in a[1].split(','): t0=time.time(); shot(float(t),f'{OUT}/s_{float(t):05.2f}.png',int(a[2])); print('FRAME',t,round(time.time()-t0,1),flush=True)
    else:
        p,m=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); st=int(os.environ.get('BL_STEP','1')); o=f'{OUT}/fr_story_button'; os.makedirs(o,exist_ok=True)
        for f in range(int(a[1])+p*st,int(a[2]),m*st):
            q=time.time(); shot(f/FPS,f'{o}/f{f:04d}.png',int(a[3])); print('FR',f,round(time.time()-q,1),flush=True)
