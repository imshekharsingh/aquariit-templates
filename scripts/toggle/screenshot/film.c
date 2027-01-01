#include "base.h"
// An instant camera of our own design, and the photo it takes of itself.
static V L0,LC,AM,GRD;static F LS,TT,DEV;static F PX,PY,PZ,PYAW,PP,LEAN,LOOK_X,LOOK_Y,LID,FL_,BTN,ZK,CUR,LOD,RAD;static int CLIP,HAVE;
static F smax(F a,F b,F k){return -smin(-a,-b,k);}
static F rb2(F x,F y,F a,F b,F r){F X=fabsf(x)-a+r,Y=fabsf(y)-b+r;return fminf(fmaxf(X,Y),0)+hypotf(fmaxf(X,0),fmaxf(Y,0))-r;}
static F ext(F d,F z,F h,F r){F a=d+r,b=fabsf(z)-h+r;return fminf(fmaxf(a,b),0)+hypotf(fmaxf(a,0),fmaxf(b,0))-r;}
/* camera space: stands on y=0, front at +z */
static V cs(V p){F a=LEAN,c=cosf(a),s=sinf(a);p.z-=.55f;V q=v(p.x,p.y*c+p.z*s,-p.y*s+p.z*c);q.z+=.55f;return q;}
static F bodyd(V p){F y=p.y-.98f;F w=1.18f-.05f*ss(-.9f,.9f,y);/* a soft loaf, narrower at the top, with a chin that slopes */F h=.58f-.10f*ss(-.1f,.95f,y)+.10f*ss(-.35f,-.75f,y);F d=ext(rb2(p.x,y,w,.95f,.42f),p.z,h,.17f);
 return d;}
static V ph(V P){F c=cosf(PYAW),s=sinf(PYAW);V q=v(P.x-PX,P.y-PY,P.z-PZ);q=v(q.x*c-q.z*s,q.y,q.x*s+q.z*c);c=cosf(PP);s=sinf(PP);return v(q.x,q.y*c+q.z*s,-q.y*s+q.z*c);}
static F map(V P,int*m){*m=1;F o=P.y;V p=cs(P);F bd=ln(v(p.x,p.y-.95f,p.z))-1.75f;
 if(bd>.52f){if(bd<o){o=bd;*m=2;}}else{F d=bodyd(p);
  {F s=ext(rb2(p.x,p.y-.34f,.90f,.055f,.05f),p.z-.60f,.16f,.03f);d=smax(d,-s,.03f);/* the slot */}
  V e=v(p.x,p.y-1.14f,p.z-.50f);F r=hypotf(e.x,e.y);F base=ext(r-.60f,e.z,.13f,.06f);d=smin(d,base,.07f);if(d<o){o=d;*m=2;}
  F ring=hypotf(r-.475f,e.z-.15f)-.062f;if(ring<o){o=ring;*m=3;}
  F lens=ext(r-.43f,e.z-.06f,.09f,.03f);if(lens<o){o=lens;*m=4;}
  F gl=ln(v(e.x,e.y,(e.z+.30f)))-.56f;gl=smax(gl,r-.36f,.02f);if(gl<o){o=gl;*m=5;}
  F fl=ext(rb2(p.x+.70f,p.y-1.66f,.20f,.095f,.06f),p.z-.48f,.07f,.03f);if(fl<o){o=fl;*m=6;}
  F vf=ext(rb2(p.x-.74f,p.y-1.66f,.105f,.095f,.05f),p.z-.48f,.06f,.03f);if(vf<o){o=vf;*m=4;}
  F bt=ext(hypotf(p.x-.72f,p.z-.02f)-.17f,p.y-1.95f+.05f*BTN,.07f,.045f);if(bt<o){o=bt;*m=3;}}
 if(HAVE){V q=ph(P);F cu=CUR*(q.x*q.x);F d=ext(rb2(q.x,q.z,.82f,1.50f,.05f),q.y-cu,.010f,.008f)*.9f;if(CLIP)d=fmaxf(d,.52f-P.z);if(d<o){o=d;*m=7;}}
 return o;}
