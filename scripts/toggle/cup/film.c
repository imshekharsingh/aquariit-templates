#include "base.h"
// One cup, one day: the sun crosses, the shadow turns like a sundial, the coffee comes and goes.
static F LV,STa,STb,MK,MT,SG,CG;static V L0,LC,AM,GRD;static F LS,TT;
static F bz(F px,F py,F ax,F ay,F bx,F by,F cx,F cy){/* distance to a quadratic curve */
 F abx=bx-ax,aby=by-ay,dx=ax-2*bx+cx,dy=ay-2*by+cy,ex=abx*2,ey=aby*2,gx=ax-px,gy=ay-py;F kk=1/(dx*dx+dy*dy),kx=kk*(abx*dx+aby*dy),ky=kk*(2*(abx*abx+aby*aby)+(gx*dx+gy*dy))/3,kz=kk*(gx*abx+gy*aby);
 F p=ky-kx*kx,p3=p*p*p,q=kx*(2*kx*kx-3*ky)+kz,h=q*q+4*p3,r;
 #define QD(t) ({F _t=cl(t,0,1);F _x=gx+(ex+dx*_t)*_t,_y=gy+(ey+dy*_t)*_t;_x*_x+_y*_y;})
 if(h>=0){h=sqrtf(h);F u=(h-q)/2,w=(-h-q)/2;F s=cbrtf(u)+cbrtf(w)-kx;r=QD(s);}else{F z=sqrtf(-p),a=acosf(cl(q/(p*z*2),-1,1))/3,m=cosf(a),n=sinf(a)*1.732050808f;r=fminf(QD((m+m)*z-kx),QD((-n-m)*z-kx));}return sqrtf(r);}
#define X0 .34f
#define Y0 .07f
#define X1 .84f
#define Y1 .10f
#define X2 .84f
#define Y2 1.02f
static F rb(F y){F u=cl((y-Y0)/(Y2-Y0),0,1);F s=sqrtf(u);s=(-2*(Y1-Y0)+sqrtf(4*(Y1-Y0)*(Y1-Y0)+4*(Y0-2*Y1+Y2)*(cl(y,Y0,Y2)-Y0)))/(2*(Y0-2*Y1+Y2));return (1-s)*(1-s)*X0+2*s*(1-s)*X1+s*s*X2;}
static F cup(V p){F r=hypotf(p.x,p.z);F d=bz(r,p.y,X0,Y0,X1,Y1,X2,Y2);{F q=r<X0?fabsf(p.y-Y0):hypotf(r-X0,p.y-Y0);d=fminf(d,q);}d-=.040f+.010f*ss(1.f,.2f,p.y);
 F ft=hypotf(r-.36f,p.y-.035f)-.040f;d=smin(d,ft,.05f);
 /* handle, turned towards the camera */F ca=.819f,sa=.574f;F x=p.x*ca+p.z*sa,z=-p.x*sa+p.z*ca;if(x>.3f&&(r>rb(p.y)||p.y>Y2)){F ex=x-.80f,ey=p.y-.60f;F a=.30f,b=.27f;F k=hypotf(ex/a,ey/b);F e=(k-1)*fminf(a,b)*1.02f;F h=hypotf(e,z*.80f)-.052f;d=smin(d,h,.07f);}return d;}
