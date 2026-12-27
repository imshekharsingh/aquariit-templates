#include "base.h"
// Weather: a real little cloud held in a pane of glass. It drifts off the sun, and the light spreads out from the sun over the pane, the wall and the word.
static F MV,WM,FR;
#pragma omp threadprivate(WM)
static unsigned char*NM;
static F h3(int x,int y,int z){unsigned h=x*374761393u+y*668265263u+z*2147483647u*3u+z*1274126177u;h=(h^(h>>13))*1274126177u;return((h^(h>>16))&0xffffff)/16777216.f;}
static F vn(V p){int i=floorf(p.x),j=floorf(p.y),k=floorf(p.z);F a=p.x-i,b=p.y-j,c=p.z-k;a=a*a*a*(a*(a*6-15)+10);b=b*b*b*(b*(b*6-15)+10);c=c*c*c*(c*(c*6-15)+10);
 #define h(u,w,q) h3(i+u,j+w,k+q)
 return mx(mx(mx(h(0,0,0),h(1,0,0),a),mx(h(0,1,0),h(1,1,0),a),b),mx(mx(h(0,0,1),h(1,0,1),a),mx(h(0,1,1),h(1,1,1),a),b),c);}
static F fbm(V p,int n){F s=0,a=.5f;for(int i=0;i<n;i++){s+=a*vn(p);a*=.5f;p=v(p.x*2.03f+p.y*.2f+11,p.y*2.03f-p.x*.2f+5,p.z*2.03f+7);}return s;}
static const F CL[9][4]={{-.70f,-.16f,.0f,.30f},{-.36f,.06f,.05f,.40f},{.06f,.24f,.0f,.47f},{.46f,.04f,.05f,.38f},{.80f,-.16f,.0f,.26f},{.0f,-.14f,.18f,.36f},{-.40f,-.20f,.14f,.30f},{.42f,-.20f,.14f,.32f},{-.98f,-.28f,.0f,.17f}};
static F CXA[2],PH[2],CY0,TEMP,TM;
static F map(V p,int*m){*m=0;return 9;}static V shade(V p,V n,V d,int m,F t){return v(0,0,0);}
static F tile(F x,F y,F h,F r){F a=fabsf(x)-(h-r),b=fabsf(y)-(h-r);return sqrtf(fmaxf(a,0)*fmaxf(a,0)+fmaxf(b,0)*fmaxf(b,0))+fminf(fmaxf(a,b),0)-r;}
static F dens(V p,int n){int w=p.x>(CXA[0]+CXA[1])*.5f;V q=v((p.x-CXA[w])/.86f,(p.y-CY0)/.86f,p.z/.86f);F d=9;for(int i=0;i<9;i++)d=smin(d,ln(su(q,v(CL[i][0],CL[i][1],CL[i][2])))-CL[i][3],.12f);if(d>.26f)return 0;d=-smin(-d,q.y+.40f,.10f);
 F z=PH[w];F f=fbm(v(q.x*2.3f+3-z*.4f,q.y*2.3f-z*.5f,q.z*2.3f+1+z),n)-.47f;F e=-d+.52f*f+.03f;return e<=0?0:ss(0,.16f,e)*12*ss(-.012f,-.075f,tile(p.x,p.y,1.30f,.36f));}
