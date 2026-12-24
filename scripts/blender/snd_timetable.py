"""Sound for timetable.py: one paper pull for each pull on screen, the names lifted and pinned, the card laid down; a morning outside, far off.
    python snd_timetable.py <narration.wav> <out.flac>"""
import sys
from snd_paper import *
D=418/24
for a,b,g in((0,1.35,.34),(1.75,2.3,.20),(2.6,5.7,.17),(9.25,10.2,.18),(12.9,15.3,.22)): put(paper(b-a+.1),a,g,.25 if g<.19 else -.25)
for t,g in((1.33,.40),(5.65,.26),(15.25,.34)): put(thup(),t,g,-.35)
put(crinkle(),10.62,.20,-.3); put(thup(1.2),11.34,.22,-.2)      # the names lift off and lie down
put(pin(),11.70,.42,-.05); put(pin(1.1),11.86,.38,.05)          # two pins
put(slap(.9),12.48,.22,.05)                                     # the code card lands
room('morning'); mix(D,sys.argv[1],sys.argv[2],1.6,hush=(11.70,))
