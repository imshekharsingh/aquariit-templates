"""Sound for chatup.py: a long strip of messages wound from roll to roll.
    python snd_chatup.py <narration.wav> <out.flac>"""
import sys
from snd_paper import *
D=394/24
for a,b,g in((.1,1.15,.34),(2.62,3.2,.24),(3.38,3.82,.24),(3.96,4.85,.26),(7.15,7.75,.30),(11.5,12.8,.26)): put(paper(b-a+.08),a,g,.1)
for t,g in((1.12,.36),(3.2,.16),(3.84,.16),(4.86,.30),(7.68,.40),(12.84,.38)): put(thup(),t,g,0)      # the roll comes to rest
put(slap(.9),10.09,.22,.05)
room('morning'); mix(D,sys.argv[1],sys.argv[2],1.0,hush=(11.5,))
