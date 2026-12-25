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






#define T 6.0f
static const float CX=540,CY=800,HW=158,HH=450,RD=128;
static float L,ST_,TT;static float*ST;static unsigned char*DG; // L: how bright, ST_: the glass gives a little at the top
static float pill(float x,float y,float g){float hh=HH+ST_*.5f,hw=HW-ST_*.10f;return bar(x-CX,y-CY+ST_*.5f,hw-g,hh-g,RD-g);}
static float sbox(float a,float b,float p,float x){return ss(a-p,a+p,x)-ss(b-p,b+p,x);}
// one plain window of sun on a pale wall; it opens from below as the level goes up
static V wall(float X,float Y){float xs=X+.20f*(Y-800),ys=Y-.17f*(X-540);
  int i=((int)(X*.95f)+610)&1023,j=((int)(Y*.95f)+200)&1023;float tx=ST[j*1024+i];float t2=fbm(X/300,Y/300);
  float top=1262-L*1130,pn=mix(9,20,cl((1262-ys)/1100));
  float win=sbox(150,935,pn,xs)*(ss(top-pn*1.4f,top+pn*1.4f,ys)-ss(1262-pn,1262+pn,ys));
  float mu=1-.97f*sbox(531,555,pn*.55f,xs);mu*=1-.97f*sbox(676,700,pn*.55f,ys);win*=mu;
  // the slider's own shadow: soft, let through a little by the glass, with a bright line where it gathers the light
  float sd=pill(X-62,Y-84,0),shw=1-ss(-26,24,sd);float ca=expf(-powf((sd+30)/13,2))*ss(-.2f,.9f,((X-62-CX)*.6f+(Y-84-CY)*.35f)/HW);
  float sun=win*(1-.90f*shw)+win*shw*ca*.85f;
  V am=mixv(v(.030f,.040f,.066f),v(.60f,.560f,.505f),powf(L,1.25f));float vg=1.06f-.30f*ss(300,1250,sqrtf((X-620)*(X-620)*1.2f+(Y-760)*(Y-760)));
  float c0=1-(.26f+.24f*L)*(1-ss(-10,70,pill(X-14,Y-22,0)));am=mul(am,vg*c0);
  V l=add(am,mul(v(1.02f,.80f,.545f),sun*(1-.45f*L*(1-ss(-6,46,pill(X-16,Y-20,0))))*(.30f+.56f*ss(.05f,.9f,L))));
  float k=1+(tx-1)*(1.0f+1.6f*sun)+(t2-.5f)*.05f;V a=v(.93f,.905f,.865f);return v(a.x*l.x*k,a.y*l.y*k,a.z*l.z*k);}
