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
static const float CX=540,CY=800,FL=1500,D0=15;
static float TT,WL,DZ,ANG,EX[8],EN[8],AS,AC,SA,CA;static float*ST;
#define NL 64
static float LX[NL],LY[NL],LI[NL];
static float rb2(float x,float y,float b,float r){float a=fabsf(x)-b+r,c=fabsf(y)-b+r;return sqrtf(fmaxf(a,0)*fmaxf(a,0)+fmaxf(c,0)*fmaxf(c,0))+fminf(fmaxf(a,c),0)-r;}
static float ext(float d,float z0,float z1,float z,float r){float h=.5f*(z1-z0),e=fabsf(z-.5f*(z0+z1))-h+r;d+=r;return sqrtf(fmaxf(d,0)*fmaxf(d,0)+fmaxf(e,0)*fmaxf(e,0))+fminf(fmaxf(d,e),0)-r;}
static float bx(float x,float y,float z,float a,float b,float c,float r){x=fabsf(x)-a+r;y=fabsf(y)-b+r;z=fabsf(z)-c+r;return sqrtf(fmaxf(x,0)*fmaxf(x,0)+fmaxf(y,0)*fmaxf(y,0)+fmaxf(z,0)*fmaxf(z,0))+fminf(fmaxf(x,fmaxf(y,z)),0)-r;}
// clockwise from the top: which of the eight bolts owns this direction
static inline int sec(float x,float y){return fabsf(y)>fabsf(x)?(y>0?(x<0?0:1):(x>0?4:5)):(x>0?(y>0?2:3):(y<0?6:7));}
enum{WALL,FRAME,DOOR,BOLT,GUIDE,ROSE,TURN,KEEP,DISC};
static float sdf(V p,int*m){float b=1e9f,d;int k=0;float ax=fabsf(p.x),ay=fabsf(p.y);
  #define U(e,i) d=e;if(d<b){b=d;k=i;}
  float R=rb2(p.x,p.y,4.16f,1.46f);
  U(fmaxf(p.z,-R),WALL)
  float pz=p.z-DZ;float u=ay>ax?ax:ay,w=ay>ax?ay:ax;float e=EX[sec(p.x,p.y)];u=fabsf(u)-1.50f;
  // the frame: one thick ring with eight round holes in its inner side
  {float q=ext(-R,-3,.80f,p.z,.13f);float fr=fmaxf(ext(rb2(p.x,p.y,4.86f,2.16f),-1,.80f,p.z,.16f),q);float hz=p.z-.37f;float ho=fmaxf(sqrtf(u*u+hz*hz)-.285f,w-4.50f);{float h=cl(.5f-.5f*(fr+ho)/.045f);fr=mix(fr,-ho,h)+.045f*h*(1-h);}U(fr,FRAME)}
  // the door: a slab with eight milled grooves
  {float D=ext(rb2(p.x,p.y,3.90f,1.22f),-1.2f,.30f,pz,.13f);float gz=pz-.34f;float g=sqrtf(u*u+gz*gz)-.285f;float gg=2.22f-w;g+=.040f*ss(3.45f,3.68f,w);g=gg>0?sqrtf(u*u+gz*gz+gg*gg)-.285f:g;float h=cl(.5f-.5f*(D+g)/.05f);D=mix(D,-g,h)+.05f*h*(1-h);U(D*.95f,DOOR)}
  {float bz=pz-.34f,r=sqrtf(u*u+bz*bz),mid=3.07f+e,hl=.80f;float cx=r-.235f+.09f,cy=fabsf(w-mid)-hl+.09f;U(sqrtf(fmaxf(cx,0)*fmaxf(cx,0)+fmaxf(cy,0)*fmaxf(cy,0))+fminf(fmaxf(cx,cy),0)-.09f,BOLT)}
  float rr=sqrtf(p.x*p.x+p.y*p.y);U(ext(rr-1.30f,.2f,.52f,pz,.14f),ROSE)
  {float x=p.x*CA+p.y*SA,y=-p.x*SA+p.y*CA;float g=bx(x,y,pz-1.00f,.40f,1.72f,.46f,.38f);U(g,TURN)}
  if(m)*m=k;return b;}
static V nrm(V p){float e=.004f;V a=v(1,-1,-1),b=v(-1,-1,1),c=v(-1,1,-1),d=v(1,1,1);
  return norm(add(add(mul(a,sdf(add(p,mul(a,e)),0)),mul(b,sdf(add(p,mul(b,e)),0))),add(mul(c,sdf(add(p,mul(c,e)),0)),mul(d,sdf(add(p,mul(d,e)),0)))));}
