/* Sticky fluid test. A box of fluid cells (lattice Boltzmann method with 19 directions) with strips made of marker points that drag the fluid.
   usage: sticky NX NY NZ scale nu tip turns halftwists mode(0 spin 1 roll in place 2 slide with frozen shape) wind copies pitch pattern(0 same 1 checkerboard 2 random start) out */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <omp.h>
#define Q 19
static const int ex[Q]={0,1,-1,0,0,0,0,1,-1,1,-1,1,-1,1,-1,0,0,0,0},ey[Q]={0,0,0,1,-1,0,0,1,-1,-1,1,0,0,0,0,1,-1,1,-1},ez[Q]={0,0,0,0,0,1,-1,0,0,0,0,1,-1,-1,1,1,-1,-1,1};
static const float wt[Q]={1/3.f,1/18.f,1/18.f,1/18.f,1/18.f,1/18.f,1/18.f,1/36.f,1/36.f,1/36.f,1/36.f,1/36.f,1/36.f,1/36.f,1/36.f,1/36.f,1/36.f,1/36.f,1/36.f};
int NX,NY,NZ;
static inline float ph(float r){r=fabsf(r);if(r>=2)return 0;return r<1?(3-2*r+sqrtf(1+4*r-4*r*r))/8:(5-2*r-sqrtf(-7+12*r-4*r*r))/8;}
int main(int c,char**a){
  NX=atoi(a[1]);NY=atoi(a[2]);NZ=atoi(a[3]);double sc=atof(a[4]),nu=atof(a[5]),tip=atof(a[6]),turns=atof(a[7]);int k=atoi(a[8]),mode=atoi(a[9]);double wind=atof(a[10]);int NC=atoi(a[11]);double pitch=atof(a[12]);int pat=atoi(a[13]);FILE*fo=fopen(a[14],"wb");
  int dir=turns<0?-1:1;turns=fabs(turns);double Om=tip/(1.51*sc),T=2*M_PI/(Om>0?Om:1);if(tip<=0){Om=0;T=2*M_PI*1.51*sc/.05;}long steps=(long)(turns*T);
  size_t N=(size_t)NX*NY*NZ;float*f=aligned_alloc(64,(N*Q*4+63)/64*64),*g=aligned_alloc(64,(N*Q*4+63)/64*64),*rho=malloc(N*4),*u=malloc(N*12),*F=malloc(N*12);double*av=calloc(N*3,8);
  #pragma omp parallel for
  for(size_t i=0;i<N;i++){rho[i]=1;u[3*i]=wind;u[3*i+1]=u[3*i+2]=0;for(int q=0;q<Q;q++){float e=ex[q]*wind;f[q*N+i]=wt[q]*(1+3*e+4.5f*e*e-1.5f*wind*wind);}}
  double R=1.05,W=.46;int nv=(int)ceil(2*W*sc/.8)+1,nu_=(int)ceil(2*M_PI*(R+.2)*sc/.8);int M1=nv*nu_,S=NC*NC,M=M1*S;float*P=malloc(M*12),*V=malloc(M*12),*D=malloc(M*12),*dA=malloc(M*4);
  double cx[64],cy[64],sg[64],p0[64];srand(5);for(int s=0;s<S;s++){int i=s/NC,j=s%NC;cx[s]=NX/2.+(i-(NC-1)/2.)*pitch*sc;cy[s]=NY/2.+(j-(NC-1)/2.)*pitch*sc;sg[s]=dir*((pat==1&&((i+j)&1))?-1:1);p0[s]=pat==2?2*M_PI*rand()/RAND_MAX:0;}
  if(wind>0)for(int s=0;s<S;s++)cx[s]=NX*.38;
  #define NP 32
  float hdr[8]={NX,NY,NZ,steps,T,S,NP,Om};fwrite(hdr,4,8,fo);double om=1/(3*nu+.5);float w=om;
  for(long t=0;t<steps;t++){
    double ramp=t<T*.25?.5-.5*cos(M_PI*t/(T*.25)):1;static double ang=0;ang+=Om*ramp;
    #pragma omp parallel for
    for(size_t b=0;b<N;b+=NZ){float r[256],x[256],y[256],z[256];for(int j=0;j<NZ;j++)r[j]=x[j]=y[j]=z[j]=0;
      for(int q=0;q<Q;q++){const float*p=f+q*N+b;float ax=ex[q],ay=ey[q],az=ez[q];for(int j=0;j<NZ;j++){float e=p[j];r[j]+=e;x[j]+=ax*e;y[j]+=ay*e;z[j]+=az*e;}}
      for(int j=0;j<NZ;j++){size_t i=b+j;rho[i]=r[j];u[3*i]=x[j]/r[j];u[3*i+1]=y[j]/r[j];u[3*i+2]=z[j]/r[j];F[3*i]=F[3*i+1]=F[3*i+2]=0;}}
    double tot[4]={0},cor[3]={0};
    for(int s=0,m=0;s<S;s++){double A=sg[s]*ang+p0[s],O=sg[s]*Om*ramp;for(int i=0;i<nu_;i++)for(int j=0;j<nv;j++,m++){
      double U=2*M_PI*i/nu_+A,v=-W+2*W*j/(nv-1),h=k*(U-A)/2.,rr=R+v*cos(h),X=rr*cos(U),Y=rr*sin(U),Z=v*sin(h);
      double sx=-O*Y,sy=O*X,sz=0,hr=-k*O/2.,rx=-v*sin(h)*hr*cos(U),ry=-v*sin(h)*hr*sin(U),rz=v*cos(h)*hr;
      if(mode==1){sx=rx;sy=ry;sz=rz;}if(mode==2){U-=A;h=k*(U+p0[s]*0)/2.;rr=R+v*cos(h);X=rr*cos(U);Y=rr*sin(U);Z=v*sin(h);hr=-k*O/2.;sx=-O*Y+v*sin(h)*hr*cos(U);sy=O*X+v*sin(h)*hr*sin(U);sz=-v*cos(h)*hr;}
      P[3*m]=cx[s]+sc*X;P[3*m+1]=cy[s]+sc*Y;P[3*m+2]=NZ/2.+sc*Z;V[3*m]=sc*sx;V[3*m+1]=sc*sy;V[3*m+2]=sc*sz;dA[m]=2*M_PI*rr*sc/nu_*2*W*sc/(nv-1)*((j==0||j==nv-1)?.5:1);}}
    for(int it=0;it<3;it++){
      #pragma omp parallel for
      for(int m=0;m<M;m++){float s0=0,s1=0,s2=0;int x0=(int)floorf(P[3*m])-1,y0=(int)floorf(P[3*m+1])-1,z0=(int)floorf(P[3*m+2])-1;
        for(int i=0;i<4;i++){float wx=ph(P[3*m]-x0-i);int X=(x0+i+NX)%NX;for(int j=0;j<4;j++){float wy=wx*ph(P[3*m+1]-y0-j);int Y=(y0+j+NY)%NY;for(int l=0;l<4;l++){float ww=wy*ph(P[3*m+2]-z0-l);int Z=(z0+l+NZ)%NZ;size_t c=((size_t)X*NY+Y)*NZ+Z;s0+=ww*u[3*c];s1+=ww*u[3*c+1];s2+=ww*u[3*c+2];}}}
        D[3*m]=V[3*m]-s0;D[3*m+1]=V[3*m+1]-s1;D[3*m+2]=V[3*m+2]-s2;}
      for(int m=0;m<M;m++){int s=m/M1;float q=dA[m]*2.2f;/* push spread over about two cells of thickness */float d0=D[3*m]*q,d1=D[3*m+1]*q,d2=D[3*m+2]*q;tot[0]+=2*d0;tot[1]+=2*d1;tot[2]+=2*d2;tot[3]+=2*((P[3*m]-cx[s])*d1-(P[3*m+1]-cy[s])*d0);if(s==S-1){cor[0]+=2*d0;cor[1]+=2*d1;cor[2]+=2*d2;}
        int x0=(int)floorf(P[3*m])-1,y0=(int)floorf(P[3*m+1])-1,z0=(int)floorf(P[3*m+2])-1;
        for(int i=0;i<4;i++){float wx=ph(P[3*m]-x0-i);int X=(x0+i+NX)%NX;for(int j=0;j<4;j++){float wy=wx*ph(P[3*m+1]-y0-j);int Y=(y0+j+NY)%NY;for(int l=0;l<4;l++){float ww=wy*ph(P[3*m+2]-z0-l);int Z=(z0+l+NZ)%NZ;size_t c=((size_t)X*NY+Y)*NZ+Z;u[3*c]+=ww*d0;u[3*c+1]+=ww*d1;u[3*c+2]+=ww*d2;F[3*c]+=2*ww*d0;F[3*c+1]+=2*ww*d1;F[3*c+2]+=2*ww*d2;}}}}}
    /* probes: ring of 32 points in the middle plane at 2.2 units and time series of push and twist */
    float rec[7+NP];rec[0]=tot[0];rec[1]=tot[1];rec[2]=tot[2];rec[3]=tot[3];rec[4]=cor[0];rec[5]=cor[1];rec[6]=cor[2];
    for(int i=0;i<NP;i++){double th=2*M_PI*i/NP,x=cx[0]+2.2*sc*cos(th),y=cy[0]+2.2*sc*sin(th);int X=((int)floor(x)+NX)%NX,Y=((int)floor(y)+NY)%NY,Z=NZ/2;float fx=x-floor(x),fy=y-floor(y);
      #define RH(p,q) rho[((size_t)((p)%NX)*NY+(q)%NY)*NZ+Z]
      rec[7+i]=((1-fx)*(1-fy)*RH(X,Y)+fx*(1-fy)*RH(X+1,Y)+(1-fx)*fy*RH(X,Y+1)+fx*fy*RH(X+1,Y+1)-1)/3;}
    if(t%8==0)fwrite(rec,4,7+NP,fo);
    int last=t>=steps-(long)T;
    #pragma omp parallel for collapse(2)
    for(int x=0;x<NX;x++)for(int y=0;y<NY;y++){size_t b=((size_t)x*NY+y)*NZ;float r[256],a0[256],a1[256],a2[256],F0[256],F1[256],F2[256],uu[256],uF[256],o[256];
      for(int j=0;j<NZ;j++){size_t i=b+j;r[j]=rho[i];a0[j]=u[3*i];a1[j]=u[3*i+1];a2[j]=u[3*i+2];F0[j]=r[j]*F[3*i];F1[j]=r[j]*F[3*i+1];F2[j]=r[j]*F[3*i+2];uu[j]=1.5f*(a0[j]*a0[j]+a1[j]*a1[j]+a2[j]*a2[j]);uF[j]=a0[j]*F0[j]+a1[j]*F1[j]+a2[j]*F2[j];}
      if(last)for(int j=0;j<NZ;j++){size_t i=b+j;av[3*i]+=a0[j];av[3*i+1]+=a1[j];av[3*i+2]+=a2[j];}
      int xp=x+1==NX?0:x+1,xm=x?x-1:NX-1,yp=y+1==NY?0:y+1,ym=y?y-1:NY-1;
      for(int q=0;q<Q;q++){const float*p=f+q*N+b;float ax=ex[q],ay=ey[q],az=ez[q],W0=wt[q],S=(1-.5f*w)*wt[q];
        for(int j=0;j<NZ;j++){float e=ax*a0[j]+ay*a1[j]+az*a2[j],eF=ax*F0[j]+ay*F1[j]+az*F2[j];o[j]=p[j]-w*(p[j]-W0*r[j]*(1+3*e+4.5f*e*e-uu[j]))+S*(3*eF-3*uF[j]+9*e*eF);}
        int X=ex[q]>0?xp:ex[q]<0?xm:x,Y=ey[q]>0?yp:ey[q]<0?ym:y;float*d=g+q*N+((size_t)X*NY+Y)*NZ;
        if(ez[q]==0)memcpy(d,o,NZ*4);else if(ez[q]>0){memcpy(d+1,o,(NZ-1)*4);d[0]=o[NZ-1];}else{memcpy(d,o+1,(NZ-1)*4);d[NZ-1]=o[0];}}}
    if(wind>0)for(int x=0;x<2;x++)for(int y=0;y<NY;y++)for(int z=0;z<NZ;z++){size_t i=((size_t)x*NY+y)*NZ+z;for(int q=0;q<Q;q++){float e=ex[q]*wind;g[q*N+i]=wt[q]*(1+3*e+4.5f*e*e-1.5f*wind*wind);}}
    float*s=f;f=g;g=s;
  }
  float*o=malloc(N*12);for(size_t i=0;i<3*N;i++)o[i]=av[i]/(long)T;fwrite(o,4,3*N,fo);fclose(fo);return 0;}
