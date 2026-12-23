/* Who gets to live behind a wall? A small test of one rule in Gemini Neon 479.
   Every number here was picked before any results came in and none got changed after.
   Build: gcc -O3 -march=native wall.c -lm -o wall      Run: ./wall 4000 1479 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#define CAP 80
#define GENS 60
static uint64_t S[2];
static double U(void){uint64_t a=S[0],b=S[1];S[0]=b;a^=a<<23;S[1]=a^b^(a>>17)^(b>>26);return ((S[1]+b)>>11)*(1.0/9007199254740992.0);}
typedef struct{int g;double v,f;}C;
static int cmp(const void*a,const void*b){double x=((C*)a)->f,y=((C*)b)->f;return x<y?1:x>y?-1:0;}
/* wall: share of the best fed whose children are kept away from the violence.  harm: how much violence nearby hurts children.
   mix: 0 nobody has guilt  1 everybody does  2 half do at the start */
static void run(int worlds,double wall,double harm,int mix,double*pop,double*share,double*viol,double*alive,double*se){
  double P=0,G=0,G2=0,V=0;int nG=0,A=0;
  for(int w=0;w<worlds;w++){
    C a[CAP*8],b[CAP*8];int n=CAP;
    for(int i=0;i<n;i++){a[i].g=mix==2?(i&1):mix;a[i].v=0.3+0.6*U();}
    for(int t=0;t<GENS&&n>0;t++){
      for(int i=0;i<n;i++)a[i].f=1.0;
      double amb=0;
      for(int i=0;i<n;i++){
        if(U()<a[i].v&&n>1){int j=(int)(U()*(n-1));if(j>=i)j++;
          double take=a[j].f<0.5?a[j].f:0.5; a[j].f-=take; a[i].f+=0.8*take;   /* a fifth gets ruined in the fight */
          if(a[i].g)a[i].v*=0.5;                                               /* guilt: less likely next time */
        } else a[i].f+=0.2;                                                    /* a quiet day's extra gathering */
        amb+=a[i].v;}
      amb/=n;
      qsort(a,n,sizeof(C),cmp);
      int in=(int)(wall*n),m=0;
      for(int i=0;i<n;i++){
        double felt=i<in?0.1*amb:amb, keep=0.9*(1-harm*felt); if(keep<0)keep=0;
        double e=1.6*a[i].f; int k=(int)e; if(U()<e-k)k++;
        for(int c=0;c<k&&m<CAP*8;c++)if(U()<keep){b[m]=a[i];b[m].v+=0.1*(U()-0.5);if(b[m].v<0)b[m].v=0;if(b[m].v>1)b[m].v=1;m++;}}
      while(m>CAP){int j=(int)(U()*m);b[j]=b[--m];}
      for(int i=0;i<m;i++)a[i]=b[i]; n=m;}
    P+=n; if(n){A++;double g=0,v=0;for(int i=0;i<n;i++){g+=a[i].g;v+=a[i].v;}g/=n;v/=n;G+=g;G2+=g*g;V+=v;nG++;}
  }
  *pop=P/worlds;*alive=100.0*A/worlds;*share=nG?100*G/nG:0;*viol=nG?V/nG:0;*se=nG?196*sqrt((G2/nG-(G/nG)*(G/nG))/nG):0;}
int main(int c,char**v){int W=c>1?atoi(v[1]):4000;S[0]=c>2?atoi(v[2]):1479;S[1]=88172645463325252ULL;for(int i=0;i<50;i++)U();
  const char*N[3]={"nobody has guilt","everybody has guilt","half have it at the start"};
  double H[3]={0.4,0.8,1.0},L[3]={0,0.1,0.25};
  for(int h=0;h<3;h++){printf("\nharm to children from violence nearby: %.1f\n",H[h]);
    printf("%-10s %-28s %8s %8s %10s %8s %6s\n","wall","who","lasted%","pop","violence","guilt%","+-");
    for(int l=0;l<3;l++)for(int m=0;m<3;m++){double p,s,vi,al,se;run(W,L[l],H[h],m,&p,&s,&vi,&al,&se);
      printf("top %2.0f%%    %-28s %8.1f %8.1f %10.3f %8.1f %6.1f\n",L[l]*100,N[m],al,p,vi,s,se);}}
  return 0;}
