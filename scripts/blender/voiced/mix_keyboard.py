"Sound for the keyboard reel (keyboard.py): every key you see is a real key stroke."
from mixlib import *
m=reel('keyboard'); h,p,s=m.hit,m.put,m.smp      # times are on the shots' own clock
TK=[.81,.92,1.2,1.3,1.53,1.87,2.33,2.91,3.36,3.57,3.82,4.29,4.41,4.72,4.92,5.3]      # single strokes inside one long take
def key(t,i,g,**k): h(t,'400699',g,pre=.012,d=.10,at=TK[i%len(TK)],fo=.04,pan=((i*37)%7-3)*.08,**k)
for i,t in enumerate((.12,.40,.64,.90,1.16)): key(t,i,.34)
h(1.62,'378083',.42,d=.35,rate=.85); h(3.05,'378085',.40,d=.3,rate=.92)
h(3.95,'265755',.30,pre=.12,d=.22,rate=1.1); h(6.38,'256438',.22,d=.3,rate=1.1)
h(7.82,'256438',.46,pre=.02,d=.4,rate=.78,hi=3500); h(8.34,'256438',.18,d=.25,rate=.95,hi=3500)
h(9.38,'418229',.32,pre=.3,d=.6,rate=1.1); p(9.5,s('14186',4.6,.42,.8,lo=250),.08); h(10.1,'14060',.10,pre=.004,d=.4,rate=1.4); h(13.15,'265755',.36,pre=.12,d=.25)
h(14.45,'378085',.44,d=.3,rate=1.); h(15.42,'378083',.20,d=.3,rate=1.2)
h(17.8,'265755',.34,pre=.12,d=.25,rate=.9); h(18.95,'265755',.42,pre=.12,d=.25,rate=1.1); h(18.96,'378085',.22,d=.3,rate=.9)
for i,t in enumerate((19.85,20.05,20.24,20.45,20.62,20.82,21.02,21.2,21.42,21.6,21.8)): key(t,i+3,.36)
for i,t in enumerate((23.75,24.35)): key(t,i,.24)
# red runs smooth and only lands; brown ticks half way, then lands; blue snaps and snaps back
h(101.57,'256438',.26,d=.25,rate=.9,hi=3500,pan=-.3); h(102.85,'378085',.20,d=.2,rate=.9,hi=5000); h(103.02,'256438',.26,d=.25,rate=.85,hi=3500)
h(104.45,'378083',.46,d=.3,rate=1.25,pan=.3); h(104.95,'378085',.30,d=.25,rate=1.3,pan=.3)
for i,t in enumerate((24.95,25.15,25.32,25.52,25.72,25.88,26.1,26.32)): key(t,i+7,.42); h(t,'336487',.10,d=.2,hi=900)
h(26.6,'378085',.5,d=.35,rate=.88); h(26.6,'336487',.2,d=.3,hi=1200)
m.out('mix.flac')
