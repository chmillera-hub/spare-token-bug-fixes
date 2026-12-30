/* Nineteen rules in made-up universes.
   A toy test of the 19 emotions in The Emotional Framework treated as plain survival rules.
   Every universe has its own hidden laws. Every creature in a group follows the same rules.
   Build: gcc -O3 -march=native creatures.c -lm -o creatures
   Run: ./creatures UNIVERSES SEED FAMILY TOGETHER   for example ./creatures 4000 2026 1 0
   This is a toy. The numbers are about these made-up creatures and not about people. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
enum {ANGER,ANNOY,BORED,DOUBT,EFFIC,EMBAR,FEAR,FRUGAL,GUILT,HAPPY,HUMOR,HUNGER,IMPULSE,LONELY,LOVE,OVERWH,SAD,TIRED,WELL,NR};
static const char*NM[NR]={"Anger","Annoyance","Boredom","Doubt","Efficiency","Embarrassment","Fear","Frugality","Guilt","Happiness","Humor","Hunger","Impulsivity","Loneliness","Love","Overwhelm","Sadness","Tiredness","Wellness"};
#define ALL ((1u<<NR)-1)
#define ON(r) ((rules>>(r))&1u)
#define KM 10
#define GM 16
#define TMAX 1000
static uint64_t s_;
static inline double U(void){ s_+=0x9E3779B97F4A7C15ull; uint64_t z=s_; z=(z^(z>>30))*0xBF58476D1CE4E5B9ull; z=(z^(z>>27))*0x94D049BB133111EBull; return ((z^(z>>31))>>11)*(1.0/9007199254740992.0);}
static double LU(double a,double b){return a*exp(U()*log(b/a));}
typedef struct{int K,takers;double y[KM],d[KM],c[KM],regrow,deplete,period,amp,drift,mis,spoil,rich,hurt;}World;
static void site(World*w,int k){w->y[k]=w->rich*LU(0.3,3.0);w->d[k]=0.25*pow(U(),2.5);w->c[k]=LU(0.2,1.5);}
static World mk(void){World w;w.K=4+(int)(U()*7);w.takers=(int)(U()*5);w.rich=LU(1.2,5.0);w.regrow=LU(0.02,0.3);w.deplete=LU(0.02,0.4);w.period=LU(20,300);w.amp=0.9*U();w.drift=U()<0.3?0:LU(0.0005,0.02);w.mis=LU(0.002,0.03);w.spoil=LU(0.002,0.05);w.hurt=LU(1,4);for(int k=0;k<w.K;k++)site(&w,k);return w;}
static int FAMILY=0,TOGETHER=0;  /* FAMILY: every plan goes past every need. TOGETHER 1: neighbors make more food than they cost. TOGETHER 2: that and being alone does damage */
typedef struct{int alive,taker,died,same;double E,S,H,F,ey[KM],ed[KM],n[KM],wait[5],trust[GM],bond[GM],surprise,since;}C;
/* how unhappy the whole family would be in some state (0 = everybody is satisfied) */
static double family(unsigned rules,const C*c,double E,double S,double H,double F,double since,double same,int N){
  double p[5]; if(E>20){if(ON(FRUGAL))S=fmin(30,S+E-20);E=20;} F=fmin(10,fmax(0,F));H=fmin(10,H);
  p[0]=ON(HUNGER)?1.6*(1-fmin(1,(E+0.5*S)/16)):0; double thin=ON(FRUGAL)?0.4*(1-fmin(1,S/15)):0;
  p[1]=ON(TIRED)?1.2*pow(F/10,1.5):0; p[2]=ON(WELL)?1.3*(1-H/10):0; p[3]=(ON(LONELY)&&N>1)?fmin(0.5,0.02*since):0; p[4]=ON(BORED)?fmin(0.45,0.05*same):0;
  if(ON(ANGER))for(int q=0;q<3;q++)p[q]*=1+0.08*fmin(c->wait[q],20);
  double t=thin*thin;for(int q=0;q<5;q++)t+=p[q]*p[q]; return t;}
