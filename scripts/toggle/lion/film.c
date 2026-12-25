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
#define VK 28
static const float CX=540,CY=712,HW=286,RD=104;
static float TT,FA,PR,LK,WV,GF;static _Float16*VW;static const float TP=.42f,TR=4.75f; // FA: how far out of focus, PR: the press, LK: locked, WV: how far the sharpness has spread
static float sq(float x,float y,float g){float k=1-.055f*PR;return bar((x-CX)/k,(y-CY)/k,HW-g,HW-g,RD-g)*k;}
static V view(float X,float Y,float df){float br=1.02f+.035f*FA;X=CX+(X-CX)/br;Y=CY+(Y-CY)/br;X=fminf(fmaxf(X-.5f,0),W-1.01f);Y=fminf(fmaxf(Y-.5f,0),H-1.01f);float k=powf(cl(df),1/1.6f)*(VK-1);k=fminf(k,VK-1.01f);int K=k,i=X,j=Y;k-=K;X-=i;Y-=j;float r[3];
  for(int c=0;c<3;c++){float q[2];for(int a=0;a<2;a++){_Float16*p=VW+((size_t)(K+a)*W*H+(size_t)j*W+i)*3+c;q[a]=mix(mix(p[0],p[3],X),mix(p[W*3],p[W*3+3],X),Y);}r[c]=mix(q[0],q[1],k);}return v(r[0],r[1],r[2]);}
static float blur(float X,float Y){float d=fmaxf(sq(X,Y,0),0);return FA*ss(WV-260,WV,d-1);}
static V street(float X,float Y){float d=sq(X,Y,0);float df=blur(X,Y);
  // the press sends one ripple through the picture, as if it lay under water
  float u=TT-TP,rp=0;if(u>0&&u<1.4f){float f=u*1050,q=(d-f)/70;rp=expf(-q*q)*expf(-u*2.4f)*(q);}float gx=(X-CX),gy=(Y-CY),r=sqrtf(gx*gx+gy*gy)+1;
  V c=view(X+gx/r*rp*26,Y+gy/r*rp*26,df);c=mul(c,1+.5f*rp);
  c=mul(c,1-.80f*ss(1190,1400,Y));return c;}
static V scene(float X,float Y){float d=sq(X,Y,0);if(d>70)return street(X,Y);V c=street(X,Y);{float s=sq(X-6,Y-20,0);c=mul(c,1-(1-GF)*.42f*(1-ss(-20,60,s)));}
  float cov=1-ss(-1,1,d);if(cov<=0)return c;float e=1.5f,gx=(sq(X+e,Y,0)-sq(X-e,Y,0))/(2*e),gy=(sq(X,Y+e,0)-sq(X,Y-e,0))/(2*e);float gl=sqrtf(gx*gx+gy*gy)+1e-4f;gx/=gl;gy/=gl;
  float tt=cl(-d/30),til=powf(1-tt,1.7f)*.95f,nz=sqrtf(1-til*til),nx=gx*til,ny=gy*til;
  float bend=12*til,in=FA*(1-LK);V a=view(X-gx*bend*.98f,Y-gy*bend*.98f,in),b=view(X-gx*bend,Y-gy*bend,in),z=view(X-gx*bend*1.02f,Y-gy*bend*1.02f,in);V g=v(a.x,b.y,z.z);g=mul(g,mix(.94f,.98f,LK));g=add(g,v(.006f,.007f,.010f));
  float fr=powf(1-nz,2.f);V sky=v(.70f,.82f,1.05f),wm=v(1.f,.70f,.34f);g=add(g,mul(sky,fr*(.03f+.20f*powf(cl(-ny*.8f-nx*.5f+.1f),2))));g=add(g,mul(wm,fr*.18f*powf(cl(nx*.8f+ny*.4f+.2f),2)));
  float k1=nx*-.46f+ny*-.70f+nz*.546f;g=add(g,mul(sky,.9f*powf(cl(k1),54)));
  float rim=expf(-powf((d+1.8f)/1.3f,2));g=add(g,mul(sky,rim*(.12f+.85f*powf(cl(-(gx*.5f+gy*.87f)),2)+.28f*powf(cl(gx*.5f+gy*.87f),3))));
  g=mixv(g,street(X,Y),GF); // once everything is sharp the glass steps back and only its corners stay
  // the four corner marks, white while it looks, warm once it holds
  {float gp=mix(60,48,LK),x=fabsf(X-CX)/(1-.055f*PR),y=fabsf(Y-CY)/(1-.055f*PR),m=HW-gp;float bx=bar(x,y,m,m,34);float ar=fabsf(bx)-2.6f;float cut=fminf(x,y)-(m-74);float dd=cut>0?ar:sqrtf(fmaxf(ar,0)*fmaxf(ar,0)+cut*cut);V ink=mixv(v(.92f,.94f,1.f),v(1.25f,.66f,.10f),LK);float on=1-ss(-.8f,1.f,dd);g=mul(g,1-.35f*expf(-fmaxf(dd,0)/14));g=mixv(g,ink,on);g=add(g,mul(ink,LK*(.16f*expf(-fmaxf(dd,0)/12)+.05f*expf(-fmaxf(dd,0)/40))));}
  return mixv(c,g,cov);}
