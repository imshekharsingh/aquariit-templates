#include "base.h"
// One broken bowl, mended with gold.
#define N 7
static V L0,LC,AM,GRD;static F LS,TT;static F RR[N][9];static V TR[N],SD[N];static F GI[9],FR,PU;static V GT,E0;static F ET(V a,V b);static F PW[N],BR[N];static int ON[N];
static F smax(F a,F b,F k){return -smin(-a,-b,k);}
static F vn3(V p){int i=floorf(p.x),j=floorf(p.y),k=floorf(p.z);F a=p.x-i,b=p.y-j,c=p.z-k;a=a*a*(3-2*a);b=b*b*(3-2*b);c=c*c*(3-2*c);
#define Q(x,y,z) hs((x)+(z)*57,(y)+(z)*113)
 return mx(mx(mx(Q(i,j,k),Q(i+1,j,k),a),mx(Q(i,j+1,k),Q(i+1,j+1,k),a),b),mx(mx(Q(i,j,k+1),Q(i+1,j,k+1),a),mx(Q(i,j+1,k+1),Q(i+1,j+1,k+1),a),b),c);}
#define RIM 1.14f
static F bowl(V p){F r=hypotf(p.x,p.z),y=p.y-RIM-.02f;F a=1.36f,b=1.06f;F k0=hypotf(r/a,y/b)+1e-5f,k1=hypotf(r/(a*a),y/(b*b))+1e-5f;F d=k0*(k0-1)/k1;d=fabsf(d)-mx(.062f,.050f,cl(p.y/RIM,0,1));d=smax(d,p.y-RIM,.060f);
 F f=fmaxf(fabsf(r-.50f)-.055f,fabsf(p.y-.07f)-.07f);return smin(d,f,.09f);}
static void cell(V p,F*d){V q=ad(p,mu(v(vn3(mu(p,2.1f))-.5f,vn3(ad(mu(p,2.1f),v(7,3,1)))-.5f,vn3(ad(mu(p,2.1f),v(2,9,5)))-.5f),.34f));q=ad(q,mu(v(vn3(mu(p,7.f))-.5f,vn3(ad(mu(p,7.f),v(5,1,8)))-.5f,vn3(ad(mu(p,7.f),v(3,4,2)))-.5f),.07f));for(int i=0;i<N;i++)d[i]=ln(su(q,SD[i]))-PW[i];}
static F edge(F*d,int i){F m=9;for(int j=0;j<N;j++)if(j!=i)m=fminf(m,d[j]);return .5f*(d[i]-m);}
static V inv(V p,int i){V q=su(p,TR[i]);F*r=RR[i];return v(r[0]*q.x+r[3]*q.y+r[6]*q.z,r[1]*q.x+r[4]*q.y+r[7]*q.z,r[2]*q.x+r[5]*q.y+r[8]*q.z);}
static V gin(V p){V q=su(p,GT);return v(GI[0]*q.x+GI[3]*q.y+GI[6]*q.z,GI[1]*q.x+GI[4]*q.y+GI[7]*q.z,GI[2]*q.x+GI[5]*q.y+GI[8]*q.z);}
static F un(F*d){F on=9,of=9;for(int i=0;i<N;i++){if(ON[i])on=fminf(on,d[i]);else of=fminf(of,d[i]);}return on>8?9:of>8?-9:.5f*(on-of);}
static int ANY;
static F map(V P,int*m){*m=1;F o=P.y;F bd=ln(v(P.x,P.y-.6f,P.z))-3.6f;if(bd>.52f)return fminf(o,bd);V p=ANY?gin(P):P;if(ANY)
 {F b=bowl(p);if(b<.25f){F d[N];cell(p,d);int n=0;for(int i=1;i<N;i++)if(d[i]<d[n])n=i;F e=-edge(d,n);/* distance to the nearest seam */
   F u=un(d);F solid=u>8?9:u<-8?b*.9f:smax(b,u,.012f)*.8f;
   if(solid<o){o=solid;*m=2;}
   if(FR>0&&u<.05f){F q=ln(su(p,E0)),a=ss(FR+.02f,FR-.05f,q);if(a>0){F bu=.030f*expf(-(q-FR)*(q-FR)*180)+PU;F g=ON[n]?smax(b-(.014f+bu)*a,e-(.024f+bu*.6f)*a,.022f)*.8f:9;if(u>-8)g=fminf(g,smax(b-(.010f+bu*.5f)*a,fabsf(u)-.016f*a,.022f)*.8f);if(g<o){o=g;*m=3;}}}
  }else{F z=b*.9f-.06f;if(z<o){o=z;*m=2;}}}
 for(int i=0;i<N;i++)if(!ON[i]){p=P;V c=su(ad(v(RR[i][0]*SD[i].x+RR[i][1]*SD[i].y+RR[i][2]*SD[i].z,RR[i][3]*SD[i].x+RR[i][4]*SD[i].y+RR[i][5]*SD[i].z,RR[i][6]*SD[i].x+RR[i][7]*SD[i].y+RR[i][8]*SD[i].z),TR[i]),p);F h=ln(c)-BR[i];if(h>.52f){if(h<o){o=h;*m=4+i;}continue;}V q=inv(p,i);F d[N];cell(q,d);F g=smax(bowl(q),edge(d,i)+.008f,.014f)*.8f;if(g<o){o=g;*m=4+i;}}
 return o;}
