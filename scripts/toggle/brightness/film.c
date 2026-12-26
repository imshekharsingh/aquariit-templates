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
static const float CX=540,CY=800,HW=162,HH=452,RD=162;
#define LW 1500
#define LH 2100
static float L,ST_,TT;static float*ST;static unsigned char*DG,*LF; // L: how bright, ST_: the glass gives a little at the top
static float pill(float x,float y,float g){float hh=HH+ST_*.5f,hw=HW-ST_*.10f;return bar(x-CX,y-CY+ST_*.5f,hw-g,hh-g,RD-g);}
static float sbox(float a,float b,float p,float x){return ss(a-p,a+p,x)-ss(b-p,b+p,x);}
static float level(void){return CY+HH-15-L*(2*HH-30+ST_);}
static float lf(int k,float x,float y){x=fminf(fmaxf(x,0),LW-1.01f);y=fminf(fmaxf(y,0),LH-1.01f);int i=x,j=y;x-=i;y-=j;unsigned char*p=LF+(k*LH+j)*LW+i;return mix(mix(p[0],p[1],x),mix(p[LW],p[LW+1],x),y)/255.f;}
// distance to the part of the glass that is filled
static float filled(float X,float Y){float lv=level(),b=CY+HH-15,hh=(b-lv)*.5f,cy=(b+lv)*.5f;float r=fminf(HW-15,hh);return bar(X-CX,Y-cy,HW-15,hh,r);}
// the light through the window: comes up the wall with the level, with leaves outside moving a little
static float window_(float X,float Y){float up=(1-L)*150;float xs=X+.20f*(Y-800),ys=Y-.17f*(X-540);float pn=mix(8,17,cl((1330-ys)/1300));
  float pe=18+190*powf(cl((1-L)/.84f),1.5f),top=1275-cl((L-.16f)/.84f)*1205;float win=sbox(120,985,pn,xs)*ss(top-pe,top+pe,ys)*(1-ss(1275-pn,1275+pn,ys));if(win<=0)return 0;
  win*=1-sbox(538,566,pn*.7f,xs);win*=1-sbox(460,484,pn*.7f,ys);win*=1-sbox(866,890,pn*.7f,ys);
  float w1=6.28318f*TT/T;float sw=(Y-300)*.004f,gx=9*sinf(w1)+4*sinf(2*w1+1.f+sw),gy=5*sinf(w1+.8f+sw);
  float a=lf(0,X+200+gx*(1.6f-X/1080),Y+60-up*.35f+gy),b=lf(1,X+200-gx*1.2f,Y+60-up*.35f-gy*1.2f);
  return win*(.10f+.90f*a)*(.42f+.58f*b);}
static V wall(float X,float Y){
  int i=((int)(X*.95f)+610)&1023,j=((int)(Y*.95f)+200)&1023;float tx=ST[j*1024+i];float t2=fbm(X/300,Y/300);
  float day=ss(.18f,1.f,L),win=window_(X,Y)*ss(.16f,.60f,L);
  // the slider's shadow: amber where the sun came through the light, pale where the glass is empty, dark at the thick edge
  float sd=pill(X-66,Y-88,0);V tr=v(1,1,1);if(sd<40){float in=1-ss(-20,18,sd),f=ss(level()+88-26,level()+88+26,Y);V g=mixv(v(.50f,.53f,.58f),v(.80f,.36f,.075f),f);
    float ed=expf(-powf((sd+10)/15,2)),ca=expf(-powf((sd+44)/11,2));g=mul(g,1-.62f*ed);g=add(g,mul(mixv(v(.5f,.5f,.5f),v(.55f,.33f,.10f),f),ca*(.35f+.65f*cl((X-66-CX)/HW))));tr=mixv(tr,g,in);}
  V sun=mul(v(1.36f*tr.x,.88f*tr.y,.46f*tr.z),win*mix(.45f,1.f,day));
  // shade: night blue, a rose dawn on the way, then a cool lilac that lets the sun look warm
  V am=mixv(v(.014f,.019f,.056f),v(.125f,.070f,.125f),ss(.16f,.55f,L));am=mixv(am,v(.335f,.235f,.345f),ss(.45f,1.f,L));
  float gr=cl((Y-100)/1700);am=v(am.x*mix(.92f,.86f,gr),am.y*mix(1.f,.74f,gr),am.z*mix(1.16f,.84f,gr));
  float vg=1.12f-.46f*ss(250,1350,sqrtf((X-560)*(X-560)*1.3f+(Y-780)*(Y-780)));
  float c0=1-.50f*(1-ss(-10,85,pill(X-18,Y-28,0)));am=mul(am,vg*c0);
  // light bounced off the bright patch, and the slider's own light on the wall
  am=add(am,mul(v(.20f,.105f,.045f),day*expf(-powf((Y-760)/620,2))));
  float fd=fmaxf(filled(X,Y),0);V lamp=mul(v(1.f,.40f,.085f),(.42f*expf(-fd/34)+.20f*expf(-fd/120)+.055f*expf(-fd/330))*mix(.75f,.80f,L));am=add(am,lamp);
  V l=add(am,sun);float br=cl(win*1.2f+.35f);
  float k=1+(tx-1)*(.9f+1.3f*br)+(t2-.5f)*.07f;V a=v(.90f,.87f,.85f);return v(a.x*l.x*k,a.y*l.y*k,a.z*l.z*k);}
