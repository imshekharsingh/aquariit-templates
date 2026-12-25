"""Sound for popupx.py: taps on a phone, its bar swings up, and a letter rolls up until its button shows.
    python snd_popupx.py <narration.wav> <out.flac>"""
import sys
from snd_paper import *
D=379/24
put(paper(.8),.2,.34,0); put(thup(1.2),1.0,.26,0)      # the letter grows and its X slides under the bar
for t in(1.2,1.75,2.5,3.2): put(tick(.8),t,.42,.3); put(thup(1.5),t+.01,.18,.3)      # taps that do nothing
put(pin(.7),5.76,.24,0); put(paper(.6),5.8,.14,0); put(slap(.95),7.92,.30,0)      # the bar swings up and shuts
put(slap(.9),9.49,.22,.05); put(paper(1.2),11.42,.18,0); put(thup(),12.55,.34,0)
put(pin(1.1),13.2,.30,.3)      # the X is back
room('fridge',-33); mix(D,sys.argv[1],sys.argv[2],1.9,hush=(13.2,))
