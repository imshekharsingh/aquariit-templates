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




#define T 7.4f
#define PH 1317
#define PY 209
static V PAL,HOT;static unsigned char*DG;static float*PL,*ST;static float S,PR,TT,GL,TM;static float SX,SY,MIST;
// ---- the view: sky and sun are drawn, the mountains are a real photo relit by the same sun
static V skyc(float h,float s){V d=mixv(mixv(v(.27f,.42f,.66f),v(.86f,.66f,.58f),ss(.05f,.74f,h)),v(1.05f,.70f,.42f),ss(.52f,.96f,h));V n=mixv(mixv(v(.012f,.021f,.056f),v(.052f,.068f,.140f),ss(.05f,.72f,h)),v(.155f,.125f,.185f),ss(.50f,1.f,h));return mixv(n,d,s);}
static V view(float X,float Y){int ix=(int)fminf(fmaxf(X,0),W-1),iy=(int)Y-PY;float al=0,l=.5f,cd=0;if(iy>=0){if(iy>=PH)iy=PH-1;float*q=PL+(iy*W+ix)*3;al=q[0];l=q[1];cd=q[2]*ss(0,60,iy);}
  float dx=X-SX,dy=Y-SY,r=sqrtf(dx*dx+dy*dy);V c;
  {c=skyc(cl(Y/760),S);c=add(c,mul(v(1.f,.62f,.30f),.62f*expf(-r/110)*mix(.12f,1,S)+.36f*expf(-r/380)*mix(.16f,1,S)));
   if(cd!=0)c=add(c,mul(mixv(v(.55f,.46f,.70f),v(2.6f,1.7f,1.15f),S),cd*1.6f*(.6f+.9f*expf(-r/300))));
   if(S<.6f&&Y<640){int i=floorf(X/25),j=floorf(Y/25);if(hsh(i+7,j*3+1)>.88f){float px=(i+.2f+.6f*hsh(i,j+90))*25,py=(j+.2f+.6f*hsh(i+50,j))*25,b=hsh(i*3,j+4);float q=(X-px)*(X-px)+(Y-py)*(Y-py);c=add(c,mul(v(.80f,.88f,1.f),(.22f+1.0f*b*b*b)*expf(-q/(.9f+1.7f*b*b))*(1-ss(.05f,.5f,S))*(1-ss(300,640,Y))));}}
   c=mixv(c,v(2.3f,1.95f,1.55f),1-ss(84.5f,87.5f,r));}
  if(al>0){float hz=cl((l-.40f)/.24f),y=cl((Y-520)/650);hz=powf(hz,1.15f);
    V nr=mixv(v(.0065f,.0100f,.0230f),v(.085f,.082f,.100f),S),fr=mixv(v(.120f,.115f,.185f),v(1.02f,.70f,.52f),S);V m=mixv(nr,fr,hz);m=mul(m,.93f+.07f*y);
    // haze in front of the sun lights up, and light spills over the ridge
    m=add(m,mul(v(1.f,.56f,.26f),S*(.34f*expf(-r/150)+.20f*expf(-r/420))*(.35f+.65f*hz)));m=add(m,mul(v(1.f,.6f,.3f),(1-S)*.030f*expf(-fabsf(X-SX)/300)*expf(-fabsf(Y-690)/60)));
    c=mixv(c,m,al);}
  return c;}
// ---- the clock: real solids, traced
static const float F=1027,HC=8,D0=10,YH=448;
static float rbox(V p,V b,float r){float x=fabsf(p.x)-b.x+r,y=fabsf(p.y)-b.y+r,z=fabsf(p.z)-b.z+r;float o=sqrtf(fmaxf(x,0)*fmaxf(x,0)+fmaxf(y,0)*fmaxf(y,0)+fmaxf(z,0)*fmaxf(z,0));return o+fminf(fmaxf(x,fmaxf(y,z)),0)-r;}
static float body(V p){float d=rbox(v(p.x,p.y-1.62f,p.z+1.15f),v(3.7f,1.62f,1.15f),.62f);
  float slot=rbox(v(p.x,p.y-3.36f,p.z+1.15f),v(2.62f,.30f,.70f),.28f);return fmaxf(d,-slot);}
