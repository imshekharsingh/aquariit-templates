"""Sound for egg.py: a long paper strip sliding in and squeezing a card, letting go, then stopped dead; breakfast room.
    python snd_egg.py <narration.wav> <out.flac>"""
import sys
from snd_paper import *
D=437/24
for t,d,g in((0,.85,.34),(1.9,.6,.20),(2.7,2.9,.22),(7.15,.6,.20),(10.4,.5,.30),(12.15,.6,.18),(13.0,.7,.24)): put(paper(d),t,g,.3)      # the strip comes and goes
put(crinkle(.4),.45,.26,-.2); put(crinkle(.6),4.7,.24,-.2)        # the photo gives in
for t in(2.05,7.32): put(thup(1.3),t,.24,-.25)                    # and springs back
put(slap(.9),9.24,.22,.05)                                        # the code card lands
put(slap(1.1),10.9,.46,0); put(pin(.8),10.91,.20,-.1)             # stopped by a photo that stands firm
put(thup(),13.7,.32,.1)
room('fridge',-33); mix(D,sys.argv[1],sys.argv[2],2.4,hush=(10.9,))