static V blurw(float X,float Y,float r){V o=v(0,0,0);for(int i=0;i<6;i++){float a=i*2.39996f,q=r*sqrtf((i+.5f)/6);o=add(o,wall(X+q*cosf(a),Y+q*sinf(a)));}return mul(o,1/6.f);}
static float sunicon(float x,float y){float r=sqrtf(x*x+y*y),a=atan2f(y,x);float d=r-19;float s=6.28318f/8;a=a-s*floorf(a/s+.5f);float px=r*cosf(a),py=r*sinf(a);float e=mix(35,46,L);float t=fminf(fmaxf(px,32),e);float ry=sqrtf((px-t)*(px-t)+py*py)-3.7f;return fminf(d,ry);}
static float win2(float a,float b,float s){return ss(-1-s,-1+s,a)*(1-ss(1-s,1+s,a))*ss(-1-s,-1+s,b)*(1-ss(1-s,1+s,b));}
static V scene(float X,float Y){float d=pill(X,Y,0);V c=wall(X,Y);if(d>3)return c;
  float cov=1-ss(-1,1,d);if(cov<=0)return c;
  float e=1.5f,gx=(pill(X+e,Y,0)-pill(X-e,Y,0))/(2*e),gy=(pill(X,Y+e,0)-pill(X,Y-e,0))/(2*e);
  // a thick rounded glass bar: steep at the edge, flat in the middle
  float tt=cl(1+d/46),til=powf(tt,2.6f)*.985f,nz=sqrtf(1-til*til),nx=gx*til,ny=gy*til;float day=ss(.2f,1.f,L);
  float bend=150*til*til+30*til;V g=blurw(X-gx*bend,Y-gy*bend,12);g=v(g.x*.80f,g.y*.84f,g.z*.90f);
  // the light inside the glass
  float in=pill(X,Y,15),lv=level(),u=(X-CX)/(HW-15),men=lv+9*u*u;float f=(1-ss(-1.2f,1.2f,in))*ss(men-1.3f,men+1.3f,Y);
  float h=cl((CY+HH-Y)/(2*HH)),dep=cl(-in/70);
  V lt=mixv(v(1.10f,.30f,.030f),v(1.22f,.56f,.085f),ss(0,.42f,h));lt=mixv(lt,v(1.28f,.80f,.37f),ss(.35f,1.f,h));
  lt=mul(lt,mix(.80f,1.f,L)*(.66f+.34f*ss(0,1,dep)));lt=add(lt,mul(v(.42f,.22f,.05f),expf(-u*u*3.2f)*(.35f+.65f*h)));
  float a1=expf(-fabsf(Y-men)/4.5f)*ss(men-2,men+1,Y),a2=expf(-(Y-men)/46)*ss(men-2,men+1,Y);lt=add(lt,add(mul(v(1.f,.86f,.55f),.75f*a1),mul(v(.60f,.38f,.13f),.45f*a2)));
  float ab=(1-ss(-1.2f,1.2f,in))*(1-ss(men-1,men+1,Y));g=add(g,mul(v(1.f,.42f,.10f),ab*(.34f*expf(-(men-Y)/38)+.13f*expf(-(men-Y)/190))));
  // the edge of the glass picks the light up and carries it round
  {float eg=ss(-1.5f,1.5f,in),fd=fmaxf(filled(X,Y),0);g=add(g,mul(v(1.15f,.46f,.09f),eg*(.62f*expf(-fd/26)+.10f*expf(-fd/200))));}
  g=mixv(g,lt,f);
  {float ic=sunicon(X-CX,Y-(CY+HH-96));float a=1-ss(-1,1,ic);g=mixv(g,v(.30f,.055f,.006f),a*.90f);}
  // reflections: the window high on the left, a thin strip on the right, the room at the rim
  float fr=.03f+.97f*powf(1-nz,4);V rm=mixv(v(.10f,.13f,.26f),v(.95f,.88f,.92f),day);g=add(g,mul(rm,fr*(.45f+.55f*cl(.5f-ny*.7f-nx*.3f))));
  float ra=(X-(CX-HW+43))/10.f,rb=(Y-(CY-HH*.30f))/(HH*.44f);float hl=win2(ra,rb,.45f)*ss(14,34,-in)*(.35f+.65f*ss(1.2f,-1.f,rb));g=add(g,mul(v(1.f,.99f,.97f),hl*mix(.13f,.42f,day)));
  float k1=nx*-.50f+ny*-.70f+nz*.51f;g=add(g,mul(v(1,1,1),mix(.50f,.95f,day)*powf(cl(k1),90)));
  float k2=nx*.62f+ny*.62f+nz*.48f;g=add(g,mul(mixv(v(1.f,.55f,.20f),v(1.f,.86f,.62f),day),mix(.75f,.9f,day)*powf(cl(k2),70)));
  float rs=win2((nx-.86f)/.045f,(Y-CY)/(HH*.62f),.35f);g=add(g,mul(rm,rs*.55f));
  g=mul(g,1-.42f*expf(-powf((in-.5f)/2.6f,2)));
  float rim=expf(-powf((d+1.6f)/1.2f,2));g=add(g,mul(mixv(v(.55f,.60f,.80f),v(1,.97f,.93f),day),rim*(.16f+.60f*powf(cl(-(gx*.5f+gy*.86f)),2)+.30f*powf(cl(gx*.6f+gy*.8f),2))));
  return mixv(c,g,cov);}
