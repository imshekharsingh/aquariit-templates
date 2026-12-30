"""The headphones film's sound: recordings only, no music, each cue on something the picture does. python snd_head.py out.wav"""
import sys,json,os; HERE=os.path.dirname(os.path.abspath(__file__))
import foley; foley.DIR=HERE+'/snd'
DUR=17.6; J=json.load(open(HERE+'/strokes_head.json')); T=J['T']
def at(t,c,l,db,s=0.,**k): return dict(clip=c,at=round(t,3),len=l,db=db,**{'from':s},**{'fin':.01,'fout':min(.25,l*.4),**k})
C=[]; o=[1.3,3.6,.2,4.6,2.4]
for i,(n,a,b) in enumerate(J['strokes']): a=max(0,a); C.append(at(a,'h_pencil',b-a+.03,-25,o[i],rate=.85+.05*(i%3),lp=6000,fin=.03,fout=.08,pan=(0,-.25,-.35,.25,.35)[i]))
C+=[at(2.0,'h_paper',1.3,-27,.05,rate=.75,lp=5000,fin=.15,fout=.6),at(3.75,'h_paper',1.1,-27,4.3,rate=.8,lp=5000,fin=.15,fout=.5,pan=.3),   # the drawing leaves the page
 at(3.95,'h_strip',1.0,-26,.45,rate=.8,lp=5200,hp=250,fin=.15,fout=.35)]                                         # the band runs out to both sides
for i,(t,p,r) in enumerate(((4.05,-.5,.62),(4.5,.5,.7),(4.85,-.3,.55),(5.2,.35,.66))): C.append(at(t,'h_air',.42/r*.95,-25+(i==2),0,rate=r,lp=3200,hp=120,fin=.12,fout=.3,pan=p))   # parts swing in
s=T['snap']
for t,c,l,db,fr,k in((.30,'h_catch',.2,-24,.18,dict(rate=.8)),(.42,'h_catch',.18,-25,.49,dict(rate=.95)),(.52,'h_catch',.2,-23,1.28,dict(rate=.75)),(.66,'h_catch',.2,-25,2.08,dict(rate=1.05)),(.78,'h_catch',.22,-22,.18,dict(rate=.65)),(1.0,'h_shell',.35,-17,0.,dict(rate=.75,lp=3800)),(1.2,'h_soft',.4,-22,4.05,dict(rate=.7,lp=3000,fin=.03))): C.append(at(s+t,c,l,db,fr,**{'fin':.003,'lp':4800,**k}))   # one part after the other clicks home
C+=[at(T['band']+.41,'h_band',.7,-15,0,rate=.9,lp=4200,fin=.003,fout=.4),                                         # the band comes down
 at(T['dial']+.12,'h_dial',.12,-24,.08,rate=.85,lp=5500,fin=.003),at(T['on'],'h_dial',.14,-21,.48,rate=.7,lp=5500,fin=.003),     # the ring, then its light
 at(T['drop']+.44,'h_drop',.32,-22,0,rate=.95,lp=5000,fin=.002,pan=.3),at(T['drop']+.68,'h_tap',.25,-28,0,rate=.9,lp=5000,fin=.002,pan=.35)]    # the pencil lands and hops
for k in range(4): C.append(at(5.99+.3927*k,'h_thud',.2,-29+k,0,rate=1.5+.03*k,lp=1300,fin=.003,pan=(-.4,.4)[k%2]))      # the open speakers tremble
w=[0.2,2.1,4.0,5.6,1.2,3.1]
for i,b in enumerate(J['beats']):
    q=(0,3,3.5,4,4.5,6)[i]; C+=[at(b-.01,'h_mattress',.5,-13-q,0,rate=1.35+.01*i,fin=.003,fout=.3),at(b-.005,'h_thud',.42,-14-q,0,rate=1.10+.015*i,lp=1700,fin=.002,fout=.3)]      # the beat
    C.append(at(b+.04,'h_water',min(1.5 if i else 1.9,DUR-b-.05),-25-q*.5,w[i],rate=.7+.03*(i%3),lp=2600,hp=140,fin=.25,fout=.8,pan=(0,-.15,.15,-.1,.1,0)[i]))                 # and the wave that runs through the room
if __name__=='__main__': foley.main({'dur':DUR,'foley':C},sys.argv[1]); foley.master(sys.argv[1],sys.argv[1],-18.5)
