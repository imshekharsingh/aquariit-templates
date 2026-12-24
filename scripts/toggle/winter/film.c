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
#include <time.h>
static float*FH,*FT;static V PAL,HOT,ICE;static unsigned char*DG;
static const float CX=540,CY=800,R0=268;static float COLD,GR,VAL,THAW,GO; // cold light 0..1, frost front 0..1.4, degrees
static float FZ[W*H],FT2[W*H];
static V bgk(float X,float Y){float x=X-CX,y=Y-CY,r=sqrtf(x*x+y*y);V AC=mixv(HOT,ICE,COLD);
  // a room behind the glass, far out of focus: lamps, a tall window of light, all of it turning blue
  V c=mul(mixv(v(.0052f,.0027f,.0018f),v(.0009f,.0022f,.0052f),COLD),1.7f-1.2f*ss(0,1900,Y));
  static const float L[7][4]={{170,300,120,.030f},{905,235,84,.040f},{1040,1180,150,.018f},{40,1020,90,.018f},{820,1600,120,.020f},{250,1700,80,.016f},{560,60,60,.0f}};
  for(int k=0;k<7;k++){float d=sqrtf((X-L[k][0])*(X-L[k][0])+(Y-L[k][1])*(Y-L[k][1]))-L[k][2];float in=1-ss(-62,62,d);float ed=1;c=add(c,mul(mixv(AC,PAL,k&1?.10f:.02f),L[k][3]*mix(1,.62f,COLD)*(in*ed+.28f*expf(-fmaxf(d,0)/70))));}
  c=add(c,mul(AC,mix(.075f,.030f,COLD)*expf(-fmaxf(r-200,0)/130)));return c;}
