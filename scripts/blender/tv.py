"""Is 4K worth it on your TV? One TV, one couch, one tape measure.  python3 tv.py still <t,..> <pct> [spp] | anim <a> <b> <spp> <part> <parts>"""
import sys,os,time,shutil; ARGV=sys.argv; sys.argv=[ARGV[0]]; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'techlook'))
from pad_parts import *
from soft import woven,cushion,loop
FPS=24; DUR=26.0; N_=round(DUR*FPS); e=lambda t,a,b: float(smooth_np((t-a)/(b-a))); mix=lambda a,b,k: np.array(a,float)*(1-k)+np.array(b,float)*k
def names(): return set(s.collection.objects)
FT=1.30                                   # one foot on this desk (a 55-inch TV is 4 ft wide)
TW,TH_=5.2,5.2*9/16; TZ=2.75; NXT,NYT=96,54
def picture(w=1920,h=1080):
    "what is on the TV: a warm balloon over evening hills"
    k=2; im=Image.new('RGB',(w,h)); yy=np.linspace(0,1,h)[:,None,None]; top,bot=np.array((22,60,120)),np.array((250,176,110)); im=Image.fromarray(np.broadcast_to((top*(1-yy**1.1)+bot*yy**1.1),(h,w,3)).astype(np.uint8).copy()); d=ImageDraw.Draw(im)
    d.ellipse((1330,500,1610,780),fill=(255,226,170))
    for c,base,amp,f,p in(((74,92,140),760,70,.0042,.3),((38,74,112),850,60,.0061,1.9),((14,50,74),955,40,.0088,.8)): d.polygon([(0,h)]+[(x,base+amp*math.sin(x*f+p)+amp*.4*math.sin(x*f*2.3+p)) for x in range(0,w+8,8)]+[(w,h)],fill=c)
    cx,cy,r=720,400,250; bal=Image.new('RGB',(w,h)); b=ImageDraw.Draw(bal); m=Image.new('L',(w,h)); q=ImageDraw.Draw(m); q.ellipse((cx-r,cy-r,cx+r,cy+r),fill=255); q.polygon([(cx-r*.86,cy+r*.5),(cx+r*.86,cy+r*.5),(cx+46,cy+r*1.52),(cx-46,cy+r*1.52)],fill=255)
    for i,u in enumerate((1.6,1.06,.62,.22)): b.ellipse((cx-r*u,cy-r*1.4,cx+r*u,cy+r*1.9),fill=((240,74,24),(252,236,206),(240,74,24),(252,236,206))[i])
    im.paste(bal,(0,0),m); d.line((cx-40,cy+r*1.5,cx-34,cy+r*1.74),fill=(60,36,26),width=6); d.line((cx+40,cy+r*1.5,cx+34,cy+r*1.74),fill=(60,36,26),width=6); d.rounded_rectangle((cx-44,cy+r*1.72,cx+44,cy+r*1.72+66),12,fill=(150,92,48)); return im
PIC=picture()
def srgb(a): a=np.asarray(a,float)/255; return np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4)
n0=names()
m_=nbump(mat('swd',TEAL,.42,coat=.25,coat_r=.3),60,.08,.005); th=np.linspace(0,math.pi/2,24); pf=[(-70.,0.)]+[(16+12*math.sin(q),12*(1-math.cos(q))) for q in th]+[(28.,80.)]; mesh('sw_',[(x,y,z) for y,z in pf for x in(-90,90)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pf)-1)],[m_])
lamp((0,-3,1),k=.80); area('wallglow',(6,11,10),(3,26,9),5,420,(1,.62,.32))
# ---- the TV: every tile of the picture is a real little pad, so stepping back really does blend them
TV=empty('tv'); q0=names(); FR=mat('tvf',(.018,.020,.024),.30,coat=.4); o=lib.rbox('tvb',TW+.10,TH_+.10,.16,.07,FR,.025); o.rotation_euler=(math.pi/2,0,0); o.location=(0,.165,TZ)
for x in(-1.45,1.45): tube('leg',[(x,.12,TZ-TH_/2-.02),(x-.0+.22*np.sign(x),.55,.05)],.055,STEEL,seg=16); tube('leg',[(x,.12,TZ-TH_/2-.02),(x+.22*np.sign(x),-.45,.05)],.055,STEEL,seg=16)
px=TW/NXT; a=np.asarray(PIC.resize((NXT,NYT),Image.BOX)); C_=srgb(a); V=[];Fc=[];K_=[]
g_,b_=px*.44,px*.36
for j in range(NYT):
    for i in range(NXT):
        x=-TW/2+(i+.5)*px; z=TZ+TH_/2-(j+.5)*px; n=len(V); V+=[(x+sx*g_,-.0,z+sz*g_) for sx,sz in((-1,-1),(1,-1),(1,1),(-1,1))]+[(x+sx*b_,-.016,z+sz*b_) for sx,sz in((-1,-1),(1,-1),(1,1),(-1,1))]; Fc+=[(n+4,n+5,n+6,n+7)]+[(n+k_,n+(k_+1)%4,n+4+(k_+1)%4,n+4+k_) for k_ in range(4)]; K_+=[(*C_[j,i],1.)]*8