static int SOL;
#pragma omp threadprivate(SOL)
static F cof(V p){F r=hypotf(p.x,p.z);if(SOL)return fmaxf(p.y-1.055f,(r-rb(p.y)-.043f)*.8f);if(LV<.09f)return 9;return fmaxf(p.y-LV,(r-rb(p.y)+.015f)*.8f);}
static F str(V p){if(STa<=STb)return 9;F y=cl(p.y,STb,STa);F w=.028f+.016f*ss(LV,LV+3,p.y);F wx=.004f*sinf(p.y*3.1f+TT*17),wz=.004f*cosf(p.y*2.3f+TT*13);return ln(v(p.x-wx+.05f,p.y-y,p.z-wz+.02f))-w-.0025f*sinf(p.y*9+TT*40);}
static F map(V p,int*m){*m=1;F o=p.y;F bd=ln(v(p.x*.9f,p.y-.5f,p.z*.9f))-1.25f;if(bd>.25f){o=fminf(o,bd);if(o==bd)*m=2;}else{F c=cup(p);if(c<o){o=c;*m=2;}F q=cof(p);if(q<o){o=q;*m=3;}}F s=str(p);if(s<o){o=s;*m=4;}return o;}
static F vn(F x,F y){int i=floorf(x),j=floorf(y);F a=x-i,b=y-j;a=a*a*(3-2*a);b=b*b*(3-2*b);return mx(mx(hs(i,j),hs(i+1,j),a),mx(hs(i,j+1),hs(i+1,j+1),a),b);}
static V env(V d){if(d.y<0){V g=ml(GRD,ad(AM,mu(LC,LS*L0.y*1.1f)));return mv(mu(ad(AM,mu(LC,.15f*LS)),.9f),g,ss(0,-.15f,d.y));}/* a soft room: brighter towards the light */V c=mu(AM,.75f+.55f*d.y);F k=dt(d,L0);c=ad(c,mu(LC,LS*(.35f*powf(fmaxf(k,0),6)+3.2f*ss(.955f,.985f,k))));return c;}
static F sh2(V p,V n){F s=1,t=.015f;int m;V q=ad(p,mu(n,.006f));for(int i=0;i<110&&t<4.5f;i++){F h=map(ad(q,mu(L0,t)),&m);s=fminf(s,.5f+.5f*h/(.075f*t+.004f));if(s<=0)return 0;t+=cl(h*.55f,.008f,.07f);}s=cl(s,0,1);return s*s*(3-2*s);}
static V shade(V p,V n,V d,int m,F t){V R=su(d,mu(n,2*dt(d,n)));F co=fmaxf(-dt(d,n),0);
 if(m==1){n=v(0,1,0);SOL=1;F s=sh2(p,n);SOL=0;F a=ao(p,n,.45f);V c=ml(GRD,ad(mu(AM,.25f+.75f*a),mu(LC,LS*fmaxf(L0.y,.16f)*1.25f*s)));F r=(p.x*p.x*.022f+(p.z+.3f)*(p.z+.3f)*.014f);return mu(c,1.04f*expf(-r));}
 F s=sh2(p,n),a=ao(p,n,.30f),l=fmaxf(dt(n,L0),0);
 if(m==2){V al=v(.90f,.885f,.87f);F fl=cl(dt(n,v(-.66f,.45f,.60f)),0,1);V bo=mu(ml(GRD,ad(AM,mu(LC,LS*.45f*L0.y))),.95f*cl(.60f-.5f*n.y,0,1));V c=ml(al,ad(ad(mu(AM,(.35f+.65f*a)*(.62f+.20f*n.y+.42f*fl)),bo),mu(LC,LS*(.92f*l+.05f*cl((dt(n,L0)+.4f)/1.4f,0,1))*s)));F fr=.04f+.55f*powf(1-co,5);V e=env(R);c=ad(c,mu(e,fr*(.4f+.6f*a)*(.45f+.55f*s)));return c;}
 if(m==4){V c=v(.085f,.026f,.010f);c=ad(ml(c,ad(AM,mu(LC,LS*(.4f+.6f*l)))),mu(env(R),.05f+.5f*powf(1-co,3)));return c;}
 /* coffee, with its milk */F r=hypotf(p.x,p.z),th=atan2f(p.z,p.x),Rm=rb(LV)-.02f;F rr=r/Rm;V c=v(.062f,.0175f,.0050f);
 F cr0=ss(.84f,.985f,rr+.03f*vn(th*4+9,3));c=mv(c,v(.42f,.20f,.075f),.62f*cr0*CG);
 if(MK>0){F w=MT*(3.6f*expf(-rr*1.5f)+.35f);F q=th-w;F x=rr*cosf(q),y=rr*sinf(q);x+=.10f*(vn(x*3+4,y*3)-.5f)*MT;y+=.10f*(vn(x*3,y*3+7)-.5f)*MT;F st=.17f*MK;F b=ss(st,st*mx(.45f,.0f,ss(.6f,3.2f,MT)),fabsf(y+.10f*sinf(x*3.4f)))*ss(.86f,.55f,fabsf(x))*ss(.99f,.90f,rr);F mixd=ss(1.6f,4.2f,MT);b=mx(b,mx(b,.42f,.55f),mixd)*MK;c=mv(c,v(.86f,.72f,.55f),cl(b,0,1)*.94f);c=mv(c,v(.36f,.175f,.075f),.45f*mixd*MK);}
 V b=ml(c,ad(mu(AM,.35f+.65f*a),mu(LC,LS*(.25f+.75f*l)*s)));V nn=nr(v(.17f*p.x+.010f*(vn(p.x*9+TT*2.2f,p.z*9)-.5f),1,.17f*p.z+.010f*(vn(p.x*9,p.z*9+TT*1.9f)-.5f)));R=su(d,mu(nn,2*dt(d,nn)));F k9=dt(nr(R),L0);b=ad(b,mu(LC,LS*((1.9f*expf(-(1-k9)/.00055f)+.34f*expf(-(1-k9)/.0042f))*(.86f+.28f*vn(TT*5.f+p.x*3,p.z*4+TT*2.f))+.07f*powf(fmaxf(k9,0),150)+.004f*powf(fmaxf(k9,0),5))*s));F fr=.025f+.5f*powf(1-co,5);return ad(b,mu(ad(AM,mu(LC,.10f*LS)),fr*1.1f));}
