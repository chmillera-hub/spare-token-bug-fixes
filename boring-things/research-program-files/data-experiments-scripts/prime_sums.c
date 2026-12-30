/* Counts neighbors n and n + 1 whose sums of prime factors (with repeats) differ by exactly 1 or match exactly
   and prints the change in prime sum from 3^k to 3^k + 1. Set N to 1000001 or 10000001.
   Checks for the page data-experiments/collatz-primes.md. Build with gcc -O2. */
#include <stdio.h>
#include <stdlib.h>
int main(){int N=1000001;int*s=calloc(N+1,sizeof(int));int*r=malloc((N+1)*sizeof(int));for(int i=0;i<=N;i++)r[i]=i;
for(int p=2;p<=N;p++)if(r[p]==p&&s[p]==0){for(int j=p;j<=N;j+=p){while(r[j]%p==0){r[j]/=p;s[j]+=p;}}}
int c1=0,c0=0,shown=0;printf("first n where sum of primes of n+1 is one more:");
for(int n=2;n<N;n++){if(s[n+1]==s[n]+1){c1++;if(shown<25){printf(" %d",n);shown++;}}if(s[n+1]==s[n])c0++;}
printf("\ncount +1 up to 1e6: %d  equal sums: %d\n",c1,c0);
int pw[]={3,9,27,81,243,729,2187,6561,19683,59049};for(int k=0;k<10;k++)printf("3^%d: %d -> %d (change %d)\n",k+1,s[pw[k]],s[pw[k]+1],s[pw[k]+1]-s[pw[k]]);
return 0;}
