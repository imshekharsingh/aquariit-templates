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






#define T 7.2f
static const float CX=540,CY=800,FL=2020,D0=15;
static float TT,P,TH,ON,SC_,DS,FOGK,DA;static unsigned char*C0,*C1,*CBL,*CB,*DK,*IC;static float LUT[256];
static V px3(unsigned char*S,int w,int h,float x,float y){x=fminf(fmaxf(x-.5f,0),w-1.01f);y=fminf(fmaxf(y-.5f,0),h-1.01f);int i=x,j=y;x-=i;y-=j;unsigned char*a=S+(j*w+i)*3,*b=a+w*3;float r[3];for(int k=0;k<3;k++)r[k]=mix(mix(LUT[a[k]],LUT[a[k+3]],x),mix(LUT[b[k]],LUT[b[k+3]],x),y);return v(r[0],r[1],r[2]);}
static float px1(unsigned char*S,int w,int h,float x,float y){x=fminf(fmaxf(x-.5f,0),w-1.01f);y=fminf(fmaxf(y-.5f,0),h-1.01f);int i=x,j=y;x-=i;y-=j;unsigned char*a=S+j*w+i,*b=a+w;return mix(mix(a[0],a[1],x),mix(b[0],b[1],x),y)/255.f;}
// ---- below us: a real city, then a real sea of clouds, both seen from a plane
static V view(float X,float Y){ // the city shrinks towards a point low on the left, and turns a little, as we climb
  float cxr=mix(1215,1130,P),cyr=mix(1640,1290,P),rt=.16f*P,cr=cosf(rt),sr=sinf(rt),qx=(X-540)/SC_,qy=(Y-960)/SC_;float x=cxr+qx*cr-qy*sr,y=cyr+qx*sr+qy*cr;
  float ed=ss(-60,260,y)*ss(-40,160,x)*ss(2440,2240,x)*ss(2700,2560,y);
  float lv=cl((1.2f-SC_)/.65f),bl=1-ss(.18f,.60f,P);V sh=mixv(px3(C0,2400,2652,x,y),px3(C1,1200,1326,x*.5f,y*.5f),lv);sh=v(fmaxf(sh.x-.030f,0),fmaxf(sh.y-.018f,0),fmaxf(sh.z-.012f,0));V c=mixv(sh,px3(CBL,1200,1326,x*.5f,y*.5f),bl);
  float dx=(X-540)/560,dy=(Y-820)/640,sp=expf(-(dx*dx+dy*dy)*.9f);float gn=mix(.07f+.76f*sp,1.05f,ss(.1f,.6f,P))*(1-.90f*ss(1235,1400,Y)*(1-.35f*P)+.04f*ss(1600,1900,Y));c=mul(c,gn*ed);V sharp=mul(sh,ed);
  V g=px3(CB,300,331,x/8,y/8);c=add(c,mul(g,.02f*ed));c=add(c,v(.007f,.010f,.020f));
  if(FOGK>0||DA>0){
    float u=810+(X-540)/DS,w=1180+(Y-1050)/DS;float L=px1(DK,1620,2160,u,w);
    // near wisps, soft and large, while we go through the layer
    if(FOGK>0){float n=px1(DK,1620,2160,810+(X-540)*.30f/(DS*.5f)+90*P,1100+(Y-960)*.30f/(DS*.5f)-160*P);float k=cl(FOGK*(.45f+1.1f*n));V f=mixv(v(.045f,.062f,.112f),v(.155f,.210f,.335f),n);f=add(f,mul(g,.10f*(1-P)));c=mixv(c,f,k);}
    if(DA>0){float l=L;V d=mixv(v(.006f,.012f,.036f),v(.075f,.125f,.260f),ss(.05f,.80f,l));d=add(d,mul(v(.30f,.38f,.52f),powf(l,3.2f)*.62f));
      float th=0;static const float PT[3][3]={{965,765,1.0f},{95,1335,1.05f},{150,430,.75f}};for(int i=0;i<2;i++){float a=(X-PT[i][0])/(95*PT[i][2]),b=(Y-PT[i][1])/(40*PT[i][2]);th+=expf(-a*a-b*b);}th=cl(th)*(1-ss(.18f,.62f,l));
      d=add(d,mul(sharp,th*2.0f));d=add(d,mul(v(.60f,.33f,.12f),th*.16f));float vg=.50f+.50f*ss(1420,420,Y);d=mul(d,vg);c=mixv(c,d,DA);}}
  return c;}
