"""Rolls the marbles once and keeps what each shot shows in marbles.npz:  python bake.py"""
import json,os,sys; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import numpy as np; from sim import run,crowd
SH=json.load(open(HERE+'/shots.json')); DOWN=3.6+2.4; T={k:v[0] for k,v in SH.items()}
S={'flood':run(crowd(0,6.4,200,3),13,lambda k,t:.5 if t<DOWN else None),
   'calm':run([(0,-1.5,0),(1.3,2,0),(2.5,-.6,1),(3.8,1.4,0),(5.0,-2,0),(6.2,.8,0),(7.4,-1,0)],10,lambda k,t:.45),
   'split':run(crowd(0,15.5,400,5),19,lambda k,t:.5,plate=True)}
FROM={'hook':('flood',DOWN-1.7),'calm':('calm',2.6),'flood':('flood',2.4),'look':('flood',2.4+T['look']-T['flood']),**{k:('split',3+T[k]-T['split']) for k in('split','orders','end')}}
out={}
for k,(n,s) in FROM.items():
    P,Q,_,_,big=S[n]; a=round(s*24); m=round((SH[k][1]-SH[k][0])*24)+3; P,Q=P[a:a+m],Q[a:a+m]
    i=np.where(((P[:,:,2]>-20)&(P[:,:,1]<17)).any(0))[0]; P,Q=P[:,i],Q[:,i].copy()
    for f in range(1,m): Q[f]*=np.where((Q[f]*Q[f-1]).sum(-1)<0,-1,1)[:,None]          # the short way round
    P=np.where(P[:,:,2:]<-20,np.array([0,31,-30.]),P)
    out.update({k+'_p':np.round(P*1000).astype(np.int16),k+'_q':np.round(Q*30000).astype(np.int16),k+'_big':big[i]})
np.savez_compressed(HERE+'/marbles.npz',**out)
