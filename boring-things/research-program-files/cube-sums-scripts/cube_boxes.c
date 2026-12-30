/* For every pair of cube sides a < b up to LIMIT find the box with whole number sides
   x <= y <= z and x*y*z = a^3 + b^3 that is closest to a cube (smallest z/x and then
   smallest surface). Print the best pairs overall and the best pairs whose sides share
   no common factor. The program also prints a SPREAD line for every pair whose box with
   the smallest gap between its longest and shortest side has a gap of at most 2. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned long long u64;
static int *spf; static int SPF_N;
static void sieve(int n){ SPF_N=n; spf=calloc(n+1,sizeof(int)); for(int i=2;i<=n;i++) if(!spf[i]) for(long j=i;j<=n;j+=i) if(!spf[j]) spf[j]=i; }
static int addf(u64 v, u64 *p, int *e, int k){
  while(v>1){ int q=spf[v]; int c=0; while(v%q==0){v/=q;c++;}
    int f=-1; for(int i=0;i<k;i++) if(p[i]==(u64)q){f=i;break;}
    if(f<0){p[k]=q;e[k]=c;k++;} else e[f]+=c; }
  return k; }
static u64 divs[200000]; static int nd;
static void gen(u64 *p,int *e,int k){ nd=1; divs[0]=1;
  for(int i=0;i<k;i++){ int cur=nd; u64 m=1; for(int t=1;t<=e[i];t++){ m*=p[i]; for(int j=0;j<cur;j++) divs[nd++]=divs[j]*m; } } }
static int cmpu(const void*a,const void*b){ u64 x=*(u64*)a,y=*(u64*)b; return x<y?-1:x>y; }
static u64 gcd(u64 a,u64 b){ while(b){u64 t=a%b;a=b;b=t;} return a; }
typedef struct { double r; u64 area; int a,b; u64 x,y,z; } Rec;
#define TOP 60
static Rec all[TOP], prim[TOP]; static int na=0,np=0;
static void ins(Rec *L,int *n,Rec v){ int i=*n; if(i<TOP) (*n)++; else { if(v.r>L[TOP-1].r || (v.r==L[TOP-1].r && v.area>=L[TOP-1].area)) return; i=TOP-1; }
  while(i>0 && (L[i-1].r>v.r || (L[i-1].r==v.r && L[i-1].area>v.area))){ L[i]=L[i-1]; i--; } L[i]=v; }
int main(int argc,char**argv){
  int LIMIT=atoi(argv[1]);
  sieve(3*LIMIT*LIMIT+10);
  long hist[8]={0}; double cut[8]={1.01,1.02,1.05,1.1,1.25,1.5,2,1e18};
  for(int a=1;a<=LIMIT;a++) for(int b=a+1;b<=LIMIT;b++){
    u64 N=(u64)a*a*a+(u64)b*b*b;
    u64 p[64]; int e[64]; int k=0;
    k=addf(a+b,p,e,k); k=addf((u64)a*a-(u64)a*b+(u64)b*b,p,e,k);
    gen(p,e,k); qsort(divs,nd,sizeof(u64),cmpu);
    double best=1e300; u64 barea=0,bx=0,by=0,bz=0;
    for(int i=0;i<nd;i++){ u64 x=divs[i]; if((double)x*x*x>(double)N+0.5) break;
      u64 M=N/x;
      for(int j=i;j<nd;j++){ u64 y=divs[j]; if((double)y*y>(double)M+0.5) break; if(M%y) continue; u64 z=M/y;
        double r=(double)z/(double)x; u64 area=2*(x*y+y*z+x*z);
        if(r<best-1e-15 || (fabs(r-best)<1e-15 && area<barea)){best=r;barea=area;bx=x;by=y;bz=z;} } }
    /* also look for the box with the smallest spread between longest and shortest side */
    u64 bs=~0ULL, sx=0,sy=0,sz=0;
    for(int i=0;i<nd;i++){ u64 x=divs[i]; if((double)x*x*x>(double)N+0.5) break; u64 M=N/x;
      for(int j=i;j<nd;j++){ u64 y=divs[j]; if((double)y*y>(double)M+0.5) break; if(M%y) continue; u64 z=M/y;
        if(z-x<bs){bs=z-x;sx=x;sy=y;sz=z;} } }
    if(bs<=2) printf("SPREAD %llu %d %d %llu %llu %llu %s\n",bs,a,b,sx,sy,sz,gcd(a,b)==1?"noshared":"shared");
    Rec v={best,barea,a,b,bx,by,bz}; ins(all,&na,v);
    if(gcd(a,b)==1) ins(prim,&np,v);
    for(int t=0;t<8;t++) if(best<=cut[t]){hist[t]++;break;}
  }
  printf("LIMIT %d\n",LIMIT);
  printf("ALL\n"); for(int i=0;i<na;i++) printf("%.6f %d %d %llu %llu %llu\n",all[i].r,all[i].a,all[i].b,all[i].x,all[i].y,all[i].z);
  printf("PRIMITIVE\n"); for(int i=0;i<np;i++) printf("%.6f %d %d %llu %llu %llu\n",prim[i].r,prim[i].a,prim[i].b,prim[i].x,prim[i].y,prim[i].z);
  printf("HIST");for(int t=0;t<8;t++) printf(" %ld",hist[t]); printf("\n");
  return 0; }
