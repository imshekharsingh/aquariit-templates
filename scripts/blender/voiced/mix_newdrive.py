"Sound for the new-drive reel (newdrive.py): a real computer fan while a hard drive works, small clicks for the arm, real clicks for the swap."
from mixlib import *
m=reel('newdrive'); h,p,s=m.hit,m.put,m.smp      # times are on the shots' own clock
def whirr(a,b,g,rate=1.): f0,f1=m.film(a),m.film(b-.01); m._put(f0,s('269744',.1,min(5.2/rate,f1-f0),rate,lo=90,hi=3200,fi=.35,fo=.45),g)
for i,t in enumerate((1.1,1.9,2.25)): h(t,'378085',.30,pre=.02,d=.16,rate=1.25+.05*i,hi=7000)      # clicks that nothing answers
whirr(0.,4.,.05,.95); whirr(4.,10.,.10,1.22)
for t in(5.6,7.3,9.0): h(t-.93,'378085',.13,d=.10,rate=1.9,hi=6000,pan=.15); h(t+.02,'378085',.20,d=.12,rate=1.6,hi=6000,pan=.1)
C0,C1=10.4,15.3; r=(C1-C0)/47; whirr(10.,C1,.075,1.1)      # the hard drive's laptop goes on working after the other one is ready
h(C0+16*r,'265755',.30,pre=.08,d=.25,pan=.3); h(C1,'265755',.24,pre=.08,d=.25,rate=.85,pan=-.3)
p(16.4,s('14186',4.6,.6,.7,lo=300,fi=.2,fo=.3),.07); h(17.9,'378085',.24,d=.2,rate=1.05); h(19.5,'378083',.24,d=.25,rate=1.1)
h(22.28,'418229',.26,pre=.12,d=.4,rate=1.1,pan=.2); p(22.7,s('14186',.6,.6,.9,lo=250,fi=.1,fo=.25),.10,.3)
p(23.8,s('14186',4.55,.6,.9,lo=250,fi=.15,fo=.2),.09,.3); h(24.96,'265755',.44,pre=.12,d=.3,rate=.95,pan=.2); h(24.98,'422649',.20,pre=.03,d=.3)
h(28.05,'265755',.26,pre=.08,d=.25)
m.out('mix.flac')