static float ext(float d,float z0,float z1,float z,float r){float h=.5f*(z1-z0),e=fabsf(z-.5f*(z0+z1))-h+r;d+=r;return sqrtf(fmaxf(d,0)*fmaxf(d,0)+fmaxf(e,0)*fmaxf(e,0))+fminf(fmaxf(d,e),0)-r;}
enum{PLATE,FIN,NUT,LEVER,RING};
static float SN,CS;
static float sdf(V p,int*m){float b=1e9f,d;int k=0;
  #define U(e,i) d=e;if(d<b){b=d;k=i;}
  float pl=ext(bar(p.x,p.y,2.05f,3.15f,.62f),-.55f,0,p.z,.11f);
  float dish=sqrtf(p.x*p.x+p.y*p.y+(p.z-2.05f)*(p.z-2.05f))-2.28f;pl=fmaxf(pl,-dish);U(pl,PLATE)
  {float fx=fabsf(p.x)-1.52f;float s=bar(p.y,p.z-.10f,2.05f,1.02f,.80f);U(ext(s,-.13f,.13f,fx,.10f),FIN)}
  float r=sqrtf(p.x*p.x+p.y*p.y);
  U(sqrtf((r-1.0f)*(r-1.0f)+(p.z+.02f)*(p.z+.02f))-.055f,RING)
  // a hexagonal nut, then a domed sleeve
  {float ax=fabsf(p.x),ay=fabsf(p.y);float hx=fmaxf(ax*.8660f+ay*.5f,ay)-.70f;U(ext(hx,-.4f,.22f,p.z,.07f),NUT)}
  {float dm=ext(r-.50f,-.2f,.50f,p.z,.16f);U(dm,NUT)}
  // the lever: thin at the neck, full at the tip
  {V q=v(p.x,p.y,p.z-.30f);float h=q.y*SN+q.z*CS;float L=2.45f,t=cl(h/L);V o=v(q.x,q.y-t*L*SN,q.z-t*L*CS);float R=.23f+.21f*t*t*(1.6f-.6f*t);U((sqrtf(dot(o,o))-R)*.93f,LEVER)}
  if(m)*m=k;return b;}
static V nrm(V p){float e=.003f;V a=v(1,-1,-1),b=v(-1,-1,1),c=v(-1,1,-1),d=v(1,1,1);
  return norm(add(add(mul(a,sdf(add(p,mul(a,e)),0)),mul(b,sdf(add(p,mul(b,e)),0))),add(mul(c,sdf(add(p,mul(c,e)),0)),mul(d,sdf(add(p,mul(d,e)),0)))));}
static V LD;static float shadow(V p,float k){float r=1,t=.03f;for(int i=0;i<40&&t<9;i++){V q=add(p,mul(LD,t));if(q.z>2.9f)break;float d=sdf(q,0);r=fminf(r,.5f+.5f*d*k/t);if(r<0)return 0;t+=fmaxf(d*.9f,.03f);}r=cl(r);return r*r*(3-2*r);}
static float ao(V p,V n){float o=0,s=1;for(int i=1;i<=4;i++){float h=.09f*i*i*.6f;o+=(h-sdf(add(p,mul(n,h)),0))*s;s*=.6f;}return cl(1-1.0f*o);}
static V env(V d){ // a long cool window above; the city's warm light, then the blue of the clouds, comes from below and behind
  V c=mul(mixv(v(.040f,.036f,.036f),v(.055f,.075f,.120f),P),.5f+.5f*ss(-1,1,d.y));
  float a=ss(.20f,.30f,d.y)*(1-ss(.62f,.74f,d.y))*ss(-.75f,-.62f,d.x)*(1-ss(.34f,.46f,d.x));c=add(c,mul(v(1.9f,2.05f,2.35f),a));
  float b=ss(.70f,.76f,d.x)*(1-ss(.90f,.95f,d.x))*ss(-.7f,-.5f,d.y)*(1-ss(.3f,.5f,d.y));c=add(c,mul(v(.75f,.85f,1.05f),b));
  float w=ss(.35f,-.35f,d.z)*ss(.10f,-.25f,d.y)+.35f*ss(.2f,-.5f,d.z);float sp=.35f+.65f*ss(.35f,.75f,vn(d.x*9+20,d.y*9+20));c=add(c,mul(mixv(v(1.55f*sp,.82f*sp,.30f*sp),v(.16f,.25f,.46f),P),w*.9f));return c;}
