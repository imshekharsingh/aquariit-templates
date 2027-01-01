"""A word lock as wide as the picture: clever swaps, why they don't help, and three words instead."""
exec(open(HERE+POST+'/common.py').read())
X2={'dial','swaps','spring','three','blank'}; LENS.update({k:92 for k in X2}); XZ=(math.radians(90),0,0)
WD='Pa55w0rd!'; PL={2:'s',3:'s',5:'o'}; BW,BH=3.55,1.72; DX=.352; LZ=.95
BDL=[B('lb',(0,0,0),(BW,.55,BH),blue,'blue',.16),B('lw',(0,-.27,0),(BW-.22,.06,.98),glow,'',.04)]
def bow():
    cu=bpy.data.curves.new('bow','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.17; cu.bevel_resolution=6; cu.use_fill_caps=True; c=BH/2+.38
    P_=[(-.98,BH/2-.42)]+[(-.98*math.cos(math.pi*a/24),c+.98*math.sin(math.pi*a/24)) for a in range(25)]+[(.98,BH/2-.42)]; q=cu.splines.new('POLY'); q.points.add(len(P_)-1)
    for a,b in zip(q.points,P_): a.co=(b[0],.05,b[1],1)
    cu.materials.append(mid); return reg(link(bpy.data.objects.new('bow',cu)),'pale','bow')
SHK=[bow()]
sp=lambda i: WD[i] in'50!'
WHL=[B('wh',((i-4)*DX,-.33,0),(DX-.03,.10,.92),orange if sp(i) else glow,'orange' if sp(i) else '',.05) for i in range(9)]
LTR=[W3(c,((i-4)*DX,-.42,0),.56,white if sp(i) else dark,'' if sp(i) else 'navy') for i,c in enumerate(WD)]
WH2={i:B('wh',((i-4)*DX,-.33,0),(DX-.03,.10,.92),glow,'',.05) for i in PL}; LT2={i:W3(c,((i-4)*DX,-.42,0),.56,dark,'navy') for i,c in PL.items()}
# three wide blocks, one under the other: the lock grows with every word
TW=['mango','train','umbrella']; BLK=[[B('bk',(0,-.33,0),(BW-.30,.12,.66),blue if j==1 else glow,'blue' if j==1 else '',.07),W3(w,(0,-.43,0),.56,white if j==1 else dark,'' if j==1 else 'navy')] for j,w in enumerate(TW)]
BDT=[B('lb',(0,0,0),(BW,.55,2.50),orange,'orange',.16),B('lw',(0,-.27,0),(BW-.18,.06,2.26),glow,'',.04)]; DSH=[[B('ds',((i-2)*.42,-.43,-.12),(.28,.04,.07),white if j==1 else dark,'' if j==1 else 'navy') for i in range(5)] for j in range(3)]
bpy.context.view_layer.update(); ALX=BDL+SHK+WHL+LTR+list(WH2.values())+list(LT2.values())+sum(BLK,[])+BDT+sum(DSH,[]); V0=((-1.1,-13.5,4.3),(0,0,2.05))
def extra2(n,m):
    for o in MSK: o.hide_render=True
    hide(SHOP); hide(NB('pave')); look(*V0)
def pose2(n,u,t,k,C,rev,W_,show,walk):
    for o in ALX: rev.pop(pi_(o),None); o.hide_render=True
    def on(g,M): setg(g,M); [setattr(o,'hide_render',False) for o in g]
    def cam_(a,b,q): look(Vector(a[0]).lerp(Vector(b[0]),q),Vector(a[1]).lerp(Vector(b[1]),q))
    V1=((-.9,-12.7,3.3),(0,0,1.34)); VS=((-1.1,-15.0,4.0),(0,0,1.66)); V2=((-1.2,-17.6,4.5),(0,0,1.80)); VB=((-1.2,-17.6,4.9),(0,0,1.99)); sg=lambda a,f=18,d=5: math.sin((u-a)*f)*math.exp(-d*(u-a)) if u>a else 0
    def roll(i,M,a,plain):                                     # wheel i turns from one sign to the other at second a
        q=min(1,max(0,(u-a)/.26)); first=q<.5; z=abs(math.cos(math.pi*q)); z=max(.06,z); S=mathutils.Matrix.Diagonal((1,1,z,1)); other=first!=plain
        g=[WHL[i],LTR[i]] if other else [WH2[i],LT2[i]]; on(g,M@S)
    lock=lambda M: (on(BDL,M),)
    if n in('dial','swaps','spring'):
        sw=2.2*math.sin(t*1.8)-1.8
        if n=='spring': z=W_('too')+.45; sw=sw*(1-ez(u/.5))+(-1.0)*ez(u/.5) if u<z else -1.0+5*sg(z,15,2.6)
        M=TR(0,0,LZ)@RY(sw); on(BDL,M)
        if n=='dial':
            cam_(V0,V1,.5*ez((u-1.15)/.42)); a=.62; dn=sg(a,40,9); M=TR(0,0,LZ+.02*dn)@RY(sw); on(BDL+SHK,M)
            for i in range(9):
                if i<8: on([WHL[i],LTR[i]],M)
            p=ez((u-.30)/(a-.30)); on([WHL[8]],M); on([LTR[8]],M@TR(0,0,(1-p)*-.5)@mathutils.Matrix.Diagonal((1,1,max(.1,p),1)) if p<1 else M@TR(0,0,.0)@SC_(1)); LTR[8].hide_render=p<=.02
        if n=='swaps':                                         # each clever sign turns back into its letter
            cam_(V0,V1,.5+.5*ez(u/.7)); on(SHK,M); a5=W_('five')+.25; a0=W_('zero')+.25
            for i in range(9):
                if i in PL: roll(i,M,{2:a5,3:a5+.16,5:a0}[i],False)
                else: on([WHL[i],LTR[i]],M)
        if n=='spring':
            cam_(V1,VS,ez((u-.15)/.55))
            for i in range(9):
                if i in PL: roll(i,M,-.05+.07*i,True)
                else: on([WHL[i],LTR[i]],M)
            v=max(0,u-z); h=min(1,v/.12)*(1+.25*sg(z+.1,20,5)); on(SHK,M@TR(-.98,0,0)@TR(0,0,.34*h)@RY(-30*ez((v-.04)/.22)-5*sg(z+.26,15,4))@TR(.98,0,0))
    if n in('three','blank'):
        cz=1.32; q=ez(u/.5) if n=='three' else 1; cam_(VS,V2,q) if n=='three' else cam_(V2,VB,ez(u/.5)); W3T=[W_(w) for w in('three','random','words')] if n=='three' else [-9]*3
        cl=W_('long')-.05 if n=='three' else -9; shk=sum(sg(a+.06,24,6)*(2.6-.3*j)*(1,-1,1)[j] for j,a in enumerate(W3T)); hit_=sum(-.13*math.exp(-9*(u-a-.06))*abs(math.cos((u-a-.06)*14))*(u>a+.06) for a in W3T)+(-.10*math.exp(-10*(u-cl-.14))*(u>cl+.14)); M=TR(0,0,cz+hit_)@RY(-1.0+shk+1.6*sg(cl+.14,30,7)+1.0*math.sin(t*1.7)*(n=='blank'))
        if n=='three' and u<.5:                                # the clever signs fall out, the ! first
            M0=TR(0,0,LZ+(cz-LZ)*ez(u/.45))@RY(-1.0); gr=ez((u-.15)/.3); on(BDL,M0@mathutils.Matrix.Diagonal((1,1,1+(2.50/BH-1)*gr,1)))
            for i in range(9): v=max(0,u-.03*(8-i)); on([WHL[i],LTR[i]],TR(0,-.2*v*4,-7*v*v)@M0@TR((i-4)*DX,0,0)@RY((60 if i%2 else -50)*v)@TR(-(i-4)*DX,0,0))
        else: on(BDL[:0]+BDT[1:],M); on([BDL[0]],M@mathutils.Matrix.Diagonal((1,1,2.50/BH,1)))
        o_=1-min(1,max(0,(u-cl)/.14))**2 if n=='three' else 0; top=1.25-BH/2; on(SHK,(M if u>=.5 or n=='blank' else M0)@TR(-.98,0,top*(1 if n=='blank' else ez(u/.45)))@TR(0,0,.34*o_)@RY(-30*o_)@TR(.98,0,0))
        for j,g in enumerate(BLK):
            a=W3T[j]-.14; v=min(1,max(0,(u-a)/.20)); 
            if u<a: continue
            T=M@TR(0,-.9*(1-v),.75-.75*j+1.6*(1-v)**2)
            if n=='blank':
                b=W_('pick')-.25+.14*j; h=min(1,max(0,(u-b)/.2)); on(g[:1],T); 
                if h<1: on(g[1:],T@mathutils.Matrix.Diagonal((1,1,max(.05,1-h),1)))
                if h>=1:
                    for i,o in enumerate(DSH[j]):
                        if (u-b-.2)>.06*i: on([o],T@TR(0,0,.03*math.sin(t*6+i+j)))
            else: on(g,T)
