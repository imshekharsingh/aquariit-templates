#include <stdio.h>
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

#define NS 9
static V PAL,HOT;static const float CX=540,Y0=392,DY=94,CHW=172,CHH=74;static float CAPY,AM[NS],PH,LV;
static float TT_;
static float sy(int k){return Y0+DY*k;}
// how far a string swings at x: the long arc plus a slowly breathing second mode
static float env(int k,float X){float u=(X+70)/1220.f;return AM[k]*47.f*fabsf(sinf(3.14159f*u)*(.90f+.10f*sinf(k*1.7f))+.30f*sinf(6.28318f*u)*sinf(6.28318f*(TT_*(1+k%3)/7.4f)+k*2.1f));}
static V scene(float X,float Y){float x=X-CX;V c=mul(v(.0020f,.0021f,.0027f),1.5f-1.0f*ss(0,1900,Y));
  float vg=expf(-powf(x/430,2)),ve=.16f+.84f*expf(-powf(fabsf(x)/400,2.6f));float lit=0;for(int k=0;k<NS;k++)lit+=AM[k]*expf(-fabsf(Y-sy(k))/80);c=add(c,mul(v(1.f,.34f,.07f),.0125f*lit*vg));
  int k0=(int)roundf((Y-Y0)/DY);for(int k=k0-1;k<=k0+1;k++){if(k<0||k>=NS)continue;float d=Y-sy(k),th=mix(4.4f,1.6f,k/(NS-1.f)),A=env(k,X),a=AM[k];
    float still=1-ss(1.f,5.f,A);
    // at rest: a round steel wire catching light from above
    {float m=1-ss(th-.6f,th+.6f,fabsf(d));float u=d/th;float wd=k<5?.80f+.20f*sinf((X+d*.6f)*(1.15f+.05f*k)):1;float sp=powf(cl(1-fabsf(u+.35f)),3);float sh=(.14f+.60f*expf(-powf((X-230)/170,2))+.85f*expf(-powf((X-850)/150,2)))*mix(1,.62f,k/(NS-1.f));c=mul(c,1-.45f*still*expf(-powf((d-th*2.4f)/(th*1.5f),2)));c=add(c,mul(mixv(PAL,HOT,.10f),still*m*wd*(.03f+.85f*sp)*sh));}
    if(A>1.f){float u=d/A,on=ss(1.f,5.f,A);float w=th*.55f+.35f;float in=1-ss(A-.8f,A+.8f,fabsf(d));float dens=.35f+2.4f*powf(fabsf(u),5);
      c=add(c,mul(v(1.f,.36f,.07f),ve*on*in*.024f*dens*(.6f+.4f*a)));
      float e=(fabsf(d)-A)/(w+.5f);c=add(c,mul(mixv(HOT,PAL,.30f),ve*on*expf(-e*e)*(.62f+.10f*sinf(k*2.3f))));
      // the string itself is never seen mid swing, only where it turns: two bright edges, a softer pair from the second partial
      for(int g=1;g<4;g++){float b=A*(1-.17f*g*(.8f+.2f*sinf(k*1.3f)));float q=(fabsf(d)-b)/(w+1.2f+1.6f*g);c=add(c,mul(mixv(HOT,PAL,.05f),ve*on*expf(-q*q)*.13f/g));}
      c=add(c,mul(HOT,ve*on*.016f*expf(-fmaxf(fabsf(d)-A,0)/12)));}
  }
  // the slot the fader runs in; it is filled with light up to the cap
  float s0=sy(0)-34,s1=sy(NS-1)+34;float sd=bar(x,Y-(s0+s1)/2,13,(s1-s0)/2,13);
  {float sh=expf(-fmaxf(sd,0)/26);c=mul(c,1-.80f*sh);}
  if(sd<1.5f){float m=1-ss(-.7f,.7f,sd);V k=v(.0016f,.0016f,.0020f);k=add(k,mul(PAL,.09f*ss(-3.5f,-.5f,sd)*cl(x/13)));float on=ss(CAPY-8,CAPY+8,Y);float core=expf(-powf(x/5.2f,2));k=add(k,mul(mixv(HOT,PAL,.30f*core),on*(.10f*ss(1,-7,sd)+1.05f*core*ss(0,-9,sd))));c=mixv(c,k,m);}
  // fader cap: brushed steel, dished for a finger
  float cy=Y-CAPY;{float d=bar(x-4,cy-26,CHW-4,CHH-4,24);c=mul(c,1-.82f*(1-ss(-18,46,d)));}
  float d=bar(x,cy,CHW,CHH,26);if(d<1.5f){float m=1-ss(-.75f,.75f,d),e=1.5f;float gx=(bar(x+e,cy,CHW,CHH,26)-bar(x-e,cy,CHW,CHH,26))/(2*e),gy=(bar(x,cy+e,CHW,CHH,26)-bar(x,cy-e,CHW,CHH,26))/(2*e);
    float u=cy/CHH;float br=.86f+.14f*vn(X*.018f+3,(cy+400)*1.1f)+.06f*(vn(X*.05f,(cy+900)*2.3f)-.5f);
    // cylinder dish: the top slope faces down into shade, the lower slope looks up at the light
    float dish=mix(.020f,.150f,ss(-.55f,.80f,u))*(1-.35f*ss(.55f,1.f,u))+.05f*expf(-powf((u+.80f)/.10f,2));
    {float g=fabsf(cy);if(g>17&&g<56){float q=fmodf(g-17,13)-6.5f;q*=cy<0?-1:1;float en=1-ss(CHW-40,CHW-32,fabsf(x));dish*=1-.62f*en*(1-ss(1.6f,3.2f,fabsf(q)));dish+=en*.10f*expf(-powf((q-3.9f)/1.1f,2));}}float side=.42f+.62f*expf(-powf((x+44)/92,2));V k=mul(PAL,dish*br*side);
    k=add(k,mul(HOT,(.10f*LV)*ss(.1f,1.f,u)*(.6f+.4f*expf(-powf(x/80,2)))));
    // bevel
    float bv=ss(-11,-9,d),up=cl(-gy),dn=cl(gy);k=mixv(k,add(mul(PAL,.05f+.62f*up*up*(.45f+.55f*side)+.05f*fabsf(gx)),mul(HOT,.55f*LV*dn*dn)),bv);
    k=add(k,mul(PAL,expf(-powf((d+1.6f)/1.1f,2))*(.05f+.75f*up*up*side)));k=mul(k,1-.5f*expf(-powf((d+12.5f)/2.0f,2)));
    // indicator: a cut line that holds the light
    float ld=bar(x,cy,CHW-34,3.4f,3.4f);k=mul(k,1-.85f*(1-ss(0,3.2f,ld)));k=add(k,mul(mixv(PAL,mixv(HOT,PAL,.35f),ss(0,.12f,LV)),(1-ss(-1,1,ld))*mix(.30f,1.5f,ss(0,.12f,LV))));k=add(k,mul(HOT,LV*.10f*expf(-fmaxf(ld,0)/11)));
    c=mixv(c,k,m);}
  return c;}
