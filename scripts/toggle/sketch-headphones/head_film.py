"""A pencil sketch becomes headphones; the first beat floods the room with colour and brings up the name. 1 unit = 1 cm. Everything is set by update(t).
python head_film.py at t1,t2 pct spp outdir | anim first last spp outdir [pct]"""
from room import *
import json
from PIL import Image,ImageDraw,ImageFont
from mathutils import noise
NAME,LINE=os.environ.get('NAME','stillven'),'Feel the room.'
PAGE=(.70,.74,.80); DEEP=(.012,.026,.085); BLUE=(.02,.07,.55)
G=setup(PAGE,((.3,.3,.3),(.3,.3,.3)),wall=(.2,.2,.2)); S=G.S
for n_ in('sheet','wallp','desk'): bpy.data.objects.remove(bpy.data.objects[n_])
Y=-20.; K=empty('K'); K.location=(0,Y,0); DUR=17.6
def par(o,p): o.parent=p; return o
white=mat('white',(.80,.81,.82),.34,coat=.35,coat_r=.25); alu=mat('alu',(.80,.81,.83),.26,1.); dark=mat('dark',(.020,.021,.025),.55); copper=mat('copper',(.80,.38,.20),.28,1.)
soft_=mat('cushion',(.028,.030,.036),.75,sheen=.35); n=N(soft_); n.bump(n.n('ShaderNodeTexNoise',{'Vector':n.n('ShaderNodeTexCoord').outputs['Object'],'Scale':9.,'Detail':3.}).outputs[0],.12,.05)
cob=mat('cobalt',BLUE,.6,sheen=.3); n=N(cob); vo=n.n('ShaderNodeTexVoronoi',{'Vector':n.n('ShaderNodeTexCoord').outputs['Object'],'Scale':7.5}).outputs[0]; n.bump(vo,.35,.03)
cone=mat('cone',(.02,.06,.42),.42,coat=.3); glow=mat('glow',(.75,.76,.78),.4,emit=0.,ecol=(.35,.6,1.))
# ---------- one ear, turned round its own axis: local z points outwards
ZC=4.25; CR=4.15
def arc(cx,cz,r,a,b,n=14): return [(cx+r*math.cos(math.radians(u)),cz+r*math.sin(math.radians(u))) for u in np.linspace(a,b,n)]
def sup(cx,cz,rx,rz,a,b,e=2.6,n=24):
    o=[]
    for u in np.radians(np.linspace(a,b,n)): c,s=math.cos(u),math.sin(u); o.append((cx+rx*math.copysign(abs(c)**(2/e),c),cz+rz*math.copysign(abs(s)**(2/e),s)))
    return o
shellP=[(3.7,6.75),(CR-.12,6.75)]+arc(CR-.12,6.87,.12,-90,0,5)+arc(CR-1.15,7.72,1.15,0,90,18)+[(1.9,8.87),(0,8.87),(0,8.4),(3.3,8.4),(3.7,8.0)]
cushP=sup(3.18,5.68,.98,1.05,-180,180,2.7,64)[:-1]
frameP=[(3.25,6.8),(3.64,6.8),(3.64,7.35),(3.25,7.35)]
coneP=[(0,7.6),(.95,7.6)]+[(.95+1.75*q,7.6-.75*q**.8) for q in np.linspace(.05,1,14)]+arc(2.95,6.9,.25,180,0,9)+[(3.2,6.8),(2.7,6.76)]+[(.95+1.75*q,7.5-.75*q**.8) for q in np.linspace(1,.05,14)]+[(0,7.5)]
magP=[(0,7.9),(1.75,7.9),(1.82,7.97),(1.82,8.28),(1.75,8.35),(0,8.35)]
coilP=[(1.0,7.63),(1.45,7.63),(1.45,7.86),(1.0,7.86)]
meshP=[(0,6.2),(2.14,6.2),(2.14,6.33),(0,6.33)]
dialP=[(0,8.9),(1.28,8.9)]+arc(1.28,9.18,.10,0,90,5)+[(1.0,9.28),(1.0,9.24),(0,9.24)]; haloP=[(1.0,9.20),(1.16,9.20),(1.16,9.30),(1.0,9.30)]
#      name   profile material  spread  lead  in from (radial, turn)
PT=[('shell',shellP,white,6.5,.16),('mag',magP,alu,4.2,.62),('coil',coilP,copper,3.1,.58),('cone',coneP,cone,1.5,.40),('frame',frameP,dark,-.2,.74),('mesh',meshP,cob,-1.3,.62),('cush',cushP,soft_,-2.2,.22)]
EAR=[]
for sd in(-1,1):
    E_=par(empty(f'ear{sd}'),K); E_.location=(0,0,ZC); E_.rotation_euler=(0,sd*math.pi/2,0); D={}
    for nm,P,m,off,ld in PT: o=lathe(f'{nm}{sd}',P,seg=160,m=m,sharp=32); o.parent=E_; D[nm]=o
    for nm,P,m in(('dial',dialP,alu),('halo',haloP,glow)): o=lathe(f'{nm}{sd}',P,seg=120,m=m,sharp=32); o.parent=E_; D[nm]=o
    EAR.append((sd,E_,D))
