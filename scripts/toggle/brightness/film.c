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


#define T 6.8f
static float OP,BY,BX,SW,TT;static const float RB=90,HL=166,ZC=190,LX=.70f,LY=.52f; // open 0..1, bead place, the sun's slant across the wall
// sunlight reaching a point of the wall plane: window, slats, ladder tapes and a tree outside that never quite keeps still
static float sun(float X,float Y,float soft){
  float u=X-540,q=Y-900,yy=q-u*.34f;                    // slats lie along the slanted line
  const float P=106;float k=floorf(yy/P),f=yy/P-k;float jit=(hsh((int)k+50,3)-.5f)*.05f;float du=.86f*OP;float ed=soft/P*(1.1f+.5f*(1-OP));float bar_=ss(-ed,ed,f-(.5f-du*.5f)-jit)*(1-ss(-ed,ed,f-(.5f+du*.5f)-jit));bar_*=ss(0,.06f,OP);
  float lw=.020f+.034f*hsh((int)k+90,7),la=vn(u*.0032f+k*3.7f+40,k*1.3f+2);float xx0=u+q*.10f;float leak=(1-ss(.0f,.30f,OP))*(.10f+.62f*ss(.35f,.75f,la))*expf(-powf((f-.5f-jit)/lw,2))*(1-ss(-60,60,fabsf(xx0-20)-600))*ss(-1040,-900,yy)*(1-ss(760,900,yy));
  float xx=u+q*.10f;for(int s=-1;s<=1;s+=2)bar_*=1-.55f*(1-ss(4,4+soft*1.3f,fabsf(xx-s*330)));
  bar_*=(1-ss(-60,60,fabsf(xx-20)-600))*ss(-1040,-900,yy)*(1-ss(760,900,yy));
  {float cm=expf(-powf(u/430,4))*expf(-powf((yy-434)/138,4));float me=.86f*OP*.985f;bar_=mix(bar_,me,cm*.94f);leak*=1-cm;}float ph=6.28318f*TT/T;float sx=X+16*sinf(ph)+7*sinf(2*ph+1),sy=Y+9*sinf(ph+2);float a=.62f*vn(sx*.0052f+3,sy*.0066f+9)+.38f*vn(sx*.0125f+21,sy*.0150f+2);float leaf=ss(.44f,.74f,a+.0008f*(X*.55f-Y*.42f)+.02f);
  return (bar_+leak)*(1-.62f*leaf);}
static float fab(float x,float y){return .5f*vn(x*.9f,y*.9f)+.5f*vn(x*.33f+9,y*.33f);}
static V wall(float X,float Y){
  float e=1.5f;float h0=fbm(X*.021f,Y*.021f)*1.1f+.30f*fbm(X*.16f+4,Y*.16f),hx=fbm((X+e)*.021f,Y*.021f)*1.1f+.30f*fbm((X+e)*.16f+4,Y*.16f)-h0,hy=fbm(X*.021f,(Y+e)*.021f)*1.1f+.30f*fbm(X*.16f+4,(Y+e)*.16f)-h0;
  float g=1-(hx*.8f+hy*.6f)*2.2f;float s=sun(X,Y,13);
  float dx=X-BX-LX*ZC,dy=Y-BY-LY*ZC;dy-=fminf(fmaxf(dy,-HL),HL);float al=(dx*LX+dy*LY)/.872f,pr=(-dx*LY+dy*LX)/.872f;float sd=sqrtf(al*al/1.45f+pr*pr)-RB;s*=ss(-12,15,sd);
  {float yt=BY-HL-RB-50;float cx=BX+LX*ZC+(Y-LY*ZC-BY)*-SW;if(Y<yt+LY*ZC+40)s*=1-.80f*(1-ss(1,11,fabsf(X-cx)*.62f))*(1-ss(yt+LY*ZC,yt+LY*ZC+40,Y));}
  float aoy=Y-BY-18;aoy-=fminf(fmaxf(aoy,-HL),HL);float ao=1-.36f*expf(-powf(sqrtf((X-BX-20)*(X-BX-20)+aoy*aoy)/200,2));
  V alb=mul(v(.93f,.895f,.845f),.965f+.07f*(fbm(X*.004f+2,Y*.004f)-.5f)*2);
  float am=mix(.105f,.235f,OP)*ao*(1.10f-.28f*Y/1920)*(1+.4f*(g-1));V L=add(mul(mixv(v(.70f,.82f,1.f),v(.95f,.95f,1.f),OP),am),mul(v(1.f,.905f,.735f),.80f*s*g));
  return v(alb.x*L.x,alb.y*L.y,alb.z*L.z);}