#define T 7.4f
static float capat(float t){float top=sy(0)-6,bot=sy(NS-1)+10;float dn=ss(.6f,2.5f,t),up=ss(4.6f,5.7f,t);return mix(top,bot,dn-up);}
int main(int c,char**a){sc=atoi(a[1]);w=W/sc;h=H/sc;int n=c-2;float*ts=malloc(4*400);if(atof(a[2])<0){n=(int)(T*30+.5f);for(int i=0;i<n;i++)ts[i]=i/30.f;}else for(int i=0;i<n;i++)ts[i]=atof(a[2+i]);
  B=malloc(w*h*12);unsigned char*o=malloc(w*h*3),*tx[2];char*nm[2]={"ta.raw","tb.raw"};for(int i=0;i<2;i++){tx[i]=malloc(W*H);FILE*f=fopen(nm[i],"rb");if(!f||fread(tx[i],1,W*H,f)<1)return 1;}
  HOT=v(1.f,.50f,.13f);PAL=v(1.f,.97f,.93f);int bw=w/4,bh=h/4;float*G=calloc(bw*bh,12),*G2=calloc(bw*bh,12);
  float off[NS],onn[NS];for(int k=0;k<NS;k++){off[k]=onn[k]=0;for(float t=.6f;t<2.6f;t+=.002f)if(capat(t)>=sy(k)-4){off[k]=t;break;}for(float t=4.6f;t<5.8f;t+=.002f)if(capat(t)<=sy(k)){onn[k]=t;break;}}
  if(getenv("EV")){for(int k=0;k<NS;k++)printf("%d %.3f %.3f\n",k,off[k],onn[k]);return 0;}
  for(int fi=0;fi<n;fi++){float t=ts[fi],GM;TT_=t;PH=6.28318f*t/9*4;CAPY=capat(t);LV=0;
   for(int k=0;k<NS;k++){float A;if(t<off[k])A=.46f+.28f*expf(-(t+T-onn[k])/1.3f);else if(t<onn[k])A=(.46f+.28f*expf(-(off[k]+T-onn[k])/1.3f))*expf(-(t-off[k])/.11f);else A=ss(onn[k]-.001f,onn[k]+.05f,t)*(.60f+.40f*expf(-(t-onn[k])/.8f))+0;if(t>=onn[k])A=ss(onn[k]-.001f,onn[k]+.05f,t)*(.46f+.28f*expf(-(t-onn[k])/1.3f)+.26f*expf(-(t-onn[k])/.35f));AM[k]=A;LV+=A/(NS*.62f);}
   LV=cl(LV);GM=ss(1.9f,2.5f,t)*(1-ss(4.7f,5.2f,t));
   #pragma omp parallel for schedule(dynamic,4)
   for(int j=0;j<h;j++)for(int i=0;i<w;i++){V q=scene((i+.5f)*sc,(j+.5f)*sc);float*p=B+(j*w+i)*3;p[0]=q.x;p[1]=q.y;p[2]=q.z;}
   #pragma omp parallel for
   for(int j=0;j<bh;j++)for(int i=0;i<bw;i++)for(int k=0;k<3;k++){float s=0;for(int y=0;y<4;y++)for(int x=0;x<4;x++)s+=fmaxf(B[((j*4+y)*w+i*4+x)*3+k]-.6f,0);G[(j*bw+i)*3+k]=s/16;}
   float sg=22.f/sc*.5f;int R=sg*3;for(int ps=0;ps<2;ps++){float*s=ps?G2:G,*d=ps?G:G2;
    #pragma omp parallel for
    for(int j=0;j<bh;j++)for(int i=0;i<bw;i++){float q[3]={0},ww=0;for(int k=-R;k<=R;k++){int x=ps?i:i+k,y=ps?j+k:j;if(x<0||y<0||x>=bw||y>=bh)continue;float g=expf(-k*k/(2*sg*sg));ww+=g;for(int l=0;l<3;l++)q[l]+=g*s[(y*bw+x)*3+l];}for(int l=0;l<3;l++)d[(j*bw+i)*3+l]=q[l]/ww;}}
   float A=cl(1-2*GM),Q=cl(2*GM-1);
   #pragma omp parallel for
   for(int j=0;j<h;j++)for(int i=0;i<w;i++){float x=(i+.5f)/4-.5f,y=(j+.5f)/4-.5f;x=fminf(fmaxf(x,0),bw-1.01f);y=fminf(fmaxf(y,0),bh-1.01f);int I=x,J=y;x-=I;y-=J;int ti=j*sc*W+i*sc;float al=(j*sc<1255?tx[0][ti]:tx[0][ti]*A+tx[1][ti]*Q)/255.f;for(int k=0;k<3;k++){float*g=G+(J*bw+I)*3+k;float b=mix(mix(g[0],g[3],x),mix(g[bw*3],g[bw*3+3],x),y);float z=tm(B[(j*w+i)*3+k]+.55f*b);z=mix(z,(k==0?.97f:k==1?.95f:.94f),al);z+=(hsh(i+k*7+fi*13,j)-.5f)/130;o[(j*w+i)*3+k]=cl(z)*255+.5f;}}
   fwrite(o,1,w*h*3,stdout);}
}
