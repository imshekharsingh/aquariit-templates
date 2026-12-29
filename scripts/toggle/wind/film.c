#include "base.h"
// Wind: an open sea, one small boat, one slider. The wind drops and the sea becomes a mirror.
#define NW 40
static F A,TT,KN,BY,BR,BP;static F wx[NW],wz[NW],wk[NW],wa[NW],wo[NW],wp[NW];
static V BO={-.85f,0,-13.6f};static const V SUN={.215f,.016f,-1.f};
static void waves(void){for(int i=0;i<NW;i++){F l=11.f*powf(.865f,i);F th=-1.05f+1.9f*(hs(i,3)-.5f);wx[i]=cosf(th);wz[i]=sinf(th);wk[i]=6.2832f/l;wa[i]=.0150f*powf(l,.98f)*(.7f+.6f*hs(i,9));F w=sqrtf(9.81f*wk[i])*.62f;F b=6.2832f/13.4f;wo[i]=roundf(w/b)*b;wp[i]=6.2832f*hs(i,17);}}
/* height and slope; short waves that are smaller than a pixel turn into roughness */
static F sea(F x,F z,F px,int n,F*sx,F*sz,F*ro){F h=0,gx=0,gz=0,r=0;for(int i=0;i<n;i++){F q=wk[i]*(x*wx[i]+z*wz[i])-wo[i]*TT+wp[i];F s=sinf(q),c=cosf(q);F am=wa[i]*(A*(.35f+.65f*A)+.0f)+wa[i]*.006f;F e=expf(s-1);/* sharper crests */F fade=ss(.9f,.30f,px*wk[i]/2.2f);h+=am*(2*e-.75f)*fade;F d=am*2*e*c*wk[i];gx+=d*wx[i]*fade;gz+=d*wz[i]*fade;r+=(1-fade)*am*am*wk[i]*wk[i]*.5f;}if(sx){F dx=x-BO.x,dz=z-BO.z,R=hypotf(dx,dz)+.01f;F k=5.2f,q=k*R-(6.2832f/13.4f)*14*TT;F g=(1-A)*(1-A)*.0085f*k*cosf(q)*ss(.5f,1.1f,R)*expf(-R*.42f)*ss(1.2f,.4f,px*k);gx+=g*dx/R;gz+=g*dz/R;*sx=gx;*sz=gz;*ro=r;}return h;}
static F vn(F x,F y){int i=floorf(x),j=floorf(y);F a=x-i,b=y-j;a=a*a*(3-2*a);b=b*b*(3-2*b);return mx(mx(hs(i,j),hs(i+1,j),a),mx(hs(i,j+1),hs(i+1,j+1),a),b);}
static F fb(F x,F y){F s=0,a=.5f;for(int i=0;i<5;i++){s+=a*vn(x,y);x=x*2.03f+17;y=y*2.03f+5;a*=.5f;}return s;}
static V sky(V d,F ro){V S=nr(SUN);F y=fmaxf(d.y,0);V c=mv(v(.98f,.50f,.33f),v(.60f,.40f,.52f),ss(0,.16f,y));c=mv(c,v(.17f,.27f,.60f),ss(.08f,.60f,y));c=mv(c,v(.055f,.14f,.44f),ss(.45f,1.f,y));
 F k=dt(d,S);c=ad(c,mu(v(1.f,.55f,.28f),.26f*expf(-(1-k)/.0045f)+.24f*expf(-(1-k)/.022f)+.11f*expf(-(1-k)/.13f)));if(ro>=0)c=ad(c,mu(v(1.f,.66f,.26f),.80f*ss(.99868f,.99958f,k)));
 /* a few thin, high clouds */if(d.y>.02f){F u=d.x/(d.y+.16f),w=d.z/(d.y+.16f);F q=fb(u*.55f+3,w*1.6f+1);q=ss(.50f,.80f,q)*ss(.03f,.16f,y)*ss(.95f,.4f,y);c=mv(c,ad(c,v(.30f,.20f,.17f)),q*.75f);}return c;}
