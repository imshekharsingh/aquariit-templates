#include "base.h"
// Downloading: a polished ball runs down one long groove and paints it as it goes
#define RG .285f
#define RB .245f
#define AX .98f
#define RT .54f
static F S0,EE,BS,BF,TM,DN;static V PB;static F LEN;static int NW;
/* path: three slopes joined by two round bends. Left in at the top, right out at the bottom */
static V P0[4],P1[4];static F SL[8];
static void seg(V p,V a,V b,F s0,F*bd,F*bs){V e=su(b,a),w=su(p,a);F l=ln(e),h=cl(dt(w,e)/(l*l),0,1);F d=hypotf(w.x-e.x*h,w.y-e.y*h);if(d<*bd){*bd=d;*bs=s0+h*l;}}
static const F TH=.13f;/* slope angle */
static V C1,C2;static F L0,L1,L2,AR;
static void setup(void){F c=cosf(TH),s=sinf(TH);C1=v(AX-.42f,1.02f,0);C2=v(-(AX-.42f),C1.y-2*RT/c-2*(AX-.42f)*s/c*0-.0f,0);
 /* slope 1 runs right and down into the top of bend 1; bend 1 turns through to a slope running left and down */
 V a1=ad(C1,v(RT*s,RT*c,0)),b1=ad(C1,v(RT*s,-RT*c,0));/* leaving bend 1 at the bottom, heading left+down */
 V dl=v(-c,-s,0);L1=2*(AX-.42f)/c;V a2=ad(b1,mu(dl,L1));C2=ad(a2,v(s*RT,-c*RT,0));/* centre below-right normal */
 V b2=ad(C2,v(-s*RT,-c*RT,0));L0=3.6f;P0[0]=su(a1,mu(v(c,-s,0),L0));P1[0]=a1;P0[1]=b1;P1[1]=a2;P0[2]=b2;L2=3.8f;P1[2]=ad(b2,mu(v(c,-s,0),L2));AR=RT*(3.14159265f-2*TH);
 LEN=L0+AR+L1+AR+L2;}
static F path(V p,F*s){F d=9;seg(p,P0[0],P1[0],0,&d,s);seg(p,P0[1],P1[1],L0+AR,&d,s);seg(p,P0[2],P1[2],L0+2*AR+L1,&d,s);
 /* bend 1: from angle +(90-TH) down to -(90-TH), on the right; bend 2 the same on the left */
 V w=su(p,C1);F a=atan2f(w.y,w.x),M=1.5707963f-TH;if(fabsf(a)<M){F q=fabsf(hypotf(w.x,w.y)-RT);if(q<d){d=q;*s=L0+(M-a)*RT;}}
 w=su(p,C2);a=atan2f(w.y,-w.x);if(fabsf(a)<M){F q=fabsf(hypotf(w.x,w.y)-RT);if(q<d){d=q;*s=L0+AR+L1+(M-a)*RT;}}return d;}
static V at(F s){F M=1.5707963f-TH;if(s<L0)return ad(P0[0],mu(su(P1[0],P0[0]),s/L0));s-=L0;if(s<AR){F a=M-s/RT;return ad(C1,v(RT*cosf(a),RT*sinf(a),0));}s-=AR;if(s<L1)return ad(P0[1],mu(su(P1[1],P0[1]),s/L1));s-=L1;if(s<AR){F a=M-s/RT;return ad(C2,v(-RT*cosf(a),RT*sinf(a),0));}s-=AR;return ad(P0[2],mu(su(P1[2],P0[2]),s/L2));}
static F map(V p,int*m){*m=1;if(p.z>.42f){F b=ln(su(p,PB))-RB;F o=p.z-.30f;if(b<o){*m=2;return b;}return o;}
 F s=0,d=path(p,&s);F tube=RG-hypotf(d,p.z-.02f);/* carve, with a soft lip */F k=.075f,a=p.z,h=fmaxf(k-fabsf(a-tube),0)/k;F w=fmaxf(a,tube)+h*h*h*k/6;w*=.93f;F b=ln(su(p,PB))-RB;if(b<w){*m=2;return b;}return w;}
static const V KEY={-.55f,.66f,.80f};
static V env(V d){F h=cl(d.z,0,1);V c=mv(v(.85f,.62f,.55f),v(.42f,.50f,.66f),h);c=mu(c,.80f);{V f=nr(v(0,-.28f,1));F q=dt(d,f);c=mv(c,v(.055f,.075f,.15f),ss(.55f,.93f,q)*.92f);}
 V a=nr(v(-.60f,.62f,.62f));V u=nr(cr(a,v(0,0,1))),w=cr(a,u);F kk=dt(d,a);if(kk>0){F x=dt(d,u)/kk,y=dt(d,w)/kk;c=ad(c,mu(v(1,.985f,.96f),5.5f*ss(.54f,.44f,fabsf(x))*ss(.40f,.30f,fabsf(y))));}
 V b=nr(v(.85f,-.25f,.40f));F k=soft(d,b,nr(cr(b,v(0,0,1))),1.0f,.09f,.05f);return ad(c,mu(v(.92f,.96f,1.f),2.6f*k));}
