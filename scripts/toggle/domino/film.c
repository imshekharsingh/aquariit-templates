#define NEARR 8.f
#include "base.h"
// Delivered: a row of dominoes passes a message along; each one falls white side down and blue side up, and the last one brings the tick
#define N 17
#define D .17f
static F TH[N],CT[N],ST[N],HT[N],BW[N],GP[N];static V P0[N],FD[N],RD[N],CN[N];static F RAD[N];
static F tile(V p,int i,F*uu,F*xx,F*ww){V q=su(p,P0[i]);F x=dt(q,RD[i]),z=dt(q,FD[i]);F u=q.y*CT[i]+z*ST[i],w=z*CT[i]-q.y*ST[i];if(uu){*uu=u;*xx=x;*ww=w;}return rbox(v(x,u-HT[i]*.5f,w+D*.5f),v(BW[i],HT[i]*.5f,D*.5f),.045f);}
static F map(V p,int*m){F o=p.y;*m=1;for(int i=0;i<N;i++){if(ln(su(p,CN[i]))-RAD[i]>o)continue;F b=tile(p,i,0,0,0);if(b<o){o=b;*m=10+i;}}return o;}
static const V KEY={-.60f,.90f,.52f};
static V env(V d){V c=mv(v(.62f,.28f,.24f),v(.78f,.66f,.70f),cl(d.y*.5f+.5f,0,1));V a=nr(v(-.75f,.80f,-.10f));V u=nr(cr(a,v(0,1,0)));return ad(c,mu(v(1,.98f,.95f),5.f*soft(d,a,u,.50f,.34f,.05f)));}
static F seg(F x,F y,F ax,F ay,F bx,F by){F dx=bx-ax,dy=by-ay,t=cl(((x-ax)*dx+(y-ay)*dy)/(dx*dx+dy*dy),0,1);x-=ax+dx*t;y-=ay+dy*t;return sqrtf(x*x+y*y);}
static V shade(V p,V n,V d,int m,F t){V L=nr(KEY);F l=fmaxf(dt(n,L),0),a=ao(p,n,.45f),sh=l>0?shadow(ad(p,mu(n,.012f)),L,.11f):0;V Rf=su(d,mu(n,2*dt(d,n)));F co=fmaxf(-dt(d,n),0);
 if(m==1){V al=v(.93f,.185f,.105f);V am=ad(mu(v(1.f,.86f,.92f),.46f*(.2f+.8f*a)),mu(v(1.f,.95f,.88f),.72f*sh*l));F r=(p.x*p.x+(p.z-1)*(p.z-1))*.0055f;return mu(ml(al,am),1.06f*expf(-r));}
 int i=m-10;F u,x,w;tile(p,i,&u,&x,&w);F bk=ss(-D+.030f,-D+.018f,w);V al=mv(v(.95f,.90f,.84f),v(.030f,.115f,.62f),bk);
 if(i==N-1){F h=HT[i];F q=fminf(seg(x,h*.5f-u,-.36f,-.30f,-.10f,-.56f),seg(x,h*.5f-u,-.10f,-.56f,.42f,-.02f));al=mv(al,v(.95f,.90f,.84f),bk*ss(.078f,.066f,q));}
 V am=ad(mu(mv(v(.72f,.30f,.26f),v(.62f,.58f,.66f),.5f+.5f*n.y),.30f+.70f*a),mu(v(1.f,.96f,.90f),.74f*cl((dt(n,L)+.15f)/1.15f,0,1)*sh));
 V c=ml(al,am);F f=.04f+.50f*powf(1-co,5);return ad(c,mu(env(Rf),f*(.4f+.6f*a)*(.35f+.65f*sh)));}
#include "smart.h"
static F contact(int i){/* the lean at which tile i first touches the next one */return asinf(cl((GP[i]-D)/HT[i],0,1));}
static F BO;static void chain(F s){/* s = how far the message has come, in tiles */for(int i=0;i<N;i++)TH[i]=0;if(s<=0)return;int k=s;if(k>N-1)k=N-1;F u=s-k;if(k<N-1)TH[k]=contact(k)*(.45f*u+.55f*u*u);else{/* the big one is heavy: slow to go, then all at once */u=cl(u,0,1);TH[k]=1.5707963f*(.14f*u+.86f*powf(u,2.5f));TH[k]-=BO;}
 for(int i=k-1;i>=0;i--){F ph=TH[i+1];TH[i]=ph+asinf(cl((GP[i]*cosf(ph)-D)/HT[i],-1,1));}}
static F head(F w){return sinf(6.2831853f*(.9f*w-.04f))*(1-ss(.75f,1.f,w));}
static void path(void){/* one wide S from the back to the viewer; the last one stands square to them */F x=-1.55f,z=-7.35f;for(int i=0;i<N;i++){F w=(F)i/(N-1),a=head(w);GP[i]=.66f;HT[i]=1.24f;BW[i]=.44f;if(i==N-1){HT[i]=1.75f;BW[i]=.90f;}P0[i]=v(x,0,z);FD[i]=v(sinf(a),0,cosf(a));RD[i]=v(cosf(a),0,-sinf(a));F b=(a+head((i+1.f)/(N-1)))*.5f;x+=sinf(b)*GP[i];z+=cosf(b)*GP[i];}
 static int once;if(!once++)fprintf(stderr,"end %.2f %.2f\n",P0[N-1].x,P0[N-1].z);}
static void set(F t){F s=0;BO=0;if(t<2.90f)s=(N-1)*cl((t-.10f)/2.80f,0,1);else if(t<5.2f){s=N-1+cl((t-2.90f)/.74f,0,1);F q=t-3.64f;if(q>0&&q<.22f)BO=.030f*sinf(3.14159265f*q/.22f);}else s=N*(1-ease((t-5.2f)/2.8f));path();chain(s);
 for(int i=0;i<N;i++){CT[i]=cosf(TH[i]);ST[i]=sinf(TH[i]);V up=ad(mu(FD[i],ST[i]),v(0,CT[i],0));CN[i]=ad(P0[i],mu(up,HT[i]*.5f));RAD[i]=sqrtf(HT[i]*HT[i]*.25f+BW[i]*BW[i]+D*D);}
 cam(v(.0f,14.6f,7.6f),v(0,0,-2.2f),2330);CY=622;}
static V ink(void){return v(.16f,.02f,.05f);}
int main(int c,char**g){T=8.2f;sheet("domino.raw");return run(c,g,ink);}
