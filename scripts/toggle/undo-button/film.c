#include <stdio.h>
#include <sys/mman.h>
#include <fcntl.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define W 1080
#define H 1920
typedef struct{float x,y,z;}V;
static inline V v(float x,float y,float z){V a={x,y,z};return a;}
static inline V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);}
static inline V mul(V a,float s){return v(a.x*s,a.y*s,a.z*s);}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline V norm(V a){return mul(a,1/sqrtf(dot(a,a)));}
static inline V cross(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline float cl(float x){return x<0?0:x>1?1:x;}
static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a));return x*x*(3-2*x);}
static inline float mix(float a,float b,float t){return a+(b-a)*t;}
static inline V mixv(V a,V b,float t){return v(mix(a.x,b.x,t),mix(a.y,b.y,t),mix(a.z,b.z,t));}
static inline float hsh(int x,int y){unsigned h=x*374761393u+y*668265263u;h=(h^(h>>13))*1274126177u;return((h^(h>>16))&0xffff)/65535.f;}
static float vn(float x,float y){int i=floorf(x),j=floorf(y);float u=x-i,w=y-j;u=u*u*(3-2*u);w=w*w*(3-2*w);return mix(mix(hsh(i,j),hsh(i+1,j),u),mix(hsh(i,j+1),hsh(i+1,j+1),u),w);}
static float fbm(float x,float y){return .5f*vn(x,y)+.27f*vn(x*2.1f+7,y*2.1f+3)+.15f*vn(x*4.3f+1,y*4.3f+9)+.08f*vn(x*8.9f,y*8.9f);}

static float bar(float x,float y,float hw,float hh,float r){float a=fabsf(x)-hw+r,b=fabsf(y)-hh+r;return sqrtf(fmaxf(a,0)*fmaxf(a,0)+fmaxf(b,0)*fmaxf(b,0))+fminf(fmaxf(a,b),0)-r;}
static float*B,*C2;static int w,h,sc;
static V tap(float*S,float x,float y){x=x/sc-.5f;y=y/sc-.5f;x=fminf(fmaxf(x,0),w-1.01f);y=fminf(fmaxf(y,0),h-1.01f);int i=x,j=y;x-=i;y-=j;float*a=S+(j*w+i)*3,*b=a+w*3;V r;r.x=mix(mix(a[0],a[3],x),mix(b[0],b[3],x),y);r.y=mix(mix(a[1],a[4],x),mix(b[1],b[4],x),y);r.z=mix(mix(a[2],a[5],x),mix(b[2],b[5],x),y);return r;}
static float tm(float x){x=x<0?0:x;x=x<.55f?x:.55f+.45f*(1-expf(-(x-.55f)/.45f));return powf(x,1/2.2f);}



#define T 7.0f
#define NF 165
#define IW 1080
#define IH 1404
static V PAL,HOT;static float SQ,LV,TT,INK;static const float CX=540,TIP=690,YO=732,DS=1.2f;static _Float16*FR[NF];static _Float16*Fa,*Fb;static float Ff;
static V back(float X,float Y){ // one colour, only its strength changes, and its tint sits exactly on a step of 8-bit video, so no green or navy patches can form
  float d=sqrtf((X-520)*(X-520)+(Y-330)*(Y-330)*.50f);float g=.150f+.98f*expf(-powf(d/620,1.7f))+.20f*(1-Y/1920);float q=.045f+powf(.0425f*g,1/2.2f)*.86f;return v(powf(q-.0211f,2.2f),powf(q+.0029f,2.2f),powf(q+.0331f,2.2f));}

static const float BY=1080,BR=188;static float RK=0,PR=0,FL=0,GO=0; // the press, how much ink is home again, how far the arrow has turned
// the ink rises like smoke out of the button; the solve ran downwards, so it is read upside down
static V water(float X,float Y){V c=back(X,Y);float y=(BY-96)-Y;y*=1.03f;if(y<0||y>=IH-1)return c;y+=0;float nk=mix(.62f,1.f,ss(40,250,y));float xs=CX+(X-CX)/nk;if(xs<0||xs>=IW-1)return c;int i=xs,j=y;size_t q=((size_t)j*IW+i)*3;float d=mix(Fa[q],Fb[q],Ff);if(d<1e-4f)return c;float wa=(1-Ff)*Fa[q],wb=Ff*Fb[q],ws=1/(wa+wb+1e-6f);float l=cl((wa*Fa[q+1]+wb*Fb[q+1])*ws),r=cl((wa*Fa[q+2]+wb*Fb[q+2])*ws);
  float al=1-expf(-d*1.1f);V k=v(.030f+.98f*powf(l,1.18f)+.075f*r,.002f+.105f*powf(l,2.4f)+.014f*r,.010f+.125f*powf(l,1.8f)+.060f*r);k=mul(k,1.12f);k=mul(k,.62f+.38f*ss(0,330,Y));return mixv(c,k,al);}
