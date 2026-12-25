"""Do you need 200 megapixels?  A phone turns round, then its sensor as a tray of little cups that catch drops of light.
python megapixels.py still <t,..> <pct> <spp>   |   python megapixels.py anim <first> <end> <spp> [part parts]"""
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import refurb as rf; from refurb import *
pb=rf.pb; pb.UI=os.path.join(HERE,'gear','mp')
SH=dict(hook=(0,4.65),tray=(4.65,9.8),join=(9.8,15.55),day=(15.55,20.85),send=(23.0,26.5),shop=(100.,107.1)); END=26.5
T=dict(open=1.9,turn=(2.55,3.45),rain=(5.1,9.1),sink=(10.55,11.35),roll=(10.8,12.2),glow=(13.4,14.0),pour=(15.9,18.7),crop=(18.7,19.4),back=(23.9,24.8),cards=(101.6,102.4),pinch=(103.0,104.8))
def back_():
    M=pb.M; m=tmat('bk','back',.38,.5); b=slab('bk',W_-.10,L_-.10,.10,1.12,M['cream'],m,.04); b.rotation_euler=(0,math.pi,0); b.location=(0,0,.06); c=camera_mod('alu'); c.rotation_euler=(0,math.pi,0); c.location=(1.7,5.35,-.02); c.scale=(1.12,)*3; [setattr(o,'hide_render',True) for o in c.children if o.name.startswith('fx')]; return b,c
def twoface(pic='photo',em=.5):
    "standing phone, turns about the vertical; +y side is the glass, so rz 180 shows the screen"
    H=empty('H'); R=closed(pic,em); R.parent=H
    for o in back_(): o.parent=R
    R.rotation_euler=(math.radians(-90),0,0); R.location=(0,-H_/2,L_/2); R.rotation_euler=(math.radians(90),0,math.pi); R.location=(0,H_/2*-1,L_/2); return H
def foot(x,y,w=4.4): b=rbox('foot',w,1.9,.5,.2,pb.M['wood'],.1); b.location=(x,y,0); return b
def s_hook():
    scene(); light(k=1.1); H=twoface(); foot(0,0); pb.area('sweep',(0,-14,15),(0,0,10),2.2,900,(1.,.95,.86)); W=bpy.data.objects['sweep']
    def f(t):
        q=e(t,*T['turn']); o=(1-min(1,t/T['open']))**3; H.location=(0,0,.42+.5*math.sin(math.pi*q)); H.rotation_euler=(0,0,math.radians(-16+4*t-52*o)+math.pi*q)
        W.location=(-15+30*e(t,.5,2.3),-14,15)      # a small light runs across the lenses while the number is said
        shoot((-3+1.8*e(t,*SH['hook']),-35,13.5),(0,0,7.6),54,(0,-1,8),.45,-3); return [cam_(),H,W],[]
    return f
# ---- the sensor as a tray of cups: 8 x 8 little ones, or 2 x 2 big ones
N_,CP,CH=8,1.5,.95; XY=lambda i,j:((i-3.5)*CP,(j-3.5)*CP)
def trayset(big=False):
    H=flat(); H.location=(5.5,17.5,0); H.rotation_euler=(0,0,.55)
    M=pb.M; w=N_*CP; fl=slab('fl',w+1.0,w+1.0,.5,.5,M['ink'],None,.08); g=grain(pb.mat('gold2',(.95,.60,.22),.42,.85),30,.1,.003)
    out=[]; inn=[]
    for k in range(N_+1):
        for ax in(0,1):
            o=rbox('w',(w+.16 if k%8==0 else w-.02) if ax==0 else (.16 if k%4==0 else .09),(.16 if k%4==0 else .09) if ax==0 else (w+.16 if k%8==0 else w-.02),CH if k%4==0 else CH-.08,.02,g if k%4==0 else M['cream'],.02); p=(k-4)*CP; o.location=(0,p,.5) if ax==0 else (p,0,.5); (out if k%4==0 else inn).append(o)
    fl2=slab('fl2',w,w,.03,.05,pb.mat('well',(.02,.07,.085),.35,coat=.6),None,0); fl2.location=(0,0,.5); return inn
