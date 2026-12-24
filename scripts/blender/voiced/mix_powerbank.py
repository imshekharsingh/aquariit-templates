"Sound for the power bank reel (powerbank.py): one recorded object per action."
from mixlib import *
m=reel('powerbank'); h,p,s=m.hit,m.put,m.smp      # times are on the shots' own clock
# the box lands, and its plug clicks
h(.22,'336487',.48,d=.6,hi=3000); h(.23,'146977',.32,d=.45); h(.49,'14060',.06,pre=.004,d=.3,rate=1.3,pan=-.4)
# phones stand up one after another: a phone put down, a little different each time
for i,(a,r) in enumerate(((.80,1.),(1.20,1.09),(1.62,.94),(2.05,1.16))): h(a+.16,'422649',.26,pre=.05,d=.35,rate=r,pan=-.3+.2*i)
# lid comes off: the spring clip of a battery cover, then air
h(3.80,'418229',.42,pre=.45,d=.8,rate=1.05); p(3.9,s('14186',4.6,.42,.8,lo=250),.10)
# four cells rise and drop back: small metal cylinders
for i,(a,r) in enumerate(((4.95,.62),(5.2,.68),(5.45,.58),(5.7,.72))): h(a+.44,'14060',.24,pre=.004,d=.3,rate=r,hi=6000,pan=-.35+.23*i); h(a+.445,'422649',.13,pre=.01,d=.2,rate=1.25+.07*i,pan=-.35+.23*i)
# each cell turns once and drops home: a soft tick
for i,a in enumerate((6.72,6.92,7.12,7.32)): h(a+.40,'14060',.13,pre=.004,d=.25,rate=.8+.05*i,hi=5000,pan=-.35+.23*i)
# butter lands, softens, sizzles very quietly
h(8.70,'330523',.22,pre=.0,d=.3,rate=.8,hi=1800); y=s('417995',4.6,3.4,1.,lo=500,hi=9000,fi=1.3,fo=.5); p(9.55,y,.13,.15)
# three phones fill: the charger plug clicks home each time
for i,(a,r) in enumerate(((13.35,1.),(13.95,1.07),(14.55,.95))): h(a+.03,'265755',.34,pre=.12,d=.22,rate=r,pan=-.3+.2*i)
# the fourth one falls over
h(16.50,'422649',.50,pre=.06,d=.5,rate=.72,pan=.3); h(16.50,'336487',.22,d=.4,hi=2500,pan=.25)
# a day goes by
y=s('416619',.05,3.0,1.,lo=300,fi=.05,fo=.4); p(16.98,y,.16)
# the big one slides aside, the small one lands
p(21.42,s('14186',.6,.5,1.,lo=200,fi=.1,fo=.2),.12,-.2); h(21.95,'336487',.30,d=.5,rate=1.25,hi=3500,pan=.25); h(21.96,'146977',.22,d=.35,rate=1.2,pan=.25)
# the bow
p(23.72,s('14186',4.55,.45,1.,lo=300),.20); h(24.0,'406278',.10,d=.25,rate=.9,hi=2500)
# it rolls over in the air and lands on its lid; the number is underlined
p(100.72,s('14186',.6,.6,1.,lo=250,fi=.12,fo=.25),.11,-.2); h(101.77,'336487',.30,d=.5,rate=1.15,hi=3000); h(101.78,'146977',.20,d=.4,rate=1.1); p(102.9,s('14186',4.6,.7,.9,lo=400,fi=.08,fo=.15),.10)
m.out('mix.flac')