static V PAL,HOT;
static V scene(float X,float Y){V c=wall(X,Y);
  // cotton cord
  {float yt=BY-HL-RB-46,cx=BX+(Y-BY)*-SW,d=X-cx,hw=10.5f;if(Y<yt+4&&fabsf(d)<hw+1){float u=d/hw,z=sqrtf(fmaxf(1-u*u,0));float tw=.5f+.5f*sinf(Y*.25f+u*2.2f);float s=sun(X+LX*ZC,Y+LY*ZC,9);V a=mul(v(.94f,.90f,.83f),(.55f+.45f*tw)*(.45f+.55f*cl(z*.8f-u*.45f)));V L=add(mul(v(.8f,.9f,1.f),mix(.13f,.26f,OP)),mul(v(1.f,.9f,.73f),.85f*s));c=mixv(c,v(a.x*L.x,a.y*L.y,a.z*L.z),1-ss(hw-.8f,hw+.8f,fabsf(d)));}}
  // brass collar
  {float x=X-BX-(Y-BY)*-SW,y=Y-(BY-HL-RB-20),d=bar(x,y,28,33,8);if(d<1){float u=x/28;float s=sun(X+LX*ZC,Y+LY*ZC,9);float m=.10f+.75f*powf(cl(1-fabsf(u+.38f)*1.5f),3)+.20f*powf(cl(1-fabsf(u-.62f)*3),2);float gr=1-.5f*expf(-powf((y+4)/2.4f,2))-.5f*expf(-powf((y-14)/2.4f,2));c=mixv(c,mul(v(.98f,.70f,.34f),m*gr*(mix(.20f,.42f,OP)+.75f*s)),1-ss(-.8f,.8f,d));}}
  // lacquered pull
  {float x=X-BX-(Y-BY)*-SW,y=Y-BY,cy=fminf(fmaxf(y,-HL),HL),r=sqrtf(x*x+(y-cy)*(y-cy));if(r<RB+1.5f){float ux=x/RB,uy=(y-cy)/RB,z=sqrtf(fmaxf(1-ux*ux-uy*uy,0));float hz=ZC+z*RB;float s=sun(X+LX*hz,Y+LY*hz,7);V Ld=norm(v(-LX,-LY*.8f,.95f));float nl=cl(ux*Ld.x+uy*Ld.y+z*Ld.z);
    float am=mix(.115f,.25f,OP)*(.46f+.40f*z-.16f*uy-.12f*ux);V base=v(.78f,.070f,.032f);V k=v(base.x*(am+1.0f*s*nl),base.y*(am+1.0f*s*nl),base.z*(am+1.0f*s*nl));
    k=add(k,mul(v(.66f,.13f,.06f),(.03f+.16f*OP)*powf(1-z,2.f)*cl(.5f+ux)));
    float fr=.030f+.45f*powf(1-z,4.5f);k=add(k,mul(mixv(v(.55f,.70f,1.f),v(.97f,.95f,.92f),OP),fr*mix(.14f,.42f,OP)));
    // the blind mirrored in the lacquer: a tall soft strip, cut by its slats as they open
    float mx=(ux+.50f)/.115f,my=y/(HL+16);float in=(1-ss(.55f,1.25f,fabsf(mx)))*(1-ss(.80f,1.02f,fabsf(my)));float br=1;for(int e=-1;e<=1;e++)br*=1-.72f*expf(-powf((my-e*.50f+ux*.10f+.02f)/.034f,2));k=add(k,mul(v(1.f,.96f,.90f),in*mix(.05f,.78f,OP)*mix(1,br,ss(.35f,.9f,OP))*(1-.35f*(my*.5f+.5f))));
    k=add(k,mul(v(1.f,.9f,.8f),.10f*OP*expf(-powf((ux-.70f)/.075f,2))*(1-ss(.86f,1.f,fabsf(my)))));
    // one turned groove near the foot
    float gd=y-HL*.62f;k=mul(k,1-.62f*expf(-powf(gd/3.6f,2)));k=add(k,mul(v(1.f,.75f,.6f),.20f*expf(-powf((gd-6.f)/2.2f,2))*(nl*s+.15f)));
    c=mixv(c,k,1-ss(-.8f,.8f,r-RB));}}
  return c;}
