"where the cars go; shared by the picture and the block fall"
import math
S_=lambda t,a,b: (lambda u:u*u*(3-2*u))(min(1,max(0,(t-a)/(b-a))))
T_BACK=12.67
A1=math.radians(-8); X0,Y0=-2.35,3.9
def car1(t):
    "creeps on its own: 0..4 s toward the blocks, then one more small lurch"
    d=.10+.57*max(0,min(t,4.2)) if t<T_BACK-.01 else 2.49+.18*max(0,min(t-T_BACK,.8))+1.05*S_(t-T_BACK,.78,1.06)
    return X0+d*math.cos(A1),Y0+d*math.sin(A1),A1
TOWER=[(1.62,3.36,0,.10),(1.60,3.34,1,-.06),(1.63,3.36,2,.14),(1.60,3.35,3,.02),(1.61,3.35,4,.2)]
def car2(t):
    "the race: swings wide and drives straight into the wall of blocks"
    u=max(0,t-.15); T1=1.72; v=3.3*T1; d=1.65*u*u if u<T1 else 1.65*T1*T1+1.25*(1-math.exp(-(u-T1)*v/1.25))
    n=40; x,y=-1.75,-3.4; h=0
    for i in range(n): q=d*(i+.5)/n; h=math.radians(66)+S_(q,1.4,3.8)*math.radians(24)*1.; x+=d/n*math.cos(h); y+=d/n*math.sin(h)
    return x,y,h
TOWER2=[(-1.9+.66*i,2.6+.02*i,0,.03*(i-1)) for i in range(3)]+[(-1.57+.66*i,2.6,1,-.04*i) for i in range(2)]+[(-1.24,2.61,2,.1)]
