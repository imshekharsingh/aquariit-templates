"""Slow page, fuller opening: a photo far too big is stuck in the phone. The rest is scenes6.py."""
exec(open(HERE+POST+'/scenes6.py').read())
old_x17,old_p17=extra2,pose2; JAM=PIC[4]
def extra2(n,m):
    old_x17(n,m)
    if n in('slowpg','queue'): hide(JAM,False)
def pose2(n,u,t,k,C,rev,W_,show,walk):
    old_p17(n,u,t,k,C,rev,W_,show,walk)
    if n in('slowpg','queue'):
        for i,o in enumerate(SPN): d=(i-int(t*8))%8; o.matrix_world=TR(QX,-.05,3.18)@SC_(1.55)@BASEM[pi_(o)]@SC_(.6+.75*(d/7))
        p=(t%.62)/.62; hit=ez(min(1,p/.30)); back=max(0,(p-.30)/.70); d=.8*(1-hit)+.8*back**1.6*(back>0); w=math.exp(-9*back*.43)*math.sin(back*26)*(p>.3)   # it bumps against the phone and falls back
        setg(JAM,TR(QX-.05-.42*d,-.50-d*.25,.03)@RY(-5-4.5*d+2.8*w)@SC_(1.36)); [rev.pop(pi_(o),None) for o in JAM+SPN]
