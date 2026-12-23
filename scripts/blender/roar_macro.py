from roar_world import *; import lib
def macro(M):
    r=empty('mac'); cut=plane((0,-1,0),.0)
    head=ell((0,0,0),(1.0,.92,.96)); noz=cap((.5,0,-.10),(1.35,0,-.22),.62,.46); st=cap((-.22,0,-.6),(-.42,0,-3.6),.36,.33)
    f=U(.5,U(.45,head,noz),st)
    openr=cap((.55,0,-.11),(2.2,0,-.34),.33); vent=rbox((-.40,0,.86),(.26,.16,.30),.06,rot('y',-24))
    sh=sub(.01,sub(.02,sub(.03,f,off(f,-.095)),openr),vent); sculpt('shell',inter(.012,sh,cut),(-1.3,-.05,-4.1),(2.1,1.1,1.2),.014,M['pearl'],r)
    F=empty('front',r); sculpt('shellF',inter(.012,sub(.03,sub(.02,sub(.03,f,off(f,-.095)),openr),vent),plane((0,1,0),0.)),(-1.3,-1.1,-4.1),(2.1,.05,1.2),.018,M['pearl'],F); m0=lib.rbox('ventF',.44,.40,.05,.08,M['mesh'],.01); m0.parent=F; m0.location=(-.42,.02,.83); m0.rotation_euler=(0,math.radians(-24),0)
    e=empty('tipax',r); e.location=(1.30,0,-.215); e.rotation_euler=(0,math.radians(98),0)
    from scipy.interpolate import splprep,splev
    pr=np.array([(.465,-.04),(.54,-.05),(.66,-.13),(.86,-.05),(.99,.22),(.97,.46),(.84,.74),(.62,.92),(.44,.95),(.355,.87),(.365,.76),(.45,.60),(.465,.1),(.465,-.04)])
    tc,_=splprep(pr.T,s=0,per=1); px,pz=splev(np.linspace(0,1,150)[:-1],tc)
    TP=list(zip(map(float,px),map(float,pz))); lathe('mtip',TP,a0=0,a1=180,m=M['sil'],sharp=50,seg=200).parent=e
    ef=empty('tipF',F); ef.location=e.location; ef.rotation_euler=e.rotation_euler; lathe('mtipF',TP,a0=180,a1=360,m=M['sil'],sharp=50,seg=200).parent=ef
    # meaning: half ring opened toward the camera
    bpy.data.objects['mtip'].rotation_euler=(0,0,0)
    d=empty('drv',r); d.location=(.10,0,-.03); d.rotation_euler=(0,math.radians(98),0)
    cu=mat('copper',(.90,.36,.12),.22,1); mem=mat('mem',(.93,.55,.22),.28,.0,coat=1.,sss=.2); gold=mat('gold',(.95,.62,.22),.2,1); pcb=mat('pcb',(.012,.10,.09),.35,coat=.6); chip=mat('chip',(.02,.02,.025),.3)
    k=dict(a0=0,a1=180,sharp=40)
    steel=mat('steel',(.30,.31,.34),.28,1); red=mat('red',(.70,.05,.03),.3,coat=1.)
    lathe('mag2',[(0,-.40),(.29,-.40),(.29,-.12),(0,-.12)],m=red,bevel=.01,**k).parent=d
    lathe('mag',[(0,-.42),(.52,-.42),(.52,-.02),(.44,-.02),(.44,-.36),(.30,-.36),(.30,-.43),(0,-.43)],m=steel,bevel=.012,**k).parent=d
    mv=empty('mv',d)
    lathe('coil',[(.335,-.22),(.405,-.22),(.405,.06),(.335,.06)],m=cu,**k).parent=mv
    lathe('memb',[(0,.16),(.12,.15),(.24,.09),(.34,.06),(.44,.07),(.55,.16),(.64,.12),(.70,.06),(.70,.03),(.64,.09),(.55,.13),(.44,.04),(.34,.03),(.24,.06),(.12,.12),(0,.13)],m=mem,seg=160,**k).parent=mv
    lathe('ring',[(.68,-.10),(.76,-.10),(.76,.10),(.68,.10)],m=gold,bevel=.01,**k).parent=d
    lathe('pole',[(0,-.10),(.29,-.10),(.29,.0),(0,.0)],m=steel,bevel=.012,**k).parent=d
    # the ear around it, cut the same way: canal and eardrum
    out=U(.5,rbox((5.3,0,-.7),(3.35,3.,6.5),1.1),ell((2.05,.3,2.5),(.62,1.2,1.15)),ell((2.1,.3,-3.3),(.6,1.2,1.0)))
    can=U(.35,cap((1.4,0,-.21),(2.5,0,-.40),.96,.80),cap((2.4,0,-.38),(4.3,0,-.56),.80,.70)); fl=ell((1.35,0,-.21),(1.1,1.5,1.25))
    ES=mat('earskin',(.50,.20,.11),.45,sss=.12); EC=mat('eardrum',(.93,.62,.50),.3,sss=.2,coat=.7)
    sculpt('earcut',inter(.02,sub(.06,sub(.35,out,fl),can),cut),(1.2,-.05,-7.4),(8.8,2.2,6),.022,ES,r)
    dz=lambda r_: .02-.20*(1-(r_/.84)**2)**1.5 if r_<.84 else .02
    dp=[(q,dz(q)) for q in np.linspace(0,.84,24)]; dr=lathe('drum',dp+[(q,z_+.07) for q,z_ in dp[::-1]],m=EC,seg=160,**k); dr.parent=r; dr.location=(4.15,0,-.545); dr.rotation_euler=(0,math.radians(95),0)
    # microphone right under the vent, with its mesh
    m=empty('mic',r); m.location=(-.36,.12,.72); m.rotation_euler=(0,math.radians(-24),0)
    o=lib.rbox('micb',.40,.30,.16,.05,gold,.02,z0=-.20); o.parent=m; o=lathe('mich',[(0,-.035),(.075,-.035),(.075,-.03),(0,-.03)],m=chip); o.parent=m; H=0
    o=lib.rbox('mice',.50,.36,.03,.05,pcb,.008,z0=-.235); o.parent=m
    for i in range(9):
        for j in range(4): 
            q=tube('mw',[(-.24+.06*i,-.14,.12),(-.24+.06*i,.14,.12)],.008,M['mesh']); q.parent=m
            if i<5: q=tube('mw2',[(-.25,-.12+.06*i,.125),(.25,-.12+.06*i,.125)],.008,M['mesh']); q.parent=m
            break
    # board + battery down the stem
    b=empty('brd',r); b.location=(-.30,.10,-1.02); b.rotation_euler=(math.radians(90),math.radians(-3.8),0)
    o=lib.rbox('pc',.44,.95,.035,.05,pcb,.008); o.parent=b
    for x,y,w,h,mm in((0,.18,.27,.27,chip),(-.10,-.16,.13,.10,chip),(.10,-.14,.11,.15,M['chrome']),(-.12,-.34,.07,.07,gold),(.02,-.33,.07,.07,gold),(.14,-.34,.07,.07,gold)):
        o=lib.rbox('cp',w,h,.055,.012,mm,.008,z0=.035); o.location=(x,y,0); o.parent=b
    bt=lathe('batt',[(0,-.95),(.21,-.95),(.225,-.92),(.225,.88),(.20,.92),(.10,.93),(.10,.97),(0,.97)],m=mat('batt',(.05,.33,.42),.25,.3,coat=1.),sharp=40); bt.parent=r; bt.location=(-.40,.12,-2.62); bt.rotation_euler=(0,.067,0)
    for z in(.72,-.75): o=lathe('bb',[(.226,-.03),(.231,-.03),(.231,.03),(.226,.03)],m=gold); o.parent=bt; o.location=(0,0,z)
    wr=spline([0,.35,.7,1],[(-.42,.05,.52),(-.62,.02,.1),(-.50,.02,-.35),(-.36,.05,-.62)]); tube('w1',[wr(q) for q in np.linspace(0,1,40)],.022,cu).parent=r
    wr2=spline([0,.5,1],[(-.05,.06,-.45),(-.12,.02,-.60),(-.22,.05,-.70)]); tube('w2',[wr2(q) for q in np.linspace(0,1,20)],.022,cu).parent=r
    return dict(root=r,mv=mv,drum=dr,front=F)