static float dig(int n,float x,float y,float s){x/=s;y/=s;float cx=(n%3)*360+180+x,cy=(n/3)*200+100+y;if(fabsf(x)>178||fabsf(y)>96)return 0;int i=cx,j=cy;float u=cx-i,q=cy-j;unsigned char*p=DG+j*1080+i;if(j>1797||i>1078)return 0;return mix(mix(p[0],p[1],u),mix(p[1080],p[1081],u),q)/255;}
static void dial(){V AC=mixv(HOT,ICE,COLD);float ang=(-135+270*VAL/24)*.0174533f;
  #pragma omp parallel for schedule(dynamic,4)
  for(int j=0;j<h;j++)for(int i=0;i<w;i++){{float x=(i+.5f)*sc-CX,y=(j+.5f)*sc-CY;if(x*x+y*y>(R0+230)*(R0+230))continue;}float*q=B+(j*w+i)*3;V acc=v(0,0,0);for(int s_=0;s_<4;s_++){float X=(i+.25f+.5f*(s_&1))*sc,Y=(j+.25f+.5f*(s_>>1))*sc,x=X-CX,y=Y-CY,r=sqrtf(x*x+y*y);V c=v(q[0],q[1],q[2]);float an=atan2f(x,-y);
   // the scale: fine marks, lit up to where the dial points
   {float st=270.f/72*.0174533f,k=roundf((an+2.35619f)/st);if(k>=0&&k<=72){float ta=k*st-2.35619f,dl=(an-ta)*r;float big=fmodf(k,6)<.5f;float r1=R0+44,r2=r1+(big?32:20),dd=fmaxf(fabsf(dl)-(big?1.7f:1.15f),fmaxf(r1-r,r-r2));float m=1-ss(-.7f,.7f,dd);float on=1-ss(-.01f,.03f,ta-ang);c=add(c,mul(PAL,m*.085f*(1-on)));c=add(c,mul(add(mul(AC,.85f),mul(PAL,.18f)),on*(m*1.15f+.045f*expf(-fmaxf(dd,0)/7))));}}
   {float sx=x-8,sy=y-30,sr=sqrtf(sx*sx+sy*sy);c=mul(c,1-.72f*(1-ss(R0-26,R0+58,sr))*ss(R0-3,R0,r));}
   float d=r-R0,cov=1-ss(-.8f*sc,.8f*sc,d);if(cov>0){float gx=x/(r+1e-4f),gy=y/(r+1e-4f);
     // knurled steel rim, chamfer, then a shallow dished face
     V k;float ln=gx*-.46f+gy*-.88f; // towards the soft light above
     if(d>-30){float kn=cosf((an-ang)*150);float rr=(d+15)/15;float body=.030f+.16f*powf(cl(ln*.5f+.5f),2.2f)*(1-.55f*rr*rr)+.34f*powf(cl(ln),14)+.10f*powf(cl(-ln),5);k=mul(PAL,body*(.60f+.40f*kn*(1-ss(.75f,1,fabsf(rr)))));k=add(k,mul(AC,.16f*powf(cl(-ln*.8f+.2f),2)*(.6f+.4f*kn)));k=add(k,mul(PAL,expf(-powf((d+1.8f)/1.2f,2))*(.04f+.75f*powf(cl(ln),2))));}
     else if(d>-40){float u=(d+40)/10;k=mul(PAL,.02f+.85f*powf(cl(ln),3)*(1-.5f*u)+.10f*powf(cl(-ln),3));k=add(k,mul(AC,.30f*powf(cl(-ln),2)));}
     else{float ri=R0-40,u=r/ri;float sp=powf(fabsf(cosf(an+.62f)),26)*.040f+powf(fabsf(cosf(an-.75f)),40)*.020f;float br=.75f+.25f*hsh((int)(r*.8f),2);k=mul(PAL,.0050f+.010f*u*u*cl(.5f-.5f*ln)+sp*br*ss(.12f,.55f,u));k=mul(k,1-.55f*expf(-(ri-r)/16)*cl(.45f+.75f*ln));k=add(k,mul(AC,.050f*expf(-powf(r/150,2))+.045f*expf(-(ri-r)/26)*cl(-ln)));
       float px=sinf(ang)*(ri-32),py=-cosf(ang)*(ri-32),pd=sqrtf((x-px)*(x-px)+(y-py)*(y-py));k=mul(k,1-.75f*(1-ss(8.5f,10,pd)));k=add(k,mul(add(mul(AC,1.7f),mul(PAL,.45f)),1-ss(6,7.4f,pd)));k=add(k,mul(AC,.28f*expf(-pd/17)));
       int n=(int)floorf(VAL+.5f);float a=dig(n,x+9,y,.98f);k=add(k,mul(AC,.05f*a));k=mixv(k,mixv(v(1.f,.95f,.90f),v(.90f,.96f,1.f),COLD),a*.93f);}
     c=mixv(c,k,cov);}
   acc=add(acc,mul(c,.25f));}q[0]=acc.x;q[1]=acc.y;q[2]=acc.z;}}

