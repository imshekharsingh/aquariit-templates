"""Sound for scoop.py: a stiff menu that claps open and knocks the button, then one soft roll-out; the hum of an ice cream counter.
    python snd_scoop.py <narration.wav> <out.flac>"""
import sys
from snd_paper import *
D=461/24
for t,g in((.08,.60),(2.56,.52),(5.42,.55),(8.95,.42)):
    put(slap(),t,g,.1); put(pin(.75),t+.045,g*.55,0)            # the card, and the thick button right after it
    for d in(.24,.31,.36,.47): put(tick(rng.uniform(1.5,2.)),t+d,.04*rng.uniform(.6,1.2),rng.uniform(-.6,.6))      # sprinkles landing
for t in(1.75,4.9,7.16,10.0): put(thup(1.2),t,.24,-.1)
put(slap(.9),11.99,.22,.05)                                     # the code card lands
put(paper(1.65),14.86,.30,0); put(thup(),16.5,.36,0)            # the menu rolls out and settles
room('fridge',-32); mix(D,sys.argv[1],sys.argv[2],.6,hush=(2.56,14.86))
