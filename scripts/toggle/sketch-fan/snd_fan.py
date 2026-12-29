"""The fan film's sound: recordings only, no music, each cue on something the picture does. python snd_fan.py out.wav"""
import sys,json,os; HERE=os.path.dirname(os.path.abspath(__file__))
import foley; foley.DIR=HERE+'/snd'
DUR=18.6
def at(t,c,l,db,s=0.,**k): return dict(clip=c,at=round(t,3),len=l,db=db,**{'from':s},**{'fin':.01,'fout':min(.25,l*.4),**k})
C=[]; o=[2.4,3.6,3.35,.55,1.4,3.7,4.4,5.2,2.0,5.6]
for i,(n,a,b) in enumerate(json.load(open(HERE+'/strokes_fan.json'))): C.append(at(max(0,a),'f_pencil',b-max(0,a)+.03,-26,o[i],rate=.8+.05*(i%3),lp=6000,fin=.03,fout=.07,pan=(0,0,0,.15,.1,.1,-.1,-.1,0,0)[i]))
C+=[at(3.45,'f_rustle',1.4,-25,.1,rate=.7,lp=4500,fin=.2,fout=.6),                                 # the drawing leaves the page
 at(4.93,'f_thump',.6,-21,0,rate=.95,lp=3200,hp=110,fin=.003),                                    # the base
 at(5.2,'f_wire2',.5,-24,rate=.75,lp=5000,fin=.02),                                               # the stem rises
 at(5.75,'f_ring',1.75,-19,.15,rate=.8,lp=4500,fin=.12,fout=1.1),                                    # the ring
 at(7.35,'f_ratchet',.7,-19,rate=.8,lp=5000,fin=.003)]                                            # the motor docks
C+=[at(7.6+.19*i,'f_cards',.32,-20+i*.5,s,rate=.85,lp=5200,fin=.02,pan=-.2+.1*i) for i,s in enumerate((.42,2.02,2.92,3.68,4.88))]   # five blades fan out
C+=[at(8.8,'f_taps',.6,-19,.28,rate=.85,lp=5000,fin=.003),at(9.4,'f_wire',.8,-14,rate=.7,lp=5500,fin=.003),   # hub, grille
 at(10.1,'f_spray',1.7,-24,1.0,rate=.62,lp=5000,fin=.2,fout=.7),                                 # the colour
 at(11.78,'f_dial',.45,-14,rate=.85,lp=5500,fin=.002),                                            # the switch
 dict(clip='f_fan',bed=True,at=11.9,len=DUR-11.9,db=-41,lp=4200,hp=180,fin=1.5,fout=1.2,env=[[11.9,-8],[13.4,0],[15.2,-1],[18.6,-2]]),
 at(13.3,'f_flap',1.5,-22,.9,lp=4500,hp=150,fin=.3,fout=.5),                                       # the sheet lifts at its edge
 at(14.0,'f_peel',.5,-21,1.35,rate=.9,lp=5200,pan=-.3),at(14.05,'f_sheet',1.5,-14,0,rate=.85,lp=5000,fin=.1,fout=.6,pan=.2)]   # the tape lets go, the paper flies
if __name__=='__main__': foley.main({'dur':DUR,'foley':C},sys.argv[1]); foley.master(sys.argv[1],sys.argv[1],-18.5)