/* the boat */
static V LQ;static F HE;
#pragma omp threadprivate(LQ)
static F bd(V p,int*m){V q=su(p,ad(BO,v(0,BY,0)));/* roll and pitch */F c=cosf(BR),s=sinf(BR);q=v(q.x*c+q.y*s,-q.x*s+q.y*c,q.z);c=cosf(BP);s=sinf(BP);q=v(q.x,q.y*c+q.z*s,-q.y*s+q.z*c);F ca=.72f,sa=.694f;q=v(q.x*ca+q.z*sa,q.y,-q.x*sa+q.z*ca);{F c=cosf(HE),s=sinf(HE);q=v(q.x,q.y*c+q.z*s,-q.y*s+q.z*c);}LQ=q;
 /* hull: a long pointed bowl */F L=q.x/(.88f+.20f*cl((q.y+.10f)/.40f,0,1));F wd=.40f*sqrtf(fmaxf(1-L*L*L*L,0))*(L>0?1-.55f*L*L:1);F top=.26f+.10f*L*L;F hy=(q.y+.10f)/(top+.10f);F r=wd*powf(cl(hy,0,1),.42f);F dh=fmaxf(fmaxf(fabsf(q.z)-r,fabsf(L)*1.05f-1.05f),fmaxf(q.y-top,-.12f-q.y))*.55f;*m=2;F o=dh;
 /* mast */F ma=ln(v(q.x-.10f,q.y-cl(q.y,.1f,2.65f),q.z))-.016f;if(ma<o){o=ma;*m=3;}
 /* two sails, a little full of wind */{F bl=.27f*(.60f+.40f*A);F y=(q.y-.42f)/2.15f;F w0=.98f*(1-cl(y,0,1));F x=.06f-q.x;F u=w0>0?cl(x/w0,0,1):0;F z=q.z-bl*4*u*(1-u)*(1-cl(y,0,1))*1.15f;F ds=fmaxf(fmaxf(fabsf(z)-.008f,fmaxf(-x,(x-w0)*.9f)),fmaxf(-y,y-1)*2.15f)*.42f;if(ds<o){o=ds;*m=4;}}
 {F bl=.22f*(.60f+.40f*A);F y=(q.y-.40f)/1.85f;F w0=.78f*(1-cl(y,0,1));F x=q.x-.15f;F u=w0>0?cl(x/w0,0,1):0;F z=q.z-bl*4*u*(1-u)*(1-cl(y,0,1))*1.15f;F ds=fmaxf(fmaxf(fabsf(z)-.008f,fmaxf(-x,(x-w0)*.9f)),fmaxf(-y,y-1)*1.85f)*.42f;if(ds<o){o=ds;*m=5;}}return o;}
static int hit(V o,V d,F mxt,F*T_,int*m){/* only inside a ball around the boat */V c=su(ad(BO,v(0,BY+1.1f,0)),o);F b=dt(c,d),q=dt(c,c)-b*b;if(q>3.6f||b<0)return 0;F h=sqrtf(3.6f-q),t=fmaxf(b-h,0),e=fminf(b+h,mxt);for(int i=0;i<300&&t<e;i++){F s=bd(ad(o,mu(d,t)),m);if(s<.0012f){*T_=t;return 1;}t+=s;}return 0;}
static V bn(V p){F e=.003f;int m;F a=bd(v(p.x+e,p.y-e,p.z-e),&m),b=bd(v(p.x-e,p.y-e,p.z+e),&m),c=bd(v(p.x-e,p.y+e,p.z-e),&m),d=bd(v(p.x+e,p.y+e,p.z+e),&m);return nr(v(a-b-c+d,-a-b+c+d,-a+b-c+d));}
static V bshade(V p,V d,int m){V n=bn(p);int mm;bd(p,&mm);V q=LQ;V S=nr(ad(nr(SUN),v(.25f,.22f,0)));V N=n;if(dt(n,d)>0)N=mu(n,-1);F l=dt(N,S);
 V am=mv(v(.30f,.24f,.36f),v(.50f,.50f,.78f),.5f+.5f*N.y);am=ad(am,mu(v(.55f,.26f,.16f),.45f*cl(.5f+.9f*N.x,0,1)));
 V al=m==2?mv(v(.040f,.065f,.17f),v(.90f,.87f,.83f),ss(.075f,.090f,q.y-.05f*q.x*q.x)):m==3?v(.35f,.24f,.17f):v(.95f,.92f,.88f);
 if(m==2){F e=ss(.24f,.255f,q.y-.10f*q.x*q.x);al=mv(al,v(.52f,.30f,.17f),e*ss(.6f,.9f,n.y));/* a wooden deck */}
 V c=ml(al,ad(mu(am,.90f),mu(v(1.f,.60f,.34f),1.5f*fmaxf(l,0))));
 if(m>=4){F y=(q.y-.42f)/.43f;F sm=ss(.040f,.012f,fabsf(y-roundf(y)));c=mu(c,1-.16f*sm);/* seams */F ed=m==4?ss(.10f,0,.06f-q.x):ss(.10f,0,q.x-.15f);c=mu(c,1-.20f*ed);c=ad(c,ml(al,mu(v(1.f,.52f,.28f),.55f*cl(.35f-l,0,1)*(1-.5f*sm))));c=mu(c,.80f+.24f*cl((q.y-.4f)/2.2f,0,1));}return c;}