static float seg(float x,float y,float ax,float ay,float bx,float by){float dx=bx-ax,dy=by-ay,t=cl(((x-ax)*dx+(y-ay)*dy)/(dx*dx+dy*dy));dx=x-ax-t*dx;dy=y-ay-t*dy;return sqrtf(dx*dx+dy*dy);}
static float arrow(float x,float y){x+=2;y+=4;const float R=31;float d=fminf(seg(x,y,-46,-R+4,18,-R+4),seg(x,y,18,R+4,-22,R+4));float q=x>18?fabsf(sqrtf((x-18)*(x-18)+(y-4)*(y-4))-R):1e3f;d=fminf(d,q);d=fminf(d,fminf(seg(x,y,-48,-R+4,-22,-R-22),seg(x,y,-48,-R+4,-22,-R+30)));return d-6.2f;}
static V scene(float X,float Y){float k0=1-.06f*PR,x=(X-CX)/k0,y=(Y-BY)/k0,r=sqrtf(x*x+y*y),d=r-BR;V c=water(X,Y);if(d>120)return c;
  {float q=sqrtf(x*x+(y-26)*(y-26))-BR;c=mul(c,1-.34f*(1-ss(-30,90,q)));}float red=FL;c=add(c,mul(v(.50f,.030f,.060f),red*.16f*expf(-fmaxf(d,0)/34)));
  float cov=1-ss(-1,1,d);if(cov<=0)return c;float gx=x/(r+1e-3f),gy=y/(r+1e-3f),tt=cl(-d/58),til=powf(1-tt,1.7f)*.95f,nz=sqrtf(1-til*til),nx=gx*til,ny=gy*til;float bend=110*til*til+r*.14f;
  V a=water(X-gx*bend*.95f,Y-gy*bend*.95f),b=water(X-gx*bend,Y-gy*bend),e=water(X-gx*bend*1.05f,Y-gy*bend*1.05f);V g=v(a.x,b.y,e.z);g=mul(g,.86f);
  // the ink that is home: it lies in the glass like in a bottle, darker where it is deep
  {float in=BR-20,ui=x/in,vi=y/in,rr=ui*ui+vi*vi;float lv=1-1.70f*FL,sw=.022f*sinf(x/38+TT*5)*(FL*(1-FL)*4)+ui*RK;float f=(1-ss(.985f,1.005f,sqrtf(rr)))*ss(lv-.012f,lv+.012f,vi+sw);float z=sqrtf(fmaxf(0,1-rr));float li=.16f+.42f*expf(-powf((ui+.34f)/.50f,2)-powf((vi+.42f)/.46f,2))+.34f*powf(cl(ui*.5f+vi*.8f),2.2f)*(1-z);V ic=v(.050f+.86f*li,.003f+.050f*li*li,.014f+.110f*li);g=mixv(g,ic,f*.96f);g=add(g,mul(v(.9f,.30f,.34f),.35f*(1-ss(.985f,1.005f,sqrtf(rr)))*expf(-powf((vi+sw-lv)/.014f,2))*ss(.02f,.1f,FL)));}
  V sky=v(.72f,.86f,1.f);float fr=powf(1-nz,2.f);g=add(g,mul(sky,.010f*(1+1.3f*cl(-y/BR))+fr*(.04f+.26f*powf(cl(-ny*.8f-nx*.45f+.1f),2)+.10f*powf(cl(ny*.8f+nx*.4f+.1f),2))));
  float k1=nx*-.46f+ny*-.70f+nz*.546f;g=add(g,mul(sky,1.0f*powf(cl(k1),50)));float k2=nx*.44f+ny*.70f+nz*.56f;g=add(g,mul(sky,.30f*powf(cl(k2),44)));
  float rim=expf(-powf((d+1.8f)/1.3f,2));g=add(g,mul(sky,rim*(.10f+.85f*powf(cl(-(gx*.5f+gy*.87f)),2)+.30f*powf(cl(gx*.5f+gy*.87f),3))));
  {float w_=-GO*6.28318f,c_=cosf(w_),s_=sinf(w_),D=arrow(x*c_+y*s_,-x*s_+y*c_);float on=1-ss(-.9f,.9f,D);g=mul(g,1-.30f*expf(-fmaxf(D,0)/12));g=mixv(g,v(.90f,.93f,.96f),on);}
  return mixv(c,g,cov);}
