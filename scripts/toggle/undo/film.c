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



#define T 6.6f
#define NF 165
#define IW 1080
#define IH 1404
static V PAL,HOT;static float SQ,LV,TT,INK;static const float CX=540,TIP=690,YO=732,DS=1.2f;static _Float16*FR[NF];static _Float16*Fa,*Fb;static float Ff;
static float rad(float y){ // the dropper's outline: rubber bulb, collar, glass tube, drawn-out tip
  float r;if(y<388){float a=(y-96)/134;r=y<230?122*sqrtf(fmaxf(0,1-powf(1-a,2.3f))):mix(122,64,ss(236,392,y));r*=1-.40f*SQ*expf(-powf((y-226)/84,2));}
  else if(y<424)r=70;else r=y<578?45:mix(45,13,ss(578,664,y));if(y>676){float q=(y-683)/7.f;r=13+3.4f*sqrtf(fmaxf(0,1-q*q));}return r;}
static V back(float X,float Y){ // one colour, only its strength changes, and its tint sits exactly on a step of 8-bit video, so no green or navy patches can form
  float d=sqrtf((X-520)*(X-520)+(Y-330)*(Y-330)*.50f);float g=.150f+.98f*expf(-powf(d/620,1.7f))+.20f*(1-Y/1920);float q=.045f+powf(.0425f*g,1/2.2f)*.86f;return v(powf(q-.0211f,2.2f),powf(q+.0029f,2.2f),powf(q+.0331f,2.2f));}
static V water(float X,float Y){V c=back(X,Y);float y=Y-YO;if(y<0||y>=IH-1)return c;float nk=mix(.40f,1.f,ss(40,250,y));float xs=CX+(X-CX)/nk;if(xs<0||xs>=IW-1)return c;int i=xs,j=y;size_t q=((size_t)j*IW+i)*3;float d=mix(Fa[q],Fb[q],Ff);if(y<76)d*=ss(56,66,y);if(d<1e-4f)return c;float wa=(1-Ff)*Fa[q],wb=Ff*Fb[q],ws=1/(wa+wb+1e-6f);float l=cl((wa*Fa[q+1]+wb*Fb[q+1])*ws),r=cl((wa*Fa[q+2]+wb*Fb[q+2])*ws);
  float al=1-expf(-d*1.1f);V k=v(.030f+.98f*powf(l,1.18f)+.075f*r,.002f+.105f*powf(l,2.4f)+.014f*r,.010f+.125f*powf(l,1.8f)+.060f*r);
  k=mul(k,1.12f-.42f*ss(1250,1920,Y));float cm=expf(-powf((X-CX)/190,4)-powf((Y-1334)/78,4));k=mul(k,1-.50f*cm);return mixv(c,k,al);}