static V env(V d){V c=d.y<0?mu(GRD,.8f):mu(AM,.55f+.5f*d.y);F k=dt(d,L0);c=ad(c,mu(LC,LS*(.25f*powf(fmaxf(k,0),5)+5.f*ss(.972f,.992f,k))));F w=soft(d,nr(v(-.45f,.62f,.68f)),nr(v(.8f,.1f,.3f)),.34f,.46f,.06f);return ad(c,mu(v(1,1,1),1.6f*w));}
static F sh2(V p,V n){F s=1,t=.02f;int m;V q=ad(p,mu(n,.010f));for(int i=0;i<150&&t<4.8f;i++){F h=map(ad(q,mu(L0,t)),&m);s=fminf(s,.5f+.5f*h/(.060f*t+.004f));if(s<=0)return 0;t+=cl(h*.6f,.008f,.07f);}s=cl(s,0,1);return s*s*(3-2*s);}
static V gnd(V p){V n=v(0,1,0);F s=sh2(p,n),a=ao(p,n,.5f);V c=ml(GRD,ad(mu(AM,.25f+.75f*a),mu(LC,LS*L0.y*1.10f*s)));F r=p.x*p.x*.010f+p.z*p.z*.0010f;return mu(c,1.04f*expf(-r));}
static F*PIC[5];/* the photo's picture, linear light, and smaller copies */
static V one(int l,F u,F w){int PW=1080/DIV>>l,PH=1920/DIV>>l;F x=cl(u*PW-.5f,0,PW-1.001f),y=cl(w*PH-.5f,0,PH-1.001f);int i=x,j=y;F a=x-i,b=y-j;V r;F*o=(F*)&r,*q=PIC[l];for(int k=0;k<3;k++)
#define P_(I,J) q[((J)*PW+(I))*3+k]
 o[k]=mx(mx(P_(i,j),P_(i+1,j),a),mx(P_(i,j+1),P_(i+1,j+1),a),b);return r;}
static V pic(F u,F w){F l=cl(LOD,0,2.999f);int k=l;return mv(one(k,u,w),one(k+1,u,w),l-k);}
static V shade(V p,V n,V d,int m,F t){if(m==1)return gnd(p);F s=sh2(p,n),a=ao(p,n,.35f),l=fmaxf(dt(n,L0),0);V R=su(d,mu(n,2*dt(d,n)));F co=fmaxf(-dt(d,n),0),f5=powf(1-co,5);V al=v(.80f,.76f,.68f);F k0=.035f;V q=cs(p);
 if(m==3){al=v(.90f,.20f,.035f);k0=.05f;}if(m==4){al=v(.030f,.032f,.036f);k0=.05f;}
 if(m==5&&q.y>1.14f+.40f-.80f*LID){al=v(.84f,.80f,.72f);}else if(m==5){/* the eye: a dark glass with a pupil that can look around */F x=q.x-LOOK_X,y=q.y-1.14f-LOOK_Y,r=hypotf(x,y);al=mv(v(.004f,.004f,.006f),v(.055f,.100f,.135f),ss(.15f,.165f,r)*ss(.36f,.24f,r));k0=.07f;}
 if(m==6){al=v(.78f,.80f,.80f);k0=.10f;}
 if(m==2){F z=q.y;al=mv(al,v(.88f,.85f,.78f),.5f);if(fabsf(q.y-.34f)<.060f&&fabsf(q.x)<.91f&&q.z>.40f&&q.z<.66f&&n.z<.5f)al=v(.03f,.03f,.03f);(void)z;}
 if(m==7){V e=ph(p);al=v(.90f,.89f,.86f);F g=rb2(e.x,e.z+.13f,.72f,1.28f,.004f);if(g<0&&n.y>.5f){F u=(e.x+.72f)/1.44f,w=(e.z+1.41f)/2.56f;F dr=hypotf((u-.5f)*1.0f,(w-.290f)*1.7778f);V c_=pic(u,w),un=v(.60f,.64f,.66f);
   F a1=ss(RAD+.05f,RAD-.05f,dr);V o=mv(un,c_,a1);F lit=mx((.55f+.45f*s)*(.5f+.5f*a),1,ZK);o=mu(o,lit);return ad(o,mu(env(R),(.02f+.25f*f5)*(1-ZK)));}k0=.03f;}
 if(m==6&&FL_>0)return ad(v(.9f,.9f,.88f),mu(v(1,.97f,.90f),1.6f*FL_));V c=ml(al,ad(mu(AM,.35f+.65f*a),mu(LC,LS*1.05f*l*s)));F fr=k0+.55f*f5;return ad(c,mu(env(R),fr*(.3f+.7f*a)*(.5f+.5f*s)));}
static F T;static void set(F t);
#include "smart.h"