static F map(V p,int*m){*m=0;return 9;}static V shade(V p,V n,V d,int m,F t){return v(0,0,0);}
static V view(F X,F Y){V d=nr(ad(CF,ad(mu(CR,(X-CX)/FO),mu(CU,-(Y-CY)/FO))));V o=CO;V S=nr(SUN);F tb;int bm;
 F tw=1e9f;if(d.y<-.0004f){F hi=.55f,t=(o.y-hi)/-d.y;F lo=(o.y+.6f)/-d.y;if(t<0)t=0;if(t<400){F st=(lo-t)/46;F pv=t;int ok=0;for(int i=0;i<48;i++){V p=ad(o,mu(d,t));F px=t/FO/fmaxf(-d.y,.05f)*.5f;F h=p.y-sea(p.x,p.z,px,22,0,0,0);if(h<0){F a=pv,b=t;for(int j=0;j<7;j++){F q=.5f*(a+b);V r=ad(o,mu(d,q));if(r.y-sea(r.x,r.z,px,22,0,0,0)<0)b=q;else a=q;}t=b;ok=1;break;}pv=t;t+=fmaxf(st,h*.45f);}tw=ok?t:lo;}else tw=o.y/-d.y;}
 if(hit(o,d,fminf(tw+.25f,60),&tb,&bm)&&tb<tw)return bshade(ad(o,mu(d,tb)),d,bm);
 if(tw>1e8f)return sky(d,0);
 V p=ad(o,mu(d,tw));F gx,gz,ro;F px=tw/FO/fmaxf(-d.y,.05f)*.5f;sea(p.x,p.z,px,NW,&gx,&gz,&ro);V n=nr(v(-gx,1,-gz));F co=fmaxf(-dt(d,n),.02f);V R=su(d,mu(n,2*dt(d,n)));R.y=fabsf(R.y)+.35f*sqrtf(ro);R=nr(R);
 F fr=.02f+.98f*powf(1-co,5)*(1/(1+9*sqrtf(ro)));V c;F th;if(hit(ad(p,mu(R,.02f)),R,60,&th,&bm))c=bshade(ad(p,mu(R,th)),R,bm);else c=sky(R,-1);
 {F dx=atan2f(R.x,-R.z)-atan2f(S.x,-S.z);F st=.55f+.9f*vn(p.x*1.3f,p.z*2.6f+TT*.9f)*vn(p.x*.5f+9,p.z*7.f);c=ad(c,mu(v(1.f,.62f,.30f),(1-ss(.0f,.5f,A))*.95f*expf(-dx*dx/(2*.030f*.030f*(1+R.y*9)))*expf(-R.y/.115f)*st));F k=dt(R,S);F w=.0024f+.55f*ro;c=ad(c,mu(v(1.f,.66f,.36f),(.010f/w)*.16f*expf(-(1-k)/w)));}
 V deep=mv(v(.010f,.045f,.125f),v(.045f,.135f,.27f),cl(.30f+(p.y)*1.3f,0,1));deep=ad(deep,mu(v(.16f,.17f,.20f),.25f*cl(.5f-dt(n,nr(v(S.x,0,S.z)))*1.2f,0,1)*A));V w=mv(deep,c,cl(mx(powf(fr,.50f),fr*1.06f,ss(0,.35f,A)),0,1));
 {F X_=p.x-BO.x,Z_=p.z-BO.z;if(X_*X_+Z_*Z_<4.f){int mm;F D=bd(p,&mm);if(mm==2){F nz=vn(p.x*9+1.1f*sinf(6.2832f/13.4f*3*TT),p.z*9)*.6f+vn(p.x*23,p.z*23+1.4f*cosf(6.2832f/13.4f*4*TT))*.4f;F fo=ss(.30f,.02f,D+.34f*(nz-.35f))*ss(.10f,.7f,A);w=mu(w,1-.45f*ss(.11f,.0f,D));w=mv(w,v(.80f,.70f,.72f),.68f*fo);}}}
 F fog=1-expf(-tw/260);w=mv(w,sky(nr(v(d.x,.004f,d.z)),-1),fog*.75f);return w;}