int main(int c,char**a){sc=atoi(a[1]);w=W/sc;h=H/sc;int n=c-2;float*ts=malloc(4*400);if(atof(a[2])<0){n=(int)(T*30+.5f);for(int i=0;i<n;i++)ts[i]=i/30.f;}else for(int i=0;i<n;i++)ts[i]=atof(a[2+i]);
  B=malloc(w*h*12);unsigned char*o=malloc(w*h*3),*tx[1];tx[0]=malloc(W*H);FILE*f=fopen("ta.raw","rb");if(!f||fread(tx[0],1,W*H,f)<1)return 1;ST=malloc(4<<20);f=fopen("stone.raw","rb");if(!f||fread(ST,4,1<<20,f)<1)return 1;
  LF=malloc(2*LW*LH);f=fopen("leaf.raw","rb");if(!f||fread(LF,1,2*LW*LH,f)<1)return 1;DG=malloc(2000*660);f=fopen("dg.raw","rb");if(!f||fread(DG,1,2000*660,f)<1)return 1;int bw=w/4,bh=h/4;float*G=calloc(bw*bh,12),*G2=calloc(bw*bh,12);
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
   for(int j=0;j<h;j++)for(int i=0;i<w;i++){float x=(i+.5f)/4-.5f,y=(j+.5f)/4-.5f;x=fminf(fmaxf(x,0),bw-1.01f);y=fminf(fmaxf(y,0),bh-1.01f);int I=x,J=y;x-=I;y-=J;int ti=j*sc*W+i*sc;float al=tx[0][ti]/255.f;{int X=i*sc-440,Y=j*sc-1470,q=(int)(100*L+.5f);if(X>=0&&X<200&&Y>=0&&Y<60)al=.86f*DG[(q/10*60+Y)*2000+q%10*200+X]/255.f;}for(int k=0;k<3;k++){float*g=G+(J*bw+I)*3+k;float b=mix(mix(g[0],g[3],x),mix(g[bw*3],g[bw*3+3],x),y);float z=tm(B[(j*w+i)*3+k]+.34f*b);z=mix(z,.97f,al);z+=(hsh(i+k*7+fi*13,j)-.5f)/74*(.6f+.8f*hsh(j+fi*29,i+k));o[(j*w+i)*3+k]=cl(z)*255+.5f;}}
   fwrite(o,1,w*h*3,stdout);}
}