# ---------- the band: one flat strip from ear to ear, with a soft pad under its top
XS=9.05; ZA=10.2; TOPZ=19.7
half=[(XS,0,z) for z in np.linspace(ZC,ZA,20)]+[(XS*math.cos(u)**(2/2.25),0,ZA+(TOPZ-ZA)*math.sin(u)**(2/2.25)) for u in np.linspace(0,math.pi/2,70)[1:]]
def even(P,st=.15): P=np.array(P,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; q=np.linspace(0,s[-1],max(8,int(s[-1]/st))); return np.stack([np.interp(q,s,P[:,i]) for i in range(3)],1)
BP=even(half+[(-x,y,z) for x,y,z in half[::-1][1:]]); BL=len(BP)
def prof2(nm,a,b,r):
    c=bpy.data.curves.new(nm,'CURVE'); c.dimensions='2D'; s=c.splines.new('POLY'); p=[(sx*(a-r)+r*math.cos(u),sy*(b-r)+r*math.sin(u)) for sx,sy,u0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)) for u in np.radians(np.linspace(u0,u0+90,8))]
    s.points.add(len(p)-1); s.points.foreach_set('co',[v for x,y in p for v in(x,y,0,1)]); s.use_cyclic_u=True; o=link(bpy.data.objects.new(nm,c)); o.location=(0,0,-500); return o
def strip(nm,P,a,b,r,m):
    o=par(tube(nm,P,.5,m,8),K); o.data.bevel_mode='OBJECT'; o.data.bevel_object=prof2(nm+'p',a,b,r); o.data.use_fill_caps=True; return o
