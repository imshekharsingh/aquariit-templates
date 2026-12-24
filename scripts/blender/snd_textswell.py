"""Sound for textswell.py: a phone turned on a table; paper words swell, jostle and shrink back.
    python snd_textswell.py <narration.wav> <out.flac>"""
import sys
from snd_paper import *
D=434/24
for a,b in((0,.4),(2.35,3.05),(4.4,5.1),(13.35,14.0),(14.6,15.3)): put(paper(b-a),a,.13,0); put(slap(.8),b-.02,.30,0)      # the phone turns and lands
for a in(.2,5.4):
    for i in range(4): put(thup(1.25-.1*i),a+.09*i+.07,.26,-.2)      # each line swells
for i in range(4): put(tick(1.3+.1*i),12.75+.11*i+.05,.16,-.2)      # and shrinks back
for a in(1.25,6.3,8.5,9.15):
    for i in range(4): put(thup(1.35-.1*i),a+.10*i+.06,.15,-.2)      # they push again
put(paper(.35),7.02,.20,-.1); put(thup(1.1),7.25,.26,-.1)      # the last line slips over the edge
put(slap(.9),11.64,.22,.05)
room('fridge',-33); mix(D,sys.argv[1],sys.argv[2],1.1,hush=(15.28,))
