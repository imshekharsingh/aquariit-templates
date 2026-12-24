"""Sound for teagap.py: a paper menu rolling shut and open, a wooden tap for the bridge; a morning outside.
    python snd_teagap.py <narration.wav> <out.flac>"""
import sys
from snd_paper import *
D=394/24
for t,g in((.42,.44),(5.45,.44)): put(paper(.34,1.1),t,g,.1); put(thup(1.3),t+.33,.34,0)      # rolls shut
for t in(2.3,7.75): put(paper(.75),t,.24,.1); put(thup(),t+.75,.24,0)                         # and out again
put(slap(.9),9.89,.22,.05); put(pin(.9),10.48,.40,-.1)                                        # the code card, the bridge laid down
put(click(),14.3,.24,0)                                                                       # and the tea is chosen
room('morning'); mix(D,sys.argv[1],sys.argv[2],1.4,hush=(5.45,10.48))