static V LD;static float shadow(V p,float k){float r=1,t=.04f;for(int i=0;i<40&&t<9;i++){V q=add(p,mul(LD,t));if(q.z>1.6f)break;float d=sdf(q,0);r=fminf(r,.5f+.5f*d*k/t);if(r<0)return 0;t+=fmaxf(d*.9f,.04f);}r=cl(r);return r*r*(3-2*r);}
static float ao(V p,V n){float o=0,s=1;for(int i=1;i<=4;i++){float h=.09f*i*i*.6f;o+=(h-sdf(add(p,mul(n,h)),0))*s;s*=.6f;}return cl(1-1.05f*o);}
static const V COLD={.42f,.72f,1.18f};
// the seam as 64 small lights, each with its own strength
static V seam(V p,V n,V rf,float gl,float*sp){float s=0,q=0;for(int i=0;i<NL;i++){float x=LX[i]-p.x,y=LY[i]-p.y,z=1.05f-p.z,r2=x*x+y*y+z*z+.05f,ir=1/sqrtf(r2);float c=(x*n.x+y*n.y+z*n.z)*ir;c=c>0?c:0;s+=LI[i]*c*ir*ir;}{float X_=p.x,Y_=p.y,Z=p.z,l=sqrtf(rf.x*rf.x+rf.y*rf.y);if(l>.05f){float k=0,dx=rf.x/l,dy=rf.y/l;for(int i=0;i<7;i++){float d=-rb2(X_,Y_,4.05f,1.35f);if(d<.02f)break;X_+=dx*d;Y_+=dy*d;k+=d;}Z+=rf.z/l*k;float b=0,bw=1e-9f;for(int i=0;i<NL;i++){float x=LX[i]-X_,y=LY[i]-Y_,g=expf(-1.2f*(x*x+y*y));b+=g*LI[i];bw+=g;}b/=bw;
    q=b*ss(-.9f,-.2f,Z)*(1-ss(.45f,1.25f,Z))*(.10f+.90f*ss(-.1f,.75f,dx*.62f+dy*.78f));}}*sp=q*2.4f;return mul(COLD,s*.185f);}
static V env(V d){ // a dark room with one long warm lamp above and to the left
  V c=mul(v(.16f,.125f,.10f),(.30f+.55f*ss(-1,1,d.y))*(.25f+.75f*WL));
  float a=ss(.16f,.34f,d.y)*(1-ss(.62f,.80f,d.y))*ss(-.85f,-.62f,d.x)*(1-ss(.26f,.46f,d.x));c=add(c,mul(v(2.9f,2.12f,1.42f),a*WL));
  float b=ss(.55f,.66f,d.x)*(1-ss(.72f,.82f,d.x))*ss(-.7f,-.3f,d.y)*(1-ss(.3f,.7f,d.y));c=add(c,mul(v(.75f,.62f,.52f),b*WL));return c;}