static V scene(float X,float Y){V c=water(X,Y);float x=(X-CX)/DS;const float X0=X,Y0=Y;Y=90+(Y-70)/DS;if(Y>TIP+3||Y<97||fabsf(x)>140)return c;float R=rad(Y),u=x/R,a=fabsf(x)-R;float sl=(rad(Y+1)-rad(Y-1))*.5f;a/=sqrtf(1+sl*sl);float cov=1-ss(-.8f,.8f,a);{float q=(Y-684)/6.5f;if(q>0){float hw=16.4f-6.f*(1-sqrtf(fmaxf(0,1-q*q)));cov*=1-ss(hw-.8f,hw+.8f,fabsf(x));cov*=1-ss(.90f,1.05f,q);}}if(cov<=0)return c;u=fminf(fmaxf(u,-1),1);float z=sqrtf(1-u*u);V n=norm(v(u,-sl*.9f,z+.02f));
  if(Y<424){ // black rubber, satin, with one tall window in it
    int col=Y>=388;float df=cl(n.x*-.55f+n.y*-.58f+n.z*.60f);V k=add(v(.0060f,.0066f,.0080f),mul(v(.022f,.025f,.030f),df));
    float ps=-.46f-.05f*sinf(Y*.004f);float w1=expf(-powf((u-ps)/.13f,4))*ss(112,180,Y)*(1-ss(330,378,Y));if(col)w1=.55f*expf(-powf((u+.46f)/.11f,4));k=add(k,mul(v(.62f,.70f,.78f),w1*(.34f+.10f*sinf(Y*.012f+1))*(1-.35f*SQ*expf(-powf((Y-226)/60,2)))));
    k=add(k,mul(v(.46f,.66f,.84f),(u>0?.85f:.22f)*expf(-powf((fabsf(u)-.955f)/.052f,2))*(.55f+.45f*ss(100,200,Y))));k=add(k,mul(v(.30f,.44f,.58f),.10f*powf(cl(1-z),1.6f)*(u>0?1:.4f)));k=add(k,mul(v(.70f,.80f,.9f),.10f*expf(-(powf((x+34)/46,2)+powf((Y-124)/15,2)))));
    // light from the ink below, once it glows
    if(col){float yy=(Y-406)/18;k=mul(k,1-.55f*fabsf(yy)*fabsf(yy));k=mul(k,.55f+.45f*ss(-.3f,.3f,cosf(asinf(u)*22)));}
    else k=mul(k,1-.75f*expf(-powf((Y-388)/7,2)));
    return mixv(c,k,cov);}
  // glass: what is behind it bends, its edges catch the light
  float lens=u*u*u;V k=water(X0+R*.55f*lens,Y0);k=mul(k,.80f+.20f*z);float in=.80f*R,ui=x/in;
  if(fabsf(ui)<1&&Y<TIP-2){float zi=sqrtf(1-ui*ui);float lvl=LV-5*(1-zi);float ink=ss(lvl-1.2f,lvl+1.2f,Y);float li=.22f+.60f*expf(-powf((ui+.40f)/.42f,2))+.10f*zi;V ic=v(.030f+.58f*li,.0030f+.030f*li*li,.012f+.055f*li);k=mixv(k,ic,ink*ss(1,.94f,fabsf(ui)));
    float my=(Y-LV)/(in*.16f);float el=ui*ui+my*my;k=add(k,mul(v(.95f,.45f,.42f),.20f*(1-ss(.06f,.22f,fabsf(el-.9f)))*(LV<TIP-30)));}
  float e=1-z;k=add(k,mul(v(.62f,.78f,.90f),.36f*powf(e,2.6f)*(u<0?1.f:.75f)));k=mul(k,1-.55f*expf(-powf((fabsf(u)-.84f)/.05f,2)));
  k=add(k,mul(v(.92f,.97f,1.f),.52f*expf(-powf((u+.56f)/.075f,2))*ss(432,452,Y)*(1-ss(620,672,Y))+.12f*expf(-powf((u-.62f)/.06f,2))*ss(440,470,Y)*(1-ss(560,640,Y))));
  k=add(k,mul(v(.80f,.92f,1.f),.62f*expf(-powf((Y-683.5f)/1.7f,2))*expf(-powf((u+.25f)/.42f,2))+.16f*expf(-powf((Y-688.f)/1.4f,2))));if(Y>674)k=mul(k,1-.35f*expf(-powf((Y-677)/1.6f,2)));
  k=mul(k,1-.6f*(1-ss(424,440,Y)));return mixv(c,k,cov);}