static V env(V d){V c=d.y<0?ml(GRD,v(.8f,.8f,.8f)):mu(AM,.55f+.5f*d.y);F k=dt(d,L0);c=ad(c,mu(LC,LS*(.25f*powf(fmaxf(k,0),5)+5.f*ss(.972f,.992f,k))));F w=soft(d,nr(v(-.50f,.72f,.50f)),nr(v(.8f,.1f,.3f)),.34f,.46f,.06f);return ad(c,mu(v(1,1,1),1.6f*w));}
static F sh2(V p,V n){F s=1,t=.02f;int m;V q=ad(p,mu(n,.010f));for(int i=0;i<170&&t<4.5f;i++){F h=map(ad(q,mu(L0,t)),&m);s=fminf(s,.5f+.5f*h/(.060f*t+.004f));if(s<=0)return 0;t+=cl(h*.5f,.008f,.06f);}s=cl(s,0,1);return s*s*(3-2*s);}
static V gnd(V p){V n=v(0,1,0);F s=sh2(p,n),a=ao(p,n,.5f);V c=ml(GRD,ad(mu(AM,.25f+.75f*a),mu(LC,LS*L0.y*1.10f*s)));F r=p.x*p.x*.012f+p.z*p.z*.0022f;return mu(c,1.04f*expf(-r));}
static V glaze(V p){F r=vn3(mu(p,26.f))*.5f+vn3(mu(p,60.f))*.5f;V c=v(.018f,.050f,.140f);c=mv(c,v(.030f,.085f,.21f),r*.5f);return c;}
static V shade(V p,V n,V d,int m,F t){if(m==1)return gnd(p);F s=sh2(p,n),a=ao(p,n,.35f),l=fmaxf(dt(n,L0),0);V R=su(d,mu(n,2*dt(d,n)));F co=fmaxf(-dt(d,n),0),f5=powf(1-co,5);
 if(m==3){V g=v(1.f,.66f,.22f);V c=ml(g,mu(mv(v(.75f,.72f,.70f),env(R),R.y<0?.35f:.9f),.95f*(.45f+.55f*a)));c=ad(c,ml(g,ad(mu(AM,.28f*a),mu(LC,LS*.55f*l*s))));{F q=ln(su(gin(p),E0)),z=(q-3.1f*cl((TT-10.75f)/1.15f,0,1))/.20f;if(TT>10.7f&&TT<12.1f)c=ad(c,mu(v(1.f,.80f,.42f),.75f*expf(-z*z)*ss(10.7f,10.85f,TT)*ss(12.1f,11.85f,TT)));}return c;}
 V q=p;int i=m-4;F e=-9;q=m>=4?inv(p,i):gin(p);{F z[N];cell(q,z);e=m>=4?edge(z,i)+.008f:un(z);}
 F cut=ss(-.030f,-.016f,e-bowl(q));V al=mv(glaze(q),v(.74f,.60f,.46f),cut);F rim=ss(RIM-.05f,RIM-.005f,q.y)*(1-cut);al=mv(al,v(.15f,.10f,.07f),rim*.45f);
 V c=ml(al,ad(mu(AM,.35f+.65f*a),mu(LC,LS*1.1f*l*s)));F fr=(.05f+.70f*f5)*(1-.85f*cut);return ad(c,mu(env(R),fr*(.3f+.7f*a)*(.55f+.45f*s)));}