static V blurw(float X,float Y,float r){V o=v(0,0,0);for(int i=0;i<6;i++){float a=i*2.39996f,q=r*sqrtf((i+.5f)/6);o=add(o,wall(X+q*cosf(a),Y+q*sinf(a)));}return mul(o,1/6.f);}
static float sunicon(float x,float y){float r=sqrtf(x*x+y*y),a=atan2f(y,x);float d=r-19;float s=6.28318f/8;a=a-s*floorf(a/s+.5f);float px=r*cosf(a),py=r*sinf(a);float e=mix(33,45,L);float t=fminf(fmaxf(px,31),e);float ry=sqrtf((px-t)*(px-t)+py*py)-3.7f;return fminf(d,ry);}
static V scene(float X,float Y){V c=wall(X,Y);float d=pill(X,Y,0);if(d>60)return c;
  // light from the filled glass falls on the wall next to it
  if(d>0){float lv=CY+HH-14-L*(2*HH-28+ST_);c=add(c,mul(v(1.f,.70f,.36f),(.05f+.10f*L)*expf(-d/22)*ss(lv-90,lv+60,Y)));}
  float cov=1-ss(-1,1,d);if(cov<=0)return c;
  float e=1.5f,gx=(pill(X+e,Y,0)-pill(X-e,Y,0))/(2*e),gy=(pill(X,Y+e,0)-pill(X,Y-e,0))/(2*e);
  float tt=cl(-d/40),til=powf(1-tt,1.7f)*.96f,nz=sqrtf(1-til*til),nx=gx*til,ny=gy*til;
  // empty glass: the wall behind, bent and softened
  float bend=64*til;V g=blurw(X-gx*bend,Y-gy*bend,16);g=mul(g,mix(.80f,.70f,L));g=add(g,v(.010f,.012f,.016f));
  // the light inside: rises with a rounded edge, warm at the bottom, almost white at the top
  float in=pill(X,Y,17);float lv=CY+HH-17-(.0f+L)*(2*HH-34+ST_*1.0f);float u=(X-CX)/HW;float men=lv+7*u*u;float f=(1-ss(-1.2f,1.2f,in))*ss(men-1.3f,men+1.3f,Y);
  float h=cl((CY+HH-Y)/(2*HH));V lt=mixv(v(1.18f,.60f,.20f),v(1.14f,.93f,.66f),ss(0,.55f,h));lt=mul(lt,mix(.50f,1.02f,ss(.1f,.9f,L)));lt=mul(lt,.90f+.10f*nz-.22f*powf(cl(-in/-1.f+1-(-in)/46),2)*0);
  lt=mul(lt,1-.20f*expf(in/16)*1.f);lt=add(lt,mul(v(1,.9f,.7f),.22f*expf(-fabsf(Y-men)/10)*ss(men-1,men+2,Y)));
  // under the surface of the light the glass above glows for a short way
  g=add(g,mul(v(1.f,.70f,.38f),(1-ss(-1.2f,1.2f,in))*(1-ss(men-1,men+1,Y))*(.16f*expf(-(men-Y)/46)+.05f*expf(-(men-Y)/170))*mix(.6f,1.f,L)));
  g=mixv(g,lt,f);
  {float ic=sunicon(X-CX,Y-(CY+HH-92));float a=1-ss(-1,1,ic);V ink=mixv(v(.62f,.64f,.70f),v(.30f,.125f,.030f),f);g=mixv(g,ink,a*.92f);}
  // surface: one long soft window light on the left, a fine bright rim, a dark inner line
  float fr=powf(1-nz,2.2f);g=add(g,mul(v(.92f,.96f,1.05f),fr*mix(.10f,.34f,L)));
  float k1=nx*-.52f+ny*-.60f+nz*.60f;g=add(g,mul(v(1,1,1),mix(.55f,.95f,L)*powf(cl(k1),60)));float k2=nx*.60f+ny*.55f+nz*.58f;g=add(g,mul(v(1.f,.86f,.66f),mix(.22f,.70f,L)*powf(cl(k2),44)));
  float sx=(X-(CX-HW+46))/9.f;float strip=expf(-sx*sx)*ss(CY-HH+70,CY-HH+190,Y)*(1-ss(CY-60,CY+170,Y));g=add(g,mul(v(1,1,1),strip*mix(.045f,.17f,L)));
  float rim=expf(-powf((d+1.7f)/1.3f,2));g=add(g,mul(v(1,.98f,.95f),rim*(.10f+mix(.35f,.75f,L)*powf(cl(-(gx*.55f+gy*.83f)),2)+.35f*L*powf(cl(gx*.6f+gy*.8f),2))));
  g=mul(g,1-(.16f+.30f*L)*expf(-powf((d+9)/5,2)));{V tn=v(.80f,.66f,.50f);float q=L*.55f*expf(-powf((d+13)/9,2))*(.35f+.65f*cl(.4f+gx*.7f+gy*.4f));g=v(g.x*mix(1,tn.x,q),g.y*mix(1,tn.y,q),g.z*mix(1,tn.z,q));}
  return mixv(c,g,cov);}