static float barr(V p){return rbox(v(p.x,p.y-(3.42f-PR*.42f),p.z+1.15f),v(2.52f,.62f,.60f),.40f);}
static float sdf(V p,int*m){float a=body(p),b=barr(p);if(m)*m=b<a;return a<b?a:b;}
static V nrm(V p,int m){float e=.004f;
  #define Q(q) (m?barr(q):body(q))
  float d=Q(p);return norm(v(Q(v(p.x+e,p.y,p.z))-d,Q(v(p.x,p.y+e,p.z))-d,Q(v(p.x,p.y,p.z+e))-d));}
static V LD;static float shadow(V p,float k){float r=1,t=.05f;for(int i=0;i<44&&t<26;i++){V q=add(p,mul(LD,t));if(q.y>4.6f)break;float d=sdf(q,0);r=fminf(r,.5f+.5f*d*k/t);if(r<0)return 0;t+=fmaxf(d*.9f,.05f);}r=cl(r);return r*r*(3-2*r);}
static float ao(V p,V n){float o=0,s=1;for(int i=1;i<=4;i++){float h=.16f*i*i*.6f;float d=fminf(sdf(add(p,mul(n,h)),0),p.y+n.y*h);o+=(h-d)*s;s*=.55f;}return cl(1-.62f*o);}
static V env(V d){ // what the clock sees around it: the sky behind, a dim warm room in front
  float up=d.y;V sk=skyc(cl(.98f-up*1.0f),S);float sd=dot(d,LD);sk=add(sk,mul(v(1.f,.62f,.32f),S*(.9f*powf(cl(sd),18)+5.f*powf(cl(sd),240))));V rm=mixv(v(.020f,.024f,.040f),v(.30f,.27f,.26f),S);rm=mul(rm,.60f+.45f*up+1.5f*ss(.18f,.62f,up)*(1-ss(.80f,.98f,up)));return mixv(rm,sk,ss(.25f,-.35f,d.z)*1.f);}
static V stone(float x,float z){float a=x*92+610,b=z*92+4330;int i=floorf(a),j=floorf(b);float fx=a-i,fz=b-j;
  #define ST_(i,j) ST[((j)&1023)*1024+((i)&1023)]
  float s=mix(mix(ST_(i,j),ST_(i+1,j),fx),mix(ST_(i,j+1),ST_(i+1,j+1),fx),fz);float t=fbm(x*.55f+3,z*.55f);float k=1+(s-1)*1.15f+(t-.5f)*.10f;return mul(v(.80f,.755f,.70f),k);}