int main(int c,char**a){sc=atoi(a[1]);w=W/sc;h=H/sc;int n=c-2;float*ts=malloc(4*400);if(atof(a[2])<0){n=(int)(T*30+.5f);for(int i=0;i<n;i++)ts[i]=i/30.f;}else for(int i=0;i<n;i++)ts[i]=atof(a[2+i]);
  B=malloc(w*h*12);unsigned char*o=malloc(w*h*3),*tx[1];tx[0]=malloc(W*H);FILE*f=fopen("ta.raw","rb");if(!f||fread(tx[0],1,W*H,f)<1)return 1;{size_t n_=(size_t)VK*W*H*3;VW=malloc(n_*2);FILE*q=fopen("view.bin","rb");if(!q||fread(VW,2,n_,q)<n_)return 1;}unsigned char*tb=malloc(W*H),*tc=malloc(W*H);{FILE*q=fopen("tb.raw","rb");if(fread(tb,1,W*H,q)<1)return 1;q=fopen("tc.raw","rb");if(fread(tc,1,W*H,q)<1)return 1;}int bw=w/4,bh=h/4;float*G=calloc(bw*bh,12),*G2=calloc(bw*bh,12);
  for(int fi=0;fi<n;fi++){float t=ts[fi];TT=t;PR=fmaxf(ss(TP-.16f,TP-.02f,t)*(1-ss(TP+.02f,TP+.36f,t)),ss(TR-.16f,TR-.02f,t)*(1-ss(TR+.02f,TR+.36f,t)));
   {float a=ss(TP,TP+.55f,t),b=ss(TR,TR+1.35f,t);LK=ss(TP+.02f,TP+.42f,t)*(1-ss(TR+.92f,TR+1.32f,t));FA=t<TR?1-.0f*a:1;GF=ss(2.55f,3.05f,t)*(1-ss(TR-.42f,TR-.06f,t));WV=t<TR?mix(0,1500,powf(ss(1.38f,2.62f,t),1.35f)):1500;if(t>=TR){WV=1500*powf(1-ss(TR+.02f,TR+.95f,t),1.35f);}}
   #pragma omp parallel for schedule(dynamic,4)
   for(int j=0;j<h;j++)for(int i=0;i<w;i++){V q=v(0,0,0);float YY=(j+.5f)*sc;int n4=fabsf(YY-712)<300&&abs(i*sc-540)<300?4:1;static const float OF[9][2]={{.35f,.15f},{.85f,.35f},{.15f,.65f},{.65f,.85f},{.5f,.5f},{.1f,.28f},{.72f,.08f},{.92f,.68f},{.3f,.92f}};float lo=9,hi=0;
    #define SM(a,b) {V z=scene((i+(a))*sc,(j+(b))*sc);z=v(fminf(z.x,1.4f),fminf(z.y,1.4f),fminf(z.z,1.3f));lo=fminf(lo,z.y);hi=fmaxf(hi,z.y);q=add(q,z);}
    if(n4==1){SM(.5f,.5f)}else{for(int s=0;s<4;s++)SM(OF[s][0],OF[s][1]);if(hi-lo>.05f){for(int s=4;s<9;s++)SM(OF[s][0],OF[s][1]);n4=9;}}q=mul(q,1.f/n4);float*p=B+(j*w+i)*3;p[0]=q.x;p[1]=q.y;p[2]=q.z;}
   #pragma omp parallel for
   for(int j=0;j<bh;j++)for(int i=0;i<bw;i++)for(int k=0;k<3;k++){float s=0;for(int y=0;y<4;y++)for(int x=0;x<4;x++)s+=fmaxf(B[((j*4+y)*w+i*4+x)*3+k]-.80f,0);G[(j*bw+i)*3+k]=s/16;}
   float sg=22.f/sc*.5f;int R=sg*3;for(int ps=0;ps<2;ps++){float*s=ps?G2:G,*d=ps?G:G2;
    #pragma omp parallel for
    for(int j=0;j<bh;j++)for(int i=0;i<bw;i++){float q[3]={0},ww=0;for(int k=-R;k<=R;k++){int x=ps?i:i+k,y=ps?j+k:j;if(x<0||y<0||x>=bw||y>=bh)continue;float g=expf(-k*k/(2*sg*sg));ww+=g;for(int l=0;l<3;l++)q[l]+=g*s[(y*bw+x)*3+l];}for(int l=0;l<3;l++)d[(j*bw+i)*3+l]=q[l]/ww;}}
   #pragma omp parallel for
   for(int j=0;j<h;j++)for(int i=0;i<w;i++){float x=(i+.5f)/4-.5f,y=(j+.5f)/4-.5f;x=fminf(fmaxf(x,0),bw-1.01f);y=fminf(fmaxf(y,0),bh-1.01f);int I=x,J=y;x-=I;y-=J;int ti=j*sc*W+i*sc;float al=(tx[0][ti]+.72f*(tb[ti]*cl(1-2*LK)+tc[ti]*cl(2*LK-1)))/255.f;for(int k=0;k<3;k++){float*g=G+(J*bw+I)*3+k;float b=mix(mix(g[0],g[3],x),mix(g[bw*3],g[bw*3+3],x),y);float z=tm(B[(j*w+i)*3+k]+.34f*b);z=mix(z,.95f,al);z+=(hsh(i+k*7+fi*13,j)-.5f)/74*(.6f+.8f*hsh(j+fi*29,i+k));o[(j*w+i)*3+k]=cl(z)*255+.5f;}}
   fwrite(o,1,w*h*3,stdout);}
}