static const V SUN={.38f,.44f,-1.15f};
static V air(F x,F y){/* the sky behind the cloud */F u=cl((y+1.3f)/2.6f,0,1);V c=mv(mv(v(.20f,.27f,.40f),v(.035f,.065f,.15f),u),mv(v(.26f,.55f,.92f),v(.022f,.17f,.62f),powf(u,.75f)),WM);F r=hypotf(x-SUN.x,y-SUN.y);c=ad(c,mu(v(1.f,.62f,.24f),mx(.35f,.75f,WM)*expf(-r*r/.22f)));c=ad(c,mu(v(1.f,.80f,.50f),.35f*expf(-r/.55f)*mx(.5f,1,WM)));return ad(c,mu(v(1.f,.92f,.72f),2.4f*ss(.30f,.17f,r)));}
static V inside(F x,F y,int px,int py){V c=air(x,y);F T0=1;V L=v(0,0,0);int N=64;F z=.62f,dz=1.24f/N;z-=dz*hs(px,py);for(int i=0;i<N&&T0>.01f;i++,z-=dz){V p=v(x,y,z);F s=dens(p,5);if(s<=0)continue;V l=su(SUN,p);F ds=ln(l);l=mu(l,1/ds);F o=0;for(int k=1;k<=6;k++)o+=dens(ad(p,mu(l,.055f*k)),3)*.055f;F up=0;for(int k=1;k<=4;k++)up+=dens(ad(p,v(-.03f*k,.075f*k,.04f*k)),3)*.075f;
  F mu0=-l.z*-1;/* looking along -z */F c0=-l.z;F ph=.32f+1.9f*powf(fmaxf(c0,0),7);(void)mu0;F sunl=(expf(-o*1.15f)+.28f*expf(-o*.22f))*ph;V a=ad(mu(mv(v(1.f,.70f,.40f),v(1.f,.80f,.54f),WM),mx(.95f,2.5f,WM)*sunl),mu(mv(v(.34f,.45f,.66f),v(.60f,.68f,.86f),WM),.16f+.70f*expf(-up*.46f)));
  F al=1-expf(-s*dz);L=ad(L,mu(a,al*T0*.80f));T0*=1-al;}return ad(L,mu(c,T0));}
#define SC 345.f
#define TY 830.f
#define T 11.f
#define TEN 419
#define DEG 618
static F track(F t){/* one way only: off the sun, a slow drift, then out behind the frame; the next one follows once the sky is empty */return .26f-.96f*ease((t-.05f)/2.8f)-.12f*ss(2.0f,5.6f,t)-4.52f*ease((t-3.9f)/6.9f);}
static unsigned char*WD;
/* the light's edge: a wide soft circle that grows from the sun, over about two seconds, and draws back into it */
static F lit(F X,F Y){return ease((FR-hypotf(X-SUN.x,Y-SUN.y))/3.6f);}