static F T;static void set(F t);
#include "smart.h"
static void rot(int i,V ax,F a){ax=nr(ax);F c=cosf(a),s=sinf(a),k=1-c;F*r=RR[i];r[0]=c+ax.x*ax.x*k;r[1]=ax.x*ax.y*k-ax.z*s;r[2]=ax.x*ax.z*k+ax.y*s;r[3]=ax.y*ax.x*k+ax.z*s;r[4]=c+ax.y*ax.y*k;r[5]=ax.y*ax.z*k-ax.x*s;r[6]=ax.z*ax.x*k-ax.y*s;r[7]=ax.z*ax.y*k+ax.x*s;r[8]=c+ax.z*ax.z*k;}
/* turn piece i about its own middle, then put that middle at c */
static void place(int i,V ax,F a,V c){rot(i,ax,a);F*r=RR[i];V s=SD[i];TR[i]=su(c,v(r[0]*s.x+r[1]*s.y+r[2]*s.z,r[3]*s.x+r[4]*s.y+r[5]*s.z,r[6]*s.x+r[7]*s.y+r[8]*s.z));}
static V onb(F an,F h){F y=h-RIM-.02f;F r=1.36f*sqrtf(fmaxf(1-y*y/(1.06f*1.06f),0));return v(r*sinf(an),h,r*cosf(an));}