static V scene(float X,float Y){V ro=v(0,0,D0),rd=norm(v((X-CX)/FL,-(Y-CY)/FL,-1));float t=(D0-2.7f)/-rd.z;int m=0,hit=0;V p;
  if(fabsf(X-CX)<430&&fabsf(Y-CY)<600)for(int i=0;i<90;i++){p=add(ro,mul(rd,t));if(p.z<-.6f)break;float d=sdf(p,&m);if(d<.002f){hit=1;break;}t+=d*.93f;}
  if(!hit){V c=view(X,Y);float d=bar(X-CX,Y-CY-34,276,424,84);return mul(c,1-.62f*ss(170,-40,d));}
  V n=nrm(p),rf=add(rd,mul(n,-2*dot(rd,n)));float o=ao(p,n),nl=cl(dot(n,LD)),sh=nl>0?shadow(add(p,mul(n,.02f)),8):0,fr=powf(1-cl(-dot(rd,n)),5);
  V a,f0;float dif=1;V BL=v(.16f,.50f,1.30f);
  switch(m){case PLATE:a=v(.030f,.032f,.038f);f0=v(.055f,.058f,.066f);break;case FIN:a=v(.10f,.105f,.115f);f0=v(.34f,.35f,.37f);dif=.8f;break;case NUT:a=v(.06f,.06f,.065f);f0=v(.42f,.43f,.45f);dif=.6f;break;
   case LEVER:a=v(.10f,.10f,.105f);f0=v(.82f,.84f,.87f);dif=.35f;break;default:a=v(.02f,.025f,.035f);f0=v(.06f,.06f,.07f);}
  V L=mul(v(1.05f,1.10f,1.22f),1.25f*nl*sh);L=add(L,mul(mixv(v(.17f,.15f,.145f),v(.15f,.18f,.25f),P),o*(.7f+.3f*n.y)));
  // the ring's own light on what is round it
  if(ON>0&&m!=RING){float r=sqrtf(p.x*p.x+p.y*p.y)+1e-4f;float k=1.0f/r;V q=v(p.x*k-p.x,p.y*k-p.y,.06f-p.z);float d2=dot(q,q)+.02f;float c_=.35f+.65f*cl(dot(q,n)/sqrtf(d2));L=add(L,mul(BL,ON*(m==PLATE?1.9f:.8f)*c_*(.30f/(d2+.16f))));}
  V c=mul(v(a.x*L.x,a.y*L.y,a.z*L.z),dif);V F=v(f0.x+(1-f0.x)*fr*.7f,f0.y+(1-f0.y)*fr*.7f,f0.z+(1-f0.z)*fr*.7f),e=env(rf);float oc=.25f+.75f*o;c=add(c,mul(v(e.x*F.x,e.y*F.y,e.z*F.z),oc));
  if(m==RING)c=add(c,mul(mixv(v(.25f,.75f,1.9f),v(1.2f,1.7f,2.2f),cl(n.z)),ON));
  if(0){float u=(p.x+.42f)/.84f*256,w=(2.86f-p.y)/.84f*256;if(u>1&&u<254&&w>1&&w<254){float k=px1(IC,256,256,u,w);c=mixv(c,mixv(v(.24f,.25f,.28f),v(.55f,1.02f,1.75f),ON),k*.92f);}}
  return c;}
