"""The kettle film's sound: recordings only, no music, each cue on something the picture does. python snd_kettle.py out.wav"""
import sys,json,os; HERE=os.path.dirname(os.path.abspath(__file__))
import foley; foley.DIR=HERE+'/snd'
DUR=20.4
def at(t,c,l,db,s=0.,**k): return dict(clip=c,at=round(t,3),len=l,db=db,**{'from':s},**{'fin':.01,'fout':min(.25,l*.4),**k})
C=[]; o=[.1,2.9,1.2,3.75,.7,3.5]
for i,(n,a,b) in enumerate(json.load(open(HERE+'/strokes_kettle.json'))): C.append(at(max(0,a),'pen_write',b-max(0,a),-20-(3 if i in(1,4,5) else 0),o[i],rate=.8+.05*(i%3),lp=6000,fin=.03,fout=.08,pan=(-.1,0,.25,-.25,0,0)[i]))
C+=[at(3.38,'paper_fold',1.35,-24,.05,rate=.6,lp=4500,fin=.15,fout=.5),                                    # the drawing leaves the page
 at(4.86,'k_pan_down',.45,-17,.02,rate=.85,lp=3800,fin=.004),                                    # the foot
 at(5.05,'k_iron_plate',1.55,-14,.12,rate=.75,lp=4200,fin=.9,fout=.5),at(6.52,'k_jar_tap',.18,-22,rate=.8,lp=4500,fin=.002),   # the body turns shut
 at(6.75,'k_tape_back1',1.0,-19,rate=.92,lp=5200,fin=.05,pan=.3),                                 # the spout runs out to its tip
 at(7.55,'k_tape_back2',.5,-27,.1,rate=1.1,lp=5000,fin=.03,pan=-.2),at(7.98,'drawer',1.1,-22,.12,rate=.72,lp=3400,fin=.02,pan=-.3),  # arm, wooden grip
 at(9.23-.03,'tin_drop',.9,-15,.95,rate=.9,lp=5200,fin=.004,fout=.4),                              # the lid lands
 at(9.80,'drawer',.4,-25,.62,rate=1.25,lp=3600,fin=.02),at(10.16,'k_jar_tap',.18,-20,rate=1.05,lp=4200,fin=.002),   # the knob screws down
 at(10.5,'pour',1.35,-21,4.2,rate=.75,lp=3600,fin=.25,fout=.4),                                    # the enamel climbs
 at(13.4,'k_hiss',2.4,-30,.15,rate=.8,lp=6500,fin=.5,fout=1.2,pan=.35),dict(clip='k_gas_burner',bed=True,at=11.5,len=DUR-11.5,db=-46,lp=4200,hp=250,fin=2.4,fout=1.4,pan=.2)]  # it warms up, then steams
if __name__=='__main__': foley.main({'dur':DUR,'foley':C},sys.argv[1]); foley.master(sys.argv[1],sys.argv[1],-18.5)