typedef struct{F w,x,y,z;}Qn;
static Qn qn(V a,F t){a=nr(a);F s=sinf(t/2);Qn q={cosf(t/2),a.x*s,a.y*s,a.z*s};return q;}
static Qn qm(Qn a,Qn b){Qn r={a.w*b.w-a.x*b.x-a.y*b.y-a.z*b.z,a.w*b.x+a.x*b.w+a.y*b.z-a.z*b.y,a.w*b.y-a.x*b.z+a.y*b.w+a.z*b.x,a.w*b.z+a.x*b.y-a.y*b.x+a.z*b.w};return r;}
static Qn sl(Qn a,Qn b,F t){F d=a.w*b.w+a.x*b.x+a.y*b.y+a.z*b.z,s=1;if(d<0){d=-d;s=-1;}F th=acosf(fminf(d,1)),k=sinf(th),p=1-t,q=t;if(k>1e-3f){p=sinf((1-t)*th)/k;q=sinf(t*th)/k;}q*=s;Qn r={a.w*p+b.w*q,a.x*p+b.x*q,a.y*p+b.y*q,a.z*p+b.z*q};F l=1/sqrtf(r.w*r.w+r.x*r.x+r.y*r.y+r.z*r.z);r.w*=l;r.x*=l;r.y*=l;r.z*=l;return r;}
static void q2r(Qn q,F*r){F w=q.w,x=q.x,y=q.y,z=q.z;r[0]=1-2*(y*y+z*z);r[1]=2*(x*y-w*z);r[2]=2*(x*z+w*y);r[3]=2*(x*y+w*z);r[4]=1-2*(x*x+z*z);r[5]=2*(y*z-w*x);r[6]=2*(x*z-w*y);r[7]=2*(y*z+w*x);r[8]=1-2*(x*x+y*y);}
static V ap(F*r,V s){return v(r[0]*s.x+r[1]*s.y+r[2]*s.z,r[3]*s.x+r[4]*s.y+r[5]*s.z,r[6]*s.x+r[7]*s.y+r[8]*s.z);}
#define MP 900
static V PT[N][MP];static int NP[N];static Qn QR[N];static V XR[N];static int INI;
/* how high the middle of a piece must be so that it just touches the ground */
static F settle(int i,Qn q){F r[9];q2r(q,r);F m=9;for(int k=0;k<NP[i];k++)m=fminf(m,r[3]*PT[i][k].x+r[4]*PT[i][k].y+r[5]*PT[i][k].z);return -m+.004f;}
static F bounce(F h,F vy,F g,F u,F e){for(int k=0;k<4;k++){F T_=(vy+sqrtf(vy*vy+2*g*fmaxf(h,0)))/g;if(u<T_)return h+vy*u-.5f*g*u*u;u-=T_;vy=e*(g*T_-vy);h=0;if(vy<.12f)return 0;}return 0;}
static Qn rock(int i,F a){F an=i*2.1f+.6f;return qn(v(cosf(an),0,sinf(an)),a);}
static V dirn(int i){return nr(v(SD[i].x,0,SD[i].z));}
static void init(void){F A[N]={0,-.95f,-2.35f,2.75f,1.60f,.75f,.10f},Hh[N]={.10f,.62f,.80f,.55f,.85f,.55f,1.02f},P[N]={-.05f,0,0,0,0,-.02f,-.22f};for(int i=0;i<N;i++){SD[i]=i?onb(A[i],Hh[i]):v(-.15f,.10f,.10f);PW[i]=P[i];}
 for(int a=0;a<150;a++)for(int b=0;b<34;b++){F an=a*6.28318f/150,y=(b+.5f)/34*RIM;V c=onb(an,y);V n=nr(v(c.x/(1.36f*1.36f),(c.y-RIM-.02f)/(1.06f*1.06f),c.z/(1.36f*1.36f)));for(int s=-1;s<=1;s+=2){V p=ad(c,mu(n,s*.055f));F d[N];cell(p,d);int k=0;for(int i=1;i<N;i++)if(d[i]<d[k])k=i;if(NP[k]<MP)PT[k][NP[k]++]=su(p,SD[k]);}}
 for(int a=0;a<40;a++)if(NP[0]<MP)PT[0][NP[0]++]=su(v(.5f*cosf(a*.157f),0,.5f*sinf(a*.157f)),SD[0]);
 for(int i=0;i<N;i++){F m=0;for(int k=0;k<NP[i];k++)m=fmaxf(m,ln(PT[i][k]));BR[i]=m+.03f;}
 static const F RX[N][3]={{0,0,0},{-1.36f,.62f,.3f},{-1.12f,-1.30f,-.4f},{.55f,-1.85f,.5f},{1.50f,-.50f,-.3f},{1.22f,1.00f,.4f},{-.38f,1.72f,.5f}};
 for(int i=0;i<N;i++){if(!i){QR[0]=qn(v(0,1,0),0);XR[0]=v(SD[0].x,0,SD[0].z);continue;}V n=nr(v(SD[i].x/(1.36f*1.36f),(SD[i].y-RIM-.02f)/(1.06f*1.06f),SD[i].z/(1.36f*1.36f)));V ax=cr(n,v(0,-1,0));F an=acosf(cl(-n.y,-1,1));QR[i]=qm(qn(v(0,1,0),RX[i][2]),qn(ax,an));XR[i]=v(RX[i][0],0,RX[i][1]);}
 E0=v(-.62f,.20f,-.22f);INI=1;}
