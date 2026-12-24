# ------------------------------------------------------------------ what comes back on the cord
def hang(name,x,y,z,tilt=0,yaw=0,lean=0): e=empty(name,SW); e.location=(x,y-0,z-ZP); e.rotation_euler=(math.radians(lean),math.radians(tilt),math.radians(yaw)); e['b']=(lean,tilt,yaw); return e
def ringw(name,r,w,m,parent,loc,rot): # split ring: two turns of wire
    t=np.linspace(0,2*math.pi*1.93,120); o=curves(name,[np.c_[r*np.cos(t),r*np.sin(t),(t/(2*math.pi)-1)*w*1.9]],w,m,parent,3); o.location=loc; o.rotation_euler=rot; return o
wire=mat('wire',(.72,.71,.69),.28,1.)
# hostel bed tag: engraved green laminate, pale letters, rubbed edges
BT=hang('bedE',-.24,-1.12,ZK-.32,13,-10,-3)
gr=mat('laminate',(.008,.040,.029),.38,0,coat=.25,coat_r=.25); k=N(gr); o=objc(k); s=k.n('ShaderNodeSeparateXYZ',{'Vector':o}).outputs
v=k.n('ShaderNodeCombineXYZ',{0:k.math('ADD',k.math('DIVIDE',s[0],2.5),.5),1:k.math('ADD',k.math('DIVIDE',s[2],3.75),1.0)}).outputs[0]
q=k.n('ShaderNodeSeparateColor',{'Color':img(k,'bed',v,True,'CLIP').outputs[0]}).outputs; a=attr(k); front=k.math('GREATER_THAN',k.n('ShaderNodeSeparateXYZ',{'Vector':k.n('ShaderNodeTexCoord').outputs['Normal']}).outputs[1],-.5); f=k.math('MULTIPLY',q[0],k.math('SUBTRACT',1.,front))
scv=k.n('ShaderNodeSeparateColor',{'Color':img(k,'scr',mapping(k,o,(.2,.2,.2)),True,proj='BOX').outputs[0]}).outputs
c=mixc(k,k.math('MULTIPLY',a[0],.6),(.008,.040,.029),(.07,.15,.11)); c=mixc(k,k.math('MULTIPLY',scv[0],.35),c,(.16,.25,.2)); c=mixc(k,f,c,(.72,.64,.46)); k.l(c,k.b.inputs['Base Color']); k.l(k.math('ADD',.26,k.math('MULTIPLY',scv[1],.30)),k.b.inputs['Roughness']); k.bump(k.math('SUBTRACT',k.math('MULTIPLY',scv[0],-.12),q[0]),.8,.02)
bt=solid('bedtag',lambda x,y,z:ss(F.box(x,y,z,(0,0,-1.72),(1.25,.15,1.87),.06)*.0+np.maximum(F.box(x,y*0,z,(0,0,-1.72),(1.25,1,1.87),.42),np.abs(y)-.10)-.045,F.cyl(np.hypot(x,z+.36),y,.19,.6,.01),.05),(-1.4,-.3,-3.8),(1.4,.3,.35),RV,gr,.05,.0015); bt.parent=BT; bt.location=(0,-.05,-.55)
ringw('bedr',.44,.038,wire,BT,(0,0,-.42),(math.pi/2,0,math.radians(62)))
steelb=metal('steelb',(.90,.89,.86),(.50,.49,.475),(.13,.115,.10),.30,.50,.30,1.2,.0025)
# car key: moulded grip, steel blade
CK=hang('carE',.42,-.74,ZK-.30,-17,14,-2)
pla=mat('plastic',(.018,.018,.020),.42,0,spec=.5); k=N(pla); k.bump(k.n('ShaderNodeTexNoise',{'Vector':objc(k),'Scale':38.,'Detail':2.}).outputs[0],.35,.006); a=attr(k); sv=k.n('ShaderNodeSeparateColor',{'Color':img(k,'scr',mapping(k,objc(k),(.16,.16,.16)),True,proj='BOX').outputs[0]}).outputs; k.l(mixc(k,k.math('ADD',k.math('MULTIPLY',a[0],.5),k.math('MULTIPLY',sv[0],.25)),(.018,.018,.020),(.09,.088,.085)),k.b.inputs['Base Color']); k.l(k.math('ADD',.30,k.math('MULTIPLY',sv[1],.30)),k.b.inputs['Roughness'])
def f_head(x,y,z):
    w=1.02-.20*np.clip((-z-1.4)/1.8,0,1)+.0*z; q0=np.abs(x)-(w-.45); q1=np.abs(z+1.55)-(1.62-.45); d2=np.sqrt(np.maximum(q0,0)**2+np.maximum(q1,0)**2)+np.minimum(np.maximum(q0,q1),0)-.45
    th=.34-.10*np.clip((np.abs(x)/1.1)**2,0,1); d=su(d2,np.abs(y)-th,-.0+.16)*0+np.where(True,-su(-d2,-(np.abs(y)-th),.20),0)
    d=ss(d,F.cyl(np.hypot(x*.55,z+.42),y,.20,.9,.05),.06); d=ss(d,np.abs(np.hypot(y,0)-.0)-.012+np.maximum(-.03-d,0)*1.5,.012)
    for zc,hz in((-1.32,.30),(-2.06,.30)):
        b=F.box(x,y,z,(0,-.33,zc),(.50,.06,hz),.05); g=F.box(x,y,z,(0,-.36,zc),(.545,.10,hz+.045),.05); d=su(ss(d,g,.01),b,.008)
        lk=np.minimum(F.box(x,y,z,(0,-.39,zc-.07),(.12,.03,.085),.01),np.maximum(np.hypot(np.hypot(x-(0 if zc>-2 else .07),z-zc-.03)-.085,y+.39)-.026,-(z-zc-.02))); d=su(d,lk,.01)
    return d
