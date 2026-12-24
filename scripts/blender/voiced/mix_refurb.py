"Sound for the refurbished phone reel (refurb.py): one recorded object per action."
from mixlib import *
m=reel('refurb'); h,p,s=m.hit,m.put,m.smp      # times are on the shots' own clock
# both phones slide in and stop; then three quick swaps, each put down
p(0,s('14186',.6,.32,1.,lo=250,fo=.1),.16); h(.30,'422649',.34,pre=.05,d=.35); h(.32,'422649',.2,pre=.03,d=.3,rate=1.12,pan=.3)
for i,(a,r) in enumerate(((.42,1.),(1.0,.92),(1.58,1.08))): p(a+.02,s('14186',(4.6,.6,4.6)[i],.4,1.+.1*i,lo=250,fi=.1,fo=.2),.09,(-.2,.2,-.1)[i]); h(a+.49,'422649',.30,pre=.05,d=.35,rate=r,pan=(-.3,.3,-.2)[i]); h(a+.53,'422649',.16,pre=.03,d=.3,rate=r*1.12,pan=(.3,-.3,.2)[i])
h(3.82,'418229',.40,pre=.45,d=.8,rate=.95); p(3.95,s('14186',4.6,.42,.8,lo=250),.10); h(5.47,'418229',.26,pre=.2,d=.5,rate=1.25)
h(7.12,'336487',.34,d=.5,rate=1.1,hi=3500,pan=-.2); h(7.13,'146977',.20,d=.4,pan=-.2); h(10.3,'336487',.36,d=.5,rate=.95,hi=3000,pan=.2); h(10.31,'146977',.18,d=.4,rate=.9,pan=.2)
p(13.1,s('14186',4.6,.42,1.,lo=300),.12,.2); h(14.35,'265755',.36,pre=.12,d=.22)
h(16.3,'422649',.12,pre=.02,d=.2,rate=1.5)
h(17.68,'336487',.26,d=.4,rate=1.3,hi=3500); h(18.48,'265755',.34,pre=.12,d=.22,rate=.9); h(18.5,'422649',.24,pre=.03,d=.3,rate=.95); h(18.92,'406278',.16,d=.3,rate=.9,hi=4000)
p(20.88,s('416619',.05,.7,1.,lo=250,fi=.05,fo=.25),.22,-.3)
h(22.2,'406278',.15,d=.3,rate=.95,hi=4000,pan=-.3); h(22.55,'406278',.15,d=.3,rate=1.08,hi=4000,pan=.3)
# Battery Health: the phone is turned to us, set down, and the bar runs up
p(100.05,s('14186',.6,.6,1.,lo=250,fi=.12,fo=.25),.12,.2); h(100.85,'422649',.26,pre=.05,d=.35,rate=.95); h(102.5,'406278',.10,d=.25,rate=1.1,hi=4000)
m.out('mix.flac')