o=mesh('tiles',V,Fc,[],smooth=False); at=o.data.color_attributes.new('Col','FLOAT_COLOR','POINT'); at.data.foreach_set('color',np.array(K_,np.float32).ravel()); TM=mat('tile',(.0,.0,.0),.25,coat=.5,coat_r=.1,emit=1.75); k_=N(TM); k_.l(k_.n('ShaderNodeVertexColor',layer_name='Col').outputs['Color'],TM.node_tree.nodes['Principled BSDF'].inputs['Emission Color']); o.data.materials.append(TM); TILES=o
SM=mat('smooth',(0,0,0),.12,coat=1.,coat_r=.06,emit=0.); k_=N(SM); PIC.save(f'/tmp/tvpic_{os.getpid()}.png'); k_.l(k_.n('ShaderNodeTexImage',image=bpy.data.images.load(f'/tmp/tvpic_{os.getpid()}.png')).outputs[0],SM.node_tree.nodes['Principled BSDF'].inputs['Emission Color']); bpy.data.images[-1].pack(); SMK=SM.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']      # the picture as the eye sees it from far away: fills the lines between the tiles
sp_=mesh('smp',[(-TW/2,-.017,TZ-TH_/2),(TW/2,-.017,TZ-TH_/2),(TW/2,-.017,TZ+TH_/2),(-TW/2,-.017,TZ+TH_/2)],[(0,1,2,3)],[SM]); uv=sp_.data.uv_layers.new(); [setattr(uv.data[i],'uv',v) for i,v in enumerate(((0,0),(1,0),(1,1),(0,1)))]; k_=N(SM); SMX=k_.n('ShaderNodeMixShader',{0:1.,1:k_.n('ShaderNodeBsdfTransparent').outputs[0],2:k_.b.outputs[0]}); k_.l(SMX.outputs[0],SM.node_tree.nodes['Material Output'].inputs[0]); SMK.default_value=1.75
def blend(v): SMX.inputs[0].default_value=v
for o in names()-q0-{TV}: o.parent=TV
# ---- the couch: soft, orange, on four wooden feet, with its back to us
CO=empty('couch'); q0=names(); FB_=woven('cloth',(.95,.175,.028),(.55,.070,.012)); PP_=mat('pipe',(.62,.075,.012),.8,sheen=.3)
sculpt('cba',U(.07,cushion((0,.25,.80),(2.45,1.12,.38),.14),cushion((-2.47,.15,1.02),(.34,1.25,.72),.24,(.05,0,.04)),cushion((2.47,.15,1.02),(.34,1.25,.72),.24,(.05,0,.04))),(-3,-1.5,.2),(3,1.7,2.4),.045,FB_)
for x in(-1.08,1.08):       # two back cushions and two seats, each its own piece
    sculpt('cbk',cushion((x,-.93,1.50),(1.075,.31,1.02),.20,(0,.13,.07)),(x-1.3,-1.6,.3),(x+1.3,-.3,2.8),.04,FB_); sculpt('ccu',cushion((x,.42,1.38),(1.02,.94,.22),.15,(0,0,.10)),(x-1.2,-.7,1.0),(x+1.2,1.6,1.9),.04,FB_)
    for y in(-1.195,-.665): tube('pip',loop((x,y,1.50),(1.035,.98),.17,(0,2)),.034,PP_,seg=10)
    tube('pip',loop((x,.42,1.545),(.98,.90),.13,(0,1)),.024,PP_,seg=10)