hd=solid('head',f_head,(-1.2,-.6,-3.3),(1.2,.6,.2),RV,pla,.05); hd.parent=CK; hd.location=(0,0,-.30)
def f_blade(x,y,z):
    d=F.box(x,y,z,(0,0,-4.6),(.40,.120,1.75),.035); d=su(d,F.box(x,y,z,(0,0,-3.2),(.47,.185,.20),.04),.04)
    ay=np.abs(y); cl=.13*np.sin(z*2.9+.4)+.05*np.sin(z*6.1); tr=np.maximum(np.abs(x-cl+.02)-.105,np.maximum(.058-ay,np.maximum(z+3.52,-(z+6.02)))); d=ss(d,tr,.012)       # milled wave track, flat floor
    for sd,ph in((1,.0),(-1,1.9)): d=ss(d,np.maximum(np.maximum(.315+.035*np.sin(z*5.2+ph)-sd*x,.080-ay),z+3.62),.012)       # side-cut ledges
    tip=(z+6.35)*-.8+np.abs(x)*.6-.12; return np.maximum(d,tip)
    # wv=.10*np.sin(z*3.4)+.04*np.sin(z*7+1); g=np.maximum(np.abs(x-wv)-.10,.035-np.abs(y)); g=np.maximum(g,-(z+6.05)); d=ss(d,np.maximum(g,z+3.55),.015); tip=(z+6.35)*-.8+np.abs(x)*.6-.12; return np.maximum(d,tip)