static inline float gt(float*p,int x,int y){x=x<0?0:x>W-1?W-1:x;y=y<0?0:y>H-1?H-1:y;return p[y*W+x];}
static void frost(){if(GR<=0)return;memcpy(C2,B,w*h*12);
  // haze scatters what is behind it: a quarter size blurred copy stands in for the room seen through ice
  #pragma omp parallel for schedule(dynamic,8)
  for(int j=0;j<h;j++)for(int i=0;i<w;i++){int X=i*sc,Y=j*sc,k=Y*W+X;float t=FT[k],g=GR*1.42f-.10f,m=ss(t-.02f,t+mix(.42f,.09f,ss(.38f,.62f,FH[k])),g),mh=ss(FT2[k],FT2[k]+.26f,g);if(m<=0&&mh<=0)continue;float a=FH[k]*m*mix(.55f+.45f*ss(.35f,.7f,FH[k]),1,mh),hz=FZ[k]*mh;
    float gx=gt(FH,X+1,Y)-gt(FH,X-1,Y),gy=gt(FH,X,Y+1)-gt(FH,X,Y-1);V b=tap(C2,X+.5f-gx*26*m,Y+.5f-gy*26*m);float dx=CX-X,dy=CY-Y,r=sqrtf(dx*dx+dy*dy);
    float near=expf(-fmaxf(r-300,0)/200);
    // moonlight behind the pane, strongest low on the left and high on the right; elsewhere the ice stays dim
    float m1=expf(-(powf((X-60)/430.f,2)+powf((Y-1560)/430.f,2))),m2=expf(-(powf((X-1010)/360.f,2)+powf((Y-120)/470.f,2))),lit=.13f+1.0f*m1+.85f*m2;float ap=powf(a,1.7f);
    V c=mul(b,1-.55f*hz-.25f*a);
    c=add(c,mul(mixv(ICE,PAL,.12f),hz*hz*lit*.20f));                    // milky veil
    c=add(c,mul(mixv(ICE,PAL,.12f+.55f*a),ap*lit*1.05f));               // crystals, lit through from behind
    float rl=cl((-gx*.5f-gy*.85f)*2.6f);c=add(c,mul(mixv(ICE,PAL,.6f),rl*rl*m*(.05f+.10f*lit)));
    float rd=cl((gx*dx+gy*dy)/r*-2.4f);c=add(c,mul(ICE,near*m*(.05f*a+.25f*rd*rd)));
    float ed=expf(-powf((g-t-.05f)/.045f,2));c=add(c,mul(mixv(ICE,PAL,.5f),a*ed*(.06f+.20f*lit)*GO));
    float*q=B+(j*w+i)*3;q[0]=c.x;q[1]=c.y;q[2]=c.z;}}
#define T 9.f
int main(int c,char**a){sc=atoi(a[1]);w=W/sc;h=H/sc;int n=c-2;float*ts=malloc(4*400);if(atof(a[2])<0){n=(int)(T*30);for(int i=0;i<n;i++)ts[i]=i/30.f;}else for(int i=0;i<n;i++)ts[i]=atof(a[2+i]);
  B=malloc(w*h*12);C2=malloc(w*h*12);unsigned char*o=malloc(w*h*3),*tx[2];char*nm[2]={"ta.raw","tb.raw"};for(int i=0;i<2;i++){tx[i]=malloc(W*H);FILE*f=fopen(nm[i],"rb");if(!f||fread(tx[i],1,W*H,f)<1)return 1;}
  DG=malloc(1080*1800);FILE*f=fopen("dg.raw","rb");if(fread(DG,1,1080*1800,f)<1)return 1;FH=malloc(4*W*H);FT=malloc(4*W*H);f=fopen("ice.bin","rb");if(fread(FH,4,W*H,f)<1||fread(FT,4,W*H,f)<1||fread(FZ,4,W*H,f)<1||fread(FT2,4,W*H,f)<1)return 1;
  HOT=v(1.f,.42f,.12f);PAL=v(.93f,.96f,1.f);ICE=v(.22f,.58f,1.f);int bw=w/4,bh=h/4;float*G=calloc(bw*bh,12),*G2=calloc(bw*bh,12);
  for(int fi=0;fi<n;fi++){float t=ts[fi],GM;float dn=ss(1.0f,3.0f,t),up=ss(6.3f,7.7f,t);VAL=24*(1-dn+up);COLD=ss(1.3f,3.1f,t)*(1-ss(6.5f,7.9f,t));{float u=cl((t-1.5f)/3.3f);GR=1.05f*(1-powf(1-u,1.7f))*(1-ss(6.35f,7.95f,t));}GO=t<5?1:0;GM=ss(1.70f,2.20f,t)*(1-ss(6.80f,7.20f,t));
   #pragma omp parallel for schedule(dynamic,4)
   for(int j=0;j<h;j++)for(int i=0;i<w;i++){V q=bgk((i+.5f)*sc,(j+.5f)*sc);float*p=B+(j*w+i)*3;p[0]=q.x;p[1]=q.y;p[2]=q.z;}
   frost();dial();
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