static void view(V o,V at,V up,F f){CO=o;FO=f;CF=nr(su(at,o));CR=nr(cr(CF,up));CU=cr(CR,CF);}
#define FZ 2450.f
#define T1 1.05f
#define EJ 1.40f
#define OUT 2.55f
#define LAND 3.05f
static F b1(F a,F b,F c,F d,F t){return ss(a,b,t)*ss(d,c,t);}
/* the camera and its photo at film time t, seen from the usual place */
static void state(F t,int back){HAVE=t>EJ;CLIP=t<OUT+.05f;PX=0;PYAW=0;PP=0;CUR=.006f;ZK=0;FL_=0;BTN=0;LID=0;
 F e=ease((t-EJ)/(OUT-EJ));e=.55f*e+.45f*cl((t-EJ)/(OUT-EJ),0,1);PY=.34f;PZ=mx(.50f-1.50f,.62f+1.46f,e);
 if(t>OUT){F u=cl((t-OUT)/(LAND-OUT),0,1);PY=mx(.34f,.022f,u*u);PP=.16f*sinf(3.14159f*u)*(1-.3f*u);PZ=mx(2.08f,2.25f,u*(2-u));PX=mx(0,-.03f,u);PYAW=mx(0,.07f,u*u);CUR=.006f+.020f*u;}
 if(t>LAND){F w=t-LAND;PP=.030f*expf(-2.6f*w)*sinf(15*w);PY=.022f+1.45f*fabsf(PP);}
 {F n=t-5.75f;if(n>0){PZ+=.05f*ss(0,.10f,n);PYAW+=.018f*expf(-3.5f*n)*sinf(17*n);PP+=.016f*expf(-3.5f*n)*sinf(19*n);PY+=.022f*expf(-3.5f*n)*fabsf(sinf(19*n));}}
 /* how it holds itself: back with the effort, forward with curiosity, a nudge */
 LEAN=.0f-.050f*b1(EJ,EJ+.3f,OUT-.1f,OUT+.25f,t)+.008f*sinf(t*55)*b1(EJ,EJ+.1f,OUT-.1f,OUT,t)+.075f*b1(4.35f,4.75f,5.45f,5.62f,t)-.02f*b1(5.45f,5.62f,5.65f,5.72f,t)+.135f*b1(5.64f,5.75f,5.78f,6.15f,t)+.030f*ss(6.2f,6.6f,t);
 if(!back){LOOK_X=-.11f*b1(.10f,.20f,.38f,.48f,t)+.11f*b1(.40f,.50f,.68f,.78f,t);BTN=b1(.90f,T1-.04f,T1+.12f,T1+.35f,t);FL_=ss(T1-.02f,T1+.03f,t)*expf(-fmaxf(t-T1-.03f,0)*9);}else LOOK_X=0;
 LOOK_Y=-.14f*ss(1.9f,2.3f,t);LID=b1(3.55f,3.62f,3.66f,3.76f,t)+b1(6.53f,6.57f,6.59f,6.65f,t);if(!back)LID+=b1(.74f,.80f,.82f,.90f,t);
 RAD=t<4.45f?-.06f+.185f*ss(3.70f,4.15f,t):mx(.125f,1.40f,powf(cl((t-4.45f)/1.75f,0,1),1.6f));if(back)RAD=9;
 GRD=v(.690f,.470f,.165f);LC=v(1.f,.95f,.86f);AM=v(.56f,.58f,.60f);LS=1.02f;L0=nr(v(-.66f,.92f,.10f));if(FL_>0)AM=mu(AM,1+.16f*FL_);
 cam(v(0,6.3f,8.2f),v(0,.62f,0),FZ);CY=582;CX=540;LOD=1.6f;}
static void set(F t){TT=t;state(t,0);if(t<6.75f)return;
 /* into the photo: straight above its picture in the end, so that the picture is the screen */
 F z=ease((t-6.75f)/3.72f);F c=cosf(PYAW),s=sinf(PYAW);V m=v(PX-.13f*s,PY+.010f,PZ-.13f*c);F D1=FZ*1.44f/1080.f;
 V o0=CO;V f0=CF,u0=CU;F dd0=ln(su(o0,m));V dir0=mu(su(o0,m),1/dd0);F D=expf(mx(logf(dd0),logf(D1),z));V up1=v(-s,0,-c);
 F ang=ss(0,1,z);V dir=nr(mv(dir0,v(0,1,0),ang));V o=ad(m,mu(dir,D));V up=nr(mv(u0,up1,ang));/* the aim drifts from the camera to the photo */V a0=ad(o0,mu(f0,dt(su(m,o0),f0)));F q=1-D/dd0;q=cl(q/(1-D1/dd0),0,1);V at=mv(a0,m,1-(1-q)*(1-q)*(D1/dd0>0?1:1));
 view(o,at,up,FZ);CY=mx(582,960,1-(1-q)*(1-q));CUR*=1-z;PP*=1-z;ZK=ss(.55f,.98f,z);{F px=FZ*1.44f/D;LOD=fmaxf(0,log2f(1080/px));}}