static V scene(float X,float Y){V ro=v(0,0,D0),rd=norm(v((X-CX)/FL,-(Y-CY)/FL,-1));float t=D0-1.7f;t/=-rd.z;int m=0;V p;for(int i=0;i<80;i++){p=add(ro,mul(rd,t));if(p.z<-.55f)break;float d=sdf(p,&m);if(d<.0025f)break;t+=d*.93f;}
  if(p.z<-.45f&&m!=WALL){}
  float R=rb2(p.x,p.y,4.16f,1.46f),D=rb2(p.x,p.y,3.90f,1.22f);
  int own=0;float bd=1e9f,li=0,ws=0;for(int i=0;i<NL;i++){float x=LX[i]-p.x,y=LY[i]-p.y,g=x*x+y*y;float w_=expf(-g*3.f);li+=LI[i]*w_;ws+=w_;if(g<bd){bd=g;own=i;}}li=ws>1e-6f?li/ws:LI[own];
  if(p.z<-.05f&&R<.0f&&D>-.02f){float dp=cl(-p.z/.5f);return add(mul(v(.0030f,.0026f,.0024f),1),mul(v(1.6f,2.35f,3.1f),li*(.35f+.65f*dp)));}
  V n=nrm(p);V rf=add(rd,mul(n,-2*dot(rd,n)));float o=ao(p,n),nl=cl(dot(n,LD));float sh=nl>0?shadow(add(p,mul(n,.02f)),7):0;float fr=powf(1-cl(-dot(rd,n)),5),sp;
  V a,f0=v(.04f,.04f,.04f);float rough=0,dif=1;
  switch(m){
   case WALL:{float A=p.x*88+610,B_=-p.y*88+4330;int i=floorf(A),j=floorf(B_);float fx=A-i,fy=B_-j;
     #define S_(i,j) ST[((j)&1023)*1024+((i)&1023)]
     float s=mix(mix(S_(i,j),S_(i+1,j),fx),mix(S_(i,j+1),S_(i+1,j+1),fx),fy);a=mul(v(.098f,.107f,.126f),1+(s-1)*1.1f);rough=1;break;}
   case FRAME:a=v(.026f,.030f,.037f);f0=v(.085f,.094f,.112f);break;
   case DOOR:a=v(.011f,.044f,.128f);f0=v(.05f,.05f,.055f);break;
   case DISC:a=v(.009f,.036f,.105f);f0=v(.05f,.05f,.055f);break;
   case ROSE:a=v(.05f,.046f,.044f);f0=v(.30f,.27f,.25f);break;
   case GUIDE:case KEEP:a=v(.045f,.042f,.040f);f0=v(.26f,.235f,.215f);break;
   default:a=v(.26f,.135f,.035f);f0=v(.96f,.66f,.29f);dif=.55f;}
  V sl=seam(p,n,rf,1,&sp);
  float vq=(p.x+1.6f)*(p.x+1.6f)*.9f+(p.y-3.6f)*(p.y-3.6f)*.62f;float vg=m==WALL?.16f+1.95f*expf(-vq/26):1.f-.35f*ss(2,9,sqrtf(vq));
  V L=mul(v(1.42f,1.06f,.76f),WL*(1.05f*nl*sh)*vg);L=add(L,mul(v(.20f,.165f,.145f),o*(.35f+.65f*WL)*vg*(.7f+.3f*n.y)));L=add(L,mul(sl,(m==TURN||m==BOLT?.10f:1.f)*(.35f+.65f*o)));
  V c=mul(v(a.x*L.x,a.y*L.y,a.z*L.z),dif);
  if(rough)c=add(c,mul(v(sl.x*.14f,sl.y*.17f,sl.z*.20f),o));
  if(!rough){V e=env(rf);V F=v(f0.x+(1-f0.x)*fr,f0.y+(1-f0.y)*fr,f0.z+(1-f0.z)*fr);float oc=.25f+.75f*o;
    if(m==ROSE){/* turned metal */float an=atan2f(p.y,p.x);oc*=.75f+.25f*cosf(2*an-1.9f);}
    c=add(c,mul(v(.62f,.84f,1.10f),sp*(m==TURN||m==BOLT?.62f:.16f+.5f*fr)*(.3f+.7f*o)));c=add(c,mul(v(e.x*F.x,e.y*F.y,e.z*F.z),oc*(m==FRAME||m==DOOR||m==DISC?.75f:1)));}
  if(m==FRAME){float ax=fabsf(p.x),ay=fabsf(p.y),u=ay>ax?ax:ay,w=ay>ax?ay:ax;u=fabsf(u)-1.50f;c=mul(c,mix(.10f,1,ss(.27f,.31f,sqrtf(u*u+(p.z-.37f)*(p.z-.37f))+(w>4.75f?1:0))));}
  return c;}
