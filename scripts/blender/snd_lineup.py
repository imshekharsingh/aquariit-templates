"""Sound for lineup.py: strips of words landing one by one, each knocking a button down a step, then three buttons landing in a row, a ball hopping over them; a quiet room.
    python snd_lineup.py <narration.wav> <out.flac>"""
import sys
from snd_paper import *
D=386/24
for t,g in((.01,.30),(.39,.30),(.59,.22),(.77,.30),(3.17,.30),(3.47,.22),(3.72,.30),(4.27,.32)): put(slap(1.15),t,g*.8,-.1); put(pin(.9),t+.05,g*.6,.05)
put(paper(.4),1.75,.18,0)                                               # the strips lift away
put(slap(.9),9.74,.22,.05)                                              # the code card lands
for i in range(3): put(pin(.8+.08*i),12.07+.17*i,.42,-.4+.4*i); put(thup(1.2),12.07+.17*i,.22,-.4+.4*i)      # one, two, three
for a in(5.8,13.2):
    for i in range(3): put(tick(1.1+.12*i),a+.52*i,.30,-.4+.4*i); put(pin(1.25+.1*i),a+.52*i,.20,-.4+.4*i)      # the ball hops over the buttons
room('fridge',-34); mix(D,sys.argv[1],sys.argv[2],1.4,hush=(12.07,))