for x in(-2.47,2.47): tube('pip',loop((x,-1.045,1.02),(.285,.665),.19,(0,2)),.026,PP_,seg=10)
for x in(-2.2,2.2):
    for y in(-.9,1.1): lathe('cft',[(0,0),(.09,0),(.15,.46),(0,.46)],seg=48,m=WOODF if 'WOODF' in globals() else CARD).location=(x,y,0)
for o in names()-q0-{CO}: o.parent=CO
# ---- the tape measure: a steel-edged orange box by the TV and a cream tape with a mark for every foot
TX_=-3.55; TP=empty('tape'); q0=names(); CRM=nbump(mat('crm',(.90,.84,.70),.5,coat=.2),40,.05,.002); INK=mat('ink',(.02,.03,.05),.6)
BX=lib.rbox('tpb',1.25,1.1,1.1,.20,OR,.07); BX.location=(TX_,-.25,0); FT_=bpy.data.fonts.load(f'{HERE}/../../cover/InterDisplay-Bold.otf'); STR=lib.rbox('tps',.95,1.,.014,.01,CRM,.0); TICK=[]
M1=3.2808*FT; NEAR=3.4*M1      # one metre on this desk; 3.4 m = 11 feet
for f in range(1,35):
    big=f%10==0; end=f==34; o=lib.rbox('tk',.95 if big or end else .42 if f%5==0 else .26,.05 if big else .022,.004,.002,INK,0); o.location=(TX_ if big or end else TX_+.475-(.21 if f%5==0 else .13),-.1*f*M1,.052); L_=[o]
    if big: q=bpy.data.curves.new('tn','FONT'); q.body='3.4 m' if end else f'{f//10}'; q.font=FT_; q.size=.50 if end else .95; q.align_x='CENTER'; q.align_y='CENTER'; q.materials.append(RM if end else INK); w=link(bpy.data.objects.new('tn',q)); w.location=(TX_-(0 if end else .12),-.1*f*M1+(.42 if end else .62),.054); L_.append(w)
    TICK.append((.1*f*M1,L_))
FLG=empty('flag'); q1=names(); fb=lib.rbox('flb',2.0,.10,1.06,.05,sm('flm',(.012,.07,.62),.38,.4),.03); fb.location=(0,0,.10); q=bpy.data.curves.new('tn','FONT'); q.body='3.4 m'; q.font=FT_; q.size=.74; q.align_x='CENTER'; q.align_y='CENTER'; q.extrude=.008; q.materials.append(CRM); w=link(bpy.data.objects.new('tn',q)); w.location=(0,-.062,.63); w.rotation_euler=(math.pi/2,0,0)
for o in names()-q1-{FLG}: o.parent=FLG
FLG.location=(TX_-.18,-NEAR-.12,0); FLG.rotation_euler=(math.radians(-24),0,0)
HK=lib.rbox('hk',1.02,.05,.13,.02,STEEL,.01)
for o in names()-q0-{TP}:
    if o.parent is None: o.parent=TP
def tape(L):
    on=L>.05; [setattr(o,'hide_render',not on) for o in(STR,HK)]; STR.scale=(1,max(L,.01),1); STR.location=(TX_,-.7-L/2,.036); HK.location=(TX_,-.7-L,.0)
    for v,L_ in TICK: [setattr(o,'hide_render',v>.72+L) for o in L_]
D11=NEAR
def far(tgt,az,el,wide,foc=None,fs=.9,dist=55.):
    "a long lens from far away: near and far things keep their size; wide = how much of the desk fits across"
    a_,b_=math.radians(az),math.radians(el); T_=np.array(tgt,float); shoot(T_+dist*np.array((math.sin(a_)*math.cos(b_),-math.cos(a_)*math.cos(b_),math.sin(b_))),T_,20.25*dist/wide,foc or tuple(tgt),fs)
