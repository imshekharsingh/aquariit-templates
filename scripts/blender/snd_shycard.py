"""Sound for shycard.py: a stiff card slapping its slot over and over, then two slow ones, then one clean lift; a morning outside.
    python snd_shycard.py <narration.wav> <out.flac>"""
import sys
from snd_paper import *
D=413/24
k=1
while (k*np.pi-.9)/(np.pi*3.4)<2.3: put(slap(rng.uniform(.95,1.1)),(k*np.pi-.9)/(np.pi*3.4),.26*rng.uniform(.8,1.1),-.1); k+=1      # the zeros of the shake in shycard.py
for t in(2.72,7.36): put(paper(.32),t,.18,0)                    # up, away from the mouse
for t in(5.65,8.35): put(slap(),t,.40,-.1)                      # and down on it
put(slap(.9),10.34,.22,.05); put(thup(1.2),10.75,.14,0)         # code card, then the slot comes up
put(paper(.4),12.93,.22,0)
room('morning'); mix(D,sys.argv[1],sys.argv[2],1.2,hush=(12.93,))
