"""Sound for pricetear.py: a paper price that tears, falls and is joined again.
    python snd_pricetear.py <narration.wav> <out.flac>"""
import sys
from snd_paper import *
D=386/24
def tear():
    x=bp(cut(CRUMPLE,.08,.30,.08),900,9000); return level(x)      # a short bright rip
for t in(.60,4.28): put(tear(),t,.52,.25); put(paper(.3),t-.3,.20,.25)
for a,b in((0,.62),(1.6,2.1),(2.45,4.3),(10.2,10.8),(12.15,13.0)): put(paper(b-a),a,.10,.5)      # the neighbour slides
put(thup(1.3),1.46,.28,-.3); put(thup(1.3),7.73,.34,-.3)            # the sign lands
put(crinkle(.3),1.72,.16,0); put(pin(1.1),2.24,.20,.2); put(pin(1.1),10.84,.38,.2)      # joined again
put(slap(.9),9.64,.22,.05); put(paper(.55),13.12,.22,-.1); put(slap(1.15),13.7,.38,-.2)
room('morning'); mix(D,sys.argv[1],sys.argv[2],1.5,hush=(4.28,))