SHOTS=(0,3.45,9.6,15.25,18.3,21.6,26.0)
def hop(t,a,b,n,h=.22): u=min(max((t-a)/(b-a),0),1)*n; i=min(int(u),n-1); v=u-i; w=v*v*(3-2*v); return (i+w)/n, h*4*v*(1-v)
def couch(d,z=0.,tip=0.): CO.location=(0,-d,z); CO.rotation_euler=(math.radians(tip),0,0)
def frame(t):
    i=sum(t>=x-1e-6 for x in SHOTS)-1; tl=t-SHOTS[i]; L=SHOTS[min(i+1,len(SHOTS)-1)]-SHOTS[i] or 1; TV.scale=(1,)*3; [setattr(o,'hide_render',False) for o in TV.children]; TP_=i in(2,3); [setattr(o,'hide_render',not TP_) for o in TP.children_recursive]
    CO.location.z=0; [setattr(o,'hide_render',i==1) for o in CO.children]; blend(1.)
    if i==0:
        k,h=hop(tl,1.70,3.05,3,.20); couch(4.3+3.3*k,h,-3*h/.20); q=e(tl,-.55,1.45); u=e(tl,1.6,3.1); far(mix(mix((.0,0,2.95),(.12,0,2.0),q),(.22,0,1.75),u),mix(-4,-1.5,q),mix(6.5,10.5,q),mix(mix(4.3,6.9,q),8.1,u),(0,0,TZ),.5,30.)
    elif i==1:      # from one tile to the whole picture, in a single move, then a rest
        k=e(tl,.55,4.55); g=k**2.3; d_=.80*(17.2/.80)**e(tl,.45,4.75); P_=mix((-.65,0,TZ+1.02),(0,0,1.95),(d_-.8)/16.4); shoot(P_+np.array((0,-d_*.985,d_*.17*(d_-.8)/16.4)),P_,50,mix((-.65,0,TZ+1.02),(0,0,TZ),(d_-.8)/16.4),.10+.35*(d_/17.2)); blend(e(tl,3.4,4.7))
    elif i in(2,3):     # one long look: the tape runs out to 3.4 m, the couch settles past it, then the tape goes on to the couch
        tl=t-SHOTS[2]; L=SHOTS[4]-SHOTS[2]; v=e(t,SHOTS[3]+.25,SHOTS[3]+1.15); tape((D11-.70)*e(tl,.25,1.75)+1.35*v); f_=e(tl,1.70,2.0)+.12*math.sin(math.pi*e(tl,1.85,2.2)); FLG.scale=(max(f_,.01),)*3; u=e(tl,2.7,4.0); couch(D11+.55+1.3*u); CO.location.x=.85
        q=e(tl,-.3,L); far(mix((-.40,-7.1,2.6),(-.32,-8.2,2.5),q),mix(-3,-1,q),mix(29,27,q),mix(10.0,9.9,q),fs=1.2)
    else:
        g=e(t,SHOTS[4]+.9,SHOTS[4]+1.7); r=1+.42*(g+.05*math.sin(math.pi*g)); TV.scale=(r,)*3 if i==4 else (1,)*3; d=14.4
        if i==5: k,h=hop(tl,.9,3.2,4,.26); d=14.4-8.7*k; couch(d,h,3*h/.26)
        else: couch(d)
        q=e(t,SHOTS[4]-.3,SHOTS[6]); v=e(tl,.9,3.4) if i==5 else 0; far(mix((.38,-1.5,2.25),(.38,-1.2,1.6),v),mix(-3,-1,q),13.5,mix(8.5,6.9,v),fs=1.1)
if __name__=='__main__':
    a=ARGV; pct=int(os.environ.get('BL_PCT','100')); out=os.environ.get('BL_OUT','/tmp/bl')
    if a[1]=='still': D=out+'/zstill'; shutil.rmtree(D,ignore_errors=True); F=[float(x) for x in a[2].split(',')]; pct=int(a[3]); spp=int(a[4]) if len(a)>4 else 8; jobs=[(x,f'{D}/t{x:06.2f}.png') for x in F]
    else: D=out+'/fr_tv'; spp=int(a[4]); jobs=[(f/FPS,f'{D}/f{f:04d}.png') for f in range(int(a[2])+int(a[5]),min(int(a[3]),N_),int(a[6]))]
    os.makedirs(D,exist_ok=True); s.render.resolution_x,s.render.resolution_y=1080,1920; s.render.resolution_percentage=pct; s.cycles.samples=spp
    for t,p in jobs:
        if os.path.exists(p): continue
        t0=time.time(); s.frame_set(round(t*FPS)); frame(t); s.render.filepath=p; bpy.ops.render.render(write_still=True); print('FR',p[-9:-4],round(time.time()-t0,2),flush=True)
