"""Sound for nightlogo.py: a page peels off into night, comes back and peels again; the logo turns over like a tile.
    python snd_nightlogo.py <narration.wav> <out.flac>"""
import sys
from snd_paper import *
D=391/24
for a,b,g in((.2,1.6,.36),(1.75,2.25,.20),(2.5,3.9,.32),(10.35,11.05,.18),(11.95,13.2,.24)): put(paper(b-a),a,g,-.2)      # the page goes and comes
put(crinkle(),.22,.24,.3)
for t in(2.3,11.75): put(click(),t,.40,.25)                       # the switch
put(slap(.9),8.93,.22,.05)                                        # the code card lands
put(crinkle(.4),13.38,.20,-.1); put(slap(1.2),14.1,.40,-.1)       # the logo turns over and lies down
room('morning'); mix(D,sys.argv[1],sys.argv[2],1.4,hush=(13.38,))
