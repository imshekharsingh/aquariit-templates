"""The bike film's sound: recordings only, no music, each cue on something the picture does. python snd_bike.py out.wav"""
import sys,json,os; HERE=os.path.dirname(os.path.abspath(__file__))
import foley; foley.DIR=HERE+'/snd'
DUR=17.; J=json.load(open(HERE+'/strokes_bike.json')); T=J['T']
for k in('down','on','dusk','roll'): T[k]-=.6                 # post_bike.py takes .6 s out of the quiet moment before the bike drops
def at(t,c,l,db,s=0.,**k): return dict(clip='b_'+c,at=round(t,3),len=l,db=db,**{'from':s},**{'fin':.01,'fout':min(.25,l*.4),**k})
C=[]; o=[1.0,2.2,.4,1.5,2.7,.75,1.9,.2]
for i,(n,a,b) in enumerate(J['strokes']): a=max(0,a); C.append(at(a,'pencil',b-a+.03,-26,o[i],rate=.72+.05*(i%3),lp=5200,hp=250,fin=.03,fout=.08,pan=(-.3,.3,0,.3,0,-.2,-.25,.3)[i]))
C+=[at(3.72,'tick',1.55,-28,0,rate=.95,lp=5000,hp=300,fin=.08,fout=.5,pan=-.3),at(3.95,'tick',2.3,-30,.35,rate=.72,lp=4500,hp=300,fin=.1,fout=1.2,pan=.3)]   # both wheels turn while they are built, and run out
for i,p in enumerate((-.35,.35)): C.append(at(T['tyre']+.18*i,'rubber',.75,-21-i,(1.0,1.02)[i],rate=(.8,.7)[i],lp=3600,fin=.06,fout=.3,pan=p))                         # the tyres run round the rims
for i,(t,s,r,db) in enumerate(((5.2,0,.95,-24),(5.45,1.7,1.12,-25),(5.62,3.57,.85,-23),(5.9,5.44,1.05,-26))): C.append(at(t,'tube',.6,db,s,rate=r,lp=3800,hp=130,fin=.003,fout=.4,pan=(.3,.1,0,-.2)[i]))   # tubes meet
C+=[at(T['coat']+.05,'spray',1.25,-27,4.0,rate=.9,lp=5200,hp=400,fin=.2,fout=.5,pan=-.1),                                                 # the yellow runs over the frame
 at(T['crank']-.15,'swing',.38,-24,0,rate=.85,lp=3000,fin=.08,fout=.15,pan=-.3),at(T['crank']+.42,'ratchet',.3,-22,0,rate=.8,lp=4500,fin=.003),     # the crank turns in
 at(T['saddle']+.39,'step',.3,-17,0,rate=.85,lp=2600,fin=.003,pan=-.3),                                                                    # the saddle lands
 at(T['belt']+.05,'chain',.85,-29,6.4,rate=.8,lp=4500,hp=250,fin=.12,fout=.3,pan=-.2),                                                     # the belt runs round
 at(T['bar']-.05,'swing',.42,-23,.02,rate=.7,lp=3000,fin=.08,fout=.18,pan=.35),at(T['bar']+.55,'tube',.5,-22,1.7,rate=1.3,lp=3800,hp=130,fin=.003,fout=.35,pan=.3),   # the bar turns down into place
 at(T['pedal']+.08,'gear',.12,-23,0,rate=.9,lp=4800,fin=.003),at(T['lamps']+.08,'gear',.12,-24,.3,rate=1.05,lp=4800,fin=.003,pan=.3),at(T['lamps']+.23,'click',.1,-25,.75,rate=.9,lp=4800,fin=.003,pan=-.3),
 at(T['down']+.23,'step',.42,-7,0,rate=.62,lp=2200,fin=.002,fout=.25),at(T['down']+.24,'rubber',.2,-22,1.3,rate=.6,lp=2200,fin=.003),at(T['down']+.42,'step',.3,-16,.01,rate=.75,lp=2200,fin=.002),       # it drops on its tyres
 at(T['on'],'click',.16,-16,1.75,rate=.8,lp=5200,fin=.003,pan=.25),                                                                        # the lamp
 at(T['roll']+.05,'roll',DUR-T['roll']-.1,-15,1.2,rate=.62,lp=1900,hp=140,fin=1.0,fout=2.2,env=[[9.6,-8],[11.2,0],[12.8,-2],[14.9,-5],[17.,-8]]),            # tyres on the floor
 at(11.95,'bell',1.6,-23,2.0,rate=.8,lp=5200,fin=.003,fout=.9,pan=-.1)]                                                                      # it rings once under its name
for t,l,s,r,db in((9.85,1.35,0,.8,-28),(11.15,1.3,.5,1.0,-26),(12.4,1.5,.2,.8,-27),(13.75,1.9,.6,.62,-29),(15.4,1.6,.1,.5,-31)): C.append(at(t,'tick',l,db,s,rate=r,lp=4500,hp=300,fin=.2,fout=.3))   # the freewheel, slower and slower
if __name__=='__main__': foley.main({'dur':DUR,'foley':C},sys.argv[1]); foley.master(sys.argv[1],sys.argv[1],-18.5)