bl=solid('blade',f_blade,(-.55,-.3,-6.6),(.55,.3,-2.9),RV,steelb,.05); bl.parent=CK; bl.location=(0,0,-.30)
CK.scale=(.88,)*3; ringw('carr',.46,.036,wire,CK,(0,0,-.40),(math.pi/2,0,math.radians(70)))
# ------------------------------------------------------------------ the baby shoe, really knitted
cream=yarnm('cream',(.53,.42,.285),(.40,.30,.195),.9,.35,9,False); honey=yarnm('honey',(.56,.30,.095),(.42,.20,.055),.9,.35,9,False); wfz=mat('wfz',(.80,.68,.50),.9); wback=mat('wback',(.40,.205,.066),1.)
def S_shoe(u,v):
    "sock tube: toe -> heel fan -> cuff. X toe to heel, Z up, Y across"
    L1,LF,L2=1.75,2.55,1.25; tot=L1+LF+L2; s=np.asarray(v)*tot; th=2*math.pi*np.asarray(u); s=np.maximum(s,0.0); px,pz=1.95,1.98; ph=np.clip((s-L1)/LF,0,1)*math.pi/2
    outr=1.95+.62*np.sin(2*ph)**1.5; outr=np.where(s<L1,1.95,outr); inr=.12+0*s
    X=np.where(s<L1,.12+s*(px-.12)/L1,px); topz=np.where(s<L1,pz-.12-.30*(1-np.clip(s/L1,0,1))**1.3*1.6,pz)
    cl=np.sqrt(np.clip(1-(1-np.clip(s/1.0,0,1))**2,0.0004,1)); up=np.clip((s-L1-LF),0,None)
    a=np.where(s<L1,topz/2,(outr-inr)/2); b=np.where(s<L1,1.12+.06*np.sin(s),1.14-.04*np.sin(2*ph)+.03*up); a=a*(.04+.96*cl); b=b*(.03+.97*cl)
    cm=np.where(s<L1,topz/2,(inr+outr)/2)     # distance of the tube centre below / behind the pivot
    dr=np.stack([np.sin(ph),0*ph,-np.cos(ph)],-1)     # pivot -> outer
    cx=np.where(s<L1,X,px+dr[...,0]*cm); cz=np.where(s<L1,topz-a-(1-cl)*.35,pz+dr[...,2]*cm); cz=cz+up; C=np.stack([cx,0*cx,cz],-1)
    n_=.86; ct=np.sign(np.cos(th))*np.abs(np.cos(th))**n_; st=np.sign(np.sin(th))*np.abs(np.sin(th))**n_
    p=C-(a*ct)[...,None]*dr; p[...,1]+=b*st; n=-(np.cos(th)/np.maximum(a,.2))[...,None]*dr; n[...,1]+=np.sin(th)/np.maximum(b,.2); n/=np.linalg.norm(n,axis=-1)[...,None]
    t=np.clip(1-s/.8,0,1); k_=np.clip(up/L2,0,1); p=p+n*(k_**1.5*(.10+.045*np.sin(3*th+1.)+.022*np.sin(5*th+2.2)))[...,None]; p[...,2]+=k_*(.05*np.sin(2*th+.6)+.012*np.sin(7*th)); n=n*(1-.6*t)[...,None]; n[...,0]-=t*.8; n/=np.linalg.norm(n,axis=-1)[...,None]; return p,n
def shoe(name):
    E=empty(name); knit(name,S_shoe,30,34,[cream,honey],wfz,E,yr=.060,ply=2,amp=.055,fuzz=500,cols=lambda r:1 if r>=29 else 0,rib=lambda r:r>=29,pts=12)
    nu,nv=60,70; U,V=np.meshgrid(np.arange(nu)/nu,np.linspace(.012,.985,nv)); p,n=S_shoe(U.ravel(),V.ravel()); p=p-n*(.075-.045*(V.ravel()>.80))[:,None]; f=[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(nv-1) for i in range(nu)]+[tuple(range(nu))]
    o=mesh(name+'b',p,f,[wback],sharp=180); o.parent=E
    # drawn cord round the ankle with a small bow at the front
    w=[S_shoe(np.array([q]),np.array([.80]))[0][0]+S_shoe(np.array([q]),np.array([.80]))[1][0]*.10 for q in np.linspace(0,1,40)]; rope(name+'d',w,.062,honey,wfz,E,3,3,.4,.03,20,21,.08)
    a=np.array(w[0]); 
    for sg in(-1,1):
        rope(name+f'l{sg}',[a,a+(-.25,.35*sg,.18),a+(-.42,.80*sg,.02),a+(-.40,.72*sg,-.32),a+(-.18,.25*sg,-.12),a],.055,honey,wfz,E,3,3,.4,.03,20,23+sg,.08); rope(name+f't{sg}',[a,a+(-.30,.18*sg,-.22),a+(-.52,.42*sg,-.62),a+(-.60,.50*sg,-.98)],.055,honey,wfz,E,3,3,.4,.03,60,26+sg,.12)
    return E