int main(int c,char**a){sc=atoi(a[1]);w=W/sc;h=H/sc;int n=c-2;float*ts=malloc(4*400);if(atof(a[2])<0){n=(int)(T*30+.5f);for(int i=0;i<n;i++)ts[i]=i/30.f;}else for(int i=0;i<n;i++)ts[i]=atof(a[2+i]);
  B=malloc(w*h*12);unsigned char*o=malloc(w*h*3),*tx[1];tx[0]=malloc(W*H);FILE*f=fopen("ta.raw","rb");if(!f||fread(tx[0],1,W*H,f)<1)return 1;ST=malloc(4<<20);f=fopen("stone.raw","rb");if(!f||fread(ST,4,1<<20,f)<1)return 1;
  int bw=w/4,bh=h/4;float*G=calloc(bw*bh,12),*G2=calloc(bw*bh,12);
  for(int fi=0;fi<n;fi++){float t=ts[fi];TT=t;
   {static const float A8[8]={.50f,.605f,.705f,.80f,.885f,.965f,1.035f,1.10f};float q=ss(.22f,.58f,t)*(1-ss(4.55f,4.95f,t));ANG=q*1.5708f+.05f*sinf(3.1416f*cl((t-.56f)/.20f))*(t<1);SA=sinf(-ANG);CA=cosf(-ANG);
    for(int i=0;i<8;i++){float a=A8[i],b=4.80f,z=t-a-.075f;EX[i]=(.57f*powf(cl((t-a)/.075f),1.8f)-(z>0?.045f*sinf(3.1416f*cl(z/.07f)):0))*(1-ss(b,b+.22f,t));EN[i]=1-ss(a+.03f,a+.10f,t)+ss(b+.10f,b+.85f,t);}
    DZ=.12f*(1-powf(cl((t-1.24f)/.10f),1.8f)+ss(4.92f,5.40f,t));WL=mix(.085f,1.f,ss(1.82f,2.55f,t)*(1-ss(4.95f,6.0f,t)));
    float per=0,hs=4.035f-1.34f,ar=1.5708f*1.34f,tot=8*hs+4*ar;for(int i=0;i<NL;i++){float s=(i+.5f)/NL*tot,x=-hs,y=4.035f;/* walk the seam clockwise from the top left */
      for(int g=0;g<4;g++){float px,py;if(s<2*hs){px=-hs+s;py=4.035f;}else if(s<2*hs+ar){float th=(s-2*hs)/1.34f;px=hs+1.34f*sinf(th);py=hs+1.34f*cosf(th);}else{s-=2*hs+ar;continue;}
        x=g==0?px:g==1?py:g==2?-px:-py;y=g==0?py:g==1?-px:g==2?-py:px;break;}
      LX[i]=x;LY[i]=y;float an=atan2f(x,y)/6.28318f*8;/* 0 at the top, clockwise */float f=an+.5f;if(f<0)f+=8;float c0=0,wt=0;for(int b=0;b<8;b++){float d=fabsf(f-b-.0f);d=fminf(d,8-d);float w_=expf(-d*d*2.2f);c0+=EN[b]*w_;wt+=w_;}LI[i]=c0/wt*(.93f+.07f*sinf(i*.6f+t*6.2832f/T*2));}}
   LD=norm(v(-.42f,.80f,.62f));
   #pragma omp parallel for schedule(dynamic,4)
   for(int j=0;j<h;j++)for(int i=0;i<w;i++){V q=v(0,0,0);float YY=(j+.5f)*sc;int n4=YY<1330&&YY>270?4:1;static const float OF[9][2]={{.35f,.15f},{.85f,.35f},{.15f,.65f},{.65f,.85f},{.5f,.5f},{.1f,.28f},{.72f,.08f},{.92f,.68f},{.3f,.92f}};float lo=9,hi=0;
    #define SM(a,b) {V z=scene((i+(a))*sc,(j+(b))*sc);z=v(fminf(z.x,1.3f),fminf(z.y,1.3f),fminf(z.z,1.3f));lo=fminf(lo,z.y);hi=fmaxf(hi,z.y);q=add(q,z);}
    if(n4==1){SM(.5f,.5f)}else{for(int s=0;s<4;s++)SM(OF[s][0],OF[s][1]);if(hi-lo>.10f){for(int s=4;s<9;s++)SM(OF[s][0],OF[s][1]);n4=9;}}q=mul(q,1.f/n4);float*p=B+(j*w+i)*3;p[0]=q.x;p[1]=q.y;p[2]=q.z;}
   #pragma omp parallel for
   for(int j=0;j<bh;j++)for(int i=0;i<bw;i++)for(int k=0;k<3;k++){float s=0;for(int y=0;y<4;y++)for(int x=0;x<4;x++)s+=fmaxf(B[((j*4+y)*w+i*4+x)*3+k]-.80f,0);G[(j*bw+i)*3+k]=s/16;}
   float sg=22.f/sc*.5f;int R=sg*3;for(int ps=0;ps<2;ps++){float*s=ps?G2:G,*d=ps?G:G2;
    #pragma omp parallel for
    for(int j=0;j<bh;j++)for(int i=0;i<bw;i++){float q[3]={0},ww=0;for(int k=-R;k<=R;k++){int x=ps?i:i+k,y=ps?j+k:j;if(x<0||y<0||x>=bw||y>=bh)continue;float g=expf(-k*k/(2*sg*sg));ww+=g;for(int l=0;l<3;l++)q[l]+=g*s[(y*bw+x)*3+l];}for(int l=0;l<3;l++)d[(j*bw+i)*3+l]=q[l]/ww;}}
   #pragma omp parallel for
   for(int j=0;j<h;j++)for(int i=0;i<w;i++){float x=(i+.5f)/4-.5f,y=(j+.5f)/4-.5f;x=fminf(fmaxf(x,0),bw-1.01f);y=fminf(fmaxf(y,0),bh-1.01f);int I=x,J=y;x-=I;y-=J;int ti=j*sc*W+i*sc;float al=tx[0][ti]/255.f;for(int k=0;k<3;k++){float*g=G+(J*bw+I)*3+k;float b=mix(mix(g[0],g[3],x),mix(g[bw*3],g[bw*3+3],x),y);float z=tm(B[(j*w+i)*3+k]+(.20f+.80f*(1-ss(.1f,.8f,WL)))*b);z=mix(z,k==0?.965f:k==1?.95f:.93f,al);z+=(hsh(i+k*7+fi*13,j)-.5f)/74*(.6f+.8f*hsh(j+fi*29,i+k));o[(j*w+i)*3+k]=cl(z)*255+.5f;}}
   fwrite(o,1,w*h*3,stdout);}
}