int main(int c,char**a){sc=atoi(a[1]);w=W/sc;h=H/sc;int n=c-2;float*ts=malloc(4*400);if(atof(a[2])<0){n=(int)(T*30+.5f);for(int i=0;i<n;i++)ts[i]=i/30.f;}else for(int i=0;i<n;i++)ts[i]=atof(a[2+i]);
  B=malloc(w*h*12);unsigned char*o=malloc(w*h*3),*tx[1];tx[0]=malloc(W*H);FILE*f=fopen("ta.raw","rb");if(!f||fread(tx[0],1,W*H,f)<1)return 1;
  for(int i=0;i<NF;i++){char nm[64];sprintf(nm,"fr/%04d.f",i);int fd=open(nm,O_RDONLY);FR[i]=mmap(0,(size_t)IW*IH*6,PROT_READ,MAP_PRIVATE,fd,0);if(FR[i]==MAP_FAILED)return 2;}HOT=v(1,1,1);PAL=v(1,1,1);int bw=w/4,bh=h/4;float*G=calloc(bw*bh,12),*G2=calloc(bw*bh,12);
  for(int fi=0;fi<n;fi++){float t=ts[fi];TT=t;{float a_=cl((t-.36f)/2.55f);float g=106*(1-powf(1-a_,1.6f));g+=(t>1.2f?18*ss(1.0f,4.8f,t):0);float u=cl((t-4.25f)/1.60f);u=u*u*(3-2*u);u=mix(u,1-powf(1-u,1.0f),.5f);g*=1-u;if(t<.36f||t>5.85f)g=0;if(g>NF-1.01f)g=NF-1.01f;int q=g;Fa=FR[q];Fb=FR[q+1];Ff=g-q;INK=g;}
   SQ=ss(.16f,.62f,t)*(1-.18f*ss(1.2f,2.4f,t))*(1-ss(4.18f,5.55f,t));LV=mix(452,640,ss(.30f,1.45f,t)*(1-ss(4.75f,5.85f,t)));
   #pragma omp parallel for schedule(dynamic,4)
   for(int j=0;j<h;j++)for(int i=0;i<w;i++){V q=scene((i+.5f)*sc,(j+.5f)*sc);float*p=B+(j*w+i)*3;p[0]=q.x;p[1]=q.y;p[2]=q.z;}
   #pragma omp parallel for
   for(int j=0;j<bh;j++)for(int i=0;i<bw;i++)for(int k=0;k<3;k++){float s=0;for(int y=0;y<4;y++)for(int x=0;x<4;x++)s+=fmaxf(B[((j*4+y)*w+i*4+x)*3+k]-.80f,0);G[(j*bw+i)*3+k]=s/16;}
   float sg=22.f/sc*.5f;int R=sg*3;for(int ps=0;ps<2;ps++){float*s=ps?G2:G,*d=ps?G:G2;
    #pragma omp parallel for
    for(int j=0;j<bh;j++)for(int i=0;i<bw;i++){float q[3]={0},ww=0;for(int k=-R;k<=R;k++){int x=ps?i:i+k,y=ps?j+k:j;if(x<0||y<0||x>=bw||y>=bh)continue;float g=expf(-k*k/(2*sg*sg));ww+=g;for(int l=0;l<3;l++)q[l]+=g*s[(y*bw+x)*3+l];}for(int l=0;l<3;l++)d[(j*bw+i)*3+l]=q[l]/ww;}}
   #pragma omp parallel for
   for(int j=0;j<h;j++)for(int i=0;i<w;i++){float x=(i+.5f)/4-.5f,y=(j+.5f)/4-.5f;x=fminf(fmaxf(x,0),bw-1.01f);y=fminf(fmaxf(y,0),bh-1.01f);int I=x,J=y;x-=I;y-=J;int ti=j*sc*W+i*sc;float al=tx[0][ti]/255.f;for(int k=0;k<3;k++){float*g=G+(J*bw+I)*3+k;float b=mix(mix(g[0],g[3],x),mix(g[bw*3],g[bw*3+3],x),y);float z=tm(B[(j*w+i)*3+k]+.55f*b);z=mix(z,.97f,al);z+=(hsh(i+k*7+fi*13,j)-.5f)/76*(.6f+.8f*hsh(j+fi*29,i+k));o[(j*w+i)*3+k]=cl(z)*255+.5f;}}
   fwrite(o,1,w*h*3,stdout);}
}