/* lawless=1 : every place gets brand new laws every single turn so nothing that anybody learned about a place is worth anything
   lawless=2 : on top of that whatever a creature tries to do turns into some random action (it lies down to rest and something else happens)
   lawless=3 : on top of that the pantry empties itself every turn and nobody can hand food to anybody */
static double run(World w,unsigned rules,int G,int lawless,uint64_t seed,double*surv){
  s_=seed; C a[GM]; memset(a,0,sizeof a); int N=G+(G>1?w.takers:0); if(N>GM)N=GM; double full[KM]; for(int k=0;k<KM;k++)full[k]=1;
  for(int i=0;i<N;i++){C*c=&a[i];c->alive=1;c->taker=i>=G;c->died=TMAX;c->E=12;c->H=10;for(int k=0;k<w.K;k++){c->ey[k]=w.rich;c->ed[k]=0.05;}for(int j=0;j<N;j++){c->trust[j]=0.5;}}
  for(int t=0;t<TMAX;t++){
    double season=1+w.amp*sin(6.283185*t/w.period);
    if(lawless)for(int k=0;k<w.K;k++)site(&w,k); else if(U()<w.drift)site(&w,(int)(U()*w.K));
    for(int k=0;k<w.K;k++){full[k]+=w.regrow*(1-full[k]);}
    int hands=0;for(int i=0;i<N;i++)hands+=a[i].alive&&!a[i].taker; double tog=TOGETHER?0.5+0.7*hands/G:1;
    if(lawless==3)for(int i=0;i<N;i++){a[i].S=0;}
    for(int i=0;i<N;i++){C*c=&a[i]; if(!c->alive)continue;
      if(c->taker){c->E=10;c->H=10; /* takers never run out and never give; they just keep asking */
        int j=(int)(U()*N); if(j!=i&&a[j].alive&&!a[j].taker&&U()<0.3){C*g=&a[j]; int yes=ON(GUILT); if(ON(OVERWH)&&(g->E<8||g->H<4||g->F>7))yes=0; if(ON(ANNOY)&&g->trust[i]<0.3)yes=0; if(yes&&g->E>3){g->E-=2; if(ON(ANNOY))g->trust[i]-=0.1; if(ON(ANGER)&&g->trust[i]<0.4)g->trust[i]=0;}}
        continue;}
      /* eat from the store */
      if(c->E<8&&c->S>0){double x=fmin(c->S,8-c->E);c->S-=x;c->E+=x;} c->S*=1-w.spoil;
      /* pressures: 0 food 1 rest 2 repair 3 company 4 something new */
      double p[5]={0};
      p[0]=ON(HUNGER)?1.6*(1-fmin(1,(c->E+0.5*c->S)/16)):0;            /* no signal means no signal */
      if(ON(FRUGAL)&&c->S<15&&p[0]<0.4*(1-c->S/15)){p[0]=0.4*(1-c->S/15);} /* a thin pantry is a lack so gather */
      p[1]=ON(TIRED)?1.2*pow(c->F/10,1.5):0;
      p[2]=ON(WELL)?1.3*(1-c->H/10):0;
      p[3]=(ON(LONELY)&&N>1)?fmin(0.5,0.02*c->since):0;
      p[4]=ON(BORED)?fmin(0.45,0.05*c->same):0;
      if(ON(ANGER))for(int q=0;q<3;q++)p[q]*=1+0.08*fmin(c->wait[q],20);
      int best=0;for(int q=1;q<5;q++)if(p[q]>p[best])best=q;
      for(int q=0;q<3;q++){if(q!=best&&p[q]>0.35)c->wait[q]++;else c->wait[q]=0;}
      c->since++; double cost=0.6; int act=best;
      if(ON(HAPPY)&&p[best]<0.15)act=5;           /* every other need is satisfied so stop */
      else if(!ON(HAPPY)&&p[best]<0.15)act=0;      /* no "enough" signal so keep working */
      if(FAMILY){ /* the plan with the least total suffering across the family */
        double eff=1-0.06*c->F,bv=-1e9,avg=0;int bk=0;for(int q=0;q<w.K;q++){avg+=(c->ey[q]-w.c[q])/w.K;double v=c->ey[q]-(ON(EFFIC)?w.c[q]:0)-(ON(FEAR)?c->ed[q]*w.hurt*(1.0+2.0*(1-c->H/10)):0);if(v>bv){bv=v;bk=q;}}
        double sc[6];sc[0]=family(rules,c,c->E+0.95*c->ey[bk]*eff-0.6-w.c[bk],c->S,c->H-(ON(FEAR)?c->ed[bk]*w.hurt:0),c->F+1,c->since,c->same+1,N);
        sc[1]=family(rules,c,c->E-0.4,c->S,c->H,c->F-4,c->since,c->same,N);sc[2]=family(rules,c,c->E-0.6,c->S,c->H+1.2,c->F-1,c->since,c->same,N);
        sc[3]=ON(LONELY)&&N>1?family(rules,c,c->E-0.6,c->S,c->H,c->F+0.3,0,c->same,N):1e9;sc[4]=ON(BORED)?family(rules,c,c->E+0.9*avg*eff-0.6,c->S,c->H-0.05*w.hurt,c->F+1,c->since,0,N):1e9;
        sc[5]=ON(HAPPY)?family(rules,c,c->E-0.4,c->S,c->H,c->F-1,c->since,c->same,N):1e9;
        act=0;for(int q=1;q<6;q++)if(sc[q]<sc[act]-1e-9)act=q;for(int q=0;q<3;q++){if(q!=act&&p[q]>0.35)c->wait[q]=fmin(20,c->wait[q]+1);else c->wait[q]=0;}}
      if(lawless>=2)act=(int)(U()*6);              /* you lie down to rest and the universe does whatever it likes */
      if(act==1){c->F=fmax(0,c->F-4);cost=0.4;}
      else if(act==2){c->H=fmin(10,c->H+1.2);c->F=fmax(0,c->F-1);cost=0.6;}
      else if(act==5){c->F=fmax(0,c->F-1);cost=0.4;}
      else if(act==3){ /* visit somebody: trade maps and build a bond */
        int j=-1;double bs=-1;for(int q=0;q<N;q++)if(q!=i&&a[q].alive){double v=U()+c->bond[q]+(ON(ANNOY)?c->trust[q]:0);if(v>bs){bs=v;j=q;}}
        c->since=0;c->F=fmin(10,c->F+0.3);
        if(j>=0&&!a[j].taker){C*g=&a[j];g->since=0;for(int k=0;k<w.K;k++){double na=c->n[k],nb=g->n[k];if(na+nb>0){double m=(na*c->ey[k]+nb*g->ey[k])/(na+nb),dd=(na*c->ed[k]+nb*g->ed[k])/(na+nb);c->ey[k]=g->ey[k]=m;c->ed[k]=g->ed[k]=dd;double mx=fmax(na,nb);c->n[k]=g->n[k]=mx;}}
          double up=ON(LOVE)?0.25:0.15;c->bond[j]=fmin(1,c->bond[j]+up);g->bond[i]=fmin(1,g->bond[i]+up);}
      } else { /* 0 or 4: go out */
        int k=0; if(act==4){double lo=1e9;for(int q=0;q<w.K;q++){double v=c->n[q]+0.5*U()+(ON(FEAR)?20*c->ed[q]:0);if(v<lo){lo=v;k=q;}}c->same=0;}
        else if(ON(IMPULSE)&&U()<0.04)k=(int)(U()*w.K);
        else{double bv=-1e9;for(int q=0;q<w.K;q++){double v=c->ey[q]-(ON(EFFIC)?w.c[q]:0)-(ON(FEAR)?c->ed[q]*w.hurt*(1.0+2.0*(1-c->H/10)):0)+1e-6*U();if(v>bv){bv=v;k=q;}}}
        double eff=1-0.06*c->F, got=w.y[k]*season*full[k]*tog*eff*(0.6+0.8*U()); full[k]*=1-w.deplete/ (N>4?3:1); cost=0.6+w.c[k]; c->F=fmin(10,c->F+1);
        int hit=U()<w.d[k]; if(hit)c->H-=w.hurt;
        double err=fabs(got-c->ey[k])/(w.rich); c->n[k]++; 
        double lr=ON(DOUBT)?fmax(0.15,1/c->n[k]):1/c->n[k]; if(ON(HUMOR)&&!hit&&err>0.5)lr=fmin(1,lr*2);
        c->ey[k]+=lr*(got-c->ey[k]); double ld=ON(DOUBT)?fmax(0.05,1/(c->n[k]+4)):1/(c->n[k]+4); c->ed[k]+=ld*(hit-c->ed[k]);
        if(err<0.4)c->same++;else c->same=0;
        double room=20-c->E; if(got>room){if(ON(FRUGAL))c->S=fmin(30,c->S+got-room);got=room;} c->E+=got;
        if(c->H<=0&&ON(SAD))for(int q=0;q<N;q++)if(a[q].alive&&a[q].bond[i]>0.2)a[q].ed[k]+=0.15;  /* a death teaches the ones who loved him */
      }
      c->E-=cost; if(U()<w.mis){if(U()<0.5)c->E-=5;else c->H-=2;} if(c->F>=10)c->H-=0.3; if(TOGETHER==2&&c->since>25)c->H-=0.12; /* being alone too long wears a creature down */ c->H=fmin(10,c->H+0.03);
      /* asking for help and answering */
      if(lawless<3&&N>1&&ON(LONELY)&&c->E<4){int asks=ON(EMBAR)?1:3; for(int r=0;r<asks;r++){int j=-1;double bs=0.1;for(int q=0;q<N;q++)if(q!=i&&a[q].alive&&!a[q].taker&&c->bond[q]>0){double v=c->bond[q]+(ON(EMBAR)?0.05*a[q].E:0.3*U());if(v>bs){bs=v;j=q;}} if(j<0||c->E>=4)break; C*g=&a[j];
          int yes=ON(GUILT)&&g->trust[i]>0.2; if(ON(OVERWH)&&(g->E<8||g->H<3))yes=0; if(g->E+g->S<4)yes=0;
          double give=ON(LOVE)?2+3*g->bond[i]:2; if(!ON(EMBAR)){g->trust[i]-=0.03;}
          if(yes){double x=fmin(give,g->E+g->S-3);double fs=fmin(x,g->S);g->S-=fs;g->E-=x-fs;c->E+=x;g->trust[i]=fmin(1,g->trust[i]+0.01);c->trust[j]=fmin(1,c->trust[j]+0.1);}}}
      if(lawless<3&&ON(LOVE)&&ON(GUILT)&&c->E>14)for(int q=0;q<N;q++)if(q!=i&&a[q].alive&&!a[q].taker&&c->bond[q]>0.5&&a[q].E<3){c->E-=3;a[q].E+=3;break;}
      if(!ON(LOVE))for(int q=0;q<N;q++)c->bond[q]*=0.98; else for(int q=0;q<N;q++)c->bond[q]*=0.997;
      if(c->E<=0||c->H<=0){c->alive=0;c->died=t;}
    }}
  double m=0,sv=0;for(int i=0;i<G;i++){m+=a[i].died;sv+=a[i].alive;} *surv=sv/G; return m/G;}