int main(int c,char**a){sc=atoi(a[1]);w=W/sc;h=H/sc;int n=c-2;float*ts=malloc(4*400);if(atof(a[2])<0){n=(int)(T*30+.5f);for(int i=0;i<n;i++)ts[i]=i/30.f;}else for(int i=0;i<n;i++)ts[i]=atof(a[2+i]);
  B=malloc(w*h*12);unsigned char*o=malloc(w*h*3),*tx[1];tx[0]=malloc(W*H);FILE*f=fopen("ta.raw","rb");if(!f||fread(tx[0],1,W*H,f)<1)return 1;ST=malloc(4<<20);f=fopen("stone.raw","rb");if(!f||fread(ST,4,1<<20,f)<1)return 1;
  DG=malloc(2000*660);f=fopen("dg.raw","rb");if(!f||fread(DG,1,2000*660,f)<1)return 1;int bw=w/4,bh=h/4;float*G=calloc(bw*bh,12),*G2=calloc(bw*bh,12);
  for(int fi=0;fi<n;fi++){float t=ts[fi];TT=t;{L=.16f+.84f*((.60f*ss(.26f,1.26f,t)+.40f*ss(1.06f,2.06f,t))*(1-ss(3.30f,4.75f,t)));
    ST_=22*ss(1.86f,2.05f,t)*(1-ss(2.05f,2.45f,t))-6*sinf(3.1416f*cl((t-2.41f)/.30f));}
   
   #pragma omp parallel for schedule(dynamic,4)
   for(int j=0;j<h;j++)for(int i=0;i<w;i++){V q=v(0,0,0);float YY=(j+.5f)*sc;int n4=fabsf(YY-800)<490&&abs(i*sc-540)<185?4:1;static const float OF[9][2]={{.35f,.15f},{.85f,.35f},{.15f,.65f},{.65f,.85f},{.5f,.5f},{.1f,.28f},{.72f,.08f},{.92f,.68f},{.3f,.92f}};float lo=9,hi=0;
    #define SM(a,b) {V z=scene((i+(a))*sc,(j+(b))*sc);z=v(fminf(z.x,1.4f),fminf(z.y,1.4f),fminf(z.z,1.3f));lo=fminf(lo,z.y);hi=fmaxf(hi,z.y);q=add(q,z);}
    if(n4==1){SM(.5f,.5f)}else{for(int s=0;s<4;s++)SM(OF[s][0],OF[s][1]);if(hi-lo>.05f){for(int s=4;s<9;s++)SM(OF[s][0],OF[s][1]);n4=9;}}q=mul(q,1.f/n4);float*p=B+(j*w+i)*3;p[0]=q.x;p[1]=q.y;p[2]=q.z;}
   #pragma omp parallel for
   for(int j=0;j<bh;j++)for(int i=0;i<bw;i++)for(int k=0;k<3;k++){float s=0;for(int y=0;y<4;y++)for(int x=0;x<4;x++)s+=fmaxf(B[((j*4+y)*w+i*4+x)*3+k]-.80f,0);G[(j*bw+i)*3+k]=s/16;}
   float sg=22.f/sc*.5f;int R=sg*3;for(int ps=0;ps<2;ps++){float*s=ps?G2:G,*d=ps?G:G2;
    #pragma omp parallel for
    for(int j=0;j<bh;j++)for(int i=0;i<bw;i++){float q[3]={0},ww=0;for(int k=-R;k<=R;k++){int x=ps?i:i+k,y=ps?j+k:j;if(x<0||y<0||x>=bw||y>=bh)continue;float g=expf(-k*k/(2*sg*sg));ww+=g;for(int l=0;l<3;l++)q[l]+=g*s[(y*bw+x)*3+l];}for(int l=0;l<3;l++)d[(j*bw+i)*3+l]=q[l]/ww;}}
   #pragma omp parallel for
   for(int j=0;j<h;j++)for(int i=0;i<w;i++){float x=(i+.5f)/4-.5f,y=(j+.5f)/4-.5f;x=fminf(fmaxf(x,0),bw-1.01f);y=fminf(fmaxf(y,0),bh-1.01f);int I=x,J=y;x-=I;y-=J;int ti=j*sc*W+i*sc;float al=tx[0][ti]/255.f;{int X=i*sc-440,Y=j*sc-1470,q=(int)(100*L+.5f);if(X>=0&&X<200&&Y>=0&&Y<60)al=.72f*DG[(q/10*60+Y)*2000+q%10*200+X]/255.f;}float tk=ss(.488f,.492f,L);for(int k=0;k<3;k++){float*g=G+(J*bw+I)*3+k;float b=mix(mix(g[0],g[3],x),mix(g[bw*3],g[bw*3+3],x),y);float z=tm(B[(j*w+i)*3+k]+.34f*b);z=mix(z,mix(.95f,k==0?.17f:k==1?.14f:.12f,tk),al);z+=(hsh(i+k*7+fi*13,j)-.5f)/74*(.6f+.8f*hsh(j+fi*29,i+k));o[(j*w+i)*3+k]=cl(z)*255+.5f;}}
   fwrite(o,1,w*h*3,stdout);}
}
