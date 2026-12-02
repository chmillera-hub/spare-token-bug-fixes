// Simulated annealing: rearrange a fixed multiset of letters (A..Z as equal as possible)
// to maximize squares covered under the program's no-sharing greedy rule.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#define MAXN 1700
#define MAXNODES 200000
int ch[MAXNODES][26]; int K=26; int codeMode=0; int term[MAXNODES]; int nn=1; int MAXLEN=0;
int S,h,N,minLen; char g[MAXN];
int dirs[8][2]={{1,0},{-1,0},{0,1},{0,-1},{1,1},{-1,-1},{1,-1},{-1,1}};
typedef struct {int len,dist,rank,idx,start,step,word;} Copy;
Copy cp[400000]; int ncp;
int usedCell[MAXN]; int stampC=1; int *usedWord; int stampW=1; int nwords=0;
int cmp(const void*a,const void*b){const Copy*x=a,*y=b; if(x->len!=y->len)return y->len-x->len; if(x->dist!=y->dist)return x->dist-y->dist; if(x->rank!=y->rank)return x->rank-y->rank; return x->idx-y->idx;}
int coverOut[MAXN]; int curCover[MAXN];
int score(int record, int *nwordsOut){
  ncp=0;
  for(int x0=-h;x0<=h;x0++)for(int y0=-h;y0<=h;y0++){int dist=x0*x0+y0*y0;
    for(int d=0;d<8;d++){int node=0;int dx=dirs[d][0],dy=dirs[d][1];
      for(int k=0;k<MAXLEN;k++){int x=x0+dx*k,y=y0+dy*k; if(x<-h||x>h||y<-h||y>h)break;
        int c=g[(y+h)*S+(x+h)]; node=ch[node][c]; if(!node)break;
        if(term[node]&&k+1>=minLen){Copy*o=&cp[ncp]; o->len=k+1;o->dist=dist;o->rank=term[node];o->idx=ncp;o->start=(y0+h)*S+(x0+h);o->step=dy*S+dx;o->word=term[node];ncp++;}
      }}}
  qsort(cp,ncp,sizeof(Copy),cmp);
  stampC++; stampW++; int cov=0,nw=0;
  for(int i=0;i<ncp;i++){Copy*o=&cp[i]; if(usedWord[o->word]==stampW)continue; int ok=1;
    for(int k=0;k<o->len;k++) if(usedCell[o->start+o->step*k]==stampC){ok=0;break;}
    if(!ok)continue; usedWord[o->word]=stampW; for(int k=0;k<o->len;k++){usedCell[o->start+o->step*k]=stampC;} cov+=o->len; nw++;}
  if(record){for(int i=0;i<N;i++)coverOut[i]=(usedCell[i]==stampC);}
  if(nwordsOut)*nwordsOut=nw;
  return cov;
}
unsigned long long rs=88172645463325252ULL; unsigned long long xr(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
double ur(){return (xr()>>11)*(1.0/9007199254740992.0);}
int main(int argc,char**argv){
  if(argc<7){fprintf(stderr,"usage: words S minLen seed seconds out [code]\n");return 1;}
  if(argc>=8&&strcmp(argv[7],"code")==0){codeMode=1;K=10;}
  FILE*f=fopen(argv[1],"r"); S=atoi(argv[2]); minLen=atoi(argv[3]); rs^=(unsigned long long)atoll(argv[4])*2654435761ULL; double secs=atof(argv[5]);
  h=(S-1)/2; N=S*S;
  static char buf[64]; int rank=0;
  const char*CODE="4800000600010320900450700000"; // A..Z -> digit char or 0 if not usable (index by letter)
  // CODE map: O0 I1 L1 N2 M3 A4 R4 S5 G6 T7 B8 P9
  int map[26]; for(int i=0;i<26;i++)map[i]=-1;
  map['O'-'A']=0;map['I'-'A']=1;map['L'-'A']=1;map['N'-'A']=2;map['M'-'A']=3;map['A'-'A']=4;map['R'-'A']=4;map['S'-'A']=5;map['G'-'A']=6;map['T'-'A']=7;map['B'-'A']=8;map['P'-'A']=9;
  (void)CODE;
  while(fscanf(f,"%63s",buf)==1){rank++; int L=strlen(buf),node=0,ok=1; for(int i=0;i<L;i++) if(buf[i]<'A'||buf[i]>'Z'){ok=0;break;} if(!ok)continue;
    if(codeMode){for(int i=0;i<L;i++) if(map[buf[i]-'A']<0){ok=0;break;} if(!ok)continue;}
    for(int i=0;i<L;i++){int c=codeMode?map[buf[i]-'A']:buf[i]-'A'; if(!ch[node][c])ch[node][c]=nn++; node=ch[node][c];}
    if(!term[node])term[node]=rank; if(L>MAXLEN)MAXLEN=L;}
  nwords=rank; usedWord=calloc(rank+2,sizeof(int));
  // letters: same multiset as the spiral that starts at A
  for(int n=0;n<N;n++) g[n]=n%K;
  for(int i=N-1;i>0;i--){int j=xr()%(i+1);char t=g[i];g[i]=g[j];g[j]=t;}
  int cur=score(1,NULL),best=cur; memcpy(curCover,coverOut,sizeof(int)*N); char bestg[MAXN]; memcpy(bestg,g,N);
  double T0=1.5,T1=0.03; clock_t t0=clock(); long it=0; double el=0;
  while(1){
    if((it&255)==0){el=(double)(clock()-t0)/CLOCKS_PER_SEC; if(el>secs)break;}
    double T=T0*pow(T1/T0,el/secs); it++;
    int a,b;
    if(ur()<0.7){int tries=0; do{a=xr()%N;tries++;}while(curCover[a]&&tries<50);} else a=xr()%N;
    do{b=xr()%N;}while(g[b]==g[a]);
    char t=g[a];g[a]=g[b];g[b]=t;
    int s=score(1,NULL);
    if(s>=cur||ur()<exp((s-cur)/T)){cur=s; memcpy(curCover,coverOut,sizeof(int)*N); if(s>best){best=s;memcpy(bestg,g,N);}}
    else{t=g[a];g[a]=g[b];g[b]=t;}
  }
  memcpy(g,bestg,N); int nw; int sc=score(0,&nw);
  FILE*o=fopen(argv[6],"w"); for(int i=0;i<N;i++)fputc((codeMode?'0':'A')+g[i],o); fprintf(o,"\n%d %d %d %ld\n",sc,nw,N,it); fclose(o);
  printf("S=%d minLen=%d best=%d of %d (%.1f%%) words=%d iters=%ld\n",S,minLen,sc,N,100.0*sc/N,nw,it);
  return 0;
}
