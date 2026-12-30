/* Which named shapes can appear as a piece after one or two full straight cuts through a triangle or a square (all sides 1)?
   Build: gcc -O3 -march=native -o named_pieces named_pieces.c -lm      Run: ./named_pieces
   The program tries every pair of marks on a list of spots (twelfths of a side plus spots tied to special angles) and names each piece. */
#include <stdio.h>
#include <math.h>
#include <string.h>
#define E 1e-9
typedef struct {double x,y;} P; typedef struct {int n; P p[12];} G;
static double D(P a,P b){return hypot(a.x-b.x,a.y-b.y);} static int eq(double a,double b){return fabs(a-b)<1e-7;}
static G clean(G g){G q={0};for(int i=0;i<g.n;i++)if(!q.n||D(g.p[i],q.p[q.n-1])>E)q.p[q.n++]=g.p[i];if(q.n>1&&D(q.p[0],q.p[q.n-1])<E)q.n--;
 G r={0};for(int i=0;i<q.n;i++){P a=q.p[(i+q.n-1)%q.n],b=q.p[i],c=q.p[(i+1)%q.n];if(fabs((b.x-a.x)*(c.y-b.y)-(b.y-a.y)*(c.x-b.x))>E)r.p[r.n++]=b;}if(r.n<3)r.n=0;return r;}
static G clip(G g,P A,P B,int s){G o={0};for(int i=0;i<g.n;i++){P p=g.p[i],q=g.p[(i+1)%g.n];double a=s*((B.x-A.x)*(p.y-A.y)-(B.y-A.y)*(p.x-A.x)),b=s*((B.x-A.x)*(q.y-A.y)-(B.y-A.y)*(q.x-A.x));
 if(a>-E)o.p[o.n++]=p;if((a>E&&b<-E)||(a<-E&&b>E)){double t=a/(a-b);o.p[o.n].x=p.x+t*(q.x-p.x);o.p[o.n++].y=p.y+t*(q.y-p.y);}}return clean(o);}
static const char*N[]={"triangle with 3 equal sides","right triangle with 2 equal sides","right triangle with 3 different sides","triangle with 2 equal sides and no right angle","triangle with 3 different sides and no right angle",
"square","rectangle","rhombus (4 equal sides and no right angle)","parallelogram","kite","trapezoid with 2 equal slanted sides","trapezoid with right angles","other trapezoid","other 4 sided piece",
"5 sided piece with a mirror line","other 5 sided piece","6 sided piece with a mirror line","6 sided piece with half-turn symmetry only","other 6 sided piece","regular 5 sided","regular 6 sided"};
#define K 21
static int mirror(G g){int n=g.n;double s[12],t[12];for(int i=0;i<n;i++)s[i]=D(g.p[i],g.p[(i+1)%n]),t[i]=D(g.p[(i+n-1)%n],g.p[(i+1)%n]);
 for(int k=0;k<n;k++){int ok=1;for(int i=0;i<n&&ok;i++){int j=((k-i)%n+n)%n;if(!eq(t[i],t[j]))ok=0;if(!eq(s[i],s[((k-i-1)%n+n)%n]))ok=0;}if(ok)return 1;}return 0;}
static int name(G g){int n=g.n;double s[12],c[12];int allS=1;for(int i=0;i<n;i++){s[i]=D(g.p[i],g.p[(i+1)%n]);P a=g.p[(i+n-1)%n],b=g.p[i],d=g.p[(i+1)%n];c[i]=((a.x-b.x)*(d.x-b.x)+(a.y-b.y)*(d.y-b.y))/D(a,b)/D(b,d);}
 for(int i=1;i<n;i++)if(!eq(s[i],s[0]))allS=0; int R=0;for(int i=0;i<n;i++)R+=fabs(c[i])<1e-7; int allA=1;for(int i=1;i<n;i++)if(!eq(c[i],c[0]))allA=0;
 if(n==3){int e=eq(s[0],s[1])||eq(s[1],s[2])||eq(s[0],s[2]);if(allS)return 0;if(R)return e?1:2;return e?3:4;}
 if(n==4){double cr[2];for(int i=0;i<2;i++){P a=g.p[i],b=g.p[i+1],d=g.p[(i+2)%4],e=g.p[(i+3)%4];cr[i]=fabs((b.x-a.x)*(e.y-d.y)-(b.y-a.y)*(e.x-d.x))/D(a,b)/D(d,e);}int p=(cr[0]<1e-7)+(cr[1]<1e-7);
  if(p==2){if(R==4)return allS?5:6;return allS?7:8;} if((eq(s[0],s[1])&&eq(s[2],s[3]))||(eq(s[1],s[2])&&eq(s[3],s[0])))return 9;
  if(p==1){int k=cr[0]<1e-7?1:0;if(R==2)return 11;return eq(s[k],s[k+2])?10:12;}return 13;}
 if(n==5){if(allS&&allA)return 19;return mirror(g)?14:15;} if(n==6){if(allS&&allA)return 20;if(mirror(g))return 16;int h=1;for(int i=0;i<3;i++)if(!eq(s[i],s[i+3])||!eq(c[i],c[i+3]))h=0;return h?17:18;}return -1;}
int main(){double sp[60];int m=0;for(int k=1;k<12;k++)sp[m++]=k/12.;double r2=sqrt(2),r3=sqrt(3);
 double ex[]={2-r3,r3-1,1/r3,1-1/r3,r2-1,2-r2,1/r2,1-1/r2,(r3-1)/2,(3-r3)/2,r3/2,1-r3/2,.31,.57,.83,.44};for(int i=0;i<16;i++)sp[m++]=ex[i];
 for(int n=3;n<=4;n++){G g={n};if(n==3){g.p[0]=(P){0,0};g.p[1]=(P){1,0};g.p[2]=(P){.5,r3/2};}else{g.p[0]=(P){0,0};g.p[1]=(P){1,0};g.p[2]=(P){1,1};g.p[3]=(P){0,1};}
  static P q[200];static int A[200],B[200];int c=0;for(int i=0;i<n;i++){P a=g.p[i],b=g.p[(i+1)%n];q[c]=a;A[c]=i;B[c++]=(i+n-1)%n;for(int k=0;k<m;k++){q[c]=(P){a.x+sp[k]*(b.x-a.x),a.y+sp[k]*(b.y-a.y)};A[c]=B[c]=i;c++;}}
  static int L[40000][2];int l=0;for(int i=0;i<c;i++)for(int j=i+1;j<c;j++)if(A[i]!=A[j]&&A[i]!=B[j]&&B[i]!=A[j]&&B[i]!=B[j])L[l][0]=i,L[l++][1]=j;
  long one[K]={0},two[K]={0};
  for(int a=0;a<l;a++){G h[2]={clip(g,q[L[a][0]],q[L[a][1]],1),clip(g,q[L[a][0]],q[L[a][1]],-1)};for(int w=0;w<2;w++)one[name(h[w])]++;
   for(int b=a+1;b<l;b++)for(int w=0;w<2;w++)for(int s=-1;s<2;s+=2){G z=clip(h[w],q[L[b][0]],q[L[b][1]],s);if(z.n)two[name(z)]++;}}
  printf("\n%s with side 1: %d single cuts and %ld pairs of cuts tried\n",n==3?"Triangle":"Square",l,(long)l*(l-1)/2);
  for(int k=0;k<K;k++)printf("   %-52s one cut %-4s two cuts %s\n",N[k],one[k]?"yes":"no",two[k]?"yes":"no");}
 return 0;}
