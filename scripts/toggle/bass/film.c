// Bass: a pool of magnetic liquid inside a dial. The dial sets how far it stands up in spikes; every drum hit makes it leap.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <omp.h>
#define W 1080
#define H 1920
typedef float F;typedef struct{F x,y,z;}V;
static V v(F a,F b,F c){V r={a,b,c};return r;}static V ad(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);}static V mu(V a,F s){return v(a.x*s,a.y*s,a.z*s);}static V ml(V a,V b){return v(a.x*b.x,a.y*b.y,a.z*b.z);}static F dt(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}static V nr(V a){return mu(a,1/sqrtf(dt(a,a)));}static V cr(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static F cl(F a,F l,F h){return a<l?l:a>h?h:a;}static F ss(F a,F b,F x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}static F mx(F a,F b,F t){return a+(b-a)*t;}static V mv(V a,V b,F t){return v(mx(a.x,b.x,t),mx(a.y,b.y,t),mx(a.z,b.z,t));}
static F hs(int a,int b){unsigned h=a*374761393u+b*668265263u;h=(h^(h>>13))*1274126177u;return((h^(h>>16))&0xffffff)/16777216.f;}
// ---- the clock
#define T 7.65f
#define BT .85f
static F LV;
static F level(F t){t=fmodf(t+2*T,T);return 1-ss(1.45f,2.45f,t)+.34f*ss(2.95f,3.35f,t)+.33f*ss(3.80f,4.20f,t)+.33f*ss(4.65f,5.05f,t);}
static F beat(F t,F r){/* height of the liquid at ring r: stands by the level, leaps on a hit, rings a little */
 F a=0;for(int n=-4;n<9;n++){F h=.35f+n*BT,u=t-h-r*.10f;if(u<=0||u>2.2f)continue;F l=level(h);a+=l*l*(.75f)*(1-expf(-u/.030f))*expf(-u/.23f)*(cosf(u*9.5f)*.80f+.20f);}
 F l=level(t-r*.08f);F z=.62f*powf(l,1.15f)+a;return z<=0?0:z*z/(z+.012f);}
#define G 1400
#define EX 1.12f
static F HT[G*G];
static int NS;static F SX[400],SY[400],SR[400],AM[400];
static void spikes(void){NS=0;SX[0]=SY[0]=SR[0]=0;NS=1;for(int k=1;k<=5;k++){int n=k*6;for(int i=0;i<n;i++){F a=(i+(k&1?.5f:0))*6.2831853f/n+k*.21f,r=k*.176f+(hs(k,i)-.5f)*.012f;a+=(hs(i,k+9)-.5f)*.05f;SX[NS]=r*cosf(a);SY[NS]=r*sinf(a);SR[NS++]=r;}}}
static F MH;
static void field(F t){LV=level(t);MH=0;for(int i=0;i<NS;i++){F r=SR[i];F env=1.06f-.74f*r*r;AM[i]=beat(t,r)*env*(.94f+.12f*hs(i,4));}
 #pragma omp parallel for reduction(max:MH)
 for(int j=0;j<G;j++)for(int i=0;i<G;i++){F x=((i+.5f)/G*2-1)*EX,y=((j+.5f)/G*2-1)*EX,r=sqrtf(x*x+y*y);F h=0,m=0;
  if(r<1.03f){for(int k=0;k<NS;k++){F dx=x-SX[k],dy=y-SY[k],d2=dx*dx+dy*dy;if(d2>.09f)continue;F a=AM[k],w=.060f+.016f*cl(a,0,1.4f);F d=sqrtf(d2+.00011f+.0009f*expf(-a*5))-.0105f;F q=a*expf(-d/w)*(1-ss(.2f,.3f,sqrtf(d2)));m+=q*q*q;}m=cbrtf(m);
   F ed=1-ss(.82f,1.0f,r);h=m*ed+.035f*(1-expf(-(1.0f-r)/.05f))*(r<1)+.10f*cl(beat(t,.3f),0,1.3f)*expf(-r*r*2.2f)*ed;}
  if(r>=1.0f)h=0;HT[j*G+i]=h;MH=fmaxf(MH,h);}}
#define LEAN .20f
static F hh(F x,F y){F X=cl((x/EX+1)*.5f*G-.5f,0,G-1.01f),Y=cl((y/EX+1)*.5f*G-.5f,0,G-1.01f);int i=X,j=Y;F u=X-i,w=Y-j;F*m=HT+j*G+i;return mx(mx(m[0],m[1],u),mx(m[G],m[G+1],u),w);}
static F liq(V p){F k=1-LEAN*fmaxf(p.z,0);F x=p.x*k,y=p.y*k;if(x*x+y*y>1.02f)return 1;return p.z-hh(x,y);}
static F ring(V p){F r=sqrtf(p.x*p.x+p.y*p.y);F a=fabsf(r-1.165f)-.150f+.045f,b=fabsf(p.z-.035f)-.085f+.045f;F d=sqrtf(fmaxf(a,0)*fmaxf(a,0)+fmaxf(b,0)*fmaxf(b,0))+fminf(fmaxf(a,b),0)-.045f;/* groove for the light */F g=sqrtf((r-1.165f)*(r-1.165f)+(p.z-.128f)*(p.z-.128f))-.026f;return fmaxf(d,-g);}
#define FZ -.055f
// march: 0 nothing, 1 liquid, 2 ring, 3 floor
static int hit(V o,V d,F mt,F*tt,int n){F t=0;F top=fmaxf(MH,.13f)+.01f;if(o.z>top){if(d.z>=0)return 0;t=(top-o.z)/d.z;}F pt=t;for(int i=0;i<n;i++){V p=ad(o,mu(d,t));if(p.z>top&&d.z>0)return 0;if(t>mt)return 0;F a=liq(p),b=ring(p),c=p.z-FZ;F s=fminf(fminf(a*.30f,b*.85f),c);if(d.z>=0)s=fminf(a*.30f,b*.85f);if(s<.0006f){if(a*.30f<=b*.85f&&a*.30f<=c+1e-4f&&a<.004f){F l=pt,h=t;for(int q=0;q<6;q++){F m=(l+h)*.5f;if(liq(ad(o,mu(d,m)))>0)l=m;else h=m;}*tt=h;return 1;}*tt=t;if(b*.85f<c)return 2;return 3;}pt=t;t+=cl(s,.0006f,p.z<MH&&p.z>.0f&&p.x*p.x+p.y*p.y<1.9f?.022f:.09f);}*tt=t;return 0;}
static V WA,FC;/* wall/floor colour now */
static const V L1={-.52f,.50f,.70f};static V LD;
static F box(V d,V c,V u,F a,F b,F s){F k=dt(d,c);if(k<=0)return 0;V w=cr(c,u);F x=dt(d,u)/k,y=dt(d,w)/k;return ss(a+s,a-s,fabsf(x))*ss(b+s,b-s,fabsf(y));}
static V env(V d){F h=cl(d.z,-1,1);V c=mu(WA,.42f*expf(-fmaxf(h,0)*4.5f));/* coloured room low down, dark ceiling */
 F k=box(d,LD,nr(cr(LD,v(0,0,1))),.42f,.20f,mx(.19f,.05f,LV));c=ad(c,mu(v(1.f,.97f,.93f),9.f*k));
 V b=nr(v(.80f,.25f,.42f));k=box(d,b,nr(cr(b,v(0,0,1))),.10f,.55f,.04f);c=ad(c,mu(mv(v(.75f,.85f,1.f),v(1.f,.80f,.70f),LV),6.5f*k));
 V e=nr(v(.1f,-.9f,.55f));k=box(d,e,v(1,0,0),.7f,.07f,.05f);c=ad(c,mu(v(1,1,1),1.6f*k));V e2=nr(v(-.95f,-.35f,.30f));k=box(d,e2,nr(cr(e2,v(0,0,1))),.07f,.6f,.03f);c=ad(c,mu(v(1,1,1),7.f*k));return c;}
static F arc(V p){/* 0..1 lit part of the groove */F a=atan2f(p.x,p.y);/* 0 at the back, clockwise */F s=2.55f;F e=-s+2*s*LV;return ss(.012f,-.012f,a-e)*ss(-.012f,.012f,a+s);}
static V ACOL;static V AP[48];static F AW[48];
static void arcs(void){for(int i=0;i<48;i++){F a=-3.14159f+(i+.5f)*6.2831853f/48;AP[i]=v(1.165f*sinf(a),1.165f*cosf(a),.12f);AW[i]=arc(AP[i]);}}
static V glow(V p,V n){F s=0;for(int i=0;i<48;i++)if(AW[i]>0){V l=ad(AP[i],mu(p,-1));F d2=dt(l,l)+.004f;F c=dt(n,l)/sqrtf(d2);s+=AW[i]*(fmaxf(c,0)*.8f+.12f)/(d2+.02f);}return mu(ACOL,s*.0042f);}
static F shadow(V p){F s=1,t=.02f;for(int i=0;i<80&&t<1.9f;i++){V q=ad(p,mu(LD,t));if(q.z>fmaxf(MH,.13f))break;F a=fminf(liq(q)*.6f,ring(q));s=fminf(s,.5f+.5f*a/(.17f*t+.006f));if(s<=0)return 0;t+=cl(a*.6f,.010f,.028f);}return s*s*(3-2*s);}
static V rn(V p){F e=.002f;return nr(v(ring(v(p.x+e,p.y,p.z))-ring(v(p.x-e,p.y,p.z)),ring(v(p.x,p.y+e,p.z))-ring(v(p.x,p.y-e,p.z)),ring(v(p.x,p.y,p.z+e))-ring(v(p.x,p.y,p.z-e))));}
static V ln(V p){F e=.0035f;return nr(v(liq(v(p.x+e,p.y,p.z))-liq(v(p.x-e,p.y,p.z)),liq(v(p.x,p.y+e,p.z))-liq(v(p.x,p.y-e,p.z)),liq(v(p.x,p.y,p.z+e))-liq(v(p.x,p.y,p.z-e))));}
static V solid(int k,V p,V d,int deep){/* ring and floor */
 if(k==3){F r=sqrtf(p.x*p.x+p.y*p.y);F sh=shadow(p);F ao=1-.55f*expf(-fmaxf(r-1.31f,0)/.07f);F fall=1.12f*expf(-(p.x*p.x*.05f+(p.y-1.2f)*(p.y-1.2f)*.035f));V c=ml(FC,v(1,1,1));c=mu(c,(.34f*ao+.78f*sh)*fall);return ad(c,ml(glow(p,v(0,0,1)),ad(mu(FC,1.2f),v(.1f,.1f,.1f))));}
 V n=rn(p);F r=sqrtf(p.x*p.x+p.y*p.y);F gv=fabsf(r-1.165f)<.024f&&p.z>.085f;if(gv){F a=arc(p);V o=mu(FC,.10f);return ad(o,mu(ACOL,a*1.9f));}
 F l=fmaxf(dt(n,LD),0)*(deep?shadow(ad(p,mu(n,.006f))):1);V base=mv(FC,v(1,1,1),.12f);V c=mu(base,.30f+.12f*n.z+.80f*l);F co=fmaxf(-dt(n,d),0);F f=.04f+.5f*powf(1-co,5);V R=ad(d,mu(n,-2*dt(d,n)));V ee=env(R);ee=v(fminf(ee.x,2.2f),fminf(ee.y,2.2f),fminf(ee.z,2.2f));c=ad(c,mu(ee,f));return ad(c,ml(glow(p,n),ad(base,v(.15f,.15f,.15f))));}
static V card(V R){V q=nr(v(R.x,R.y,R.z+.62f));V a=nr(v(-.86f,-.18f,.34f)),b=nr(v(.80f,-.42f,.30f)),e=nr(v(-.25f,.80f,.62f));F k=1.25f*box(q,a,nr(cr(a,v(0,0,1))),.085f,.62f,.03f)+.75f*box(q,b,nr(cr(b,v(0,0,1))),.045f,.62f,.025f)+.9f*box(q,e,nr(cr(e,v(0,0,1))),.30f,.12f,.05f);return mu(mv(v(.86f,.93f,1.f),v(1.f,.95f,.90f),LV),k);}
static V trace(V o,V d){F t;int k=hit(o,d,20,&t,260);if(!k){F tf=(FZ-o.z)/d.z;if(tf>0)return solid(3,ad(o,mu(d,tf)),d,1);return mu(WA,1);}V p=ad(o,mu(d,t));if(k>1)return solid(k,p,d,1);
 V n=ln(p),thr=v(1,1,1),c=v(0,0,0);for(int b=0;b<3;b++){F co=fmaxf(-dt(n,d),0);F f=.06f+.75f*powf(1-co,5);V R=nr(ad(d,mu(n,-2*dt(d,n))));if(R.z<.02f&&b==2)R.z=.02f;if(b<2)c=ad(c,mu(ml(thr,card(R)),b?.6f:ss(-.02f,.10f,p.z)*.85f));c=ad(c,ml(thr,mu(mv(v(.006f,.005f,.009f),mu(FC,.012f),.5f),1-f)));thr=mu(thr,f);V q=ad(p,mu(n,.006f));F tt;int h=b<2?hit(q,R,3.2f,&tt,70):0;
  if(!h){c=ad(c,ml(thr,env(R)));break;}V hp=ad(q,mu(R,tt));if(h>1){c=ad(c,ml(thr,mu(solid(h,hp,R,0),.62f)));break;}p=hp;n=ln(p);d=R;}
 return c;}
static F B[W*H*3],G1[270*480*3],G2[270*480*3];
static F tm(F x){x=x<0?0:x;x=x<.62f?x:.62f+.38f*(1-expf(-(x-.62f)/.38f));return x<=.0031308f?12.92f*x:1.055f*powf(x,1/2.4f)-.055f;}
static unsigned char*TX;/* label 1080x260: 'Bass' ; digits 11 cells of 70x130 below */
static unsigned char*DG;
static void render(F t,unsigned char*o,int fi,int sp){field(t);LD=nr(L1);
 F l=LV;V a=v(.30f,.36f,.62f),b=v(.66f,.24f,.52f),c=v(.93f,.17f,.075f);FC=l<.5f?mv(a,b,ss(0,1,l*2)):mv(b,c,ss(0,1,l*2-1));WA=mu(FC,.95f);ACOL=mv(v(.85f,.92f,1.f),v(1.f,.90f,.74f),l);arcs();
 V CO=v(0,-3.55f,3.35f),at=v(0,.02f,.12f),CF=nr(ad(at,mu(CO,-1))),CR=nr(cr(CF,v(0,0,1))),CU=cr(CR,CF);F FO=1830,CX=540,CY=800;
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){V s=v(0,0,0);for(int q=0;q<sp*sp;q++){F X=x+(q%sp+.5f)/sp,Y=y+(q/sp+.5f)/sp;V c=trace(CO,nr(ad(CF,ad(mu(CR,(X-CX)/FO),mu(CU,-(Y-CY)/FO)))));c.x=fminf(c.x,3);c.y=fminf(c.y,3);c.z=fminf(c.z,3);s=ad(s,c);}F*p=B+(y*W+x)*3;p[0]=s.x/(sp*sp);p[1]=s.y/(sp*sp);p[2]=s.z/(sp*sp);}
 #pragma omp parallel for
 for(int j=0;j<480;j++)for(int i=0;i<270;i++)for(int k=0;k<3;k++){F s=0;for(int b=0;b<4;b++)for(int a=0;a<4;a++)s+=fmaxf(B[((j*4+b)*W+i*4+a)*3+k]-.95f,0);G1[(j*270+i)*3+k]=fminf(s/16,1.5f);}
 for(int ps=0;ps<2;ps++){F*s=ps?G2:G1,*d=ps?G1:G2;
 #pragma omp parallel for
 for(int j=0;j<480;j++)for(int i=0;i<270;i++)for(int k=0;k<3;k++){F q=0,w=0;for(int r=-15;r<=15;r++){int a=ps?i:i+r,b=ps?j+r:j;if(a<0||b<0||a>=270||b>=480)continue;F g=expf(-r*r/50.f);q+=g*s[(b*270+a)*3+k];w+=g;}d[(j*270+i)*3+k]=q/w;}}
 int num=(int)(l*100+.5f);
 #pragma omp parallel for
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){F X=cl((x+.5f)/4-.5f,0,268.9f),Y=cl((y+.5f)/4-.5f,0,478.9f);int i=X,j=Y;F u=X-i,w=Y-j;
  F q=0;if(y>=1400&&y<1530)q=TX[(y-1400)*W+x]/255.f;if(y>=1530&&y<1610){int n=num>=100?3:num>=10?2:1;F x0=540-n*17;int k=floorf((x-x0)/34);if(k>=0&&k<n){int dgt=n==3?(k==0?1:0):n==2?(k==0?num/10:num%10):num;q=.97f*DG[(y-1530)*340+dgt*34+(int)(x-x0-k*34)]/255.f;}}
  for(int k=0;k<3;k++){F*g=G1+(j*270+i)*3+k;F b=mx(mx(g[0],g[3],u),mx(g[810],g[813],u),w);F z=tm(B[(y*W+x)*3+k]+b*.5f);z=mx(z,1,q*.97f);z+=(hs(x+k*7+fi*13,y)-.5f)/140;o[(y*W+x)*3+k]=cl(z*255+.5f,0,255);}}
}
int main(int c,char**g){FILE*f=fopen("tx.raw","rb");TX=malloc(W*130);if(!f||fread(TX,1,W*130,f)<1)return 1;f=fopen("dg.raw","rb");DG=malloc(340*80);if(!f||fread(DG,1,340*80,f)<1)return 1;spikes();
 unsigned char*o=malloc(W*H*3);if(atof(g[1])<0){int n=(int)(T*30+.5f);for(int i=0;i<n;i++){render(i/30.f,o,i,2);fwrite(o,1,W*H*3,stdout);}}else for(int i=1;i<c;i++){render(atof(g[i]),o,i,2);fwrite(o,1,W*H*3,stdout);}}