static void put(int i,Qn q,F x,F y,F z){F*r=RR[i];q2r(q,r);TR[i]=su(v(x,y,z),ap(r,SD[i]));}
#define T0 .34f
#define TB 3.75f
static const F ARR[N]={0,7.05f,6.20f,7.80f,9.10f,8.50f,10.35f},DUR_[N]={0,.75f,.80f,.70f,.60f,.62f,.60f};
static const F ST[N]={0,1.95f,1.50f,2.10f,2.25f,1.80f,0};
static void set(F t){/* the last rocking before the gold runs quicker */if(t>4.35f)t=t<4.80f?4.35f+(t-4.35f)*2.2222f:t+.55f;if(!INI)init();TT=t;Qn I={1,0,0,0};FR=0;PU=0;ANY=1;GT=v(0,0,0);q2r(I,GI);
 GRD=v(.66f,.235f,.170f);LC=v(1.f,.94f,.84f);AM=v(.56f,.56f,.62f);LS=1.02f;L0=nr(v(-.66f,.92f,-.42f));
 {F k=ease((t-5.2f)/4.2f),z=ease((t-10.3f)/1.6f);cam(v(0,6.1f+1.5f*z,7.0f-1.75f*z),v(0,.55f,0),1980+(2420-1980)*k+330*z);CY=800-30*k+10*z;CX=540-32*k+20*z;}
 Qn qt=qm(qn(v(.35f,0,-1),.42f),qn(v(0,1,0),0));F rt[9];q2r(qt,rt);F low=9;for(int i=0;i<N;i++)for(int k=0;k<NP[i];k++)low=fminf(low,ap(rt,ad(SD[i],PT[i][k])).y);
 V off=v(.10f,-low+.004f,0);
 if(t<T0){for(int i=0;i<N;i++)ON[i]=1;F u=t/T0;Qn q=qm(qn(v(.35f,0,-1),.42f-.10f*(1-u)),I);q2r(q,GI);GT=ad(off,v(0,1.15f*(1-powf(.35f+.65f*u,2)),0));return;}
 if(t>=5.0f){/* gold */static const F K[8][2]={{5.0f,0},{5.9f,.95f},{6.25f,1.15f},{7.1f,1.75f},{7.85f,2.20f},{8.55f,2.60f},{9.2f,2.95f},{9.9f,3.5f}};FR=3.5f;for(int k=0;k<7;k++)if(t>=K[k][0]&&t<K[k+1][0])FR=mx(K[k][1],K[k+1][1],(t-K[k][0])/(K[k+1][0]-K[k][0]));FR-=.05f;
  F sh=0;for(int i=1;i<N;i++)if(t>ARR[i]){F u=t-ARR[i];PU+=.016f*expf(-u*6)*ss(0,.05f,u);sh+=(i&1?.020f:-.020f)*expf(-u*9)*sinf(u*38);}
  q2r(qm(qn(v(0,1,0),.95f*(1-powf(1-cl((t-10.55f)/2.45f,0,1),2.2f))*ss(10.5f,10.9f,t)),qn(v(1,0,.4f),sh)),GI);GT=v(0,fabsf(sh)*.5f,0);}
 ANY=0;
 for(int i=0;i<N;i++){ON[i]=t>=(i?ARR[i]:5.0f);if(ON[i]){ANY=1;continue;}
  Qn q=QR[i];F x=XR[i].x,z=XR[i].z,l=0;V o=dirn(i);V up=v(SD[i].x+o.x*.055f,SD[i].y+.01f,SD[i].z+o.z*.055f);V tg=v(o.z,0,-o.x);
  if(!i){F u=t-T0;if(u<.9f){V c=ad(ap(rt,SD[0]),off);F k=ss(0,.22f,u);q=sl(qt,I,k);q=qm(rock(0,.10f*expf(-5*u)*sinf(16*u)*ss(.1f,.25f,u)),q);x=mx(c.x,x,k);z=mx(c.z,z,k);l=(c.y-settle(0,qt))*(1-k)+0;}
  }else if(t<ST[i]||(i==6&&t<9.3f)){F u=t-T0;V c=ad(ap(rt,SD[i]),off);F k=1-expf(-u*4.2f);F kr=ss(0,.42f,u);q=sl(qt,q,kr);if(u>.2f)q=qm(rock(i,(i==6?.30f:.20f)*ss(.2f,.45f,u)*expf(-2.3f*(u-.2f))*sinf(13*u+i)),q);x=mx(c.x,x,k);z=mx(c.z,z,k);F h=fmaxf(c.y-settle(i,qt),0);l=bounce(h,i==6?2.6f:1.3f+.25f*(i%3),11,u,.34f);
   if(i==6&&t>3.0f){F w=ss(3.0f,3.3f,t)*ss(4.0f,3.8f,t);q=qm(rock(6,.07f*w*sinf(t*36)),q);}
  }else if(i<6&&t<TB+.035f*i){F k=ease((t-ST[i])/.95f);F lA=up.y-settle(i,I);q=sl(q,I,k);F w=ss(3.00f,TB,t);q=qm(qn(tg,-.17f*w*(.30f+.70f*sinf((t-3.00f)*16+i*.5f))),q);x=mx(x,up.x,k);z=mx(z,up.z,k);l=lA*k+.42f*sinf(3.14159f*k);if(k>=1)l=up.y-settle(i,q);
   {F p=ss(0,.18f,t-ST[i]+.25f)*ss(.10f,0,t-ST[i]);(void)p;}
  }else if(i<6&&t<ARR[i]-DUR_[i]){F u=t-TB-.035f*i;Qn q0=qm(qn(tg,-.14f),I);F k=1-expf(-u*4.6f);F kr=ss(0,.40f,u);q=sl(q0,QR[i],kr);if(u>.2f)q=qm(rock(i,.17f*ss(.2f,.4f,u)*expf(-3.2f*(u-.2f))*sinf(13*u+i)),q);x=mx(up.x,x,k);z=mx(up.z,z,k);l=bounce(up.y-settle(i,q0),.15f,11,u,.30f);
  }else if(i<6){F u=(t-ARR[i]+DUR_[i])/DUR_[i];F k=u*u*(3-2*u);k=mx(k,u*u,.4f);q=sl(q,I,ss(.05f,.9f,u));x=mx(x,SD[i].x+o.x*.18f*(1-u),k);z=mx(z,SD[i].z+o.z*.25f*(1-u),k);F h0=settle(i,QR[i]);F y=mx(h0,SD[i].y,k)+.75f*sinf(3.14159f*powf(u,.8f))*(1-.25f*u);put(i,q,x,fmaxf(y,settle(i,q)),z);continue;
  }else{F s0=ARR[6]-DUR_[6];F a=-.34f*ss(9.3f,9.45f,t)*ss(9.72f,9.55f,t);q=qm(qn(v(1,0,.3f),a),q);if(t>s0){F u=(t-s0)/DUR_[6],k=u*u*(3-2*u);q=sl(QR[6],I,ss(.1f,.92f,u));q=qm(q,qn(v(0,1,0),0));x=mx(x,SD[6].x,k);z=mx(z,SD[6].z+.25f*(1-u),k);F y=mx(settle(6,QR[6]),SD[6].y,k)+1.05f*sinf(3.14159f*powf(u,.85f));put(6,q,x,y,z);continue;}}
  put(i,q,x,settle(i,q)+l,z);}}
static unsigned char*WS[3];
static V ink(void){static const F A[3]={-1,1.62f,10.42f},B_[3]={1.50f,10.32f,99};memset(TX,0,W*H);for(int k=0;k<3;k++){F a=ss(A[k],A[k]+.12f,TT)*ss(B_[k]+.12f,B_[k],TT);if(a>0)for(int i=0;i<W*H;i++)TX[i]=fmaxf(TX[i],WS[k][i]*a);}return v(1,1,1);}
int main(int c,char**g){T=12.466f;TX=malloc(W*H);FILE*f=fopen("words.raw","rb");static unsigned char b[1080*200];for(int k=0;k<3;k++){WS[k]=calloc(W*H,1);if(!f||!fread(b,1,sizeof b,f))return 1;for(int y=0;y<200;y+=DIV)for(int x=0;x<1080;x+=DIV)WS[k][(1440+y)/DIV*W+x/DIV]=b[y*1080+x];}return run(c,g,ink);}