SH=hang('shoeE',.95,-1.85,ZK-.36,-12,0,0); sh1=shoe('shoe'); sh1.parent=SH; sh1.scale=(.86,)*3; HP=Vector((3.80,0,3.05))
rs=Euler((0,math.radians(-34),math.radians(24)),'XYZ'); sh1.rotation_euler=rs; YL=2.02; sh1.location=Vector((0,0,-YL))-rs.to_matrix()@(HP*.86)
rope('shy',[(-.55,.80,.22),(-.09,.02,-.12),(-.05,0,-.7),(0,0,-YL-.05),(.05,0,-.7),(.09,.02,-.12),(-.50,.85,.22)],.05,honey,wfz,SH,3,3,.4,.03,20,30,.08)
# ------------------------------------------------------------------ the paper tag
PT=hang('tagE',.32,-.66,ZK-.34,0,31,0); TW,THT=4.7,7.77; pp=mat('paper',(.8,.7,.5),.82,0,sheen=.1); k=N(pp); o=k.n('ShaderNodeVertexColor',layer_name='rest').outputs[0]; s=k.n('ShaderNodeSeparateColor',{'Color':o}).outputs; v=k.n('ShaderNodeCombineXYZ',{0:s[0],1:s[2]}).outputs[0]
c=img(k,'paper',v,ext='EXTEND').outputs[0]; bk_=img(k,'paper',mapping(k,v,(-1.,.12,1.),(1.,.86,0)),ext='EXTEND').outputs[0]; isb=k.math('GREATER_THAN',s[1],.5); k.l(mixc(k,isb,c,bk_),k.b.inputs['Base Color']); k.bump(img(k,'paper_h',v,True,'EXTEND').outputs[0],.55,.012)
def f_tag(x,y,z):
    d=np.maximum(np.abs(x)-TW/2,np.maximum(z-.75,-(z+THT-.75))); d=np.maximum(d,(np.abs(x)+z-.75-TW/2+1.05)*.707); d=np.maximum(d,np.abs(y)-.028); return np.maximum(d,.20-np.hypot(x,z))
def bend(o,rest=False):
    n=len(o.data.vertices); co=np.empty(n*3,'f4'); o.data.vertices.foreach_get('co',co); co=co.reshape(-1,3)
    if rest: a=o.data.color_attributes.new('rest','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.c_[co[:,0]/TW+.5,co[:,1]>0,(co[:,2]-.75+THT)/THT,np.ones(n)].astype('f4').ravel())
    x,z=co[:,0],co[:,2]; co[:,1]+= .10*(x/2.35)**2*1.2-.22*np.clip((-z-3)/4,0,1)**2+.05*np.sin(z*.9+x*.6)-.18*np.clip((x-z*.35-3.2)/1.4,0,1)**2; o.data.vertices.foreach_set('co',co.ravel()); o.data.update()
tg=solid('tag',f_tag,(-2.5,-.09,-7.2),(2.5,.09,.9),.022,pp,.04); bend(tg,True); tg.parent=PT; tg.location=(0,0,-1.25)
eye=mat('eyelet',(.42,.24,.10),.7); er=solid('eye',lambda x,y,z:np.maximum(np.maximum(np.hypot(x,z)-.46,.19-np.hypot(x,z)),np.abs(y)-.050),(-.6,-.1,-.6),(.6,.1,.6),.014,eye,.04); bend(er); er.parent=PT; er.location=(0,0,-1.25)
tw=yarnm('twine',(.62,.47,.28),(.44,.31,.16),.9,.2,22); twf=mat('twf',(.66,.52,.33),.9)
rope('twn',[(.02,.80,.20),(-.12,.10,-.02),(-.14,-.05,-.55),(-.07,-.12,-1.02),(0,.0,-1.40),(.07,.12,-1.05),(.14,.05,-.55),(.10,.12,-.02),(-.02,.82,.20)],.052,tw,twf,PT,2,4,.35,.03,60,31,.12)
