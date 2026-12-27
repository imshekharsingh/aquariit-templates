#define NEARR 7.f
#include "base.h"
// Syncing: four china balls on threads; whatever arrives on one side leaves on the other, and the colour goes with it
#define NB 4
#define R .40f
#define LL 6.25f
#define HY 5.70f
static int NT;static __thread int omp_shadow;static F TH[NB],COL[NB];static V PC[NB];
static F map(V p,int*m){F o=p.y+1.42f;F w=p.z+5.2f;/* floor runs up into the wall */F k=2.0f,h=fmaxf(k-fabsf(o-w),0)/k;o=fminf(o,w)-h*h*k/4;*m=1;
 for(int i=0;i<NB;i++){F b=ln(su(p,PC[i]))-R;if(b<o){o=b;*m=10+i;}
  /* two threads to each ball, front and back */V c=PC[i];F x0=(i-(NB-1)*.5f)*2*R;V n=v(sinf(TH[i]),-cosf(TH[i]),0);for(int s=0;s<(omp_shadow?0:1);s++){V a=ad(c,mu(n,-R*.93f)),e=v(x0,HY,s*1.05f);V q=su(p,a),g=su(e,a);F u=cl(dt(q,g)/dt(g,g),0,1);F d=ln(su(q,mu(g,u)))-.011f;if(d<o){o=d;*m=2;}}}
 return o;}
static const V KEY={-.30f,.95f,.42f};
static V env(V d){F h=cl(d.y*.5f+.5f,0,1);V c=mv(v(.20f,.07f,.26f),v(.52f,.34f,.60f),h);V a=nr(v(-.55f,.66f,.60f));V u=nr(cr(a,v(0,1,0)));c=ad(c,mu(v(1,.98f,.95f),7.f*soft(d,a,u,.36f,.42f,.03f)));V b=nr(v(.92f,.10f,.25f));c=ad(c,mu(v(1.f,.80f,.80f),2.4f*soft(d,b,nr(cr(b,v(0,1,0))),.05f,.9f,.04f)));return c;}
static V shade(V p,V n,V d,int m,F t){V L=nr(KEY);F l=fmaxf(dt(n,L),0),a=ao(p,n,.40f),sh;omp_shadow=1;sh=l>0?shadow(ad(p,mu(n,.012f)),L,.10f):0;omp_shadow=0;V Rf=su(d,mu(n,2*dt(d,n)));F co=fmaxf(-dt(d,n),0);
 if(m==1){V al=v(.24f,.065f,.38f);V am=ad(mu(v(.90f,.80f,1.f),.52f*(.15f+.85f*a)),mu(v(1.f,.95f,.90f),.85f*l*sh));/* the lit ball warms the floor beneath it */V e=v(0,0,0);for(int i=0;i<NB;i++)if(COL[i]>.01f){F q=ln(su(p,PC[i]));e=ad(e,mu(v(1.f,.42f,.05f),COL[i]*.22f/(q*q+.15f)));}
  V c=ml(al,ad(am,e));F r=(p.x*p.x+(p.z)*(p.z))*.022f;return mu(c,1.12f*expf(-r));}
 if(m==2)return mu(v(.95f,.80f,.78f),.25f+.6f*sh);
 int i=m-10;V al=mv(v(.95f,.90f,.84f),v(1.f,.40f,.030f),COL[i]);F wl=cl((dt(n,L)+.30f)/1.30f,0,1);F up=.5f+.5f*n.y;V am=mv(v(.40f,.17f,.48f),v(.62f,.54f,.66f),up);am=mu(am,(.3f+.7f*a));am=ad(am,mu(v(1.f,.96f,.90f),.62f*wl*mx(.45f,1,sh)));
 V c=ml(al,am);F f=.045f+.60f*powf(1-co,5);return ad(c,mu(env(Rf),f*(.45f+.55f*a)));}
#include "smart.h"
static void set(F t){F ph=(t+.33f)/1.1f;int k=floorf(ph);F u=ph-k;F A=.165f;for(int i=0;i<NB;i++)TH[i]=0;F s=A*sinf(3.14159265f*u);/* even beats go left, odd go right */
 if(k%2==0)TH[0]=-s;else TH[NB-1]=s;/* the colour runs through the row in the moment of the knock */F tr=ss(-.03f,.10f,u);F fr=(k%2==0)?NB-1:0,to=(k%2==0)?0:NB-1;F pos=mx(fr,to,tr);for(int i=0;i<NB;i++)COL[i]=ss(1.15f,.25f,fabsf(i-pos));
 for(int i=0;i<NB;i++){F x0=(i-(NB-1)*.5f)*2*R;PC[i]=v(x0+sinf(TH[i])*LL,HY-cosf(TH[i])*LL,0);}
 cam(v(6.6f,1.7f,8.0f),v(.30f,.05f,0),2470);CY=850;}
static V ink(void){return v(1.f,.90f,.86f);}
int main(int c,char**g){T=8.8f;sheet("cradle.raw");return run(c,g,ink);}