static float pl(float t,float t0){ // the hand: down, held for a moment, let go, and the cord springs
  float d=ss(t0,t0+.55f,t);float u=t-(t0+.80f);if(u<0)return d;return expf(-u*5.2f)*cosf(u*13.f)*(1)+0;}
int main(int c,char**a){sc=atoi(a[1]);w=W/sc;h=H/sc;int n=c-2;float*ts=malloc(4*400);if(atof(a[2])<0){n=(int)(T*30+.5f);for(int i=0;i<n;i++)ts[i]=i/30.f;}else for(int i=0;i<n;i++)ts[i]=atof(a[2+i]);
  B=malloc(w*h*12);unsigned char*o=malloc(w*h*3),*tx[1];tx[0]=malloc(W*H);FILE*f=fopen("ta.raw","rb");if(!f||fread(tx[0],1,W*H,f)<1)return 1;
  HOT=v(1,1,1);PAL=v(1,1,1);int bw=w/4,bh=h/4;float*G=calloc(bw*bh,12),*G2=calloc(bw*bh,12);
  for(int fi=0;fi<n;fi++){float t=ts[fi];TT=t;OP=ss(.42f,1.55f,t)*(1-ss(4.22f,5.25f,t));float p1=t>=.20f?pl(t,.20f):0,p2=t>=4.0f?pl(t,4.0f):0;BY=700+130*(p1+p2);
   {float u1=t-1.0f,u2=t-4.8f;SW=0;if(u1>0)SW+=.020f*expf(-u1*1.1f)*sinf(u1*3.6f);if(u2>0)SW+=.020f*expf(-u2*2.4f)*sinf(u2*3.6f);}BX=540+SW*(BY+300)*.8f;
   #pragma omp parallel for schedule(dynamic,4)
   for(int j=0;j<h;j++)for(int i=0;i<w;i++){V q=scene((i+.5f)*sc,(j+.5f)*sc);float*p=B+(j*w+i)*3;p[0]=q.x;p[1]=q.y;p[2]=q.z;}
   #pragma omp parallel for
   for(int j=0;j<bh;j++)for(int i=0;i<bw;i++)for(int k=0;k<3;k++){float s=0;for(int y=0;y<4;y++)for(int x=0;x<4;x++)s+=fmaxf(B[((j*4+y)*w+i*4+x)*3+k]-.80f,0);G[(j*bw+i)*3+k]=s/16;}
   float sg=22.f/sc*.5f;int R=sg*3;for(int ps=0;ps<2;ps++){float*s=ps?G2:G,*d=ps?G:G2;
    #pragma omp parallel for
    for(int j=0;j<bh;j++)for(int i=0;i<bw;i++){float q[3]={0},ww=0;for(int k=-R;k<=R;k++){int x=ps?i:i+k,y=ps?j+k:j;if(x<0||y<0||x>=bw||y>=bh)continue;float g=expf(-k*k/(2*sg*sg));ww+=g;for(int l=0;l<3;l++)q[l]+=g*s[(y*bw+x)*3+l];}for(int l=0;l<3;l++)d[(j*bw+i)*3+l]=q[l]/ww;}}
   #pragma omp parallel for
   for(int j=0;j<h;j++)for(int i=0;i<w;i++){float x=(i+.5f)/4-.5f,y=(j+.5f)/4-.5f;x=fminf(fmaxf(x,0),bw-1.01f);y=fminf(fmaxf(y,0),bh-1.01f);int I=x,J=y;x-=I;y-=J;int ti=j*sc*W+i*sc;float al=tx[0][ti]/255.f;for(int k=0;k<3;k++){float*g=G+(J*bw+I)*3+k;float b=mix(mix(g[0],g[3],x),mix(g[bw*3],g[bw*3+3],x),y);float z=tm(B[(j*w+i)*3+k]+.55f*b);z=mix(z,mix((k==0?.97f:k==1?.97f:.98f),(k==0?.15f:k==1?.13f:.12f),ss(.44f,.54f,OP)),al);z+=(hsh(i+k*7+fi*13,j)-.5f)/130;o[(j*w+i)*3+k]=cl(z)*255+.5f;}}
   fwrite(o,1,w*h*3,stdout);}
}
