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


#define VN 1000
#define VK 32
static V PAL,HOT;static const float CX=540,CY=776,RG=408;static float DF,ROT,LUM;static float*VW;static unsigned char*DG;static V SP[64];
static V view(float x,float y){ // the picture in the glass; it breathes a little as the lens moves, like a real one
  float br=1+.045f*DF,u=(x/RG*.5f/br+.5f)*(VN-1),w_=(y/RG*.5f/br+.5f)*(VN-1);u=fminf(fmaxf(u,0),VN-1.01f);w_=fminf(fmaxf(w_,0),VN-1.01f);
  float k=powf(fabsf(DF),1/1.6f)*(VK-1);k=fminf(k,VK-1.01f);int K=k;k-=K;int i=u,j=w_;u-=i;w_-=j;float r[3];
  for(int c=0;c<3;c++){float q[2];for(int a=0;a<2;a++){float*p=VW+((size_t)(K+a)*VN*VN+j*VN+i)*3+c;q[a]=mix(mix(p[0],p[3],u),mix(p[VN*3],p[VN*3+3],u),w_);}r[c]=mix(q[0],q[1],k);}return v(r[0],r[1],r[2]);}
static float dgs(float x,float y){x+=600;y+=600;if(x<0||y<0||x>1198||y>1198)return 0;int i=x,j=y;x-=i;y-=j;unsigned char*p=DG+j*1200+i;return mix(mix(p[0],p[1],x),mix(p[1200],p[1201],x),y)/255;}
static float FOC,DR;static V scene(float X,float Y,float ROT){float x=X-CX,y=Y-CY,r=sqrtf(x*x+y*y),an=atan2f(x,-y),gx=x/(r+1e-3f),gy=y/(r+1e-3f),ln=gx*-.42f+gy*-.91f;
  // light the street throws on whatever is near the glass: each direction gets the colour of the picture's rim there
  float sa=(an+3.14159f)/6.28319f*64;int s0=sa;float sf=sa-s0;V SPL=mixv(SP[s0&63],SP[(s0+1)&63],sf);
  V c;
  if(r<RG+1){c=view(x,y);float u=r/RG;{float m=fmaxf(c.x,fmaxf(c.y,c.z));if(m>.5f)c=mul(c,(.5f+.36f*(1-expf(-(m-.5f)/.6f)))/m);}c=mul(c,1.f-.80f*powf(u,7));
    // the front element: faint coated reflections that slide as the lens turns
    float a1=expf(-powf((sqrtf((x+70)*(x+70)+(y+150)*(y+150))-250)/16,2))*ss(.1f,.9f,-gy*.7f-gx*.5f);c=add(c,mul(v(.45f,.28f,.75f),.012f*a1));
    float hx=x+150+DF*34,hy=y+262;float ht=hx*.87f+hy*-.5f,hn=hx*.5f+hy*.87f;float w1=(1-ss(.75f,1,sqrtf(powf(ht/120,2)+powf((hn+ht*ht*.0011f)/30,2))));c=add(c,mul(v(.72f,.80f,1.f),.0f*w1));
    float w2=(1-ss(.6f,1,sqrtf(powf((x-172-DF*26)/52,2)+powf((y-250)/17,2))));c=add(c,mul(v(1.f,.66f,.40f),.0f*w2));
    c=mul(c,1-.55f*(1-ss(0,34,RG-r))*cl(.5f+.6f*ln));}
  else if(r<RG+42){ // stepped black baffles going down to the glass
    float u=(r-RG)/42,st=fmodf(u*3,1);c=mul(PAL,.0035f+.010f*powf(cl(-ln*.5f+.5f),2));c=add(c,mul(SPL,(.26f+.30f*FOC)*powf(1-u,1.5f)*(.35f+.65f*ss(.0f,.4f,st))));c=mul(c,.55f+.45f*ss(0,.16f,st));c=add(c,mul(PAL,.05f*expf(-powf((st-.94f)/.04f,2))*cl(.3f+.7f*fabsf(ln))));}
  else if(r<RG+150){ // the engraved ring
    float u=(r-RG-42)/108;c=mul(PAL,.0032f+.012f*powf(cl(ln*.5f+.5f),3)+.085f*powf(fabsf(cosf((an+.44f))),60)*ss(0,.2f,u)+.030f*powf(fabsf(cosf(an-.95f)),40));
    c=mul(c,.92f+.16f*(hsh((int)(r*1.3f),5)-.5f));
    float ca=cosf(ROT),sa_=sinf(ROT);float g=dgs(x*ca+y*sa_,-x*sa_+y*ca),g2=dgs(x*ca+y*sa_-1.1f*sa_,-x*sa_+y*ca-1.1f*ca);float hot=expf(-powf(an/.10f,2));
    c=mul(c,1-.6f*g2);c=add(c,mul(mixv(mul(PAL,.40f),mul(PAL,1.f),hot),g*(.55f+.45f*cl(ln+.4f))));
    c=add(c,mul(PAL,.34f*expf(-powf((r-RG-43.5f)/1.2f,2))*powf(cl(ln*.6f+.4f),2)+.10f*expf(-powf((r-RG-148.5f)/1.2f,2))*cl(ln)));c=add(c,mul(SPL,(.07f+.30f*FOC)*expf(-(u*108)/mix(22,46,FOC))));}
  else if(r<RG+262){ // ribbed rubber grip, turning with the scale
    float u=(r-RG-150)/112,k=cosf((an-ROT)*18*2),rb=ss(-.25f,.35f,k);float side=-sinf((an-ROT)*18*2);float lit=.0020f+.018f*powf(cl(ln*.5f+.5f),3.f);
    c=mul(PAL,lit*(.35f+.75f*rb)+.11f*powf(cl(ln),3)*rb*cl(.45f+side*.5f*tanhf(gx*5))*(1-ss(.55f,1,fabsf(2*u-1))));c=mul(c,ss(0,.07f,u)*(1-.8f*ss(.86f,1,u)));c=add(c,mul(SPL,.085f*FOC*rb*ss(0,.07f,u)*(1-.6f*u)));}
  else{c=mul(v(.0030f,.0034f,.0046f),1.5f-1.1f*ss(0,1920,Y));c=mul(c,.25f+.75f*ss(RG+262,RG+350,r));c=add(c,mul(SPL,.085f*FOC*ss(RG+262,RG+300,r)*expf(-(r-RG-262)/190)));}
  // fixed index: one small orange line above the ring
  {float d=bar(x,Y-(CY-RG-44+2),2.4f,13,2.4f);c=mul(c,1-.8f*(1-ss(0,5,d)));c=add(c,mul(HOT,(1-ss(-.8f,.8f,d))*1.05f+.05f*expf(-fmaxf(d,0)/9)));}
  return c;}
