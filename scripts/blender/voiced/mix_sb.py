"Sound for the space bar reel (sb.py): soft taps, real keys, small wooden ticks as the cursor passes each letter, a bowl put down. All recordings, no music. Writes mix.flac."
import numpy as np
from mixlib import reel
m=reel('sb'); I=lambda t:float(np.interp(t,[0,.85,2.55,3.5,7.6,9.6,12.45],[0,.55,1.85,2.9,7.0,9.5,12.35]))      # the picture's own clock (sb.py)
hit=lambda t,k,g,**kw: m.hit(I(t),k,g,**kw)
for t,g,r in((.85,.16,1.0),(1.75,.19,1.06),(2.55,.24,.94)): hit(t,'406272',g,rate=r,d=.25,pan=.2); m.put(I(t)+.10,m.smp('389690',.05,.30,1.5,lo=300),.035,.2)   # a tap, and the cursor hops away
hit(4.15,'256438',.30,d=.35,rate=.85,lo=50); m.put(I(4.5),m.smp('211246',.1,.55,.9,lo=200),.05)                       # the space bar goes down, the letters fade
for k,t in enumerate((5.72,5.86,5.98,6.09,6.20,6.95)): hit(t,'406276',.055,rate=1.25+.07*k,d=.14,pan=-.1+.07*k)       # one tick for every letter passed
hit(7.65,'378083',.14,d=.25,rate=.9); hit(8.15,'378085',.26,d=.3); hit(8.52,'406273',.08,rate=.8,d=.25); hit(8.75,'378083',.28,d=.3); hit(9.02,'406277',.10,rate=1.2,d=.2)
hit(9.75,'378085',.28,d=.3,rate=.92,pan=.2); m.put(I(9.78),m.smp('389690',0,.55,.9,lo=150,fo=.25),.07)                   # sent
hit(11.05,'406272',.10,rate=1.1,d=.2,pan=-.2); hit(11.5,'235497',.13,rate=.72,d=.5,pan=-.1)                              # "Yum!", and the bowl lands
m.fx*=3.2
m.out('mix.flac')