int main(int c,char**a){sc=atoi(a[1]);w=W/sc;h=H/sc;int n=c-2;float*ts=malloc(4*400);if(atof(a[2])<0){n=(int)(T*30+.5f);for(int i=0;i<n;i++)ts[i]=i/30.f;}else for(int i=0;i<n;i++)ts[i]=atof(a[2+i]);
  B=malloc(w*h*12);unsigned char*o=malloc(w*h*3),*tx[1];tx[0]=malloc(W*H);FILE*f=fopen("ta.raw","rb");if(!f||fread(tx[0],1,W*H,f)<1)return 1;
  unsigned char*tb=malloc(W*H),*tc=malloc(W*H);{FILE*q=fopen("tb.raw","rb");if(fread(tb,1,W*H,q)<1)return 1;q=fopen("tc.raw","rb");if(fread(tc,1,W*H,q)<1)return 1;}for(int i=0;i<NF;i++){char nm[64];sprintf(nm,"fr/%04d.f",i);int fd=open(nm,O_RDONLY);FR[i]=mmap(0,(size_t)IW*IH*6,PROT_READ,MAP_PRIVATE,fd,0);if(FR[i]==MAP_FAILED)return 2;}HOT=v(1,1,1);PAL=v(1,1,1);int bw=w/4,bh=h/4;float*G=calloc(bw*bh,12),*G2=calloc(bw*bh,12);
  for(int fi=0;fi<n;fi++){float t=ts[fi];TT=t;
    // the reel opens with the ink already out; one press on undo and it all runs home, then it slips out again before the loop
    {const float TP=.46f,TB=3.55f;float g=0;{float full=150;if(t<TP+.06f)g=full-4*(TP-t>0?(TP-t):0);else if(t<TB){float u=cl((t-TP-.06f)/1.62f);u=mix(u*u*(3-2*u),1-powf(1-u,1.6f),.45f);g=full*(1-u);}else{float u=cl((t-TB)/(T-TB));g=mix(0,full-4*TP,1-powf(1-u,1.75f));}}
    if(g>NF-1.01f)g=NF-1.01f;if(g<0)g=0;int q=g;Fa=FR[q];Fb=FR[q+1];Ff=g-q;INK=g;FL=t<TB?ss(TP+.25f,TP+1.72f,t):1-ss(TB,TB+1.7f,t);PR=ss(TP-.16f,TP-.02f,t)*(1-ss(TP+.03f,TP+.40f,t))+.8f*ss(TB-.16f,TB-.02f,t)*(1-ss(TB+.03f,TB+.40f,t));GO=0;{float u=t-2.10f;RK=u>0&&t<TB+.2f?.17f*sinf(u*7.4f)*expf(-u*2.3f)*ss(0,.10f,u):0;}}
   #pragma omp parallel for schedule(dynamic,4)
   for(int j=0;j<h;j++)for(int i=0;i<w;i++){V q=scene((i+.5f)*sc,(j+.5f)*sc);float*p=B+(j*w+i)*3;p[0]=q.x;p[1]=q.y;p[2]=q.z;}
   #pragma omp parallel for
   for(int j=0;j<bh;j++)for(int i=0;i<bw;i++)for(int k=0;k<3;k++){float s=0;for(int y=0;y<4;y++)for(int x=0;x<4;x++)s+=fmaxf(B[((j*4+y)*w+i*4+x)*3+k]-.80f,0);G[(j*bw+i)*3+k]=s/16;}
   float sg=22.f/sc*.5f;int R=sg*3;for(int ps=0;ps<2;ps++){float*s=ps?G2:G,*d=ps?G:G2;
    #pragma omp parallel for
    for(int j=0;j<bh;j++)for(int i=0;i<bw;i++){float q[3]={0},ww=0;for(int k=-R;k<=R;k++){int x=ps?i:i+k,y=ps?j+k:j;if(x<0||y<0||x>=bw||y>=bh)continue;float g=expf(-k*k/(2*sg*sg));ww+=g;for(int l=0;l<3;l++)q[l]+=g*s[(y*bw+x)*3+l];}for(int l=0;l<3;l++)d[(j*bw+i)*3+l]=q[l]/ww;}}
   #pragma omp parallel for
   for(int j=0;j<h;j++)for(int i=0;i<w;i++){float x=(i+.5f)/4-.5f,y=(j+.5f)/4-.5f;x=fminf(fmaxf(x,0),bw-1.01f);y=fminf(fmaxf(y,0),bh-1.01f);int I=x,J=y;x-=I;y-=J;int ti=j*sc*W+i*sc;float al=(tx[0][ti]+.72f*(tb[ti]*cl(1-2*FL)+tc[ti]*cl(2*FL-1)))/255.f;for(int k=0;k<3;k++){float*g=G+(J*bw+I)*3+k;float b=mix(mix(g[0],g[3],x),mix(g[bw*3],g[bw*3+3],x),y);float z=tm(B[(j*w+i)*3+k]+.55f*b);z=mix(z,.97f,al);z+=(hsh(i+k*7+fi*13,j)-.5f)/76*(.6f+.8f*hsh(j+fi*29,i+k));o[(j*w+i)*3+k]=cl(z)*255+.5f;}}
   fwrite(o,1,w*h*3,stdout);}
}
