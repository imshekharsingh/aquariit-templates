// shared by the pieces that aren't switches: a small ray tracer for soft, simple shapes on a plain ground
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <omp.h>
#ifndef DIV
#define DIV 1
#endif
#define W (1080/DIV)
#define H (1920/DIV)
typedef float F;typedef struct{F x,y,z;}V;
static V v(F a,F b,F c){V r={a,b,c};return r;}static V ad(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);}static V su(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}static V mu(V a,F s){return v(a.x*s,a.y*s,a.z*s);}static V ml(V a,V b){return v(a.x*b.x,a.y*b.y,a.z*b.z);}static F dt(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}static F ln(V a){return sqrtf(dt(a,a));}static V nr(V a){return mu(a,1/(ln(a)+1e-9f));}static V cr(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static F cl(F a,F l,F h){return a<l?l:a>h?h:a;}static F ss(F a,F b,F x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}static F mx(F a,F b,F t){return a+(b-a)*t;}static V mv(V a,V b,F t){return v(mx(a.x,b.x,t),mx(a.y,b.y,t),mx(a.z,b.z,t));}
static F ease(F x){x=cl(x,0,1);return x*x*x*(x*(6*x-15)+10);}
static F hs(int a,int b){unsigned h=a*374761393u+b*668265263u;h=(h^(h>>13))*1274126177u;return((h^(h>>16))&0xffffff)/16777216.f;}
static F smin(F a,F b,F k){F h=fmaxf(k-fabsf(a-b),0)/k;return fminf(a,b)-h*h*h*k/6;}
static F rbox(V p,V b,F r){V q=v(fabsf(p.x)-b.x+r,fabsf(p.y)-b.y+r,fabsf(p.z)-b.z+r);V m=v(fmaxf(q.x,0),fmaxf(q.y,0),fmaxf(q.z,0));return ln(m)+fminf(fmaxf(q.x,fmaxf(q.y,q.z)),0)-r;}
static F map(V p,int*m);          // the scene, set by each piece; m = material
static V shade(V p,V n,V d,int m,F t);
static F TIME;
#define LIP .8f
#ifndef NEARR
#define NEARR 3.2f
#endif
static V nrm(V p){F e=.0015f;int m;F a=map(v(p.x+e,p.y-e,p.z-e),&m),b=map(v(p.x-e,p.y-e,p.z+e),&m),c=map(v(p.x-e,p.y+e,p.z-e),&m),d=map(v(p.x+e,p.y+e,p.z+e),&m);return nr(v(a-b-c+d,-a-b+c+d,-a+b-c+d));}
static F shadow(V p,V l,F k){F s=1,t=.02f;int m;for(int i=0;i<48&&t<4;i++){F h=map(ad(p,mu(l,t)),&m);s=fminf(s,.5f+.5f*h/(k*t+.004f));if(s<=0)return 0;t+=cl(h,.012f,.12f);}s=cl(s,0,1);return s*s*(3-2*s);}
static F ao(V p,V n,F r){F s=0,w=0;int m;for(int i=1;i<=5;i++){F h=r*i/5.f;F q=1.f/i;s+=q*cl(map(ad(p,mu(n,h)),&m)/h,0,1);w+=q;}return s/w;}
static F soft(V d,V c,V u,F a,F b,F s){F k=dt(d,c);if(k<=0)return 0;V w=cr(c,u);F x=dt(d,u)/k,y=dt(d,w)/k;return ss(a+s,a-s,fabsf(x))*ss(b+s,b-s,fabsf(y));}
static F B[W*H*3];
static F tmo(F x){x=x<0?0:x;x=x<.72f?x:.72f+.28f*(1-expf(-(x-.72f)/.28f));return x<=.0031308f?12.92f*x:1.055f*powf(x,1/2.4f)-.055f;}
static unsigned char*TX;static V CO,CF,CR,CU;static F FO,CX=540,CY=960;
static void cam(V o,V at,F f){CO=o;FO=f;CF=nr(su(at,o));CR=nr(cr(CF,v(0,1,0)));CU=cr(CR,CF);}
static V ray(F X,F Y){X*=DIV;Y*=DIV;V d=nr(ad(CF,ad(mu(CR,(X-CX)/FO),mu(CU,-(Y-CY)/FO))));F t=ln(CO)-NEARR;if(t<0)t=0;int m=0;for(int i=0;i<160;i++){F h=map(ad(CO,mu(d,t)),&m);if(h<.0006f)break;t+=h*LIP;if(t>40)break;}V p=ad(CO,mu(d,t));return shade(p,nrm(p),d,m,t);}
static void trace(int sp){
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){V s=v(0,0,0);for(int q=0;q<sp*sp;q++){V c=ray(x+(q%sp+.5f)/sp,y+(q/sp+.5f)/sp);c.x=fminf(c.x,2.5f);c.y=fminf(c.y,2.5f);c.z=fminf(c.z,2.5f);s=ad(s,c);}F w=1.f/(sp*sp);F*p=B+(y*W+x)*3;p[0]=s.x*w;p[1]=s.y*w;p[2]=s.z*w;}}
static void out(unsigned char*o,int fi,V ink){/* TX: one full-size sheet of lettering */
 #pragma omp parallel for
 for(int i=0;i<W*H;i++)for(int k=0;k<3;k++){F z=tmo(B[i*3+k]),q=TX?TX[i]/255.f:0;z=mx(z,k==0?ink.x:k==1?ink.y:ink.z,q);z+=(hs(i%W+k*7+fi*13,i/W)-.5f)/140;o[i*3+k]=cl(z*255+.5f,0,255);}}
static void sheet(const char*f){FILE*h=fopen(f,"rb");if(!h){TX=0;return;}TX=malloc(W*H);if(fread(TX,1,W*H,h)<1)TX=0;fclose(h);}