static void frame(F t,unsigned char*o,int fi){t=fmodf(t+T,T);F x0=track(t);CXA[0]=x0;CXA[1]=x0+5.6f;PH[0]=.055f*(t+T);PH[1]=.055f*t;CY0=.12f;F D=fminf(fabsf(CXA[0]-.26f),fabsf(CXA[1]-.26f));FR=7.8f*ease((t-.80f)/2.9f)*(1-ease((t-8.05f)/2.85f));TEMP=6*ease((t-1.15f)/2.0f)*(1-ease((t-8.6f)/2.0f));
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){F X1=(x+.5f-540)/SC,Y1=-(y+.5f-TY)/SC,d1=tile(X1,Y1,1.30f,.36f);int nq=(d1>-.045f&&d1<.02f)||(d1<0&&Y1<-.45f&&X1<.25f)?4:1;V s=v(0,0,0);for(int q=0;q<nq;q++){F X=nq==1?X1:(x+(q%2+.5f)/2-540)/SC,Y=nq==1?Y1:-(y+(q/2+.5f)/2-TY)/SC;F d=tile(X,Y,1.30f,.36f);V k;WM=lit(X,Y);F ed=4*WM*(1-WM);
  /* the wall, and the light and shade the pane throws on it */V wl=mv(v(.010f,.022f,.070f),v(.024f,.048f,.135f),ss(-3,2.5f,Y)),wa=mv(v(.86f,.40f,.20f),v(1.02f,.62f,.36f),ss(-3,2.2f,Y));F gr=hypotf(X-SUN.x,Y-SUN.y);wa=ad(wa,mu(v(.30f,.20f,.10f),expf(-gr*gr/3.2f)));
  F sh=ss(.30f,-.12f,tile(X+.10f*WM,Y+.13f+.10f*WM,1.28f,.36f));wl=mu(wl,1-.60f*sh);wa=v(wa.x*(1-.34f*sh),wa.y*(1-.50f*sh),wa.z*(1-.52f*sh));wl=mv(mv(wl,mu(v(.46f,.20f,.42f),1-.35f*sh),ss(0,.50f,WM)),wa,ss(.30f,1,WM));k=wl;
  if(d<.012f){/* glass: the edge bends what is behind it */F e=ss(-.20f,0,d);F nx,ny;{F h=.004f;nx=(tile(X+h,Y,1.3f,.36f)-tile(X-h,Y,1.3f,.36f))/(2*h);ny=(tile(X,Y+h,1.3f,.36f)-tile(X,Y-h,1.3f,.36f))/(2*h);}F bd=-.15f*e*e;V i=inside(X+nx*bd,Y+ny*bd,x*2+q%2,y*2+q/2);
   i=mu(i,1-.30f*ss(-.16f,-.01f,d));F li=fmaxf(nx*-.55f+ny*.80f,0),lo=fmaxf(nx*.62f-ny*.55f,0);F r1=ss(-.030f,-.010f,d)*ss(.004f,-.006f,d),r2=ss(-.115f,-.075f,d)*ss(-.030f,-.075f,d);
   i=ad(i,mu(v(.80f,.90f,1.f),r1*(.10f+1.05f*li*li+.30f*lo)));i=ad(i,mu(v(1.f,.74f,.42f),(r1*.9f*lo+r2*.30f*(lo+.25f*li))*mx(.35f,1,WM)));
   {F XX=(X+1.02f)*430+272,YY=(-.86f-Y)*430+212;int a=floorf(XX),b=floorf(YY);if(a>=0&&b>=0&&a<999&&b<399){F t=0;/* the number rolls up like a counter */F u=XX-a;for(int h=0;h<7;h++){int col=a>=DEG?2:a>=TEN?1:0;F r=TEMP-h;if(col==2){if(h)continue;r=0;}else if(col==0){if(h!=0&&h!=6)continue;F q=cl(TEMP-1,0,1);r=h?q-1:q;}F y2=YY+r*300.f;int bb=floorf(y2);if(bb<0||bb>=399)continue;F w=y2-bb;unsigned char*z=NM+(bb+400*h)*1000+a;t+=mx(mx(z[0],z[1],u),mx(z[1000],z[1001],u),w)/255*(col==2?1:ss(26,84,YY)*ss(372,316,YY));}t=fminf(t,1);i=mv(i,v(1.3f,1.3f,1.3f),t*.97f);}}
   k=mv(k,i,ss(.004f,-.004f,d));}
  s=ad(s,v(fminf(k.x,2.2f),fminf(k.y,2.2f),fminf(k.z,2.2f)));}F*p=B+(y*W+x)*3;p[0]=s.x/nq;p[1]=s.y/nq;p[2]=s.z/nq;}
 F lt=lit(0,-1.8f),so=1-ss(.25f,.48f,lt),su=ss(.52f,.75f,lt);
 #pragma omp parallel for
 for(int i=0;i<W*H;i++){int y=i/W,x=i%W;F q=0;if(y>=1400&&y<1510)q=(so*WD[(y-1400)*W+x]+su*WD[(y-1290)*W+x])/255.f;for(int k=0;k<3;k++){static const F IW[3]={.97f,.97f,.98f},ID[3]={.20f,.09f,.06f};F z=mx(tmo(B[i*3+k]),mx(IW[k],ID[k],ss(.35f,.65f,lt)),q);z+=(hs(x+k*7+fi*13,y)-.5f)/110;o[i*3+k]=cl(z*255+.5f,0,255);}}}
int main(int c,char**g){FILE*f=fopen("d.raw","rb");NM=malloc(2800000);if(fread(NM,1,2800000,f)<2800000)return 1;f=fopen("w.raw","rb");WD=malloc(W*220);if(fread(WD,1,W*220,f)<W*220)return 1;unsigned char*o=malloc(W*H*3);if(atof(g[1])<0){for(int i=0;i<T*30-.5f;i++){frame(i/30.f,o,i);fwrite(o,1,W*H*3,stdout);}}else for(int i=1;i<c;i++){frame(atof(g[i]),o,i);fwrite(o,1,W*H*3,stdout);}}
