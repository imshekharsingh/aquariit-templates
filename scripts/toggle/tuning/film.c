// Tuning: a radio dial over a plate of loose sand. Between stations the sand boils; on a station it runs to the still lines of the plate.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <omp.h>
#define W 1080
#define H 1920
#define N 1000000
#define SG 1400
typedef float F;typedef struct{F x,y,z;}V;
static V v(F a,F b,F c){V r={a,b,c};return r;}static V ad(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);}static V mu(V a,F s){return v(a.x*s,a.y*s,a.z*s);}static F dt(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}static V nr(V a){return mu(a,1/sqrtf(dt(a,a)));}static V cr(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static F cl(F a,F l,F h){return a<l?l:a>h?h:a;}static F ss(F a,F b,F x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}static F mx(F a,F b,F t){return a+(b-a)*t;}static V mv(V a,V b,F t){return v(mx(a.x,b.x,t),mx(a.y,b.y,t),mx(a.z,b.z,t));}
static inline unsigned rn(unsigned*s){*s^=*s<<13;*s^=*s>>17;*s^=*s<<5;return *s;}static inline F u1(unsigned*s){return (rn(s)>>8)/16777216.f;}static inline F gs(unsigned*s){return (u1(s)+u1(s)+u1(s)+u1(s)-2)*1.73f;}
static F hs(int a,int b){unsigned h=a*374761393u+b*668265263u;h=(h^(h>>13))*1274126177u;return((h^(h>>16))&0xffffff)/16777216.f;}
static F vn(F x,F y){int i=floorf(x),j=floorf(y);F u=x-i,w=y-j;u=u*u*(3-2*u);w=w*w*(3-2*w);return mx(mx(hs(i,j),hs(i+1,j),u),mx(hs(i,j+1),hs(i+1,j+1),u),w);}
static void blurD(void);
// ---- the clock
#define T 8.0f
static F TM;
static const F ST[3]={91.5f,97.3f,104.9f};static F FR,Q[3],NO;
static void clockat(F t){t=fmodf(t+T,T);TM=t;FR=ST[2];FR=mx(FR,ST[1],ss(.20f,.95f,t));FR=mx(FR,ST[0],ss(2.25f,3.0f,t));FR=mx(FR,ST[2],ss(4.25f,5.35f,t));
 F s=0;for(int i=0;i<3;i++){F d=(FR-ST[i])/.62f;Q[i]=expf(-d*d);s=fmaxf(s,Q[i]);}NO=1-s;}
// ---- plate shapes, x,y in -1..1, edges free
static F md(int k,F x,F y){F a=1.5707963f*(x+1),b=1.5707963f*(y+1);
 if(k==0)return .5f*(cosf(4*a)*cosf(2*b)+cosf(2*a)*cosf(4*b));
 if(k==1)return .5f*(cosf(6*a)*cosf(2*b)+cosf(2*a)*cosf(6*b))+.28f*cosf(4*a)*cosf(4*b);
 return .5f*(cosf(10*a)*cosf(4*b)+cosf(4*a)*cosf(10*b))+.22f*(cosf(6*a)*cosf(6*b));}
#define MG 512
static F *MT[3];// |w|
static F ml(int k,F x,F y,F*gx,F*gy){F X=cl((x+1)*.5f*(MG-1),1,MG-2.01f),Y=cl((y+1)*.5f*(MG-1),1,MG-2.01f);int i=X,j=Y;F u=X-i,w=Y-j;F*m=MT[k]+j*MG+i;F a=mx(mx(m[0],m[1],u),mx(m[MG],m[MG+1],u),w);*gx+=Q[k]*mx(m[1]-m[0],m[MG+1]-m[MG],w)*(MG-1)*.5f*a;*gy+=Q[k]*mx(m[MG]-m[0],m[MG+1]-m[1],u)*(MG-1)*.5f*a;return a;}
#define CAP 7.5f
static F DN[SG*SG];static F *px,*py,*pz,*vx,*vy,*vz;static unsigned*sd;
static void step(F h){memset(DN,0,sizeof DN);for(int i=0;i<N;i++)if(pz[i]<=0)DN[(int)((py[i]+1.1f)/2.2f*SG)*SG+(int)((px[i]+1.1f)/2.2f*SG)]+=1;blurD();
 #pragma omp parallel for schedule(static)
 for(int i=0;i<N;i++){unsigned s=sd[i];F gx=0,gy=0,a=NO*(.22f+1.15f*vn(px[i]*2.6f+TM*2.3f,py[i]*2.6f+TM*5.f));for(int k=0;k<3;k++)if(Q[k]>.02f)a+=Q[k]*fabsf(ml(k,px[i],py[i],&gx,&gy));
  if(pz[i]<=0){F on=a-.014f;if(on>0&&u1(&s)<cl(h*60*(.55f+on),0,1)){F e=fminf(on,1.25f);F r=u1(&s);F up=e*(.50f+(1.5f+1.2f*NO)*r*r*r);vz[i]=up;F sp=.40f*e+.012f;vx[i]=sp*gs(&s)-.24f*gx;vy[i]=sp*gs(&s)-.24f*gy;pz[i]=1e-4f;}
   else{vx[i]=vy[i]=vz[i]=0;}}
  if(pz[i]<=0){int a=(px[i]+1.1f)/2.2f*SG,b=(py[i]+1.1f)/2.2f*SG;F q=DN[b*SG+a]/(CAP*(.45f+1.1f*vn(px[i]*34+7,py[i]*34)))-1;if(q>0&&u1(&s)<.45f*fminf(q,1)){px[i]+=.0062f*gs(&s);py[i]+=.0062f*gs(&s);}}
  if(pz[i]>0){vz[i]-=6.2f*h;px[i]+=vx[i]*h;py[i]+=vy[i]*h;pz[i]+=vz[i]*h;if(pz[i]<=0){pz[i]=0;vz[i]=0;}}
  if(px[i]<-.992f){px[i]=-1.984f-px[i];vx[i]=-vx[i];}if(px[i]>.992f){px[i]=1.984f-px[i];vx[i]=-vx[i];}if(py[i]<-.992f){py[i]=-1.984f-py[i];vy[i]=-vy[i];}if(py[i]>.992f){py[i]=1.984f-py[i];vy[i]=-vy[i];}
  F r=px[i]*px[i]+py[i]*py[i];if(r<.052f*.052f&&pz[i]<.05f){r=sqrtf(r)+1e-6f;px[i]*=.052f/r;py[i]*=.052f/r;}
  sd[i]=s;}}
static V CO,CR,CU,CF;static F FO=2080,CXs=540,CYs=742,FD;
static void cam(void){CO=v(0,-1.80f,3.42f);V at=v(0,-.02f,0);CF=nr(ad(at,mu(CO,-1)));CR=nr(cr(CF,v(0,0,1)));CU=cr(CR,CF);V a=ad(v(0,-.12f,0),mu(CO,-1));FD=dt(a,CF);}
static int pj(V p,F*x,F*y,F*d){V q=ad(p,mu(CO,-1));F z=dt(q,CF);*d=z;*x=CXs+FO*dt(q,CR)/z;*y=CYs-FO*dt(q,CU)/z;return z>.1f;}
static F HM[SG*SG],SH[SG*SG],TMP[SG*SG];static void blur(F*a,int r,int n){for(int p=0;p<n;p++){
 #pragma omp parallel for
 for(int j=0;j<SG;j++){F s=0;for(int i=-r;i<SG;i++){if(i+r<SG)s+=a[j*SG+i+r];if(i-r-1>=0)s-=a[j*SG+i-r-1];if(i>=0)TMP[j*SG+i]=s/(2*r+1);}}
 #pragma omp parallel for
 for(int i=0;i<SG;i++){F s=0;for(int j=-r;j<SG;j++){if(j+r<SG)s+=TMP[(j+r)*SG+i];if(j-r-1>=0)s-=TMP[(j-r-1)*SG+i];if(j>=0)a[j*SG+i]=s/(2*r+1);}}}}
static void blurD(void){blur(DN,2,1);}
static F sg(F*a,F x,F y){F X=cl((x+1.1f)/2.2f*SG-.5f,0,SG-1.01f),Y=cl((y+1.1f)/2.2f*SG-.5f,0,SG-1.01f);int i=X,j=Y;F u=X-i,w=Y-j;F*m=a+j*SG+i;return mx(mx(m[0],m[1],u),mx(m[SG],m[SG+1],u),w);}
static F *AC[16];static V LD;static F B[W*H*3],G1[270*480*3],G2[270*480*3];
static F tm(F x){x=x<0?0:x;x=x<.6f?x:.6f+.4f*(1-expf(-(x-.6f)/.4f));return x<=.0031308f?12.92f*x:1.055f*powf(x,1/2.4f)-.055f;}
static unsigned char *TK,*DG;/* scale strip 4400x150, digits */
static F bx2(F x,F y,F a,F b,F r){F p=fabsf(x)-a+r,q=fabsf(y)-b+r;return sqrtf(fmaxf(p,0)*fmaxf(p,0)+fmaxf(q,0)*fmaxf(q,0))+fminf(fmaxf(p,q),0)-r;}
static void render(unsigned char*o,int fi){F on=1-NO,nt=omp_get_max_threads();
 memset(HM,0,sizeof HM);memset(SH,0,sizeof SH);LD=nr(v(-.78f,.52f,.40f));
 for(int i=0;i<N;i++){int a=(px[i]+1.1f)/2.2f*SG,b=(py[i]+1.1f)/2.2f*SG;if(pz[i]<.004f)HM[b*SG+a]+=1;F k=pz[i]/LD.z;int c=(px[i]-LD.x*k+1.1f)/2.2f*SG,d=(py[i]-LD.y*k+1.1f)/2.2f*SG;if(pz[i]>.004f&&c>=0&&d>=0&&c<SG&&d<SG)SH[d*SG+c]+=1;}
 blur(HM,2,1);blur(SH,2,2);
 for(int k=0;k<SG*SG;k++)HM[k]=HM[k]<.03f?0:.0060f*powf(HM[k]-.03f,.72f);/* pile height */
 V key=mv(v(.40f,.60f,1.25f),v(1.75f,1.27f,.74f),on),amb=mv(v(.075f,.10f,.17f),v(.085f,.090f,.140f),on);
 // grains
 #pragma omp parallel
 {F*A=AC[omp_get_thread_num()];memset(A,0,W*H*16);
  #pragma omp for schedule(static)
  for(int i=0;i<N;i++){F h=pz[i]<.004f?sg(HM,px[i],py[i])*hs(i,3):0;F j1=hs(i,21)*2-1,j2=hs(i,22)*2-1;j1*=j1*j1;j2*=j2*j2;F x,y,d;pj(v(px[i]+.015f*j1,py[i]+.015f*j2,pz[i]+h+.0015f),&x,&y,&d);if(x<-8||y<-8||x>W+8||y>H+8)continue;
   F coc=fabsf(1/FD-1/d)*FO*.013f*FD*.9f;F big=hs(i,23);big=big*big*big;big*=big;F g0=.62f+.95f*big;F r=sqrtf(g0*g0+coc*coc);
   V n=nr(v(hs(i,11)*2-1,hs(i,12)*2-1,hs(i,13)*1.6f+.1f));F e=.0045f;F gx=(sg(HM,px[i]+e,py[i])-sg(HM,px[i]-e,py[i]))/(2*e),gy=(sg(HM,px[i],py[i]+e)-sg(HM,px[i],py[i]-e))/(2*e);if(pz[i]>.004f)gx=gy=0;
   V m=nr(v(-gx*1.0f+n.x*1.05f,-gy*1.0f+n.y*1.05f,1+n.z*.25f));F l=fmaxf(dt(m,LD),0);F sh=1;for(int q=1;q<=9;q++){F z=q*.005f;F oc=sg(HM,px[i]+LD.x/LD.z*z*.8f,py[i]+LD.y/LD.z*z*.8f)-h-z*.8f;sh=fminf(sh,1-ss(0,.008f,oc)*.85f);}
   if(pz[i]>.004f)sh=1;F al=.30f+1.05f*hs(i,5)*hs(i,5)+.25f*hs(i,8);V c=mv(v(.74f,.47f,.22f),v(.98f,.82f,.56f),hs(i,6));F gl=hs(i,7)>.972f?powf(fmaxf(dt(n,nr(ad(LD,mu(CF,-1)))),0),6)*7:0;
   V L=ad(amb,mu(key,(l*1.35f+gl)*sh));V C=v(c.x*L.x*al,c.y*L.y*al,c.z*L.z*al);
   F ar=g0*g0*(1.4f+16*big)*(FD/d)*(FD/d);F w=ar/(r*r*3.1416f);int R=ceilf(r*1.7f);int X=floorf(x),Y=floorf(y);
   F sw=0,ww[25*25];if(R>8)R=8;int n1=2*R+1;for(int b=0;b<n1;b++)for(int a=0;a<n1;a++){F q=(X+a-R+.5f-x)*(X+a-R+.5f-x)+(Y+b-R+.5f-y)*(Y+b-R+.5f-y);q=expf(-q/(r*r)*1.1f);ww[b*n1+a]=q;sw+=q;}
   w*=r*r*3.1416f/sw;for(int b=0;b<n1;b++)for(int a=0;a<n1;a++){int xx=X+a-R,yy=Y+b-R;if(xx<0||yy<0||xx>=W||yy>=H)continue;F q=ww[b*n1+a]*w;F*p=A+(yy*W+xx)*4;p[0]+=C.x*q;p[1]+=C.y*q;p[2]+=C.z*q;p[3]+=q;}}
 }
 #pragma omp parallel for schedule(dynamic,8)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){F S[3]={0},ac[4]={0};for(int t=0;t<nt;t++)for(int k=0;k<4;k++)ac[k]+=AC[t][(y*W+x)*4+k];
  F vy=(y-700.f)/1100;V bg=mv(v(.0055f,.0075f,.016f),v(.0075f,.0075f,.015f),on);bg=mu(bg,1.25f-.55f*fminf(fabsf(vy),1));
  V acc=v(0,0,0);for(int s=0;s<4;s++){F X=x+.25f+.5f*(s&1),Y=y+.25f+.5f*(s>>1);V d=nr(ad(CF,ad(mu(CR,(X-CXs)/FO),mu(CU,-(Y-CYs)/FO))));F t=-CO.z/d.z;V p=ad(CO,mu(d,t));V c=bg;F ed=fmaxf(fabsf(p.x),fabsf(p.y));F th=.035f;
   F sd=bx2(p.x,p.y,1.0f,1.0f,.045f);
   if(sd<0){// top: dark brushed metal, a long soft light from the back left
    F br=vn(p.x*7,p.y*620)*.5f+vn(p.x*19+4,p.y*1300)*.5f;V r=v(d.x,d.y,-d.z);r.y+=(br-.5f)*.05f;F so=expf(-powf((r.x+.34f)/.34f,2)-powf((r.y-.62f)/.17f,2));V sk=mv(v(.10f,.15f,.30f),v(.34f,.27f,.27f),on);
     F sh=sg(SH,p.x,p.y),hm=sg(HM,p.x-LD.x*-.012f,p.y-LD.y*-.012f);F oc=1/(1+.55f*sh);F ps=0;for(int q=1;q<=12;q++)ps=fmaxf(ps,ss(0,.009f,sg(HM,p.x+LD.x/LD.z*q*.0022f,p.y+LD.y/LD.z*q*.0022f)-q*.0022f));oc*=1-.8f*ps;(void)hm;
     F b0=.017f+.006f*(br-.5f);c=v(b0*key.x*oc+amb.x*.05f,b0*key.y*oc+amb.y*.05f,b0*key.z*oc+amb.z*.055f);c=ad(c,mu(sk,so*(.20f+.13f*(br-.5f))*(.35f+.65f*oc)));
     F rim=expf(-powf((sd+.006f)/.0045f,2));c=ad(c,mu(key,rim*.20f*(.35f+.65f*cl(-p.x*.5f+p.y*.6f+.4f,0,1))));
     F rr=sqrtf(p.x*p.x+p.y*p.y);if(rr<.05f){F q=rr/.05f;V n=nr(v(p.x/.05f*q*.9f,p.y/.05f*q*.9f,1));F l=fmaxf(dt(n,LD),0);V hh=nr(ad(LD,mu(d,-1)));F sp=powf(fmaxf(dt(n,hh),0),50);c=mu(v(.60f,.40f,.19f),.10f+.75f*l);c=ad(c,mu(key,sp*1.6f));c=mu(c,1-.75f*ss(.86f,1.f,q));}}
   else{// front edge of the plate
    F t2=-(CO.z+th)/d.z;V q=ad(CO,mu(d,t2));if(q.y>-1.0f-0.f&&p.y<-1.0f&&fabsf(p.x)<.985f){F g=(-1-p.y)/fmaxf(q.y-p.y,1e-5f);c=mu(key,.030f+.10f*expf(-g*9)+.03f*expf(-(1-g)*8));}
    else{F gl=expf(-fmaxf(sd,0)/.16f);c=ad(c,mu(mv(v(.012f,.018f,.04f),v(.030f,.017f,.013f),on),gl));}}
   acc=ad(acc,mu(c,.25f));}
  F al=1-expf(-ac[3]*1.5f);F iw=ac[3]>1e-5f?1/ac[3]:0;S[0]=mx(acc.x,ac[0]*iw,al);S[1]=mx(acc.y,ac[1]*iw,al);S[2]=mx(acc.z,ac[2]*iw,al);
  F*p=B+(y*W+x)*3;for(int k=0;k<3;k++)p[k]=S[k];}
 // the dial: a drum of ticks under one lit needle, and the station number
 F yc=1482;
 #pragma omp parallel for
 for(int y=1180;y<H;y++)for(int x=0;x<W;x++){F*p=B+(y*W+x)*3;F sh=ss(1200,1340,y);for(int k=0;k<3;k++)p[k]*=1-.55f*sh;
  F u=(x+.5f-540)/470;if(fabsf(u)<1&&y>=1415&&y<1565){F an=asinf(u);F tx=(FR-86)*200+400+an*400;F fade=powf(cosf(an),1.3f);int X=floorf(tx);F f=tx-X;F q=0;if(X>=0&&X<5599)q=mx(TK[(y-1415)*5600+X],TK[(y-1415)*5600+X+1],f)/255.f;q*=fade;V c=v(.86f,.88f,.95f);p[0]=mx(p[0],c.x,q*.92f);p[1]=mx(p[1],c.y,q*.92f);p[2]=mx(p[2],c.z,q*.92f);}
  F nd=bx2(x+.5f-540,y+.5f-(yc-22),3.0f,52,3.0f);F a=1-ss(-.6f,.9f,nd);V nc=mv(v(.95f,.20f,.10f),v(1.5f,.52f,.13f),on);F g=expf(-fmaxf(nd,0)/9)*.16f+expf(-fmaxf(nd,0)/42)*.055f;g*=.45f+.9f*on;p[0]=mx(p[0]+nc.x*g,nc.x,a);p[1]=mx(p[1]+nc.y*g,nc.y,a);p[2]=mx(p[2]+nc.z*g,nc.z,a);
  if(y>=1278&&y<1398){int dn=(int)(FR*10+.5f);int id[5]={dn/1000,dn/100%10,dn/10%10,10,dn%10};F w[5]={62,62,62,28,62};F tot=0;int s0=id[0]?0:1;for(int k=s0;k<5;k++)tot+=w[k];F x0=540-tot/2;for(int k=s0;k<5;k++){if(x>=x0&&x<x0+w[k]){int X=x-(int)x0+(k==3?17:0);F q=DG[(y-1278)*(62*11)+id[k]*62+(X<62?X:61)]/255.f;V c=mv(v(.62f,.66f,.76f),v(1.f,.95f,.88f),on);p[0]=mx(p[0],c.x,q);p[1]=mx(p[1],c.y,q);p[2]=mx(p[2],c.z,q);}x0+=w[k];}}}
 #pragma omp parallel for
 for(int j=0;j<480;j++)for(int i=0;i<270;i++)for(int k=0;k<3;k++){F s=0;for(int b=0;b<4;b++)for(int a=0;a<4;a++)s+=fmaxf(B[((j*4+b)*W+i*4+a)*3+k]-.55f,0);G1[(j*270+i)*3+k]=fminf(s/16,1.5f);}
 for(int ps=0;ps<2;ps++){F*s=ps?G2:G1,*d=ps?G1:G2;
 #pragma omp parallel for
 for(int j=0;j<480;j++)for(int i=0;i<270;i++)for(int k=0;k<3;k++){F q=0,w=0;for(int r=-15;r<=15;r++){int a=ps?i:i+r,b=ps?j+r:j;if(a<0||b<0||a>=270||b>=480)continue;F g=expf(-r*r/50.f);q+=g*s[(b*270+a)*3+k];w+=g;}d[(j*270+i)*3+k]=q/w;}}
 #pragma omp parallel for
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){F X=cl((x+.5f)/4-.5f,0,268.9f),Y=cl((y+.5f)/4-.5f,0,478.9f);int i=X,j=Y;F u=X-i,w=Y-j;for(int k=0;k<3;k++){F*g=G1+(j*270+i)*3+k;F b=mx(mx(g[0],g[3],u),mx(g[810],g[813],u),w);F z=tm(B[(y*W+x)*3+k]*1.12f+b*.55f);z+=(hs(x+k*7+fi*13,y)-.5f)/110;o[(y*W+x)*3+k]=cl(z*255+.5f,0,255);}}
}
int main(int c,char**g){/* s <still times...> | s -1 (film) */
 FILE*f=fopen("tk.raw","rb");TK=malloc(5600*150);if(!f||fread(TK,1,5600*150,f)<1)return 1;f=fopen("dg.raw","rb");DG=malloc(682*120);if(!f||fread(DG,1,682*120,f)<1)return 1;
 for(int k=0;k<3;k++){MT[k]=malloc(MG*MG*4);for(int j=0;j<MG;j++)for(int i=0;i<MG;i++)MT[k][j*MG+i]=md(k,i*2.f/(MG-1)-1,j*2.f/(MG-1)-1);}
 F**P[6]={&px,&py,&pz,&vx,&vy,&vz};for(int k=0;k<6;k++)*P[k]=calloc(N,4);sd=malloc(N*4);for(int i=0;i<N;i++){sd[i]=(i+1)*2654435761u|1;for(int k=0;k<5;k++)rn(sd+i);px[i]=u1(sd+i)*1.98f-.99f;py[i]=u1(sd+i)*1.98f-.99f;}
 for(int t=0;t<omp_get_max_threads();t++)AC[t]=malloc(W*H*16);cam();unsigned char*o=malloc(W*H*3);int n=(int)(T*30+.5f),film=atof(g[1])<0;
 for(int i=0;i<30;i++){clockat(T-1.f+i/30.f);for(int s=0;s<4;s++)step(1/120.f);}
 for(int cy=film?-1:0;cy<1;cy++)for(int i=0;i<n;i++){F t=i/30.f;clockat(t);for(int s=0;s<4;s++)step(1/120.f);int w=film&&cy==0;for(int k=1;k<c&&!film;k++)if((int)(atof(g[k])*30+.5f)==i)w=1;int e=i-(n-14);static unsigned char*KP;if(film&&e>=0){if(!KP)KP=malloc((size_t)14*W*H*3);render(o,i);unsigned char*q=KP+(size_t)e*W*H*3;if(cy<0)memcpy(q,o,W*H*3);else{F b=(e+1)/14.f;for(int z=0;z<W*H*3;z++)o[z]=o[z]+(q[z]-o[z])*b+.5f;fwrite(o,1,W*H*3,stdout);}}else if(w){render(o,i);fwrite(o,1,W*H*3,stdout);}}
}