int main(int c,char**a){sc=atoi(a[1]);w=W/sc;h=H/sc;int n=c-2;float*ts=malloc(4*400);if(atof(a[2])<0){n=(int)(T*30+.5f);for(int i=0;i<n;i++)ts[i]=i/30.f;}else for(int i=0;i<n;i++)ts[i]=atof(a[2+i]);
  B=malloc(w*h*12);unsigned char*o=malloc(w*h*3),*tx[1];tx[0]=malloc(W*H);FILE*f=fopen("ta.raw","rb");if(!f||fread(tx[0],1,W*H,f)<1)return 1;
  #define RD(p,n,z) p=malloc(z);f=fopen(n,"rb");if(!f||fread(p,1,z,f)<(z))return 1;
  RD(C0,"c0.raw",2400*2652*3)RD(C1,"c1.raw",1200*1326*3)RD(CBL,"cs.raw",1200*1326*3)RD(CB,"cb.raw",300*331*3)RD(DK,"d.raw",1620*2160)RD(IC,"ic.raw",256*256)for(int i=0;i<256;i++)LUT[i]=powf(i/255.f,2.2f);
  int bw=w/4,bh=h/4;float*G=calloc(bw*bh,12),*G2=calloc(bw*bh,12);
  for(int fi=0;fi<n;fi++){float t=ts[fi];TT=t;{float z=cl((t-.24f)/.24f),y=cl((t-4.55f)/.26f);z=z<.5f?4*z*z*z:1-powf(-2*z+2,3)/2;y=y<.5f?4*y*y*y:1-powf(-2*y+2,3)/2;float a=mix(-1,1,z-y);a+=.05f*sinf(3.1416f*2*cl((t-.48f)/.20f))*(1-cl((t-.48f)/.20f));a+=-.05f*sinf(3.1416f*2*cl((t-4.81f)/.20f))*(1-cl((t-4.81f)/.20f));TH=a*.86f;SN=sinf(TH);CS=cosf(TH);
    ON=ss(.40f,.50f,t)*(1-ss(4.66f,4.80f,t));float u=cl((t-.42f)/2.35f),d=cl((t-4.72f)/2.35f);u=u*u*u*(u*(u*6-15)+10);d=d*d*d*(d*(d*6-15)+10);P=u-d;
    SC_=1.75f*powf(.50f/1.75f,P);DS=2.3f*powf(1.0f/2.3f,ss(.30f,1.f,P));DA=ss(.62f,.90f,P);FOGK=.97f*ss(.36f,.68f,P)*(1-ss(.70f,.97f,P));}
   LD=norm(v(-.38f,.72f,.72f));
   #pragma omp parallel for schedule(dynamic,4)
   for(int j=0;j<h;j++)for(int i=0;i<w;i++){V q=v(0,0,0);float YY=(j+.5f)*sc;int n4=fabsf(YY-800)<600&&abs(i*sc-540)<430?4:1;static const float OF[9][2]={{.35f,.15f},{.85f,.35f},{.15f,.65f},{.65f,.85f},{.5f,.5f},{.1f,.28f},{.72f,.08f},{.92f,.68f},{.3f,.92f}};float lo=9,hi=0;
    #define SM(a,b) {V z=scene((i+(a))*sc,(j+(b))*sc);z=v(fminf(z.x,1.3f),fminf(z.y,1.3f),fminf(z.z,1.3f));lo=fminf(lo,z.y);hi=fmaxf(hi,z.y);q=add(q,z);}
    if(n4==1){SM(.5f,.5f)}else{for(int s=0;s<4;s++)SM(OF[s][0],OF[s][1]);if(hi-lo>.10f){for(int s=4;s<9;s++)SM(OF[s][0],OF[s][1]);n4=9;}}q=mul(q,1.f/n4);float*p=B+(j*w+i)*3;p[0]=q.x;p[1]=q.y;p[2]=q.z;}
   #pragma omp parallel for
   for(int j=0;j<bh;j++)for(int i=0;i<bw;i++)for(int k=0;k<3;k++){float s=0;for(int y=0;y<4;y++)for(int x=0;x<4;x++)s+=fmaxf(B[((j*4+y)*w+i*4+x)*3+k]-.80f,0);G[(j*bw+i)*3+k]=s/16;}
   float sg=22.f/sc*.5f;int R=sg*3;for(int ps=0;ps<2;ps++){float*s=ps?G2:G,*d=ps?G:G2;
    #pragma omp parallel for
    for(int j=0;j<bh;j++)for(int i=0;i<bw;i++){float q[3]={0},ww=0;for(int k=-R;k<=R;k++){int x=ps?i:i+k,y=ps?j+k:j;if(x<0||y<0||x>=bw||y>=bh)continue;float g=expf(-k*k/(2*sg*sg));ww+=g;for(int l=0;l<3;l++)q[l]+=g*s[(y*bw+x)*3+l];}for(int l=0;l<3;l++)d[(j*bw+i)*3+l]=q[l]/ww;}}
   #pragma omp parallel for
   for(int j=0;j<h;j++)for(int i=0;i<w;i++){float x=(i+.5f)/4-.5f,y=(j+.5f)/4-.5f;x=fminf(fmaxf(x,0),bw-1.01f);y=fminf(fmaxf(y,0),bh-1.01f);int I=x,J=y;x-=I;y-=J;int ti=j*sc*W+i*sc;float al=tx[0][ti]/255.f;for(int k=0;k<3;k++){float*g=G+(J*bw+I)*3+k;float b=mix(mix(g[0],g[3],x),mix(g[bw*3],g[bw*3+3],x),y);float z=tm(B[(j*w+i)*3+k]+(.40f+.35f*ON)*b);z=mix(z,k==0?.965f:k==1?.95f:.93f,al);z+=(hsh(i+k*7+fi*13,j)-.5f)/74*(.6f+.8f*hsh(j+fi*29,i+k));o[(j*w+i)*3+k]=cl(z)*255+.5f;}}
   fwrite(o,1,w*h*3,stdout);}
}