def drops(n):
    m=pb.mat('drop',(1.,.52,.10),.16,sss=.3,coat=1.,coat_r=.03,ecol=(1.,.42,.05),emit=.55); o=[]
    base=None
    for i in range(n):
        import bmesh
        if base is None: bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=40,v_segments=24,radius=.46); base=bpy.data.meshes.new('dr'); bm.to_mesh(base); bm.free(); base.materials.append(m); base.polygons.foreach_set('use_smooth',[True]*len(base.polygons))
        q=link(bpy.data.objects.new('dr',base)); o.append(q)
    return o
rng=np.random.default_rng(12); DIM=[(i,j) for g0 in((0,0),(4,0),(0,4),(4,4)) for i,j in [(g0[0]+a,g0[1]+b) for a,b in rng.permutation([(a,b) for a in range(4) for b in range(4)])[:7]]]
ORD=rng.permutation(len(DIM)); FL=.5+.03+.46
def home_(i,j): x,y=XY(i,j); return np.array((x,y,FL))
PK=[(0,0,0)]+[(1.02*math.cos(a),1.02*math.sin(a),0) for a in np.radians(np.arange(0,360,60)+15)]
def tcam(t,a,b,sh): shoot(tuple(np.array(a)+(np.array(b)-np.array(a))*e(t,*SH[sh])),(0,.2,.6),58,(0,-1,.9),.40,-5)
def s_tray():
    scene(); light(k=.95); trayset(); D=drops(len(DIM)); a,b=T['rain']; at=[a+(b-a)*k/len(DIM) for k in ORD]
    def f(t):
        for o,(i,j),u in zip(D,DIM,at): h=home_(i,j); o.location=(h[0],h[1],h[2]+drop(t,u,15,.5,.42))
        tcam(t,(-6,-25,23),(-3.5,-24.5,24),'tray'); return [cam_()]+D,[]
    return f
