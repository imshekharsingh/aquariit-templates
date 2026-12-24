"Sound for the 200 megapixel reel (megapixels.py): small wooden taps for the drops of light, landing when the picture shows them."
from mixlib import *
m=reel('megapixels'); h,p,s=m.hit,m.put,m.smp      # times are on the shots' own clock
K=('406271','406273','406278'); tap=lambda t,i,g,**k: h(t,K[i%3],g,pre=.01,d=.16,rate=1.5+.09*((i*5)%6),hi=5200,pan=((i*37)%9-4)*.09,**k)
p(2.6,s('14186',.6,.6,1.,lo=250,fi=.15,fo=.25),.13); h(3.42,'422649',.30,pre=.05,d=.35)
for k in range(28): tap(5.1+4.0*k/28,k,.17)
p(10.55,s('418229',.0,.5,.8,lo=150,fi=.1),.14); 
for k in range(12): tap(11.2+1.1*k/12+.02*(k%3),k+4,.10)
h(12.25,'422649',.22,pre=.04,d=.3,rate=1.1)
for k in range(64): tap(15.9+2.8*k/64,k+1,.11+.05*(k%5==0))
h(21.05,'406278',.18,d=.3,rate=.9,hi=4000); p(21.95,s('416619',.05,.5,1.,lo=250,fi=.04,fo=.2),.20,-.3)
p(23.95,s('14186',4.55,.5,1.,lo=250,fi=.12,fo=.2),.12); h(24.78,'422649',.30,pre=.05,d=.35,rate=.95)
# shop test: two name cards land, both pictures are zoomed by a finger on glass
h(101.6,'406278',.18,d=.3,rate=.95,hi=4000,pan=-.3); h(102.4,'406278',.18,d=.3,rate=1.08,hi=4000,pan=.3); p(104.1,s('14186',4.6,.5,.7,lo=300,fi=.15,fo=.3),.09); h(105.8,'265755',.12,pre=.05,d=.2,rate=1.2)
m.out('mix.flac')