#include "smart.h"
static F key(F t,const F*T_,const F*V_,int n){for(int i=0;i<n-1;i++)if(t<=T_[i+1]){F u=(t-T_[i])/(T_[i+1]-T_[i]);u=u*u*(3-2*u);return mx(V_[i],V_[i+1],u);}return V_[n-1];}
static F INK;
static void set(F t){TT=t;/* light through the day */
 enum{N=8};static const F K[N]={0,2.2f,4.8f,7.0f,8.9f,10.4f,12.1f,13.4f};
 static const V S[N]={{1.0f,.46f,.40f},{1.f,.78f,.52f},{1.f,.97f,.92f},{1.f,.92f,.78f},{1.f,.50f,.20f},{.50f,.40f,.72f},{.62f,.74f,1.f},{1.0f,.46f,.40f}},A[N]={{.26f,.22f,.42f},{.46f,.42f,.56f},{.54f,.62f,.76f},{.54f,.56f,.68f},{.36f,.24f,.44f},{.13f,.12f,.32f},{.09f,.12f,.28f},{.26f,.22f,.42f}},
 G[N]={{.62f,.27f,.44f},{.82f,.31f,.14f},{.050f,.25f,.62f},{.115f,.24f,.60f},{.80f,.21f,.19f},{.34f,.20f,.50f},{.10f,.15f,.36f},{.62f,.27f,.44f}};
 static const F I[N]={1.30f,1.10f,.95f,.98f,1.25f,.26f,1.15f,1.30f};F a[N];
 #define KV(o,Q) {F x_[N],y_[N],z_[N];for(int i=0;i<N;i++){x_[i]=Q[i].x;y_[i]=Q[i].y;z_[i]=Q[i].z;}o=v(key(t,K,x_,N),key(t,K,y_,N),key(t,K,z_,N));}
 KV(GRD,G);KV(LC,S);KV(AM,A);LS=key(t,K,I,N);(void)a;
 /* the sun goes from left to right behind the cup; the moon makes the same trip at night */F az,el;if(t<10.2f){F u=t/10.2f;az=mx(-1.22f,1.30f,u);el=.24f+.49f*sinf(3.1416f*cl((t+.5f)/11.f,0,1));}else{F u=ease((t-10.2f)/3.2f);az=mx(1.30f,-1.22f,u);el=.32f+.30f*sinf(3.1416f*u)-.02f;el=mx(el,.24f+.49f*sinf(3.1416f*.5f/11.f),ss(.5f,1,u));}
 L0=nr(v(sinf(az)*cosf(el),sinf(el),-cosf(az)*cosf(el)*.85f));
 LV=.06f+.74f*ease((t-.30f)/2.35f)*(1-ease((t-5.3f)/5.7f));STa=STb=0;{F q=t>13.15f?t-13.15f:t+.25f,e=t>13.15f?-1:t-2.15f;if(q>0&&(t>13.15f||t<2.8f)){STa=e<0?7:7-22*e*e-3*e;STb=fmaxf(LV-.02f,7-22*q*q-4*q);}}CG=1;MK=0;
 cam(v(0,6.9f,6.6f),v(0,.30f,0),3150);CY=770;}