def s_join():
    scene(); light(k=.95); inn=trayset(); D=drops(len(DIM)); a,b=T['roll']; G=principled(bpy.data.materials['drop']).inputs['Emission Strength']
    def f(t):
        q=e(t,*T['sink'])
        for o in inn: o.location.z=.5-1.0*q
        for k,(o,(i,j)) in enumerate(zip(D,DIM)):
            h=home_(i,j); g=np.array(((i//4-.5)*4*CP,(j//4-.5)*4*CP,FL)); u=e(t,a+.05*(k%7),b+.05*(k%7)); p=h+(g+np.array(PK[k%7])-h)*u; o.location=p; o.rotation_euler=(-(p-h)[1]/.46,(p-h)[0]/.46,0)
        G.default_value=.55+.75*e(t,*T['glow']); tcam(t,(-3.5,-24.5,24),(-1,-22.5,23.5),'join'); return [cam_()]+inn+D,[G]
    return f
def s_day():
    scene(); light(k=1.15,p=4.2); trayset(); C=[(i,j) for i in range(8) for j in range(8)]; D=drops(64); a,b=T['pour']; od=np.random.default_rng(3).permutation(64); at=[a+(b-a)*k/64 for k in od]
    def f(t):
        for o,(i,j),u in zip(D,C,at): h=home_(i,j); o.location=(h[0],h[1],h[2]+drop(t,u,15,.5,.42))
        c=e(t,*T['crop']); shoot((3.5-2.5*e(t,*SH['day'])+1.5*c,-24+9*c,23.5-9*c),(1.6*c,.2-2.6*c,.6),58,(1.6*c,-1+1.2*c,.9),.40,-5); return [cam_()]+D,[]
    return f
def flat():
    "phone face down, its back up"
    H=empty('H'); R=closed('photo',.2); R.parent=H
    for o in back_(): o.parent=R
    R.rotation_euler=(0,math.pi,0); R.location=(0,0,H_+.06); return H
def zoomer(n):
    "a phone whose picture can be zoomed; returns phone and the zoom socket (1 = whole picture)"
    M=pb.M; R=shell(); m=pb.mat('zm'+n,(0,0,0),.10,coat=1.,coat_r=.02); k=N(m); uv=k.n('ShaderNodeTexCoord').outputs['UV']; z=k.n('ShaderNodeValue'); z.outputs[0].default_value=1.; Z=z.outputs[0]; sp=k.n('ShaderNodeSeparateXYZ',{0:uv}); c=(.47,.545)
    ax=[k.math('ADD',k.math('MULTIPLY',k.math('SUBTRACT',sp.outputs[i],c[i]),Z),c[i]) for i in(0,1)]; q=imgnode(k,'snap',k.n('ShaderNodeCombineXYZ',{0:ax[0],1:ax[1]}).outputs[0]); k.l(q,k.b.inputs['Base Color']); k.l(q,k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value=.45
    G=empty('front'); G.parent=R; G.location=(0,0,H_-.02); a=slab('gl',W_-.06,L_-.06,.10,1.12,M['glass'],None,.035); a.parent=G; s_=slab('pic',W_-.42,L_-.42,.004,.96,m,m,0); s_.location=(0,0,.10); s_.parent=G; i=slab('isl',1.7,.46,.004,.229,M['ink'],None,0); i.location=(0,L_/2-.78,.105); i.parent=G; return R,Z
def s_shop():
    "the same picture on two phones, both zoomed in together"
    scene(); light(k=1.1); P=[]
    for i,(n,x) in enumerate((('a',-4.1),('b',4.1))):
        R,Z=zoomer(n); H=empty('t'); R.parent=H; R.location=(0,0,L_/2); R.rotation_euler=(math.radians(90),0,0); H.location=(x,0,0); H.rotation_euler=(math.radians(-14),0,math.radians(-3+i*6)); st=rbox('st',3.6,2.2,3.2,.3,M_()['wood'],.12); st.location=(x,2.6,0); c=card(('t_12mp','t_200mp')[i],5.0,2.5); c.location=(x,-4.6,0); c.rotation_euler=(0,0,(-.03,.04)[i]); P.append((c,Z))
    def f(t):
        q=e(t,*T['pinch']); z=math.exp(-1.25*q)
        for i,(c,Z) in enumerate(P): Z.default_value=z; c.location=rf.slide(t,T['cards'][i],(-4.1,4.1)[i],-4.6,(-1,1)[i])
        shoot((-3+2.6*e(t,*SH['shop']),-47.5,21),(0,-.6,5.8),60,(0,-1,8),.42,-2); return [cam_()]+[c for c,_ in P],[Z for _,Z in P]
    return f
def M_(): return pb.M
def s_send():
    scene(); light(k=1.1); H=twoface(); foot(0,0)
    def f(t):
        q=e(t,*T['back']); H.location=(0,0,.42+.5*math.sin(math.pi*q)); H.rotation_euler=(0,0,math.radians(6-3*(t-SH['send'][0]))+math.pi*q)
        shoot((2.5-1.8*e(t,*SH['send']),-36,14),(0,0,7.6),56,(0,-1,8),.45,3); return [cam_(),H],[]
    return f
pb.UP.update(hook=.12,tray=.09,join=.09,day=.09,send=.115,shop=.09)
pb.SH=SH; pb.T=T; rf.SH=SH; rf.T=T
for n_ in SH: setattr(pb,'s_'+n_,globals()['s_'+n_])
if __name__=='__main__':
    pb.clock_from(os.path.splitext(os.path.abspath(__file__))[0]+'.clock.json'); a=sys.argv[1:]; base=os.environ.get('BL_OUT','/tmp/w4')
    if a[0]=='still': shutil.rmtree(f'{base}/still',ignore_errors=True); run([round(float(x)*FPS) for x in a[1].split(',')],f'{base}/still',int(a[2]),int(a[3]))
    else: p,n=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); run(range(int(a[1])+p,int(a[2]),n),f'{base}/fr_megapixels',int(os.environ.get('BL_PCT','100')),int(a[3]))