static unsigned char*WS[2];
static V ink(void){memset(TX,0,W*H);F A[2]={ss(6.17f,6.05f,TT),ss(6.19f,6.31f,TT)*ss(7.38f,7.12f,TT)};if(TT<0)A[0]=1,A[1]=0;for(int k=0;k<2;k++)if(A[k]>0)for(int i=0;i<W*H;i++)TX[i]=fmaxf(TX[i],WS[k][i]*A[k]);return v(.20f,.125f,.045f);}
static F inv(F y){y=y<=.04045f?y/12.92f:powf((y+.055f)/1.055f,2.4f);return y<.72f?y:.72f-.28f*logf(fmaxf(1-(y-.72f)/.28f,.002f));}
static void take(void){/* what is on the screen, words and all, becomes the photo's picture */V k_=ink();for(int i=0;i<W*H;i++)for(int k=0;k<3;k++){F z=tmo(B[i*3+k]),q=TX[i]/255.f;z=mx(z,k==0?k_.x:k==1?k_.y:k_.z,q);PIC[0][i*3+k]=inv(z);}
 for(int l=1;l<5;l++){int w=W>>l,h=H>>l,w0=W>>(l-1);for(int y=0;y<h;y++)for(int x=0;x<w;x++)for(int k=0;k<3;k++)PIC[l][(y*w+x)*3+k]=.25f*(PIC[l-1][(2*y*w0+2*x)*3+k]+PIC[l-1][(2*y*w0+2*x+1)*3+k]+PIC[l-1][((2*y+1)*w0+2*x)*3+k]+PIC[l-1][((2*y+1)*w0+2*x+1)*3+k]);}}
static void star(void){for(int i=0;i<4;i++){state(6.9f,0);RAD=i?9:0;TT=-1;LOOK_Y=0;LID=0;smart();take();}}
int main(int c,char**g){T=10.5f;TX=malloc(W*H);FILE*f=fopen("words.raw","rb");static unsigned char b[1080*200];for(int k=0;k<2;k++){WS[k]=calloc(W*H,1);if(!f||!fread(b,1,sizeof b,f))return 1;for(int y=0;y<200;y+=DIV)for(int x=0;x<1080;x+=DIV)WS[k][(1462+y)/DIV*W+x/DIV]=b[y*1080+x];}
 size_t n=0;for(int l=0;l<5;l++){size_t z=sizeof(F)*3*(W>>l)*(H>>l);PIC[l]=malloc(z);n+=z;}static F*SV[5];
 star();for(int l=0;l<5;l++){size_t z=sizeof(F)*3*(W>>l)*(H>>l);SV[l]=malloc(z);memcpy(SV[l],PIC[l],z);}
 unsigned char*o=malloc(W*H*3);int OR[400],no=0;for(int k=0;k<311;k++){int p=(k+230)%311;if(!((p>=4&&p<=6)||p==11||p==12||(p>=25&&p<=28)||(p>=112&&p<=117)||p>=309))OR[no++]=p;}
 int all=atof(g[1])<0,N_=all?no:c-1;for(int i=0;i<N_;i++){F t=all?OR[i]/30.f:atof(g[i+1]);t=t<.6f?t*1.75f:t<5.85f?t+.45f:t<6.75f?6.30f+(t-5.85f)*.5f:t; /* the opening runs quicker, the word Saved stands longer; the film begins with the way into the photo: pictures 230 to 308, then 0 to 229; a few where nearly nothing moves are left out */
  /* near the end the little camera in the picture takes its photo back, and is ready to begin again */
  for(int l=0;l<5;l++)memcpy(PIC[l],SV[l],sizeof(F)*3*(W>>l)*(H>>l));if(t>8.15f){F u=cl((t-8.15f)/1.9f,0,1);F tb=mx(3.9f,1.35f,u);state(tb,1);LOOK_Y=-.14f*ss(0,.12f,u)*ss(1,.80f,u);LID=0;if(u<.2f){V k=v(0,0,0);(void)k;}TT=-1;smart();take();}
  set(t>=10.455f?0:t);smart();out(o,i,ink());fwrite(o,1,W*H*3,stdout);}return 0;}