static unsigned char*GS;
static F rr(F x,F y,F hx,F hy,F r){F a=fabsf(x)-hx+r,b=fabsf(y)-hy+r;return hypotf(fmaxf(a,0),fmaxf(b,0))+fminf(fmaxf(a,b),0)-r;}
static V px(F X,F Y){V c=view(X,Y);{F a=(X-540)/330,b=(Y-1530)/135;c=mu(c,1-(.20f+.44f*A)*expf(-powf(a*a+b*b,1.4f)));}/* the slider: a clear bar with a white knob */F y=Y-1352,x=X-540;F d=rr(x,y,330,15,15);F kx=mx(-300,300,KN);if(d<1.5f){F f=x<kx?.80f:.20f;V g=ad(mu(c,1-f*.72f),v(f*.80f,f*.80f,f*.82f));c=mv(c,g,ss(1.f,-1.f,d));}F r=hypotf(x-kx,y);F sh=expf(-powf(fmaxf(hypotf(x-kx,y-9)-38,0)/20,2))*.30f;if(r>42)c=mu(c,1-sh*ss(300,60,r));if(r<45){F l=.90f+.09f*cl(-y/44,-1,1);V k=v(l,l*.985f,l*.97f);c=mv(c,k,ss(44.f,42.5f,r));}return c;}
static void set(F t){TT=t;A=1-ease((t-.15f)/6.1f)*(1-ease((t-8.2f)/4.9f));HE=-.30f*A*(1+.18f*sinf(6.2832f/13.4f*7*t));KN=mx(.03f,.97f,A);F a,b,r;BY=.95f*sea(BO.x,BO.z,.4f,14,&a,&b,&r)-.02f-.085f*A;BR=-a*.80f;BP=b*.6f;cam(v(0,2.5f,0),v(0,2.32f,-15.f),1500);CY=745;}
static F TB[W*H*3];
static void out2(unsigned char*o,int fi){F lt=ss(.42f,.60f,A),st=1-ss(.22f,.42f,A);
 #pragma omp parallel for
 for(int i=0;i<W*H;i++){int y=i/W,x=i%W;F q=0;if(y>=1420&&y<1530)q=GS[(y-1420)*W+x]/255.f;if(y>=1530&&y<1620)q=.86f*(lt*GS[(y-1530+110)*W+x]+st*GS[(y-1530+200)*W+x])/255.f;for(int k=0;k<3;k++){F z=mx(tmo(B[i*3+k]),1,q);z+=(hs(x+k*7+fi*13,y)-.5f)/140;o[i*3+k]=cl(z*255+.5f,0,255);}}}
static void go(F t,unsigned char*o,int fi,int sp){set(t);
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){int n=sp;V s=v(0,0,0);for(int q=0;q<n*n;q++){V c=px(x+(q%n+.5f)/n,y+(q/n+.5f)/n);s=ad(s,v(fminf(c.x,2.2f),fminf(c.y,2.2f),fminf(c.z,2.2f)));}F*p=B+(y*W+x)*3;p[0]=s.x/(n*n);p[1]=s.y/(n*n);p[2]=s.z/(n*n);}
 out2(o,fi);}
int main(int c,char**g){waves();GS=malloc(W*300);FILE*f=fopen("sea.raw","rb");if(fread(GS,1,W*300,f)<W*300)return 1;unsigned char*o=malloc(W*H*3);if(atof(g[1])<0)for(int i=0;i<402;i++){go(i/30.f,o,i,2);fwrite(o,1,W*H*3,stdout);}else for(int i=1;i<c;i++){go(atof(g[i]),o,i,2);fwrite(o,1,W*H*3,stdout);}}
