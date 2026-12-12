/* Collatz step counts for odd primes and odd non-primes up to one million and paths of the 5x + 1 rule.
   Checks for the page data-experiments/collatz-primes.md. Build with gcc -O2. */
#include <stdio.h>
#include <stdlib.h>
int main(){int N=1000000;char*c=calloc(N+1,1);for(long i=2;i*i<=N;i++)if(!c[i])for(long j=i*i;j<=N;j+=i)c[j]=1;
double sp=0,so=0;long np=0,no=0;long maxp=0,maxo=0,ap=0;
for(long n=3;n<=N;n+=2){unsigned long x=n;long s=0;while(x!=1){x=(x&1)?3*x+1:x/2;s++;}
 if(!c[n]){sp+=s;np++;}else{so+=s;no++;}}
printf("avg steps odd primes %.2f (%ld) odd non-primes %.2f (%ld)\n",sp/np,np,so/no,no);
/* 5x+1 */
long seq[]={13,7,5,1};
for(int k=0;k<4;k++){unsigned long x=seq[k];printf("5x+1 from %lu:",x);for(int i=0;i<40;i++){printf(" %lu",x);x=(x&1)?5*x+1:x/2;if(x==seq[k]&&i>0){printf(" -> back to %lu",x);break;}}printf("\n");}
return 0;}
