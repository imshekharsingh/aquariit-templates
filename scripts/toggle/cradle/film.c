// Syncing: four porcelain balls on threads in front of one plain wall; the colour crosses the row with each knock
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <omp.h>
#define W 1080
#define H 1920
#define NB 4
#define R 95.f
#define CY 830.f
#define LL 1500.f
#define BT 1.4f
#define T 8.4f
#define NS 12
typedef float F;typedef struct{F x,y,z;}V;
static V v(F a,F b,F c){V r={a,b,c};return r;}static V ad(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);}static V su(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}static V mu(V a,F s){return v(a.x*s,a.y*s,a.z*s);}static V ml(V a,V b){return v(a.x*b.x,a.y*b.y,a.z*b.z);}static F dt(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}static F ln(V a){return sqrtf(dt(a,a));}static V nr(V a){return mu(a,1/ln(a));}
static F cl(F a,F l,F h){return a<l?l:a>h?h:a;}static F ss(F a,F b,F x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}static F mx(F a,F b,F t){return a+(b-a)*t;}static V mv(V a,V b,F t){return v(mx(a.x,b.x,t),mx(a.y,b.y,t),mx(a.z,b.z,t));}
static F hs(int a,int b){unsigned h=a*374761393u+b*668265263u;h=(h^(h>>13))*1274126177u;return((h^(h>>16))&0xffffff)/16777216.f;}
static F tm(F x){x=x<0?0:x;x=x<.78f?x:.78f+.22f*(1-expf(-(x-.78f)/.22f));return x<=.0031308f?12.92f*x:1.055f*powf(x,1/2.4f)-.055f;}
typedef struct{V c[NB];F q[NB],a[NB];}S;/* y points down, z to the viewer */
static S at(F t){S s;F ph=(t+.42f)/BT;int k=floorf(ph);F u=ph-k,A=.092f*sinf(3.14159265f*u);for(int i=0;i<NB;i++)s.a[i]=0;if(k&1)s.a[NB-1]=A;else s.a[0]=-A;
 F f=ss(-.02f,.20f,u),fr=(k&1)?0:NB-1,to=(k&1)?NB-1:0,p=mx(fr,to,f);for(int i=0;i<NB;i++){s.q[i]=ss(1.1f,.1f,fabsf(i-p));s.c[i]=v(540+(i-1.5f)*2*R+sinf(s.a[i])*LL,CY-LL+cosf(s.a[i])*LL,0);}return s;}
static F shd(const S*s,V p,V L,int me,F lo,F hi){F m=1;for(int i=0;i<NB;i++){if(i==me)continue;V d=su(s->c[i],p);F k=dt(d,L);if(k<=0)continue;F h=ln(su(d,mu(L,k)));m*=1-ss(hi*R,lo*R,h);}return m;}
static F occ(const S*s,V p,V n,int me){F m=1;for(int i=0;i<NB;i++){if(i==me)continue;V d=su(s->c[i],p);F r=ln(d);F c=dt(d,n)/r;m*=1-cl(.5f+.5f*c,0,1)*cl(c+.25f,0,1)*fminf(R*R/(r*r),1);}return m;}
static V warm(const S*s,V p,V n,int me){F e=0;for(int i=0;i<NB;i++){if(i==me)continue;V d=su(s->c[i],p);F r=ln(d);e+=s->q[i]*cl(.35f+.65f*dt(d,n)/r,0,1)*R*R/(r*r+R*.3f*R);}return mu(v(1.f,.40f,.10f),e);}
static V pix(const S*s,F x,F y){static const V KL={-.52f,-.66f,.62f};V L=nr(KL);
 for(int i=0;i<NB;i++){F dx=(x-s->c[i].x)/R,dy=(y-s->c[i].y)/R,r2=dx*dx+dy*dy;if(r2>=1)continue;V n=v(dx,dy,sqrtf(1-r2)),p=ad(s->c[i],mu(n,R));F w=cl((dt(n,L)+.55f)/1.55f,0,1);w=w*w*(1.6f-.6f*w);F o=occ(s,p,n,i),sh=mx(.74f,1,shd(s,p,L,i,.35f,1.35f));
  V al=mv(v(.93f,.915f,.895f),v(1.f,.300f,.030f),s->q[i]);V am=mv(v(.46f,.42f,.41f),v(.58f,.59f,.62f),.5f-.5f*n.y);V c=ml(al,ad(mu(am,.30f+.70f*o),mu(v(.62f,.60f,.57f),w*sh)));c=ad(c,ml(al,mu(warm(s,p,n,i),.16f)));
  V rf=v(2*n.z*n.x,2*n.z*n.y,2*n.z*n.z-1);V h=nr(v(-.50f,-.66f,.56f));F k=1-dt(rf,h);c=ad(c,mu(v(1,.99f,.97f),.34f*expf(-k*k/.020f)+.10f*expf(-k/.22f)));F fz=powf(1-n.z,4);c=mv(c,v(.80f,.78f,.76f),.30f*fz*o);return c;}
 /* the wall */V p=v(x,y,-1.75f*R),n=v(0,0,1);F g=expf(-((x-470)*(x-470)/(1100.f*1100)+(y-700)*(y-700)/(1500.f*1500)));V c=mu(v(.800f,.725f,.655f),.80f+.24f*g);F sh=shd(s,p,L,-1,.20f,1.75f);c=ml(c,mv(v(.68f,.61f,.59f),v(1,1,1),sh));c=mu(c,occ(s,p,n,-1)*.35f+.65f);c=ad(c,ml(c,mu(warm(s,p,n,-1),.55f)));
 /* one thin thread to each ball, and nothing of it on the wall */for(int i=0;i<NB;i++){if(y>s->c[i].y-R*.9f)continue;F px=540+(i-1.5f)*2*R,k=(y-(CY-LL))/(cosf(s->a[i])*LL),tx=px+(s->c[i].x-px)*k;if(fabsf(x-tx)<1.5f)c=mv(c,v(.36f,.33f,.32f),.75f);}
 return c;}
int main(int c,char**g){FILE*f=fopen("cradle.raw","rb");unsigned char*tx=malloc(W*H),*o=malloc(W*H*3);if(!f||fread(tx,1,W*H,f)<1)return 1;int all=atof(g[1])<0,n=all?(int)(T*30+.5f):c-1;for(int i=0;i<n;i++){F t=all?i/30.f:atof(g[i+1]);S s[NS];for(int k=0;k<NS;k++)s[k]=at(fmodf(t+((k+.5f)/NS-.5f)*.6f/30+T,T));
 #pragma omp parallel for schedule(dynamic,8)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){V a=v(0,0,0);for(int k=0;k<NS;k++)a=ad(a,pix(&s[k],x+(k+.5f)/NS,y+fmodf(k*.618034f+.31f,1)));F z[3]={a.x/NS,a.y/NS,a.z/NS};static const F ink[3]={.16f,.13f,.13f};for(int k=0;k<3;k++){F q=mx(tm(z[k]),ink[k],tx[y*W+x]/255.f)+(hs(x+k*7+i*13,y)-.5f)/160;o[(y*W+x)*3+k]=cl(q*255+.5f,0,255);}}
 fwrite(o,1,W*H*3,stdout);}}