BAND=strip('band',BP,.13,1.15,.09,alu)                          # which way round the strip lies is checked in the stills
pad=BP[int(BL*.27):int(BL*.73)]; tn=np.gradient(pad,axis=0); tn/=np.linalg.norm(tn,axis=1)[:,None]; nr=np.c_[-tn[:,2],0*tn[:,0],tn[:,0]]; nr*=np.sign((nr*(np.array([0,0,8.])-pad)).sum(1))[:,None]
w_=np.linspace(0,1,len(pad)); PR=np.clip(np.minimum(w_,1-w_)/.17,0,1); PR=.05+.95*np.sqrt(1-(1-PR)**2)       # it thins out towards both ends and lies against the metal
PADP=pad+nr*(.11+.40*PR)[:,None]; PAD=strip('pad',PADP,1.10,.40,.38,soft_); PAD.data.splines[0].points.foreach_set('radius',list(map(float,PR)))
def grow(o,a,b): o.hide_render=b-a<1e-3; c=o.data; c.bevel_factor_mapping_start=c.bevel_factor_mapping_end='SPLINE'; c.bevel_factor_start,c.bevel_factor_end=max(0,a),min(1,b)
# ---------- the drawing, seen from the front
UP=9.6; lineM,guideM=pencil('line',.95),pencil('guide',.55); wireM=mat('wirem',(.05,.055,.065),.4)
def off(P,d): t=np.gradient(P,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; return P+np.c_[-t[:,2],0*t[:,0],t[:,0]]*d
bo,bi=off(BP,-.13),off(BP,.13); up_=BP[:,2]>ZC+.1
def ear2(P,sd,closed=True):
    "both halves of a turned profile, as one outline from the front"
    q=[(sd*w,0,ZC+r) for r,w in P]+[(sd*w,0,ZC-r) for r,w in P[::-1]]; return q+[q[0]]
sh=[(CR-.12,6.75)]+shellP[3:-5]+[(1.4,8.87)]; cu=sup(3.18,5.68,.98,1.05,-90,90,2.7,24)
RAW=[('band',[*bo,*bi[::-1]],2.2,'band')]
for sd in(-1,1): RAW+=[(f'cushL{sd}',ear2([(3.18,4.63)]+cu[1:-1]+[(3.18,6.73)],sd),.8,sd),(f'shellL{sd}',ear2(sh,sd),.85,sd)]
STK=[]; t=-.4; gap=.05; T0=3.7; k_=(T0+.4-gap*(len(RAW)-1))/sum(r[2] for r in RAW)
for nm,P,w,grp in RAW:
    p=even(P,.2); s=dict(n=nm,p=p,a=t,b=t+w*k_,g=grp); t=s['b']+gap; s['ink']=tube('ink'+nm,[(x,-.05,z+UP) for x,y,z in p],.055,lineM,12); s['wire']=par(tube('w'+nm,p,.055,wireM.copy(),12),K); STK.append(s)
LIFT={'band':1.95,-1:2.55,1:3.75}; LAND={'band':3.7,-1:4.1,1:4.95}           # the band leaves the page while the pencil still draws the ears
GD=[(tube('gd',[(x,-.05,z+UP) for x,z in P],.024,guideM,8),a,b) for P,a,b in (([(0,-1.4),(0,24)],-1,-.5),([(-20,ZC),(20,ZC)],-1,-.4),([(-20,TOPZ),(20,TOPZ)],-1,-.4),
 ([(-XS,-1),(-XS,-4.6)],.7,1.),([(XS,-1),(XS,-4.6)],.7,1.),([(-XS,-3.9),(XS,-3.9)],.9,2.1),([(13.6,ZC),(13.6,TOPZ)],.3,1.5),([(13.0,TOPZ),(14.2,TOPZ)],.2,.4),([(13.,ZC),(14.2,ZC)],1.4,1.6))]
CIRC=[tube('gc',[(r*math.cos(u),-.05,ZA+.2+r*math.sin(u)+UP) for u in np.linspace(math.pi/2,2.5*math.pi,140)],.020,guideM,8) for r in(9.3,)]
numM=pencil('num',.75); NUM=[(text('0',1.5,(0,-.05,-3.4+UP),numM,'Inter-Medium.otf' if os.path.exists(INTER+'Inter-Medium.otf') else 'InterDisplay-Medium.otf',1.0),181,.9,2.1),(text('0',1.5,(16.0,-.05,11.4+UP),numM,'InterDisplay-Medium.otf',1.0),197,.3,1.5)]
PEN=empty('PEN'); PEN.rotation_mode='QUATERNION'
for o in(lathe('pb',[(0,3.1),(.40,3.1),(.40,17.2),(0,17.2)],seg=6,m=mat('lac',(.03,.032,.04),.28,coat=.5),sharp=20),lathe('pw',[(0,.45),(.075,.45),(.40,3.1),(0,3.1)],seg=48,m=mat('pwood',(.62,.42,.25),.6)),lathe('pl',[(0,0),(.075,.45),(0,.46)],seg=24,m=mat('lead',(.04,.04,.045),.35)),lathe('pe',[(0,17.2),(.40,17.2),(.40,18.),(.3,18.2),(0,18.2)],seg=48,m=alu)): o.parent=PEN
def ez(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def pen_at(t):
    pr=STK[0]
    for s in STK:
        if t<s['a']: u=smooth(t,pr['b'],s['a']); return V(pr['p'][-1]).lerp(V(s['p'][0]),u),.7*math.sin(math.pi*u)
        if t<=s['b']: q=ez((t-s['a'])/(s['b']-s['a']))*(len(s['p'])-1); i=int(q); j=min(i+1,len(s['p'])-1); return V(s['p'][i]).lerp(V(s['p'][j]),q-i),0.
        pr=s
    return V(pr['p'][-1]),0.
# ---------- the room: one fine sheet that carries waves, colour and the name
W_,R_=170.,4.6; pr=[(-78+i*.5,.0) for i in range(int((78-R_)/.5))]+[(-R_+R_*math.sin(a),R_-R_*math.cos(a)) for a in np.linspace(0,math.pi/2,30)]+[(0.,z) for z in np.arange(R_+.5,92,.5)]
pr=np.array(pr); tg=np.gradient(pr,axis=0); tg/=np.linalg.norm(tg,axis=1)[:,None]; nrm=np.c_[-tg[:,1],tg[:,0]]; arcs=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pr,axis=0),axis=1))]
XX=np.arange(-W_/2,W_/2+.01,.5); NX,NS=len(XX),len(pr); s0=np.interp(Y,pr[:NS//2,0],arcs[:NS//2])
gx,gs=np.meshgrid(XX,arcs); D0=np.hypot(gx,gs-s0).ravel(); base=np.stack([gx.ravel(),np.repeat(pr[:,0],NX),np.repeat(pr[:,1],NX)],1); nn=np.stack([0*D0,np.repeat(nrm[:,0],NX),np.repeat(nrm[:,1],NX)],1)
ZW=lambda z:arcs[-1]-(pr[-1,1]-z)                          # height on the wall -> length along the sheet
def label():
    "mark, name and line as one picture on the sheet"
    q=70; w,h=int(44*q),int(34*q); im=Image.new('L',(w,h)); d=ImageDraw.Draw(im); cx=w/2; f=lambda s,n_: ImageFont.truetype(INTER+n_,int(s*q))
    y0=6.6*q; r=3.35*q; lw=int(.5*q); d.arc((cx-r-lw/2,y0-r-lw/2,cx+r+lw/2,y0+r+lw/2),180,360,fill=255,width=lw)
    for sx in(-1,1):                                          # the strip runs down into a round ear with its ring of light
        x_=cx+sx*r; y1=y0+3.5*q; R=2.0*q; d.rectangle((x_-lw/2,y0-2,x_+lw/2,y1),fill=255); d.ellipse((x_-R,y1-R,x_+R,y1+R),fill=255); R=.95*q; d.ellipse((x_-R,y1-R,x_+R,y1+R),fill=0)
    d.text((cx,20.6*q),NAME,font=f(7.2,'InterDisplay-Medium.otf'),fill=255,anchor='ms'); d.text((cx,25.2*q),LINE,font=f(2.7,'InterDisplay-Medium.otf'),fill=255,anchor='ms'); im.save('/tmp/label.png'); return w/q,h/q
LW,LH=label(); LZ0=18.5
sheet=mat('sheetm',PAGE,.82); n=N(sheet)
at=lambda nm:n.n('ShaderNodeAttribute',attribute_name=nm).outputs['Fac']
VAL={}
def val(k,v): x=n.n('ShaderNodeValue'); x.outputs[0].default_value=v; VAL[k]=x; return x.outputs[0]
dd=at('dist'); fr=n.n('ShaderNodeMapRange',{'Value':n.math('SUBTRACT',val('front',-5.),dd),'From Min':0.,'From Max':.5}).outputs[0]
im=n.n('ShaderNodeTexImage'); im.image=bpy.data.images.load('/tmp/label.png'); im.image.colorspace_settings.name='Non-Color'; im.extension='CLIP'
n.l(n.n('ShaderNodeCombineXYZ',{0:at('lu'),1:at('lv')}).outputs[0],im.inputs['Vector'])
lb=n.math('MULTIPLY',im.outputs[0],n.n('ShaderNodeMapRange',{'Value':n.math('SUBTRACT',val('name',-5.),dd),'From Min':0.,'From Max':4.}).outputs[0])
c1=n.n('ShaderNodeMix',{0:fr,6:(*PAGE,1),7:(*DEEP,1)},data_type='RGBA').outputs[2]; c2=n.n('ShaderNodeMix',{0:lb,6:c1,7:(.86,.89,.95,1)},data_type='RGBA').outputs[2]; n.l(c2,n.b.inputs['Base Color'])
n.l(n.math('SUBTRACT',.82,n.math('MULTIPLY',fr,.36)),n.b.inputs['Roughness']); n.b.inputs['Emission Color'].default_value=(.75,.85,1.,1); n.l(n.math('MULTIPLY',lb,val('ng',0.)),n.b.inputs['Emission Strength'])
tx=n.n('ShaderNodeTexNoise',{'Vector':n.n('ShaderNodeTexCoord').outputs['Object'],'Scale':3.2,'Detail':3.}).outputs[0]; n.bump(tx,.10,.05)
SH=mesh('sheet',base,[(i*NX+j,i*NX+j+1,(i+1)*NX+j+1,(i+1)*NX+j) for i in range(NS-1) for j in range(NX-1)],[sheet],sharp=180)
for nm,v in(('dist',D0),('lu',base[:,0]/LW+.5),('lv',(gs.ravel()-ZW(LZ0))/LH)): SH.data.attributes.new(nm,'FLOAT','POINT').data.foreach_set('value',v.astype('f4'))
T=dict(strip=3.9,parts=3.9,snap=7.0,band=8.3,pad=8.75,dial=9.0,on=9.65,beat=10.4,drop=11.15)
BEATS=[T['beat']+q for q in(0,1.3,2.6,3.9,5.2,6.5)]; SPD=36.
def wave(d,t):
    h=0*d
    for i,b in enumerate(BEATS):
        a=t-b
        if a<=0: continue
        x=d-SPD*a+3; h=h+(1.0 if i==0 else .72)*np.exp(-(x/4.6)**2)*np.cos(x*.95)*np.exp(-a*.42)*np.minimum(1,np.maximum(0,(d-9)/9))
    return h
cam=camera(70)
# ---------- light
D_=V((.66,.60,-.46)).normalized(); SUN=sunlight(D_,3.4,(1.,.965,.92)); U_=V((D_.y,-D_.x,0)).normalized(); Q_=U_.cross(D_).normalized(); Q_=Q_ if Q_.z>0 else -Q_
SOFT=area('soft',(-70,-80,75),(0,-8,16),70,1,(.95,.975,1.)); FRONT=area('front',(24,-95,26),(0,Y,9),44,1,(.97,.98,1.)); RIML=area('rim',(70,-22,50),(0,-18,12),30,9000,(.92,.96,1.)); gob=mat('gobo',(.1,)*3,1); BARS=[]
for r in((-1.,1.,-60,60),(-60,60,3,5),(-60,-26,-200,200),(26,60,-200,200)):
    o=mesh('bar',[tuple(V((0,0,18))-D_*110+U_*x+Q_*z) for x,z in((r[0],r[2]),(r[1],r[2]),(r[1],r[3]),(r[0],r[3]))],[(0,1,2,3)],[gob]); o.visible_camera=o.visible_glossy=o.visible_diffuse=False; BARS.append(o)
#    t    x     y    z    h   az  el
CK=[(0,1.6,0,23.,40,-8,3),(.35,-.8,0,22.7,43,-7,3),(.8,.2,0,22.,46,-6,3),(1.8,.6,0,18.6,57,-3,4),(3.,1.2,-4,16.4,60,3,5),(4.,.6,Y*.8,11.6,56,14,8),(5.2,0,Y,9.4,50,32,13),(6.3,0,Y,8.2,46,50,18),(7.3,.3,Y,7.6,42,62,17),(8.2,0,Y,8.8,39,44,12),(9.1,0,Y,10.4,43,30,9),(9.8,5.6,Y,6.6,26,40,8),(10.3,5.,Y,7.2,29,36,8),(11.8,0,-11,21.8,69,19,8),(17.6,0,-11,22.1,64.5,12,7)]
CAM=spline([q[0] for q in CK],[(q[1],q[2],q[3],math.log(q[4]),q[5],q[6]) for q in CK])
def back(x,o=1.4): x=min(1,max(0,x)); return 1+(o+1)*(x-1)**3+o*(x-1)**2
def seta(m,a): m.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=a
# where each part flies in from: angle seen from the front for the left and the right ear, and how far out, how far in front; always from above, so nothing comes through the floor
FLY=dict(shell=(168,12,50,.5),cush=(94,86,46,1.15),cone=(97,83,50,.35),coil=(92,88,54,.95),mag=(96,84,56,.15),mesh=(93,87,56,.95),frame=(95,85,58,.45))
def update(t):
    tip,up=pen_at(t); w=smooth(t,T0+.05,T0+.6); rest=t>6
    if rest:                                                    # it drops back into the picture once the colour has passed, and hops with every wave
        hz=float(wave(np.array([math.hypot(13.5,-36-Y)]),t)[0]); f_=(t-T['drop'])/.45; dz=30*(1-f_*f_) if f_<1 else 1.3*max(0,math.sin(math.pi*min(1,(f_-1)/.5)))
        PEN.location=(6.5,-36.5,.42+max(0,hz)*1.6+dz); PEN.rotation_quaternion=Euler((0,math.pi/2+(.9*(1-f_) if f_<1 else -.03*dz),math.radians(17+3*hz+(50*(1-f_) if f_<1 else 0))),'XYZ').to_quaternion()
    else: PEN.location=V((tip.x,-.10-up,tip.z+UP))+V((34,-28,18))*w; PEN.rotation_quaternion=V((.40+.03*math.sin(t*3.1),-.66,.52+.04*math.sin(t*4.3+1))).to_track_quat('Z','X')
    for o in PEN.children: o.hide_render=(w>=1 and not rest) or 6<t<T['drop']
    front=(t-T['beat'])*SPD-1 if t>T['beat'] else -5.; VAL['front'].outputs[0].default_value=front; nm=(t-BEATS[1])*SPD-1 if t>BEATS[1] else -5.; VAL['name'].outputs[0].default_value=nm
    fl=1-smooth(t,T['beat']+.35,T['beat']+.85); setn=lambda m,a: setattr(m.node_tree.nodes['a'].outputs[0],'default_value',a)
    setn(lineM,(.95-.62*smooth(t,3.9,4.8))*fl); setn(guideM,(.55-.2*smooth(t,3.9,4.8))*fl); setn(numM,(.8-.35*smooth(t,3.9,4.8))*fl)
    for g,a,b in GD: grow(g,0,ez((t-a)/(b-a))*(fl>0))
    for g in CIRC: grow(g,0,ez((t-.1)/1.7)*(fl>0))
    for o,v,a,b in NUM: o.data.body=str(round(v*ez((t-a)/(b-a)))); o.hide_render=t<a or fl<=0
    for s in STK:
        x=1. if t>s['b'] else ez((t-s['a'])/(s['b']-s['a'])); grow(s['ink'],0,x if fl>0 else 0); a,b=LIFT[s['g']],LAND[s['g']]; a=max(a,s['b']+.05); u=smooth(t,a,b); W=s['wire']
        e=(T['strip']+1.0 if s['g']=='band' else T['parts']+(1.25 if 'shell' in s['n'] else 1.1)); al=1-smooth(t,e-.2,e+.25); W.hide_render=t<a or al<=0; sd=s['g'] if s['g'] in(-1,1) else 0
        W.location=(sd*3.*math.sin(math.pi*u)*(1-u),(-Y-.05)*(1-u),UP*(1-u)+2.*math.sin(math.pi*u)*(1-u)); W.rotation_euler=(0,0,sd*.5*math.sin(math.pi*u)); seta(W.data.materials[0],al*smooth(t,a,a+.3))
    x=smooth(t,T['strip'],T['strip']+1.0); grow(BAND,.5-.5*x,.5+.5*x); x=back((t-T['pad'])/.4); PAD.hide_render=t<T['pad']-.6; y=smooth(t,T['pad']-.6,T['pad']-.05); grow(PAD,0,1) if y>0 else None; PAD.location=(0,0,-7.*(1-y)); PAD.scale=(1,1,1)
    q=(t-T['band'])/.42; hb=5.6*smooth(t,4.25,4.95)*(1-q*q if 0<=q<1 else (1. if q<0 else 0.)); BAND.location=(0,0,hb+(.10*math.sin(t*1.9) if hb>5 else 0)); PAD.location.z+=hb; STK[0]['wire'].location.z+=hb
    beat=sum(math.exp(-(t-b)*7)*math.cos((t-b)*38) for b in BEATS if t>=b)
    for sd,E_,D in EAR:
        for i,(nm_,P,m,offs,ld) in enumerate(PT):
            o=D[nm_]; a=T['parts']+ld*1.5+(.12 if sd>0 else 0); u=smooth(t,a-.9,a+1.0); o.hide_render=u<=0; sn=T['snap']+{'cone':.0,'frame':.12,'coil':.22,'mesh':.36,'mag':.46,'shell':.70,'cush':.90}[nm_]; c=back((t-sn)/.42,0.) if t>sn else 0.
            hov=.12*math.sin(t*1.7+i*1.3+sd)*(1-min(1,max(0,c)))*u; ph=i*2.1+sd; rad=46*(1-u)
            z=(offs*1.0+(1.4 if offs>0 else -.2))*(1-c)+hov+(18*(1-u) if nm_=='shell' else 0); th=math.radians((FLY[nm_][0] if sd<0 else FLY[nm_][1])); r_=FLY[nm_][2]*(1-u); o.location=V((0,0,z))+E_.matrix_world.to_3x3().inverted()@V((r_*math.cos(th),-FLY[nm_][3]*r_,r_*math.sin(th))); o.rotation_euler=((1-u)*2.2*math.cos(ph),(1-u)*2.2*math.sin(ph),(1-u)*3+ (1-min(1,c))*.4*t)
        D['cone'].location.z+=.16*(beat if t>T['beat'] else .5*math.sin(t*16)*smooth(t,5.6,6.)*(1-smooth(t,7.,7.3)))
        p=back((t-T['dial']-(.08 if sd>0 else 0))/.35,1.8)
        for nm_ in('dial','halo'): o=D[nm_]; o.hide_render=t<T['dial']+(.08 if sd>0 else 0); o.scale=(max(p,.01),)*2+(1,)
    on=smooth(t,T['on'],T['on']+.25); glow.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=on*(3.+3.*max(0,beat)); VAL['ng'].outputs[0].default_value=.22+.25*max(0,beat)
    K.scale=(1,1,1); h=wave(D0,t) if t>T['beat'] else None
    if h is not None: SH.data.vertices.foreach_set('co',(base+nn*h[:,None]).ravel()); SH.data.update()
    s=smooth(t,T['beat']-.05,T['beat']+1.2); SUN.data.energy=3.4+.6*s; SOFT.data.energy=26000-13000*s; FRONT.data.energy=3000+3000*s; RIML.data.energy=9000+15000*s; G.bg.inputs[0].default_value=(.66,.79,.96,1); G.bg.inputs[1].default_value=.34-.12*s
    x,y,z,hh,az,el=(float(q) for q in CAM(t)); look(cam,(x,y,z),math.exp(hh),az,el,.3 if t<4 else .45,near=.8)
def go(frames,out,pct,spp):
    S.render.resolution_percentage=pct; S.cycles.samples=spp; os.makedirs(out,exist_ok=True)
    for f in frames:
        p=f'{out}/f{f:04d}.png'
        if os.path.exists(p): continue
        t=time.time(); S.frame_set(f); update(f/FPS); S.render.filepath=p; bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-t,1),flush=True)
A=sys.argv
if A[1]=='at': go([round(float(x)*FPS) for x in A[2].split(',')],A[5],int(A[3]),int(A[4]))
if A[1]=='anim': go(range(int(A[2]),int(A[3]),int(os.environ.get('STEP','1'))),A[5],int(A[6]) if len(A)>6 else 100,int(A[4]))
if A[1]=='pen':                     # is the pencil's tip inside the picture while it draws?
    from bpy_extras.object_utils import world_to_camera_view as wc
    for t in np.arange(0,3.7,.1): update(float(t)); bpy.context.view_layer.update(); c=wc(S,cam,PEN.location); print('PEN',round(float(t),1),'OUT' if not(.03<c.x<.97 and .04<c.y<.96) else 'in',round(c.x,2),round(c.y,2))
if A[1]=='cues': json.dump(dict(strokes=[(s['n'],round(s['a'],3),round(s['b'],3)) for s in STK],T=T,beats=BEATS),open('strokes_head.json','w'))
