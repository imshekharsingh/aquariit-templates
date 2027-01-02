"""Can't hit the typo? One phone on soft lavender: three taps miss, then the space bar is held and the cursor slides to the wrong letter.
python3 sb.py still <t,..> <pct> [spp] | anim <a> <b> <spp> <part> <parts>"""
import sys,os,time,shutil; ARGV=sys.argv; sys.argv=[ARGV[0]]; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lib; from lib import *
from PIL import ImageFont
FPS=24; DUR=12.75; N_=round(DUR*FPS); HERE=os.path.dirname(os.path.abspath(__file__))
s=reset(spp=12); s.view_settings.view_transform='Khronos PBR Neutral'; s.view_settings.look='None'
FF=f'{HERE}/../../assets/none'; FF=f'{HERE}/../cover/InterDisplay-Bold.otf'; FT=bpy.data.fonts.load(FF); PF=ImageFont.truetype(FF,1000)
hx=lambda h:tuple((lambda c:c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(1,3,5)); lerp=lambda a,b,k:tuple(x*(1-k)+y*k for x,y in zip(a,b))
C=lambda x,a=0.,b=1.:min(b,max(a,x)); L=lambda a,b,u:a+(b-a)*u
def S(t,a,b): u=C((t-a)/(b-a)); return u*u*(3-2*u)
def B(t,a,d=.4): u=C((t-a)/d); return 0. if u<=0 else 1+2.7*(u-1)**3+1.7*(u-1)**2
INKC,VIO,KEYC,MODC,TRAY=hx('#2a2438'),hx('#6a4fd0'),hx('#ffffff'),hx('#cbc3de'),hx('#e5e0ef')
FAC=1.4995   # this font comes out at two thirds of its size in Blender; measured
def clay(n,c,r=.5,**k): return mat(n,c,r,**{'coat':.12,'coat_r':.35,**k})
def word(t,size,m,al='CENTER',ex=.02,bev_=.006):
    q=bpy.data.curves.new('wd','FONT'); q.body=t; q.font=FT; q.size=size*FAC; q.align_x=al; q.align_y='BOTTOM_BASELINE'; q.extrude=ex; q.bevel_depth=bev_; q.bevel_resolution=2; q.materials.append(m); return link(bpy.data.objects.new('wd',q))
P=empty('phone')
def put(o,px,py,z,par=None): o.parent=par or P; o.location=((px-440)/100,(780-py)/100,z); return o       # the draft's own numbers: px of an 880 x 1560 screen
def slab(px,py,w,h,r,z,m,b=.05): return put(lib.rbox('r',w/100,h/100,z,r/100,m,b,12),px+w/2,py+h/2,0)
# ---- the ground, the light
mesh('ground',[(-200,-200,-1.0),(200,-200,-1.0),(200,200,-1.0),(-200,200,-1.0)],[(0,1,2,3)],[mat('gnd',hx('#e4e0ec'),.75)])
s.world.node_tree.nodes['Background'].inputs[0].default_value=(*hx('#f4f1fa'),1); s.world.node_tree.nodes['Background'].inputs[1].default_value=.80
area('key',(-11,12,22),(0,0,0),9,2900,(1.,.965,.92)); area('soft',(14,2,16),(0,-1,0),14,760,(.94,.93,1.)); area('glint',(3,19,13),(0,3,0),3,300,(1,1,1),10)
# ---- the phone
GRA=mat('gra',hx('#37313f'),.28,.9); BLK=mat('blk',(.006,.005,.009),.12,coat=1.,coat_r=.03); SCR=mat('scr',hx('#fbfafe'),.35,coat=.35,coat_r=.08,emit=.30,ecol=hx('#ffffff'))
slab(-24,-24,928,1608,120,.9,GRA,.14).location[2]=-.95; slab(-13,-13,906,1586,109,.03,BLK,.01).location[2]=-.055; slab(0,0,880,1560,96,.03,SCR,.01).location[2]=-.03
slab(340,26,200,40,20,.014,BLK,.004)
INK=clay('ink',INKC,.45); LAV=clay('lav',hx('#e6e0f3')); AV=clay('av',hx('#b7a6ea')); WHM=clay('whm',(1,1,1),.4); VIOM=clay('viom',VIO,.35); TRM=clay('tray',TRAY,.6); BOXM=clay('box',hx('#cfc6e2'),.45)
put(lathe('av',[(0,0),(.40,0),(.42,.02),(.42,.06),(.40,.08),(0,.08)],m=AV,seg=96),110,116,0); put(word('M',.44,WHM),110,132,.075); put(word('Mia',.46,INK,'LEFT'),176,132,.0)
CH=empty('chat'); CH.parent=P                                                                         # what scrolls
def bubble(w,h,r,m,txt,size,tm,tx,ty):
    E=empty('bub'); E.parent=CH; o=lib.rbox('bb',w/100,h/100,.16,r/100,m,.06,14); o.parent=E; o.location=(w/200,0,0); q=word(txt,size/100,tm,'LEFT') if txt else None
    if q: q.parent=E; q.location=(tx/100,-ty/100,.165)
    return E
at=lambda E,px,py,z=0.: setattr(E,'location',((px-440)/100,(780-py)/100,z))
B1=bubble(440,104,48,LAV,'I’m starving!',54,INK,42,19); B3=bubble(420,132,52,LAV,'Yum!',58,INK,44,20); B4=bubble(190,112,52,LAV,None,0,None,0,0); DOTS=[]
for i in range(3): o=lathe('dt',[(0,-.13),(.08,-.10),(.13,0),(.08,.10),(0,.13)],m=clay('dt',hx('#9a8fb6')),seg=32); o.parent=B4; DOTS.append(o)
# a real little bowl of soup beside the "Yum!"
BW=empty('bowl'); BW.parent=B3; BWM=clay('bw',(.93,.91,.88),.25,coat=.8,coat_r=.06); SOUP=clay('soup',(.85,.20,.02),.12,coat=1.,coat_r=.03); GRN=clay('grn',(.10,.36,.06))
SP=tube('spn',[(.10,-.12,.46),(.35,-.30,.62),(.62,-.50,.80)],.045,mat('steel',(.8,.8,.82),.2,1.),seg=14); SP.parent=BW
for o in(lathe('bo',[(0,0),(.26,0),(.28,.07),(.46,.20),(.56,.42),(.58,.52),(.545,.54),(.52,.43),(.42,.24),(0,.16)],m=BWM,seg=96),lathe('so',[(0,.30),(.52,.42),(.52,.44),(0,.44)],m=SOUP,seg=64)): o.parent=BW
for i,(x,y) in enumerate(((-.20,.16),(-.10,.24),(-.25,.02),(-.08,.10))): o=lathe('pa',[(0,0),(.055,0),(.055,.025),(0,.025)],m=GRN,seg=5); o.parent=BW; o.location=(x,y,.44); o.rotation_euler=(.2,.1,i)
STM=mat('stm',(1,1,1),.9,alpha=.35); SPN=[]
for i in range(3): o=tube('st',[(.06*math.sin(k*.5+i),0,k*.05) for k in range(16)],.03,STM,seg=10,rad=[math.sin(math.pi*(k+.5)/16) for k in range(16)]); o.parent=BW; o.visible_shadow=False; SPN.append(o)
# ---- the message box and its letters, each its own piece
Y0=592; X0=86; base=list('I made you soap'); wd=lambda c:24. if c==' ' else PF.getlength(c)*.084*1.0
slab(40,Y0-118,800,166,50,.10,BOXM,.05); slab(47,Y0-111,786,152,44,.115,WHM,.02)
LT={}
AM=clay('am',INKC,.4); UM=clay('um',VIO,.35); SENT=mat('sent',(1,1,1),.4)
for i,c in enumerate(base):
    if c!=' ': LT[i]=word(c,.84,AM if i==13 else INK); LT[i].parent=P
LT['u']=word('u',.84,UM); LT['u'].parent=P; LT['a']=LT.pop(13)
B2=bubble(790,124,56,VIOM,'',0,None,0,0); S2=[]
SM=clay('sen',(1,1,1),.5)
for c,x in zip('I made you soup',np.cumsum([0]+[wd(c) for c in 'I made you soup'])):
    if c!=' ': o=word(c,.84,SM); o.parent=B2; o.location=((34+x+wd(c)/2)/100,-.28,.165); S2.append(o)
def posOf(w):
    x=X0; r=[]
    for c in w: r.append(x); x+=wd(c)
    return r+[x]
TD,TU,TS=8.15,8.75,9.75; P0=posOf(base); aX=P0[13]+wd('a')/2; PD=posOf(list('I made you sop')); PU=posOf(list('I made you soup'))
RED=clay('red',hx('#e5484d'),.4); SQ=tube('sq',[((x-440)/100,-.05*math.sin(x*.30),0) for x in np.arange(P0[11],P0[15],3)],.032,RED,seg=12); SQ.parent=P; SQ.location=(0,(780-Y0-25)/100,.15)
CURM=mat('cur',VIO,.3,emit=.35,ecol=VIO); CUR=lib.rbox('cu',.10,.96,.14,.05,CURM,.03,8); CUR.parent=P
# ---- the keys
K={}; KW,KG,KH,KY=76,8,104,764
for (r,o),j in zip((('qwertyuiop',0),('asdfghjkl',42),('zxcvbnm',126)),range(3)):
    for i,c in enumerate(r): K[c]=(24+o+i*(KW+KG),KY+j*(KH+18),KW,KH,c,0)
K['shift']=(24,KY+2*(KH+18),110,KH,'⇧',1); K['del']=(746,KY+2*(KH+18),110,KH,'⌫',1); K['num']=(24,KY+3*(KH+18),150,KH,'123',1); K['sp']=(184,KY+3*(KH+18),500,KH,'space',0); K['send']=(694,KY+3*(KH+18),162,KH,'↑',1)

q_=[(x,y) for x,y in((-4.4,.46),(4.4,.46))][::-1]+[(-3.44-.96*math.sin(a),-6.84-.96*math.cos(a)) for a in np.linspace(math.pi/2,0,20)]+[(3.44+.96*math.sin(a),-6.84-.96*math.cos(a)) for a in np.linspace(0,math.pi/2,20)]
q_=[(-4.4,.46)]+q_[2:]+[(4.4,.46)]; mesh('tr',[(x,y,.006) for x,y in q_],[tuple(range(len(q_)))],[TRM],smooth=False).parent=P; mesh('hb',[],[])
slab(300,1506,280,12,6,.03,clay('hb',hx('#8d84a5')),.004)
kc=lambda k:(K[k][0]+K[k][2]/2,K[k][1]+K[k][3]/2); KO={}; KZ=.34
def icon(k,m):
    "shift, delete and send are drawn by us"
    E=empty('ic')
    def tb(p,c=False): o=tube('i',[(x,y,0) for x,y in p],.026,m,seg=12,cyc=c); o.parent=E
    if k=='send': tb([(0,-.20),(0,.20)]); tb([(-.16,.05),(0,.21),(.16,.05)])
    if k=='shift': tb([(0,.20),(.20,-.01),(.09,-.01),(.09,-.18),(-.09,-.18),(-.09,-.01),(-.20,-.01)],True)
    if k=='del': tb([(-.27,0),(-.11,.17),(.25,.17),(.25,-.17),(-.11,-.17)],True); tb([(-.02,.07),(.12,-.07)]); tb([(-.02,-.07),(.12,.07)])
    return E
for k,(x,y,w_,h_,t,d) in K.items():
    E=empty('k'); put(E,*kc(k),0); m=clay('k_'+k,MODC if d else KEYC,.42); lm=mat('l_'+k,INKC,.5); o=lib.rbox('key',w_/100,h_/100,KZ,.18,m,.075,10); o.parent=E; lab=icon(k,lm) if k in('shift','del','send') else word(t,.38 if k=='sp' else .40 if k=='num' else .52,lm,ex=.004,bev_=0.); lab.parent=E; lab.location=(0,0 if k in('shift','del','send') else -.13 if len(t)>1 else -.15,KZ+.004)
    KO[k]=(E,lab,m.node_tree.nodes['Principled BSDF'].inputs['Base Color'],lm.node_tree.nodes['Principled BSDF'].inputs['Base Color'],MODC if d else KEYC)
POP=empty('pop'); POP.parent=P; o=lib.rbox('pp',1.24,1.30,.16,.28,WHM,.06,12); o.parent=POP; o.location=(0,.65,0); o=word('u',.84,INK); o.parent=POP; o.location=(0,.42,.165)
# ---- the finger: one glossy ball
BM=mat('ball',VIO,.16,coat=1.,coat_r=.04,sss=.15); BALL=lathe('ball',[(.47*math.sin(q),-.47*math.cos(q)) for q in np.linspace(0,math.pi,40)],m=BM,seg=96,sharp=80); BALL.parent=P
RM=mat('ring',(1,1,1),.4,emit=.25,ecol=(1,1,1)); RP=mat('rip',VIO,.4); th=np.linspace(0,2*math.pi,97); circ=lambda m,r:tube('rg',[(math.sin(q),math.cos(q),0) for q in th],r,m,seg=12)
HR=circ(RM,.075); HR.parent=P; RIP=circ(RP,.05); RIP.parent=P
# ---- time: the same clock as the approved draft
MT=[0,.55,1.85,2.9,7.0,9.5,12.35]; Mt=[0,.85,2.55,3.5,7.6,9.6,12.45]; warp=lambda T:float(np.interp(T,MT,Mt)) if T<=12.35 else T+.1
TAP=[.85,1.75,2.55]; HOLD,REL=4.15,7.65
def ct(t):
    if t<TAP[0]+.04: return P0[15]+4
    if t<TAP[1]+.04: return P0[11]-6
    if t<TAP[2]+.04: return P0[15]+4
    if t<5.5: return P0[10]
    if t<TD+.05: return P0[10]+(P0[15]+10-P0[10])*S(t,5.5,6.6)-(P0[15]+10-P0[14])*S(t,6.75,7.3)
    return PU[13] if t<TU+.05 else PU[14]
CS=[]; x,v=ct(0),0.
for i in range(int(14*60)):
    t=i/60; k=70 if 5.4<t<7.7 else 420; f=k*(ct(t)-x)-2*math.sqrt(k)*.72*v; v+=f/60; x+=v/60; CS.append((x,v))
sp,dl,ku,sn=map(kc,('sp','del','u','send'))
F=[(0,760,960,1),(.72,aX+6,Y0+50,.5),(.85,aX+6,Y0+50,0),(.98,aX+6,Y0+50,0),(1.3,aX+70,Y0+120,1),(1.63,aX-8,Y0+50,.5),(1.75,aX-8,Y0+50,0),(1.86,aX-8,Y0+50,0),(2.15,aX+50,Y0+90,.9),(2.45,aX,Y0+50,.5),(2.55,aX,Y0+50,0),(2.72,aX,Y0+50,0),(3.1,aX-40,Y0+110,1),(3.9,sp[0]-130,sp[1],.8),(HOLD,sp[0]-130,sp[1],0),(5.5,sp[0]-130,sp[1],0),(6.6,sp[0]+190,sp[1],0),(6.75,sp[0]+192,sp[1],0),(7.3,sp[0]+130,sp[1],0),(REL,sp[0]+130,sp[1],0),(7.9,dl[0]-60,dl[1]+60,.8),(TD-.03,*dl,0),(TD+.1,*dl,0),(8.45,ku[0]+60,ku[1]+110,.9),(TU-.03,*ku,0),(TU+.12,*ku,0),(9.3,sn[0]-60,sn[1]-90,1),(TS-.03,*sn,0),(TS+.12,*sn,0),(10.5,1130,1500,1.6),(20,1130,1500,1.6)]
def fin(t):
    for a,b in zip(F,F[1:]):
        if t<=b[0]: u=S(t,a[0],b[0]); return [L(a[j],b[j],u) for j in(1,2,3)]
HITS=[(TAP[0],aX,Y0+42,1),(TAP[1],aX,Y0+42,1.2),(TAP[2],aX,Y0+42,1.5),(HOLD,sp[0]-130,sp[1],1.3),(TD,*dl,.9),(TU,*ku,.9),(TS,*sn,1.2)]
osc=lambda t,h,f=17.,z=6.:0. if t<h else math.exp(-(t-h)*z)*math.sin((t-h)*f)
def press(k,t):
    q={'sp':(HOLD,REL),'del':(TD,TD+.12),'u':(TU,TU+.14),'send':(TS,TS+.14)}.get(k); return S(t,q[0]-.03,q[0]+.05)*(1-B(t,q[1],.3)) if q else 0.
show=lambda E,on:[setattr(o,'hide_render',not on) for o in(E,*E.children_recursive)]
cam=camera(85); aimq=lambda a,b:(Vector(b)-Vector(a)).to_track_quat('-Z','Y'); TILT=math.radians(24)
def frame(T):
    t=warp(T); fx,fy,fz=fin(t); cx,cv=CS[min(len(CS)-1,round(t*60))]; rx=ry=dz=0.
    for a,x,y,g in HITS: o=osc(t,a)*g; ry+=o*(x-440)/440*2.2; rx+=o*(y-900)/700*1.2; dz-=o*.05
    ry+=math.sin(t*.9)*.9+(S(t,5.5,6.6)-S(t,6.75,7.9))*1.6; P.rotation_euler=(math.radians(-rx),math.radians(ry),0); P.location=(0,.04*math.sin(t*1.3),.10+dz)
    push=S(t,4.6,6)-S(t,7.7,9); c0=1-S(T,2.45,3.25); W_=(10.8-.30*push)*(1-c0)+(7.7-.12*T)*c0; D=40.; tx,ty=(-.15*c0,(1.62+.1*push)*(1-c0)+2.95*c0); c=(tx+.25*math.sin(t*.35),ty-D*math.sin(TILT),D*math.cos(TILT)); cam.location=c; cam.rotation_quaternion=aimq(c,(tx,ty,0)); cam.data.lens=36*D/(W_*16/9)
    pad=S(t,4.55,5.1)*(1-S(t,REL,REL+.5))
    for k,(E,lab,cb,cl,c0) in KO.items():
        x,y=kc(k); pr=press(k,t); d=math.hypot(x-sp[0]+130,y-sp[1]); fd=S(t,4.5+d/1900,4.72+d/1900)*(1-S(t,REL+d/2200,REL+.25+d/2200)); wv=math.sin(math.pi*C((t-4.45-d/1900)/.35))*.11+math.sin(math.pi*C((t-REL-d/2200)/.3))*.07
        near=pad*math.exp(-(math.hypot(x-fx,y-fy)/170)**2); E.location[2]=wv-.20*pr; col=lerp(c0,hx('#b3a2ee'),C(near*.75+pr*(.55 if k=='sp' else .9 if k=='send' else .4))); cb.default_value=(*col,1); cl.default_value=(*lerp(INKC,col,fd),1); show(lab,fd<.97)
    # the finger and its rings
    zt=.20 if fy<740 else KZ-.16; BALL.location=((fx-440)/100,(780-fy)/100,zt+.38+1.5*fz); sq=1-.16*S(1-fz,.9,1); BALL.scale=(1/math.sqrt(sq),1/math.sqrt(sq),sq); BALL.hide_render=t>10.5
    on=HOLD<t<REL; HR.hide_render=not on
    if on: HR.location=((fx-440)/100,(780-fy)/100,KZ-.10); HR.scale=(.72,.72,1); HR.data.bevel_factor_end=max(.01,C((t-HOLD)/.6)); HR.data.bevel_factor_mapping_end='SPLINE'
    RIP.hide_render=True
    for a,x,y,g in HITS:
        u=(t-a)/.5
        if 0<u<1: RIP.hide_render=False; RIP.location=((x-440)/100,(780-y)/100,.18 if y<740 else KZ+.06); RIP.scale=(.5+.55*u,)*2+(1,); RIP.data.bevel_depth=.055*(1-u)+.001
    # the letters
    sent=t>TS+.05; show(B2,sent); up=S(t,TS+.05,TS+.55); bu=B(t,TS+.05,.55); scr=1.26*S(t,10.0,10.5); CH.location=(0,scr,0)
    at(B1,40,L(404,252,S(t,TS-.05,TS+.22))); B1.scale=(1,1,1); show(B1,scr<.35); at(B2,52+10*up,L(Y0-30,378,bu),.25*math.sin(math.pi*up)+.02)
    for key,o in LT.items():
        o.hide_render=sent
        if key=='a':
            o.hide_render=t>TD+.5; x,y,z,r=aX,0.,0.,0.; sh=sum(osc(t,a+.12,34,5)*10 for a in TAP); g=S(t,6.9,7.4)
            AM.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*lerp(INKC,VIO,g),1); i=13
            if t>TD: u=C((t-TD)/.5); o.location=((aX-10*u-440)/100,(780-Y0)/100+1.25*(1-(1-u)**2),.14+.9*u); o.rotation_euler=(0,0,.35*u); o.scale=(max(.01,1-u**2.5),)*3; continue
            c=aX; xx=aX+sh; rot=-math.radians(sh*1.3); scl=1.
        elif key=='u':
            o.hide_render=sent or t<TU; u=S(t,TU,TU+.3); c=PU[13]+wd('u')/2; xx=L(ku[0],c,u); rot=0.; scl=.5+.5*B(t,TU,.45); i='u'
        else:
            i=key; c=P0[i]+wd(base[i])/2; rot=0.; scl=1.
            if i==14: c=L(P0[14],PD[13],B(t,TD,.3)) if t<TU else L(PD[13],PU[14],B(t,TU,.3)); c+=wd('p')/2
            xx=c
        xx+=(13*C((c-cx)/14) if c>cx else -9*C((cx-c)/14)); near=math.exp(-((cx-c)/38)**2); z=.13+near*(.42 if 5.4<t<7.7 else .08); y=near*(.14 if 5.4<t<7.7 else .04)
        for a in TAP: dd=abs(c-aX); q=osc(t,a+dd/1400,22,8)*math.exp(-dd/220); z+=max(0,.16*q); y-=.10*q
        if key=='u': y+=(Y0-ku[1]-30)/100*(1-S(t,TU,TU+.3)); z+=1.1*math.sin(math.pi*C((t-TU)/.3))
        o.location=((xx-440)/100,(780-Y0)/100+y,z); o.rotation_euler=(0,0,rot); o.scale=(scl,)*3
    SQ.hide_render=t>TU; SQ.data.bevel_factor_mapping_end='SPLINE'; SQ.data.bevel_factor_end=max(.01,1-S(t,TU-.15,TU))
    hop=sum(math.sin(math.pi*C((t-a-.04)/.3)) for a in TAP); bl=1. if 5<t<TS or abs(cv)>20 or math.sin(t*6.5)>-.5 else .0
    CUR.hide_render=sent or bl==0; CUR.location=((cx-440)/100,(780-Y0+29)/100+.08*hop,.13+.45*hop+.25*pad); CUR.rotation_euler=(0,0,C(cv/90,-6,6)*math.pi/180); CUR.scale=(1+min(.5,abs(cv)/2600),1+.16*pad,1)
    pu=S(t,TU-.14,TU-.03)*(1-S(t,TU+.02,TU+.12)); show(POP,pu>.35); POP.location=((ku[0]-440)/100,(780-K['u'][1]+14)/100,.5); POP.scale=(max(.01,pu),)*3
    ty_=10.35<t<11.0; show(B4,ty_); at(B4,40,395+scr*100); B4.scale=(max(.01,B(t,10.35,.35)),)*3
    for i,o in enumerate(DOTS): o.location=(.5+i*.45,.10*max(0,math.sin(t*9-i*.8)),.26+.16*max(0,math.sin(t*9-i*.8)))
    show(B3,t>=11.0); at(B3,40,395+scr*100); q=B(t,11.0,.4); B3.scale=(max(.01,q),)*3; BW.location=(3.22,-.10,.17+.5*math.sin(math.pi*C((t-11.15)/.35))+.16*math.sin(math.pi*C((t-12.05)/.3))); BW.scale=(.98,)*3; BW.rotation_euler=(.10*osc(t,11.5,14,4)+.22,.16*osc(t,11.5,12,4),0)
    for i,o in enumerate(SPN): u=(t*.7+i*.37)%1; o.location=(-.2+i*.2,0,.46+.45*u); o.scale=(1+.4*u,1,max(.01,math.sin(math.pi*u))*.9)
def shot(t,p): s.frame_set(round(t*FPS)); frame(t); s.render.filepath=p; bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    a=ARGV; out=os.environ.get('BL_OUT','/tmp/bl')
    if a[1]=='still': D=out+'/zstill'; shutil.rmtree(D,ignore_errors=True); pct=int(a[3]); spp=int(a[4]) if len(a)>4 else 8; jobs=[(float(x),f'{D}/t{float(x):06.2f}.png') for x in a[2].split(',')]
    else: D=out+'/fr_sb'; pct=int(os.environ.get('BL_PCT','100')); spp=int(a[4]); jobs=[(f/FPS,f'{D}/f{f:04d}.png') for f in range(int(a[2])+int(a[5]),min(int(a[3]),N_),int(a[6]))]
    os.makedirs(D,exist_ok=True); s.render.resolution_percentage=pct; s.cycles.samples=spp
    for t,p in jobs:
        if os.path.exists(p): continue
        t0=time.time(); shot(t,p); print('FR',p[-9:-4],round(time.time()-t0,2),flush=True)