static int cmp(const void*a,const void*b){double x=*(double*)a,y=*(double*)b;return x<y?-1:x>y;}
int main(int argc,char**argv){int W=argc>1?atoi(argv[1]):3000; uint64_t base=argc>2?strtoull(argv[2],0,10):7; FAMILY=argc>3?atoi(argv[3]):1; TOGETHER=argc>4?atoi(argv[4]):0;
  printf("universes %d  seed %llu  chooser %s  neighbors make food together %s\n",W,(unsigned long long)base,FAMILY?"whole family":"loudest wins",TOGETHER==2?"yes and isolation does damage":TOGETHER?"yes":"no");
  World*w=malloc(W*sizeof*w);for(int i=0;i<W;i++){s_=base*1000003ull+i*7919ull;w[i]=mk();}
  /* five ways to sort universes: how poor, how dangerous, how seasonal, how often laws change, how many takers */
  enum{ND=5};const char*dn[ND]={"poor","dangerous","seasonal","changing","takers"};double*dv[ND],cut[ND];
  for(int d=0;d<ND;d++){dv[d]=malloc(W*8);double*t=malloc(W*8);for(int i=0;i<W;i++){double x=0;if(d==0){for(int k=0;k<w[i].K;k++)x-=w[i].y[k];x/=w[i].K;}
     if(d==1){for(int k=0;k<w[i].K;k++)x+=w[i].d[k]*w[i].hurt;x/=w[i].K;}if(d==2)x=w[i].amp*log(w[i].period);if(d==3)x=w[i].drift;if(d==4)x=w[i].takers+1e-6*i/W;dv[d][i]=t[i]=x;}qsort(t,W,8,cmp);cut[d]=t[(int)(0.75*W)];}
  struct{char n[48];unsigned r;int L;}V[60];int nv=0;
  #define ADD(a,b,d) (strcpy(V[nv].n,a),V[nv].r=(b),V[nv].L=d,nv++)
  ADD("all 19",ALL,0);for(int r=0;r<NR;r++){char b[48];sprintf(b,"no %s",NM[r]);ADD(b,ALL&~(1u<<r),0);}
  unsigned body=(1u<<HUNGER)|(1u<<TIRED)|(1u<<WELL)|(1u<<FEAR),soc=(1u<<ANNOY)|(1u<<EMBAR)|(1u<<GUILT)|(1u<<LONELY)|(1u<<LOVE)|(1u<<SAD);
  ADD("no rules",0,0);ADD("Hunger only",1u<<HUNGER,0);ADD("four body rules",body,0);ADD("no social six",ALL&~soc,0);
  
  ADD("MAP LAWLESS all 19",ALL,1);ADD("MAP LAWLESS body",body,1);ADD("MAP LAWLESS none",0,1);
  ADD("TOTAL LAWLESS all 19",ALL,2);ADD("TOTAL LAWLESS body",body,2);ADD("TOTAL LAWLESS none",0,2);
  ADD("NO LAWS AT ALL all 19",ALL,3);ADD("NO LAWS AT ALL body",body,3);ADD("NO LAWS AT ALL none",0,3);
  double*L0=malloc(W*8);
  {int keep=FAMILY;double m=0,m2=0;int bt=0,ws=0;for(int i=0;i<W;i++){double sv;FAMILY=1;double x=run(w[i],ALL,10,0,base*31+i*104729ull,&sv);FAMILY=0;x-=run(w[i],ALL,10,0,base*31+i*104729ull,&sv);m+=x;m2+=x*x;bt+=x>10;ws+=x<-10;}
   m/=W;printf("whole family minus loudest wins (all 19 rules, same universes): %+.1f turns +- %.1f  better in %.0f%%  worse in %.0f%%\n",m,1.96*sqrt((m2/W-m*m)/W),100.0*bt/W,100.0*ws/W);FAMILY=keep;}printf("%-26s %6s %6s %7s %5s %5s %5s |","","life","alive","change","+-","worse","betr");for(int d=0;d<ND;d++)printf(" %9s",dn[d]);puts("");
  for(int v=0;v<nv;v++){double m=0,s=0,df=0,d2=0,q[ND]={0};int qn[ND]={0},better=0,worse=0;for(int i=0;i<W;i++){double sv,l=run(w[i],V[v].r,10,V[v].L,base*31+i*104729ull,&sv);m+=l;s+=sv;if(v==0)L0[i]=l;double d=l-L0[i];df+=d;d2+=d*d;if(d>10)better++;if(d<-10)worse++;for(int e=0;e<ND;e++)if(dv[e][i]>=cut[e]){q[e]+=d;qn[e]++;}}
    m/=W;s/=W;df/=W;printf("%-26s %6.1f %5.1f%% %+7.1f %5.1f %4.0f%% %4.0f%% |",V[v].n,m,100*s,df,1.96*sqrt((d2/W-df*df)/W),100.0*worse/W,100.0*better/W);for(int e=0;e<ND;e++)printf(" %+9.1f",q[e]/qn[e]);puts("");}
}