#define T 7.0f
static float pull(float t){ // 1 = as far out as it goes; the hand goes just past sharp and comes back
  float a=ss(.22f,1.75f,t),b=ss(1.65f,2.25f,t),z=ss(4.4f,5.9f,t);return mix(mix(1,-.030f,a),0,b)+z;}
int main(int c,char**a){sc=atoi(a[1]);w=W/sc;h=H/sc;int n=c-2;float*ts=malloc(4*400);if(atof(a[2])<0){n=(int)(T*30+.5f);for(int i=0;i<n;i++)ts[i]=i/30.f;}else for(int i=0;i<n;i++)ts[i]=atof(a[2+i]);
  B=malloc(w*h*12);unsigned char*o=malloc(w*h*3),*tx[1];tx[0]=malloc(W*H);FILE*f=fopen("ta.raw","rb");if(!f||fread(tx[0],1,W*H,f)<1)return 1;DG=malloc(1440000);f=fopen("dg.raw","rb");if(fread(DG,1,1440000,f)<1)return 1;
  size_t vn=(size_t)VK*VN*VN*3;_Float16*hf=malloc(vn*2);f=fopen("view.bin","rb");if(!f||fread(hf,2,vn,f)<vn)return 1;VW=malloc(vn*4);
  #pragma omp parallel for
  for(size_t i=0;i<vn;i++)VW[i]=hf[i];free(hf);
  HOT=v(1.f,.40f,.07f);PAL=v(.97f,.98f,1.f);int bw=w/4,bh=h/4;float*G=calloc(bw*bh,12),*G2=calloc(bw*bh,12);
  for(int fi=0;fi<n;fi++){float t=ts[fi];DF=pull(t);ROT=(1-DF)*-1.40f+1.0f-.35f;ROT=mix(-.05f,1.25f,DF);DR=.6f*1.30f*(pull(t+1/60.f)-pull(t-1/60.f));FOC=1-ss(0,.55f,fabsf(DF));
   for(int k=0;k<64;k++){float an=(k+.5f)/64*6.28319f-3.14159f;V s=v(0,0,0);for(int q=0;q<5;q++)s=add(s,view(sinf(an)*(RG*(.72f+.05f*q)),-cosf(an)*(RG*(.72f+.05f*q))));SP[k]=mul(s,.2f);}
   {V z[64];for(int k=0;k<64;k++){V s=v(0,0,0);for(int q=-3;q<4;q++)s=add(s,SP[(k+q)&63]);z[k]=mul(s,1/7.f);}memcpy(SP,z,sizeof z);}
   #pragma omp parallel for schedule(dynamic,4)
   for(int j=0;j<h;j++)for(int i=0;i<w;i++){V q=v(0,0,0);float R0=DR>=0?DR:-DR;int S=R0>.0012f?12:4;float jt=hsh(i,j);for(int s=0;s<S;s++)q=add(q,scene((i+.25f+.5f*(s&1))*sc,(j+.25f+.5f*((s>>1)&1))*sc,ROT+DR*((s*(S==12?5:1)%S+jt)/S-.5f)));q=mul(q,4.f/S);float*p=B+(j*w+i)*3;p[0]=q.x*.25f;p[1]=q.y*.25f;p[2]=q.z*.25f;}
   #pragma omp parallel for
   for(int j=0;j<bh;j++)for(int i=0;i<bw;i++)for(int k=0;k<3;k++){float s=0;for(int y=0;y<4;y++)for(int x=0;x<4;x++)s+=fmaxf(B[((j*4+y)*w+i*4+x)*3+k]-.6f,0);G[(j*bw+i)*3+k]=s/16;}
   float sg=22.f/sc*.5f;int R=sg*3;for(int ps=0;ps<2;ps++){float*s=ps?G2:G,*d=ps?G:G2;
    #pragma omp parallel for
    for(int j=0;j<bh;j++)for(int i=0;i<bw;i++){float q[3]={0},ww=0;for(int k=-R;k<=R;k++){int x=ps?i:i+k,y=ps?j+k:j;if(x<0||y<0||x>=bw||y>=bh)continue;float g=expf(-k*k/(2*sg*sg));ww+=g;for(int l=0;l<3;l++)q[l]+=g*s[(y*bw+x)*3+l];}for(int l=0;l<3;l++)d[(j*bw+i)*3+l]=q[l]/ww;}}
   #pragma omp parallel for
   for(int j=0;j<h;j++)for(int i=0;i<w;i++){float x=(i+.5f)/4-.5f,y=(j+.5f)/4-.5f;x=fminf(fmaxf(x,0),bw-1.01f);y=fminf(fmaxf(y,0),bh-1.01f);int I=x,J=y;x-=I;y-=J;int ti=j*sc*W+i*sc;float al=tx[0][ti]/255.f;for(int k=0;k<3;k++){float*g=G+(J*bw+I)*3+k;float b=mix(mix(g[0],g[3],x),mix(g[bw*3],g[bw*3+3],x),y);float z=tm(B[(j*w+i)*3+k]+.55f*b);z=mix(z,(k==0?.97f:k==1?.95f:.94f),al);z+=(hsh(i+k*7+fi*13,j)-.5f)/130;o[(j*w+i)*3+k]=cl(z)*255+.5f;}}
   fwrite(o,1,w*h*3,stdout);}
}