static float DUM;
static V scene(float X,float Y){V ro=v(0,HC,D0),rd=norm(v((X-540)/F,-(Y-YH)/F,-1));V sunc=mul(v(1.f,.66f,.40f),2.5f*S);V ambu=mixv(v(.040f,.052f,.112f),v(.52f,.54f,.62f),S);
  int m=0,hit=0;float t=0;if(Y>700&&Y<1330&&fabsf(X-540)<460){t=7;for(int i=0;i<90;i++){float d=sdf(add(ro,mul(rd,t)),&m);if(d<.0016f*t*.6f){hit=1;break;}t+=d*.96f;if(t>17)break;}}
  float tp=rd.y<0?-HC/rd.y:1e9f;V gp=add(ro,mul(rd,tp));int sill=tp<1e8f&&gp.z>-3.15f;if(hit&&sill&&tp<t)hit=0;
  if(!hit){if(!sill){V c=view(X,Y);return c;}
    V a=stone(gp.x,gp.z);float sh=shadow(v(gp.x,.01f,gp.z),7.5f),o=ao(v(gp.x,.0f,gp.z),v(0,1,0));float nl=LD.y;
    V L=add(mul(ambu,o*(.80f+.10f*ss(6,-3,gp.z))),mul(sunc,sh*nl));V c=v(a.x*L.x,a.y*L.y,a.z*L.z);
    if(gp.z>0){float q=gp.z/1.5f,ww=ss(3.6f+gp.z*.6f,1.2f,fabsf(gp.x));c=add(c,v(a.x*.17f*GL*(1-S)*ww*q*expf(1-q*1.25f),a.y*.115f*GL*(1-S)*ww*q*expf(1-q*1.25f),a.z*.066f*GL*(1-S)*ww*q*expf(1-q*1.25f)));}
    // low light skims the polished stone
    V rf=v(rd.x,-rd.y,rd.z);float fr=.04f+.96f*powf(1-cl(-rd.y),5);V e=env(rf);int mm;V q=add(v(gp.x,.02f,gp.z),mul(rf,.6f));float oc=ss(0,1.2f,sdf(q,&mm)+.35f);c=add(c,mul(e,fr*.55f*oc*(.6f+.4f*sh)));
    float ed=gp.z+3.15f;c=add(c,mul(sunc,.16f*expf(-ed*ed/.006f)));return c;}
  V p=add(ro,mul(rd,t)),n=nrm(p,m);float sh=shadow(add(p,mul(n,.03f)),9),o=ao(p,n),nl=cl(dot(n,LD));V rf=add(rd,mul(n,-2*dot(rd,n)));float fr=powf(1-cl(-dot(rd,n)),5);
  float upw=.5f+.5f*n.y;V room=mixv(v(.030f,.036f,.066f),v(.40f,.37f,.37f),S);V am=add(mul(ambu,upw*(n.z<0?1.f:.75f)),mul(room,(1-upw)*.8f+.35f*cl(n.z)));
  // bounce from the sunlit stone
  am=add(am,mul(sunc,.10f*cl(.5f-.5f*n.y)*ss(4,0,p.y)));
  V k;if(m){V a=v(.86f,.205f,.085f);V L=add(mul(am,o),mul(sunc,sh*nl));k=v(a.x*L.x,a.y*L.y,a.z*L.z);
    // a little sun gets through the edge of the coloured bar
    float bk=cl(.55f+dot(n,LD))*expf(-fabsf(p.y-(3.42f-PR*.42f)-.62f)/.20f);k=add(k,mul(v(1.f,.30f,.10f),.34f*S*bk*sh));k=add(k,mul(env(rf),(.085f+.85f*fr)*(.35f+.65f*o)));return k;}
  V a=v(.86f,.835f,.80f);float px=p.x,py=p.y-1.60f;float d2=bar(px,py,3.30f,1.20f,.34f);
  if(n.z>.55f&&d2<.05f){ // glass front
    float in=1-ss(-.012f,.004f,d2);V g=v(.0065f,.0070f,.0085f);
    int fr_=(int)(TM+.5f);float u=(px+2.55f)/5.10f*760,w_=(1.02f-py)/ (5.10f*280/760)*280*1.0f;w_=(.94f-py)/1.88f*280;if(u>0&&u<759&&w_>0&&w_<279){int iu=u,iw=w_;float fx=u-iu,fy=w_-iw;unsigned char*q=DG+(fr_*280+iw)*760+iu;float gl=(iw<278)?mix(mix(q[0],q[1],fx),mix(q[760],q[761],fx),fy)/255.f:0;g=add(g,mul(v(1.f,.80f,.58f),gl*GL));}{float hx=px/2.1f,hy=(py)/.8f;g=add(g,mul(v(1.f,.62f,.34f),.022f*GL*(1-S)*expf(-hx*hx-hy*hy)));}
    // the room mirrored in the glass: one soft slanted pane of light
    float pn=ss(-.05f,.05f,(px-.95f+py*.55f))*(1-ss(-.05f,.05f,px-2.05f+py*.55f))+.55f*ss(-.04f,.04f,px-2.25f+py*.55f)*(1-ss(-.04f,.04f,px-2.55f+py*.55f));V re=mul(mixv(v(.016f,.020f,.034f),v(.115f,.110f,.118f),S),.30f+.70f*ss(-1.4f,1.3f,py)*pn);g=add(g,re);
    g=add(g,mul(mixv(v(.05f,.06f,.10f),v(.8f,.62f,.5f),S),.55f*expf(-powf((d2+.030f)/.016f,2))*ss(-.2f,1.1f,py)));
    V L=mul(am,o);V f=v(a.x*L.x,a.y*L.y,a.z*L.z);f=mul(f,1-.55f*expf(-powf(d2/.03f,2)));return mixv(f,g,in);}
  V L=add(mul(am,o),mul(sunc,sh*nl));k=v(a.x*L.x,a.y*L.y,a.z*L.z);k=add(k,mul(env(rf),(.030f+.55f*fr)*(.4f+.6f*o)));return k;}
