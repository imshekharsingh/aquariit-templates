// ink let into still water: a fluid solve on a staggered grid carrying many fine grains of ink; each frame saved as light + thickness
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <omp.h>
#define NX 120
#define NY 156
#define NZ 120
#define H 12.f
#define ID(i,j,k) ((k)*NY*NX+(j)*NX+(i))
#define N (NX*NY*NZ)
#define PW 1080
#define PH 1404
static float *u,*v,*w,*u1,*v1,*w1,*p,*dv,*D,*tmp;
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;}
static inline float smp(float*f,float x,float y,float z){x=cl(x,0,NX-1.001f);y=cl(y,0,NY-1.001f);z=cl(z,0,NZ-1.001f);int i=x,j=y,k=z;float a=x-i,b=y-j,c=z-k;float*q=f+ID(i,j,k);
 #define L(q) ((q)[0]*(1-a)*(1-b)+(q)[1]*a*(1-b)+(q)[NX]*(1-a)*b+(q)[NX+1]*a*b)
 return L(q)*(1-c)+L(q+NX*NY)*c;}
static inline void vel(float x,float y,float z,float*a,float*b,float*c){*a=smp(u,x,y-.5f,z-.5f);*b=smp(v,x-.5f,y,z-.5f);*c=smp(w,x-.5f,y-.5f,z);} // grid units
static void adv(float*o,float*f,float ox,float oy,float oz,float dt){
 #pragma omp parallel for
 for(int k=0;k<NZ;k++)for(int j=0;j<NY;j++)for(int i=0;i<NX;i++){float x=i+ox,y=j+oy,z=k+oz,a,b,c,a2,b2,c2;vel(x,y,z,&a,&b,&c);vel(x-.5f*dt*a,y-.5f*dt*b,z-.5f*dt*c,&a2,&b2,&c2);float X=x-dt*a2-ox,Y=y-dt*b2-oy,Z=z-dt*c2-oz;float s=smp(f,X,Y,Z);
  // sharpen: undo half of the error of a round trip
  float a3,b3,c3;vel(X+ox,Y+oy,Z+oz,&a3,&b3,&c3);(void)a3;tmp[ID(i,j,k)]=s;}
 #pragma omp parallel for
 for(int k=0;k<NZ;k++)for(int j=0;j<NY;j++)for(int i=0;i<NX;i++){float x=i+ox,y=j+oy,z=k+oz,a,b,c;vel(x,y,z,&a,&b,&c);float bk=smp(tmp,i+dt*a,j+dt*b,k+dt*c);int q=ID(i,j,k);float r=tmp[q]+.5f*(f[q]-bk);
  float X=i-dt*a,Y=j-dt*b,Z=k-dt*c;int I=cl(X,0,NX-2),J=cl(Y,0,NY-2),K=cl(Z,0,NZ-2);float lo=1e9,hi=-1e9;for(int e=0;e<8;e++){float g=f[ID(I+(e&1),J+((e>>1)&1),K+(e>>2))];if(g<lo)lo=g;if(g>hi)hi=g;}o[q]=cl(r,lo,hi);}
}
static unsigned rs=1;static inline float rnd(unsigned*s){*s=*s*1664525u+1013904223u;return(*s>>8)/16777216.f;}
int main(int c,char**a){long M=atof(a[1])*1e6;int F=atoi(a[2]);float strength=c>3?atof(a[3]):1;
 u=calloc(N,4);v=calloc(N,4);w=calloc(N,4);u1=calloc(N,4);v1=calloc(N,4);w1=calloc(N,4);p=calloc(N,4);dv=calloc(N,4);D=calloc(N,4);tmp=calloc(N,4);
 float*P=malloc(M*12);long n=0;const float tx=NX*.5f,ty=3.f,tz=NZ*.5f;const float dt=1/60.f;
 // a trace of older movement in the water, so the cloud doesn't fall as a perfect ring
 for(int m=0;m<26;m++){unsigned s=m*7919+13;float kx=(rnd(&s)-.5f)*.34f,ky=(rnd(&s)-.5f)*.34f,kz=(rnd(&s)-.5f)*.34f,ph=rnd(&s)*6.28f,A=3.2f;float ax=(rnd(&s)-.5f),ay=(rnd(&s)-.5f),az=(rnd(&s)-.5f);float cx=ay*kz-az*ky,cy=az*kx-ax*kz,cz=ax*ky-ay*kx;float l=sqrtf(cx*cx+cy*cy+cz*cz)+1e-6f;for(int k=0;k<NZ;k++)for(int j=0;j<NY;j++)for(int i=0;i<NX;i++){float q=A*cosf(kx*i+ky*j+kz*k+ph)/l;int e=ID(i,j,k);u[e]+=q*cx;v[e]+=q*cy;w[e]+=q*cz;}}
 const int G=2,gx=NX*G,gy=NY*G,gz=NZ*G;long GN=(long)gx*gy*gz;float*R=malloc(GN*4),*Tl=malloc(GN*4),*Ac=malloc(GN*4),*R2=malloc(GN*4);
 float*im=malloc(PW*PH*4*sizeof(float));const int LW[4]={1080,540,270,135},LH[4]={1404,702,351,176};size_t LO[5]={0};for(int l=0;l<4;l++)LO[l+1]=LO[l]+(size_t)LW[l]*LH[l]*4;int nt=omp_get_max_threads();float*ims=malloc(nt*LO[4]*4);
 for(int f=0;f<F;f++){float t=f*dt;
  // the squeeze: quick push, easing off
  float q=t<.10f?t/.10f:t<1.25f?1-.55f*(t-.10f)/1.15f:fmaxf(0,.45f*(1-(t-1.25f)/.25f));float wob=1+.25f*sinf(t*23)+.18f*sinf(t*41+1);
  long add=(long)(M*dt/1.02f*q);if(n+add>M)add=M-n;
  #pragma omp parallel
  {unsigned s=f*131+omp_get_thread_num()*7717+5;for(int z=0;z<9;z++)rnd(&s);
   #pragma omp for
   for(long i=n;i<n+add;i++){float r=2.7f*sqrtf(rnd(&s)),h=6.28318f*rnd(&s);P[i*3]=tx+r*cosf(h);P[i*3+1]=ty+rnd(&s)*1.6f;P[i*3+2]=tz+r*sinf(h);}}
  n+=add;
  // ink weight on the grid
  memset(D,0,N*4);
  for(int th=0;th<1;th++){
   #pragma omp parallel for schedule(static)
   for(int part=0;part<nt;part++){ /* slabs of z, each thread keeps its own */ int z0=part*NZ/nt,z1=(part+1)*NZ/nt;for(long i=0;i<n;i+=3){int k=P[i*3+2];if(k<z0||k>=z1)continue;int I=P[i*3],J=P[i*3+1];D[ID(I,J,k)]+=3;}}}
  float per=M/9000.f; 
  adv(u1,u,0,.5f,.5f,dt);adv(v1,v,.5f,0,.5f,dt);adv(w1,w,.5f,.5f,0,dt);float*x_;x_=u;u=u1;u1=x_;x_=v;v=v1;v1=x_;x_=w;w=w1;w1=x_;
  #pragma omp parallel for
  for(int k=1;k<NZ-1;k++)for(int j=1;j<NY-1;j++)for(int i=1;i<NX-1;i++){int e=ID(i,j,k);float d=(D[e]+D[e-NX])*.5f/per;v[e]+=dt*420*strength*(d/(1+.35f*d));
   float dx=i+.5f-tx,dz=k+.5f-tz,r2=dx*dx+dz*dz;if(j<8&&r2<20){float g=expf(-r2/9.f)*q;v[e]+=(170*strength*wob*q-v[e])*g;u[e]+=g*6*sinf(t*17+k);w[e]+=g*6*cosf(t*19+i);}}
  // swirl kept alive
  #pragma omp parallel for
  for(int k=1;k<NZ-1;k++)for(int j=1;j<NY-1;j++)for(int i=1;i<NX-1;i++){int e=ID(i,j,k);float ox=(w[e+NX]-w[e-NX]-v[e+NX*NY]+v[e-NX*NY])*.5f,oy=(u[e+NX*NY]-u[e-NX*NY]-w[e+1]+w[e-1])*.5f,oz=(v[e+1]-v[e-1]-u[e+NX]+u[e-NX])*.5f;tmp[e]=sqrtf(ox*ox+oy*oy+oz*oz);u1[e]=ox;v1[e]=oy;w1[e]=oz;}
  #pragma omp parallel for
  for(int k=2;k<NZ-2;k++)for(int j=2;j<NY-2;j++)for(int i=2;i<NX-2;i++){int e=ID(i,j,k);float a_=tmp[e+1]-tmp[e-1],b_=tmp[e+NX]-tmp[e-NX],c_=tmp[e+NX*NY]-tmp[e-NX*NY],l=1/sqrtf(a_*a_+b_*b_+c_*c_+1e-3f)*dt*5.f;a_*=l;b_*=l;c_*=l;u[e]+=b_*w1[e]-c_*v1[e];v[e]+=c_*u1[e]-a_*w1[e];w[e]+=a_*v1[e]-b_*u1[e];}
  // walls, then make it divergence free
  #pragma omp parallel for
  for(int k=0;k<NZ;k++)for(int j=0;j<NY;j++)for(int i=0;i<NX;i++){int e=ID(i,j,k);if(i==0)u[e]=0;if(j==0)v[e]=0;if(k==0)w[e]=0;}
  #define U(i,j,k) ((i)>=NX?0:u[ID(i,j,k)])
  #define V_(i,j,k) ((j)>=NY?0:v[ID(i,j,k)])
  #define W_(i,j,k) ((k)>=NZ?0:w[ID(i,j,k)])
  #pragma omp parallel for
  for(int k=0;k<NZ;k++)for(int j=0;j<NY;j++)for(int i=0;i<NX;i++)dv[ID(i,j,k)]=U(i+1,j,k)-u[ID(i,j,k)]+V_(i,j+1,k)-v[ID(i,j,k)]+W_(i,j,k+1)-w[ID(i,j,k)];
  for(int it=0;it<70;it++)for(int rb=0;rb<2;rb++)
   #pragma omp parallel for
   for(int k=0;k<NZ;k++)for(int j=0;j<NY;j++)for(int i=(j+k+rb)&1;i<NX;i+=2){int e=ID(i,j,k);float s=0,m=0;if(i>0)s+=p[e-1],m++;if(i<NX-1)s+=p[e+1],m++;if(j>0)s+=p[e-NX],m++;if(j<NY-1)s+=p[e+NX],m++;if(k>0)s+=p[e-NX*NY],m++;if(k<NZ-1)s+=p[e+NX*NY],m++;p[e]+=1.85f*((s-dv[e])/m-p[e]);}
  #pragma omp parallel for
  for(int k=0;k<NZ;k++)for(int j=0;j<NY;j++)for(int i=0;i<NX;i++){int e=ID(i,j,k);if(i)u[e]-=p[e]-p[e-1];if(j)v[e]-=p[e]-p[e-NX];if(k)w[e]-=p[e]-p[e-NX*NY];}
  #pragma omp parallel for
  for(long i=0;i<n;i++){float*g=P+i*3,x,y,z,x2,y2,z2;vel(g[0],g[1],g[2],&x,&y,&z);vel(g[0]+.5f*dt*x,g[1]+.5f*dt*y,g[2]+.5f*dt*z,&x2,&y2,&z2);g[0]=cl(g[0]+dt*x2,.01f,NX-.02f);g[1]=cl(g[1]+dt*y2,.01f,NY-.02f);g[2]=cl(g[2]+dt*z2,.01f,NZ-.02f);}
  if(c>4){int ok=0;for(int z=4;z<c;z++)ok|=atoi(a[z])==f;if(!ok)continue;}
  // light: how much reaches each place from above, and how much of it can be seen from the front
  memset(R,0,GN*4);
  #pragma omp parallel for schedule(static)
  for(int part=0;part<nt;part++){int z0=part*gz/nt,z1=(part+1)*gz/nt;for(long i=0;i<n;i++){int k=P[i*3+2]*G;if(k<z0||k>=z1)continue;int I=P[i*3]*G,J=P[i*3+1]*G;R[((long)k*gy+J)*gx+I]+=1;}}
  float sg=.9f*9000000.f/M*.30f; // light lost per grain in a cell
  #pragma omp parallel for
  for(int k=0;k<gz;k++)for(int j=0;j<gy;j++)for(int i=0;i<gx;i++){long e=((long)k*gy+j)*gx+i;float s=2*R[e],m=2;if(i)s+=R[e-1],m++;if(i<gx-1)s+=R[e+1],m++;if(j)s+=R[e-gx],m++;if(j<gy-1)s+=R[e+gx],m++;if(k)s+=R[e-(long)gx*gy],m++;if(k<gz-1)s+=R[e+(long)gx*gy],m++;s=s/m*sg;R2[e]=s/(1+s/1.1f);}
  for(int ps=0;ps<2;ps++){
  #pragma omp parallel for
  for(int k=1;k<gz-1;k++)for(int j=1;j<gy-1;j++)for(int i=1;i<gx-1;i++){long e=((long)k*gy+j)*gx+i;R[e]=(2*R2[e]+R2[e-1]+R2[e+1]+R2[e-gx]+R2[e+gx]+R2[e-(long)gx*gy]+R2[e+(long)gx*gy])/8;}float*q_=R;R=R2;R2=q_;}
  #pragma omp parallel for
  for(int j=0;j<gy;j++)for(int i=0;i<gx;i++){float s=0;for(int k=0;k<gz;k++){long e=((long)k*gy+j)*gx+i;s+=R2[e]*.5f;Ac[e]=s;s+=R2[e]*.5f;}}
  for(int j=0;j<gy;j++){
   #pragma omp parallel for
   for(int k=0;k<gz;k++)for(int i=0;i<gx;i++){long e=((long)k*gy+j)*gx+i;float s=0;if(j){float X=i-.62f,Z=k-.55f;if(X>=0&&Z>=0&&X<gx-1&&Z<gz-1){int I=X,K=Z;float fx=X-I,fz=Z-K;long b=((long)K*gy+j-1)*gx+I,d=b+(long)gx*gy;s=(Tl[b]*(1-fx)+Tl[b+1]*fx)*(1-fz)+(Tl[d]*(1-fx)+Tl[d+1]*fx)*fz;}}Tl[e]=s+R2[e]*1.29f;}}
  memset(ims,0,nt*LO[4]*4);
  #pragma omp parallel
  {float*O=ims+omp_get_thread_num()*LO[4];
   #pragma omp for schedule(static)
   for(long i=0;i<n;i++){float*g=P+i*3;float qx=cl(g[0]*G-.5f,1,gx-3),qy=cl(g[1]*G-.5f,1,gy-3),qz=cl(g[2]*G-.5f,1,gz-3);float X=(g[0]-NX*.5f)*H+540,Y=g[1]*H;if(X<-40||Y<0||X>PW+40||Y>PH+40)continue;
    int ix=qx,iy=qy,iz=qz;float ax=qx-ix,ay=qy-iy,az=qz-iz;const long sy=gx,sz=(long)gx*gy;long b0=iz*sz+iy*sy+ix;float ac=0,tl=0,ro=0,nx=0,ny=0,nz=0;
    for(int z=0;z<8;z++){float q_=(z&1?ax:1-ax)*(z&2?ay:1-ay)*(z&4?az:1-az);long b=b0+(z&1)+((z>>1)&1)*sy+(z>>2)*sz;ac+=q_*Ac[b];tl+=q_*Tl[b];ro+=q_*R2[b];nx+=q_*(R2[b-1]-R2[b+1]);ny+=q_*(R2[b-sy]-R2[b+sy]);nz+=q_*(R2[b-sz]-R2[b+sz]);}
    float vis=expf(-fminf(ac*.8f,22));float li=.80f*expf(-tl*.30f)+.20f*expf(-tl*.055f);float nl=1/sqrtf(nx*nx+ny*ny+nz*nz+1e-4f);li=cl(li+.30f*(.35f+.65f*expf(-tl*.12f))*cl((-nx*.50f-ny*.62f-nz*.60f)*nl,0,1),0,1);float rim=cl((nx*.78f+ny*.10f-nz*.52f)*nl,0,1);
    // thin ink spreads each grain wider, thick ink keeps it fine
    float sp=.62f*H*.5f/cbrtf(ro/sg+.02f);float lv=cl(log2f(sp/.9f),0,2.999f);int l0=lv;float lf=lv-l0;
    for(int e=0;e<2;e++){int l=l0+e;float wt=e?lf:1-lf;if(wt<.01f)continue;float sc=1.f/(1<<l),x=X*sc-.5f,y=Y*sc-.5f;int I=floorf(x),J=floorf(y);if(I<0||J<0||I>=LW[l]-1||J>=LH[l]-1)continue;float fx=x-I,fy=y-J;wt*=sc*sc;float*o=O+LO[l]+((size_t)J*LW[l]+I)*4;
     for(int z=0;z<4;z++){float q_=wt*(z&1?fx:1-fx)*(z&2?fy:1-fy);float*d=o+((z&1)+(z>>1)*(size_t)LW[l])*4;d[0]+=q_;d[1]+=q_*vis;d[2]+=q_*vis*li;d[3]+=q_*vis*rim;}}}
   #pragma omp for schedule(static)
   for(size_t i=0;i<LO[4];i++){float x=0;for(int th=0;th<nt;th++)x+=ims[th*LO[4]+i];ims[i]=x;}
  }
  static float*bl=0;if(!bl)bl=malloc(PW*PH*16);memset(im,0,PW*PH*16);
  for(int l=0;l<4;l++){float*q=ims+LO[l];int lw=LW[l],lh=LH[l];
   for(int ps=0;ps<(l?2:1);ps++){
   #pragma omp parallel for
   for(int y=0;y<lh;y++)for(int x=0;x<lw;x++){int a_=x?x-1:0,b_=x<lw-1?x+1:x;for(int e=0;e<4;e++)bl[((size_t)y*lw+x)*4+e]=.25f*q[((size_t)y*lw+a_)*4+e]+.5f*q[((size_t)y*lw+x)*4+e]+.25f*q[((size_t)y*lw+b_)*4+e];}
   #pragma omp parallel for
   for(int y=0;y<lh;y++){int a_=y?y-1:0,b_=y<lh-1?y+1:y;for(int x=0;x<lw*4;x++)q[(size_t)y*lw*4+x]=.25f*bl[(size_t)a_*lw*4+x]+.5f*bl[(size_t)y*lw*4+x]+.25f*bl[(size_t)b_*lw*4+x];}}
   #pragma omp parallel for
   for(int y=0;y<PH;y++)for(int x=0;x<PW;x++){float X=cl((x+.5f)/(1<<l)-.5f,0,lw-1.001f),Y=cl((y+.5f)/(1<<l)-.5f,0,lh-1.001f);int I=X,J=Y;float fx=X-I,fy=Y-J;float*a_=q+((size_t)J*lw+I)*4;for(int e=0;e<4;e++)im[((size_t)y*PW+x)*4+e]+=((a_[e]*(1-fx)+a_[4+e]*fx)*(1-fy)+(a_[lw*4+e]*(1-fx)+a_[lw*4+4+e]*fx)*fy)*sg*.5f;}}
  char nm[64];sprintf(nm,"fr/%04d.f",f);FILE*o=fopen(nm,"wb");static _Float16 hb[PW*PH*3];for(int i=0;i<PW*PH;i++){float*q=im+(size_t)i*4;hb[i*3]=q[0];hb[i*3+1]=q[2]/(q[1]+1e-6f);hb[i*3+2]=q[3]/(q[1]+1e-6f);}fwrite(hb,2,PW*PH*3,o);fclose(o);float mv=0;for(int i=0;i<N;i++)if(fabsf(v[i])>mv)mv=fabsf(v[i]);fprintf(stderr,"%d n=%ld vmax=%.0f thick=%.1f\n",f,n,mv,(double)im[(PH/3*PW+PW/2)*4]);}
}
