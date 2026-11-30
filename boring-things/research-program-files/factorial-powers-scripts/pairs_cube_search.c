#include <stdio.h>
#include <math.h>
typedef unsigned __int128 u128;
typedef unsigned long long u64;
static u64 isq(u128 R){ u64 s=(u64)sqrtl((long double)R); while((u128)s*s>R)s--; while((u128)(s+1)*(s+1)<=R)s++; return s;}
static u64 icb(u128 R){ u64 s=(u64)cbrtl((long double)R); while((u128)s*s*s>R)s--; while((u128)(s+1)*(s+1)*(s+1)<=R)s++; return s;}
static void pr(u128 v){char b[64];int i=63;b[i]=0;if(!v){printf("0");return;}while(v){b[--i]='0'+(int)(v%10);v/=10;}printf("%s",b+i);}
int main(){
  for(int x=20;x<=25;x++){
    u128 N=1; for(int i=2;i<=x;i++) N*=i;
    u64 top=icb(N); u64 bestmax=0; u64 ba=0,bb=0; int bq=0; long cnt=0;
    for(u64 b=1;b<=top;b++){
      u128 R=N-(u128)b*b*b; if(R==0)continue;
      u64 c=icb(R); if((u128)c*c*c==R){ u64 m=b>c?b:c; if(!bestmax||m<bestmax){bestmax=m;ba=b;bb=c;bq=3;} cnt++; }
      u64 s=isq(R); if((u128)s*s==R){ u64 m=b>s?b:s; if(!bestmax||m<bestmax){bestmax=m;ba=b;bb=s;bq=2;} cnt++; }
    }
    printf("%d! top=%llu found=%ld ",x,top,cnt);
    if(bestmax){printf("best %llu^3 + %llu^%d",ba,bb,bq);} printf("\n"); fflush(stdout);
  }
}
