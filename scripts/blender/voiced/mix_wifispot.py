"Sound for the router reel (wifispot.py): the router is picked up and put down, the phone and the TV click on; the light itself makes no sound."
from mixlib import *
m=reel('wifispot'); h,p,s=m.hit,m.put,m.smp      # times are on the shots' own clock
p(0.,s('14186',.6,.7,1.,lo=250,fi=.05,fo=.45),.07); p(4.,s('14186',4.6,.7,.7,lo=300,fi=.2,fo=.4),.06)
h(9.74,'422649',.18,pre=.05,d=.25,rate=1.2,pan=-.3); p(9.95,s('14186',.6,.7,.9,lo=250,fi=.15,fo=.3),.10); h(10.96,'422649',.42,pre=.05,d=.4,rate=.95); h(10.96,'336487',.12,d=.3,hi=900)
for k in range(9): h(12.95+1.15*(k/9)**.8,('406271','406273','406278')[k%3],.09+.008*k,pre=.01,d=.14,rate=1.35+.06*k,hi=5000,pan=.2)      # the number climbs
h(14.2,'265755',.30,pre=.08,d=.25,pan=.2)      # the number on the bed settles
h(17.6,'265755',.26,pre=.08,d=.25,pan=-.3); h(18.6,'265755',.22,pre=.08,d=.25,rate=.85,pan=.3); h(22.6,'265755',.22,pre=.08,d=.25,rate=.8,pan=.2)
for t,g in((27.9,.30),(28.36,.38)): h(t,'422649',g,pre=.04,d=.35,rate=1.0,pan=.2); h(t,'336487',g*.25,d=.25,hi=900)
h(28.6,'378083',.24,d=.25,rate=1.)
m.out('mix.flac')
