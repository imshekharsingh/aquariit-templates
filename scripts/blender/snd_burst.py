"""Sound for burst.py: a photo swelling off its card and falling back, a wooden frame set down, then the same swell held in; a morning outside.
    python snd_burst.py <narration.wav> <out.flac>"""
import sys
from snd_paper import *
D=391/24
for t,g in((.38,.34),(3.45,.32),(11.75,.20)): put(paper(.45),t,g,.1)      # it grows
put(crinkle(),1.32,.14,.1); put(crinkle(),3.62,.20,.1)
for t in(2.28,8.58): put(thup(),t,.34,0)                                # falls back on its card
put(slap(.9),10.49,.22,.05); put(pin(.8),11.18,.46,0)                   # the code card, the frame
put(thup(1.3),12.05,.16,0)
room('morning'); mix(D,sys.argv[1],sys.argv[2],2.4,hush=(11.18,))
