"""Sound for swipe.py: a page dragged off the table and put back, photos sliding, a soft stop at the end of the row; a morning outside.
    python snd_swipe.py <narration.wav> <out.flac>"""
import sys
from snd_paper import *
D=408/24
for t,d,g,p in((0,1.1,.36,.4),(1.3,.5,.18,.3),(1.95,1.0,.18,-.2),(4.45,1.6,.30,.4),(8.75,.57,.18,.3)): put(paper(d),t,g,p)      # leaves, back, photos pulled, leaves again, back
for t,g in((1.78,.30),(2.93,.22),(9.3,.30)): put(thup(),t,g,-.1)
put(paper(.5),6.4,.13,-.4); put(paper(.3),8.62,.11,-.4)           # the back arrow slides in and out
for t in(7.45,8.15): put(tick(1.2),t+.1,.16,-.3)                 # and nudges
put(slap(.9),10.64,.22,.05)                                     # the code card lands
put(paper(.5),12.2,.18,0); put(thup(1.3),12.88,.30,0); put(paper(.5),14.0,.15,0); put(thup(1.2),14.68,.26,0)      # pulled twice at the end of the row, falls back
room('morning'); mix(D,sys.argv[1],sys.argv[2],1.6,hush=(4.45,))