static unsigned char*GS;static void put(int sx,int sy,int w,int h,int dx,int dy,F k){for(int y=0;y<h;y++)for(int x=0;x<w;x++){int q=(dy+y)*W+dx+x,z=GS[(sy+y)*W+sx+x]*k;if(z>TX[q])TX[q]=z;}}
static void steam(F t){F k=ease((t-1.6f)/2.f)*(1-ease((t-5.6f)/3.f))*.30f;if(k<=0)return;
 #pragma omp parallel for
 for(int y=60;y<700;y++){F u=(700-y)/640.f;/* 0 at the coffee, 1 at the top */F al=ss(.12f,.52f,u)*powf(1-u,1.2f)*1.5f;for(int x=200;x<880;x++){F d=0;for(int i=0;i<3;i++){F sp=t*(.50f+.06f*i),c=540+(i-1)*62+ (20+120*u)*(vn(u*2.6f-sp*1.3f+i*7,i*3.1f+t*.15f)-.5f)*2,w=(16+58*u)*(.6f+.8f*vn(u*3-sp*1.5f,i*5+2.f));F q=(x-c)/w;d+=expf(-q*q)*(.35f+.9f*vn(u*5-sp*2.6f+i*11,x*.006f));}d=1-expf(-d*k*al);F*p=B+(y*W+x)*3;p[0]=mx(p[0],AM.x+.50f*LS*LC.x,d);p[1]=mx(p[1],AM.y+.50f*LS*LC.y,d);p[2]=mx(p[2],AM.z+.50f*LS*LC.z,d);}}}
static V ink(void){F t=TT;steam(t);memset(TX,0,W*H);static const F M[8]={348,452,690,930,1125,1290,1500,1788};F m=348;static const F J[8]={0,2.7f,4.8f,7.0f,8.9f,10.4f,12.1f,13.4f};for(int i=0;i<7;i++)if(t>=J[i])m=mx(M[i],M[i+1],(t-J[i])/(J[i+1]-J[i]));int a=(int)m%1440,d[5]={a/600,a/60%10,10,a%60/10,a%10};
 int x=540-(4*98+56)/2;for(int i=0;i<5;i++){int w=i==2?56:98;put(d[i]*98+(98-w)/2,0,w,180,x,1370,1);x+=w;}
 F b[6]={-9,2.55f,4.25f,7.9f,10.0f,13.0f};for(int i=0;i<6;i++){F k=ss(b[i]+.14f,b[i]+.34f,t)*(i<5?1-ss(b[i+1]-.06f,b[i+1]+.12f,t):1);if(k>0)put(0,200+90*(i%5),W,90,0,1535,k*.88f);}return v(1,1,1);}
int main(int c,char**g){T=13.4f;TX=malloc(W*H);GS=malloc(W*900);FILE*f=fopen("cup.raw","rb");if(fread(GS,1,W*900,f)<W*900)return 1;return run(c,g,ink);}