int main(int c,char**a){sc=atoi(a[1]);w=W/sc;h=H/sc;int n=c-2;float*ts=malloc(4*400);if(atof(a[2])<0){n=(int)(T*30+.5f);for(int i=0;i<n;i++)ts[i]=i/30.f;}else for(int i=0;i<n;i++)ts[i]=atof(a[2+i]);
  B=malloc(w*h*12);unsigned char*o=malloc(w*h*3),*tx[1];tx[0]=malloc(W*H);FILE*f=fopen("ta.raw","rb");if(!f||fread(tx[0],1,W*H,f)<1)return 1;DG=malloc(760*280*25);f=fopen("dg.raw","rb");if(!f||fread(DG,1,760*280*25,f)<1)return 1;PL=malloc(W*PH*12);f=fopen("plate.raw","rb");if(!f||fread(PL,4,W*PH*3,f)<1)return 1;ST=malloc(4<<20);f=fopen("stone.raw","rb");if(!f||fread(ST,4,1<<20,f)<1)return 1;
  HOT=v(1,1,1);PAL=v(1,1,1);int bw=w/4,bh=h/4;float*G=calloc(bw*bh,12),*G2=calloc(bw*bh,12);
  for(int fi=0;fi<n;fi++){float t=ts[fi];TT=t;S=1-ss(.42f,2.10f,t)+ss(4.55f,6.6f,t);PR=ss(.20f,.40f,t)*(1-ss(.62f,.95f,t));GL=mix(.30f,1.05f,1-ss(.34f,.60f,t)+ss(5.4f,6.6f,t))+.34f*ss(1.2f,2.4f,t)*(1-ss(4.6f,5.6f,t));TM=24*S;SX=430;SY=mix(900,545,S);LD=norm(v(-.30f,mix(.02f,.40f,S),-1));
   #pragma omp parallel for schedule(dynamic,4)
   for(int j=0;j<h;j++)for(int i=0;i<w;i++){V q=v(0,0,0);float YY=(j+.5f)*sc;int n4=YY>690?4:1;for(int s=0;s<n4;s++)q=add(q,scene(n4==1?(i+.5f)*sc:(i+(s&1?.75f:.25f)+(s>>1?.1f:-.1f))*sc,n4==1?YY:(j+(s>>1?.75f:.25f)+(s&1?-.1f:.1f))*sc));q=mul(q,1.f/n4);float*p=B+(j*w+i)*3;p[0]=q.x;p[1]=q.y;p[2]=q.z;}
   #pragma omp parallel for
   for(int j=0;j<bh;j++)for(int i=0;i<bw;i++)for(int k=0;k<3;k++){float s=0;for(int y=0;y<4;y++)for(int x=0;x<4;x++)s+=fmaxf(B[((j*4+y)*w+i*4+x)*3+k]-.80f,0);G[(j*bw+i)*3+k]=s/16;}
   float sg=22.f/sc*.5f;int R=sg*3;for(int ps=0;ps<2;ps++){float*s=ps?G2:G,*d=ps?G:G2;
    #pragma omp parallel for
    for(int j=0;j<bh;j++)for(int i=0;i<bw;i++){float q[3]={0},ww=0;for(int k=-R;k<=R;k++){int x=ps?i:i+k,y=ps?j+k:j;if(x<0||y<0||x>=bw||y>=bh)continue;float g=expf(-k*k/(2*sg*sg));ww+=g;for(int l=0;l<3;l++)q[l]+=g*s[(y*bw+x)*3+l];}for(int l=0;l<3;l++)d[(j*bw+i)*3+l]=q[l]/ww;}}
   #pragma omp parallel for
   for(int j=0;j<h;j++)for(int i=0;i<w;i++){float x=(i+.5f)/4-.5f,y=(j+.5f)/4-.5f;x=fminf(fmaxf(x,0),bw-1.01f);y=fminf(fmaxf(y,0),bh-1.01f);int I=x,J=y;x-=I;y-=J;int ti=j*sc*W+i*sc;float al=tx[0][ti]/255.f;for(int k=0;k<3;k++){float*g=G+(J*bw+I)*3+k;float b=mix(mix(g[0],g[3],x),mix(g[bw*3],g[bw*3+3],x),y);float z=tm(B[(j*w+i)*3+k]+.55f*b);z=mix(z,mix(.96f,(k==0?.17f:k==1?.13f:.14f),ss(.50f,.60f,S)),al);z+=(hsh(i+k*7+fi*13,j)-.5f)/74*(.6f+.8f*hsh(j+fi*29,i+k));o[(j*w+i)*3+k]=cl(z)*255+.5f;}}
   fwrite(o,1,w*h*3,stdout);}
}