static V wall(V p,V n,V d,F t,int hit){V L=nr(KEY);F l=fmaxf(dt(n,L),0),sh=l>0?shadow(ad(p,mu(n,.004f)),L,.13f):0,a=ao(p,n,.34f);F s=0,q=path(p,&s);
 V al=v(.47f,.69f,.95f);/* the coat: only inside the groove, crisp at the lip, round at both ends */
 F ed=ss(.262f,.250f,q)*ss(.004f,-.012f,p.z);F fr=BF+sqrtf(fmaxf(.0f,.05f-q*q*.6f))-.12f,tl=S0+sqrtf(fmaxf(0,.07f-q*q));F f2=BS+sqrtf(fmaxf(.0f,.05f-q*q*.6f))-.12f;F on=ed*fmaxf(ss(.012f,-.012f,s-fr)*ss(-.012f,.012f,s-tl),NW?ss(.012f,-.012f,s-f2):0);
 al=mv(al,v(.98f,.255f,.115f),on);
 V am=ad(mu(v(.90f,.95f,1.f),.50f*(.22f+.78f*a)),mu(v(1.f,.965f,.92f),.74f*l*sh));am=ad(am,mu(v(.30f,.06f,.0f),ss(.55f,.24f,q)*(1-a)*1.2f*ss(.3f,-.1f,s-fr)*ss(-.3f,.1f,s-tl)));
 V c=ml(al,am);F co=fmaxf(-dt(d,n),0);if(!hit){V R=su(d,mu(n,2*dt(d,n)));c=ad(c,mu(env(R),(.02f+.05f*on)*(.3f+.7f*a)+.16f*powf(1-co,5)));}return mu(c,1.05f*expf(-((p.x+.3f)*(p.x+.3f)*.02f+(p.y-.6f)*(p.y-.6f)*.018f)));}
static V shade(V p,V n,V d,int m,F t){if(m!=2)return wall(p,n,d,t,0);
 /* glazed white china: one clean round shape, light above, soft below, a touch of orange from behind */
 V L=nr(KEY);F l=fmaxf(dt(n,L),0),sh=l>0?shadow(ad(p,mu(n,.012f)),L,.16f):0;V R=su(d,mu(n,2*dt(d,n)));F co=fmaxf(-dt(d,n),0);V q=su(at(cl(BS-.4f,0,LEN)),PB);q.z=-.12f;V bk=nr(q);F or=powf(fmaxf(.5f+.5f*dt(n,bk),0),2.6f);
 F up=.5f+.5f*n.y;V am=mv(v(.40f,.50f,.68f),v(.74f,.80f,.90f),up);am=mu(am,.62f);am=ad(am,mu(v(1.f,.97f,.93f),.60f*l*(.35f+.65f*sh)));am=ad(am,mu(v(.85f,.20f,.06f),.42f*or));
 V c=ml(v(.97f,.965f,.95f),am);F f=.045f+.45f*powf(1-co,5);V a=nr(v(-.50f,.62f,.70f));V u=nr(cr(a,v(0,0,1)));F k=soft(R,a,u,.46f,.34f,.05f);V e=mv(v(.36f,.55f,.80f),v(.80f,.88f,.98f),ss(-.3f,.8f,R.y));return ad(c,ad(mu(e,f*.6f),mu(v(1,.99f,.97f),.85f*k)));}
#include "smart.h"
static F KS;static V INK;
static void set(F t){static int ok=0;if(!ok){setup();ok=1;}TM=t;
 /* the ball: even roll, a touch slower in the bends' tops and quicker down the slopes. The coat rests, then slides away after it */
 F v0=2.05f;F x0=1.95f;/* where it is at t=0 */F s=x0+LEN*0;(void)s;F tt=t;F lap=T;F run=(tt<6.6f)?tt:tt-lap;{F q=x0;int n=fabsf(run)*600;F h=(run<0?-1:1)/600.f;for(int i=0;i<n;i++){F e1=(q-4.25f)/.62f,e2=(q-6.93f)/.62f;q+=h*v0*(1.12f-.42f*expf(-e1*e1)-.42f*expf(-e2*e2));}BS=q;}
 S0=-1;NW=tt>=6.6f;BF=tt<6.6f?BS:LEN+2;F z=(tt-5.0f)/3.6f;if(z>0)S0=-1+(LEN+1.f)*ease(z)*1.02f;F s0=S0;(void)s0;PB=at(cl(BS,-0.f,LEN));if(BS<0||BS>LEN)PB=v(9,9,0);PB.z=.02f+RB-RG+.0f;
 if(tt>=6.6f){/* the next ball comes in behind the last of the coat */}
 cam(v(0,-2.6f,9.0f),v(0,0,0),2920);CY=850;}
static V ink(void){return v(.05f,.12f,.30f);}
int main(int c,char**g){T=9;if(c>3&&atof(g[1])<-1){sheet("marble.raw");unsigned char*o=malloc(W*H*3);for(int i=atoi(g[2]);i<atoi(g[3]);i++){set(i/30.f);smart();out(o,i,ink());fwrite(o,1,W*H*3,stdout);}return 0;}if(c<2){for(F t=0;t<5;t+=.1f){set(t);printf("%.1f %.2f %.2f\n",t,BS,PB.x);}for(F t=8;t<9;t+=.1f){set(t);printf("%.1f %.2f %.2f\n",t,BS,PB.x);}return 0;}sheet("marble.raw");return run(c,g,ink);}
