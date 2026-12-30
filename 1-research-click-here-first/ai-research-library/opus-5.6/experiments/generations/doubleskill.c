/* Double skill: the same made-up universes and children as generations.c with a third kind of Guilt.
   DOUBLE GUILT does all that the plain new Guilt does. On top of that it learns WAYS which are nonviolent ways to eat.
   It learns some each time it hurts somebody or runs low without using force or calls violence out. Looking costs energy.
   Ways do two jobs. They bring more food home from each trip (up to WFOOD more) and they make children safer (up to WNURT less danger).
   PLAIN GUILT: uses force less after hurting somebody and asks neighbors for food and calls violence out. It learns no ways.
   OLD GUILT: it says yes to requests and that is all.
   Build: gcc -O3 -march=native -fopenmp doubleskill.c -lm -o doubleskill
   Run:   ./doubleskill UNIVERSES SEED WFOOD WNURT EVERYBODY CHOICE   for example ./doubleskill 4000 2028 0.3 0.5 0 1
   EVERYBODY: how fast creatures without Double Guilt learn ways by running low (0 is never and 0.33 is a third as fast).
   This is a toy. The numbers are about these made-up creatures and not about people. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
enum {ANGER,ANNOY,BORED,DOUBT,EFFIC,EMBAR,FEAR,FRUGAL,GUILT,HAPPY,HUMOR,HUNGER,IMPULSE,LONELY,LOVE,OVERWH,SAD,TIRED,WELL,OLDBORED,OLDGUILT,PLAIN,NR};
static const char*NM[NR]={"Anger","Annoyance","Boredom","Doubt","Efficiency","Embarrassment","Fear","Frugality","Guilt","Happiness","Humor","Hunger","Impulsivity","Loneliness","Love","Overwhelm","Sadness","Tiredness","Wellness","OldBoredom","OldGuilt","PlainGuilt"};
#define B(r) (1u<<(r))
#define ALL (B(19)-1)
#define ON(x,r) (((x)->rules>>(r))&1u)
#define NEWG(x) (ON(x,GUILT)||ON(x,PLAIN))
#define GIVES(x) (NEWG(x)||ON(x,OLDGUILT))
#define KM 10
#define GM 40
#define TMAX 1500
#define GROW 40
static __thread uint64_t s_;
static inline double U(void){ s_+=0x9E3779B97F4A7C15ull; uint64_t z=s_; z=(z^(z>>30))*0xBF58476D1CE4E5B9ull; z=(z^(z>>27))*0x94D049BB133111EBull; return ((z^(z>>31))>>11)*(1.0/9007199254740992.0);}
static double LU(double a,double b){return a*exp(U()*log(b/a));}
static double cl(double x,double a,double b){return x<a?a:x>b?b:x;}
typedef struct{int K,takers;double y[KM],d[KM],c[KM],regrow,deplete,period,amp,drift,mis,spoil,rich,hurt;}World;
static void site(World*w,int k){w->y[k]=w->rich*LU(0.3,3.0);w->d[k]=0.25*pow(U(),2.5);w->c[k]=LU(0.2,1.5);}
static World mk(void){World w;w.K=4+(int)(U()*7);w.takers=(int)(U()*5);w.rich=LU(1.2,5.0);w.regrow=LU(0.02,0.3);w.deplete=LU(0.02,0.4);w.period=LU(20,300);w.amp=0.9*U();w.drift=U()<0.3?0:LU(0.0005,0.02);w.mis=LU(0.002,0.03);w.spoil=LU(0.002,0.05);w.hurt=LU(1,4);for(int k=0;k<w.K;k++)site(&w,k);return w;}
static int CHOICE=1,HELPS=1,HARMS=1,KEY=0; static double PRACTICE=1,VSTART=0.6,WFOOD=0.3,WNURT=0.5,EVERY=0;
#define LEARN(x,a) do{double z_=ON(x,GUILT)?1:EVERY;if(z_>0){(x)->ways+=z_*(a)*(1-(x)->ways);(x)->E-=0.3*z_;}}while(0)
typedef struct{unsigned rules;int alive,taker,child,pa,pb,kid;double age,skill,viol,ways,same;double E,S,H,F,ey[KM],ed[KM],n[KM],wait[3],since;float trust[GM],bond[GM];}C;
static double borep(const C*c,double same,double skill){double b=fmin(0.45,0.05*same);return ON(c,BORED)?b*(1-skill):ON(c,OLDBORED)?b:0;}
/* how unhappy the whole family would be in some state (0 = everybody is satisfied) */
static double family(const C*c,double E,double S,double H,double F,double since,double same,double skill){
  double p[5]; if(E>20){if(ON(c,FRUGAL))S=fmin(30,S+E-20);E=20;} F=cl(F,0,10);H=fmin(10,H);
  p[0]=ON(c,HUNGER)?1.6*(1-fmin(1,(E+0.5*S)/16)):0; double thin=ON(c,FRUGAL)?0.4*(1-fmin(1,S/15)):0;
  p[1]=ON(c,TIRED)?1.2*(F/10)*sqrt(F/10):0; p[2]=ON(c,WELL)?1.3*(1-H/10):0; p[3]=ON(c,LONELY)?fmin(0.5,0.02*since):0; p[4]=borep(c,same,skill);
  if(ON(c,ANGER))for(int q=0;q<3;q++)p[q]*=1+0.08*fmin(c->wait[q],20);
  double t=thin*thin;for(int q=0;q<5;q++)t+=p[q]*p[q]; return t;}
typedef struct{double ways,pop,lived,grown,attacks,skill,viol,share,life;int hasshare;}Out;
static void forget(C*a,int i){for(int q=0;q<GM;q++){a[q].trust[i]=0.5;a[q].bond[i]=0;if(a[q].kid==i)a[q].kid=-1;if(a[q].pa==i)a[q].pa=-1;if(a[q].pb==i)a[q].pb=-1;}}
/* half the founders follow rules r1 and half follow r2. A child takes after one parent picked at random. */
static Out run(World w,unsigned r1,unsigned r2,uint64_t seed){
  s_=seed; static __thread C a[GM]; memset(a,0,sizeof a); double full[KM]; for(int k=0;k<KM;k++)full[k]=1; double env=0; Out o={0}; double acts=0,lifesum=0;int deaths=0;
  int T0=w.takers; /* takers sit in the first slots */
  for(int i=0;i<GM;i++){C*c=&a[i];c->pa=c->pb=c->kid=-1;for(int j=0;j<GM;j++)c->trust[j]=0.5;if(i<T0+10){c->alive=1;c->taker=i<T0;c->rules=((i-T0)&1)?r2:r1;c->E=12;c->H=10;c->age=100*U();c->skill=0.2*U();c->viol=VSTART*U();for(int k=0;k<w.K;k++){c->ey[k]=w.rich;c->ed[k]=0.05;}}}
  for(int t=0;t<TMAX;t++){
    double season=1+w.amp*sin(6.283185*t/w.period);
    if(U()<w.drift)site(&w,(int)(U()*w.K)); for(int k=0;k<w.K;k++)full[k]+=w.regrow*(1-full[k]);
    int adults=0,att=0; for(int i=T0;i<GM;i++)adults+=a[i].alive&&!a[i].child; if(!adults)break; 
    for(int i=0;i<GM;i++){C*c=&a[i]; if(!c->alive)continue;
      if(c->taker){int j=(int)(U()*GM);if(a[j].alive&&!a[j].taker&&!a[j].child&&U()<0.3){C*g=&a[j];int yes=GIVES(g);if(ON(g,OVERWH)&&(g->E<8||g->H<4||g->F>7))yes=0;if(ON(g,ANNOY)&&g->trust[i]<0.3)yes=0;if(yes&&g->E>3){g->E-=2;if(ON(g,ANNOY))g->trust[i]-=0.1;if(ON(g,ANGER)&&g->trust[i]<0.4)g->trust[i]=0;}}continue;}
      if(c->child){ /* children eat what their parents bring and stay safe by what their parents know how to do */
        c->age++; C*p1=c->pa>=0?&a[c->pa]:0,*p2=c->pb>=0?&a[c->pb]:0; double need=0.5,sk=0,wy=0;int np=0;
        for(int q=0;q<2;q++){C*p=q?p2:p1;if(!p||!p->alive)continue;np++;sk+=p->skill;wy+=p->ways;p->skill+=0.002*PRACTICE*(1-p->skill);double x=fmin(need,fmax(0,p->E+p->S-2));double fs=fmin(x,p->S);p->S-=fs;p->E-=x-fs;need-=x;}
        if(np){sk/=np;wy/=np;} c->E=fmin(8,c->E-0.5+(0.5-need)); double hz=0.025*(HELPS?1-0.8*sk:0.6)+(HARMS?0.3*env:0);hz*=1-WNURT*wy;
        if(c->E<=0||U()<hz){c->alive=0;forget(a,i);continue;}
        if(c->age>=GROW){c->child=0;c->age=0;o.grown++;c->E=10;c->H=10;c->skill=np?0.3*sk:0;c->ways=np?0.3*wy:0;for(int q=0;q<2;q++){C*p=q?p2:p1;if(p&&p->alive){p->kid=-1;for(int k=0;k<w.K;k++){c->ey[k]=p->ey[k];c->ed[k]=p->ed[k];c->n[k]=fmin(p->n[k],3);}c->bond[(int)(p-a)]=0.6;p->bond[i]=0.6;}}c->pa=c->pb=-1;}
        continue;}
      c->age++;
      if(c->E<8&&c->S>0){double x=fmin(c->S,8-c->E);c->S-=x;c->E+=x;} c->S*=1-w.spoil;
      double p[3]; p[0]=ON(c,HUNGER)?1.6*(1-fmin(1,(c->E+0.5*c->S)/16)):0;p[1]=ON(c,TIRED)?1.2*pow(c->F/10,1.5):0;p[2]=ON(c,WELL)?1.3*(1-c->H/10):0;
      if(ON(c,ANGER))for(int q=0;q<3;q++)p[q]*=1+0.08*fmin(c->wait[q],20);
      c->since++; double cost=0.6; int act=0;
      double eff=1-0.06*c->F,bv=-1e9,avg=0;int bk=0;for(int q=0;q<w.K;q++){avg+=(c->ey[q]-w.c[q])/w.K;double v=c->ey[q]-(ON(c,EFFIC)?w.c[q]:0)-(ON(c,FEAR)?c->ed[q]*w.hurt*(1.0+2.0*(1-c->H/10)):0);if(v>bv){bv=v;bk=q;}}
      double sc[6];sc[0]=family(c,c->E+0.95*c->ey[bk]*eff-0.6-w.c[bk],c->S,c->H-(ON(c,FEAR)?c->ed[bk]*w.hurt:0),c->F+1,c->since,c->same+1,c->skill);
      sc[1]=family(c,c->E-0.4,c->S,c->H,c->F-4,c->since,c->same,c->skill);sc[2]=family(c,c->E-0.6,c->S,c->H+1.2,c->F-1,c->since,c->same,c->skill);
      sc[3]=ON(c,LONELY)?family(c,c->E-0.6,c->S,c->H,c->F+0.3,0,c->same,c->skill):1e9;
      sc[4]=ON(c,BORED)?family(c,c->E-0.6,c->S,c->H,c->F+0.3,c->since,0,c->skill+0.05*(1-c->skill)):ON(c,OLDBORED)?family(c,c->E+0.9*avg*eff-0.6,c->S,c->H-0.05*w.hurt,c->F+1,c->since,0,c->skill):1e9;
      sc[5]=ON(c,HAPPY)?family(c,c->E-0.4,c->S,c->H,c->F-1,c->since,c->same,c->skill):1e9;
      for(int q=1;q<6;q++)if(sc[q]<sc[act]-1e-9)act=q; for(int q=0;q<3;q++){if(q!=act&&p[q]>0.35)c->wait[q]=fmin(20,c->wait[q]+1);else c->wait[q]=0;}
      acts++;
      /* running low: this is where violence can happen. It works. It brings food and it hurts somebody. */
      int fought=0;
      if(c->E<7){
        if(U()<c->viol){int j=T0+(int)(U()*(GM-T0));C*g=&a[j];
          if(j!=i&&g->alive&&!g->child){double x=fmin(4,g->E+g->S-0.5);if(x>0){double fs=fmin(x,g->S);g->S-=fs;g->E-=x-fs;c->E+=x;}g->H-=1.5;c->H-=0.5;g->trust[i]=fmax(0,g->trust[i]-0.3);g->bond[i]=0;att++;fought=1;cost=0.6;
            c->viol+=0.02*(1-c->viol);                         /* it worked so the habit grows */
            LEARN(c,0.1);if(NEWG(c))c->viol*=0.8;                         /* new Guilt: do it less from here on */
            for(int q=T0;q<GM;q++)if(q!=i&&a[q].alive&&!a[q].child&&NEWG(&a[q])&&U()<0.2){a[q].E-=0.3;if(ON(&a[q],GUILT))LEARN(&a[q],0.05);c->viol*=NEWG(c)?0.97:0.99;break;} /* somebody calls it out */
          }}
        else{LEARN(c,0.05);if(NEWG(c)){ /* new Guilt: the other way to eat is to ask whoever is around */
          for(int r=0;r<3&&c->E<7;r++){int j=T0+(int)(U()*(GM-T0));C*g=&a[j];if(j==i||!g->alive||g->child)continue;int yes=GIVES(g)&&g->trust[i]>0.2;if(ON(g,OVERWH)&&(g->E<8||g->H<3))yes=0;if(g->E+g->S<9)yes=0;if(yes){double x=2,fs=fmin(x,g->S);g->S-=fs;g->E-=x-fs;c->E+=x;c->bond[j]=fmin(1,c->bond[j]+0.1);}}}}
      }
      if(fought){c->F=fmin(10,c->F+1);}
      else if(act==1){c->F=fmax(0,c->F-4);cost=0.4;}
      else if(act==2){c->H=fmin(10,c->H+1.2);c->F=fmax(0,c->F-1);}
      else if(act==5){c->F=fmax(0,c->F-1);cost=0.4;}
      else if(act==3){int j=-1;double bs=-1;for(int q=0;q<GM;q++)if(q!=i&&a[q].alive&&!a[q].child){double v=U()+c->bond[q]+(ON(c,ANNOY)?c->trust[q]:0);if(v>bs){bs=v;j=q;}}
        c->since=0;c->F=fmin(10,c->F+0.3);
        if(j>=0&&!a[j].taker){C*g=&a[j];g->since=0;for(int k=0;k<w.K;k++){double na=c->n[k],nb=g->n[k];if(na+nb>0){double m=(na*c->ey[k]+nb*g->ey[k])/(na+nb),dd=(na*c->ed[k]+nb*g->ed[k])/(na+nb);c->ey[k]=g->ey[k]=m;c->ed[k]=g->ed[k]=dd;c->n[k]=g->n[k]=fmax(na,nb);}}
          double up=ON(c,LOVE)?0.25:0.15;c->bond[j]=fmin(1,c->bond[j]+up);g->bond[i]=fmin(1,g->bond[i]+up);}}
      else if(act==4&&ON(c,BORED)){c->skill+=0.05*(1-c->skill);c->same=0;c->F=fmin(10,c->F+0.3);} /* study */
      else{int k=bk; if(act==4){double lo=1e9;for(int q=0;q<w.K;q++){double v=c->n[q]+0.5*U()+(ON(c,FEAR)?20*c->ed[q]:0);if(v<lo){lo=v;k=q;}}c->same=0;} else if(ON(c,IMPULSE)&&U()<0.04)k=(int)(U()*w.K);
        double got=w.y[k]*season*full[k]*eff*(0.6+0.8*U())*(1+WFOOD*c->ways);full[k]*=1-w.deplete/3;cost=0.6+w.c[k];c->F=fmin(10,c->F+1);int hit=U()<w.d[k];if(hit)c->H-=w.hurt;
        double err=fabs(got-c->ey[k])/w.rich;c->n[k]++;double lr=ON(c,DOUBT)?fmax(0.15,1/c->n[k]):1/c->n[k];if(ON(c,HUMOR)&&!hit&&err>0.5)lr=fmin(1,lr*2);
        c->ey[k]+=lr*(got-c->ey[k]);double ld=ON(c,DOUBT)?fmax(0.05,1/(c->n[k]+4)):1/(c->n[k]+4);c->ed[k]+=ld*(hit-c->ed[k]); if(act!=4){if(err<0.4)c->same++;else c->same=0;}
        double room=20-c->E;if(got>room){if(ON(c,FRUGAL))c->S=fmin(30,c->S+got-room);got=room;}c->E+=got;
        if(c->H<=0)for(int q=T0;q<GM;q++)if(a[q].alive&&ON(&a[q],SAD)&&a[q].bond[i]>0.2)a[q].ed[k]+=0.15;}
      c->E-=cost;if(U()<w.mis){if(U()<0.5)c->E-=5;else c->H-=2;}if(c->F>=10)c->H-=0.3;c->H=fmin(10,c->H+0.03);
      if(ON(c,LONELY)&&c->E<4){int asks=ON(c,EMBAR)?1:3;for(int r=0;r<asks;r++){int j=-1;double bs=0.1;for(int q=T0;q<GM;q++)if(q!=i&&a[q].alive&&!a[q].child&&c->bond[q]>0){double v=c->bond[q]+(ON(c,EMBAR)?0.05*a[q].E:0.3*U());if(v>bs){bs=v;j=q;}}if(j<0||c->E>=4)break;C*g=&a[j];int yes=GIVES(g)&&g->trust[i]>0.2;if(ON(g,OVERWH)&&(g->E<8||g->H<3))yes=0;if(g->E+g->S<4)yes=0;double give=ON(g,LOVE)?2+3*g->bond[i]:2;if(!ON(c,EMBAR))g->trust[i]-=0.03;
          if(yes){double x=fmin(give,g->E+g->S-3),fs=fmin(x,g->S);g->S-=fs;g->E-=x-fs;c->E+=x;g->trust[i]=fmin(1,g->trust[i]+0.01);c->trust[j]=fmin(1,c->trust[j]+0.1);}}}
      if(ON(c,LOVE)&&GIVES(c)&&c->E>14)for(int q=T0;q<GM;q++)if(q!=i&&a[q].alive&&!a[q].child&&c->bond[q]>0.5&&a[q].E<3){c->E-=3;a[q].E+=3;break;}
      float fade=ON(c,LOVE)?0.997f:0.98f;for(int q=0;q<GM;q++)c->bond[q]*=fade;
      /* two creatures who both say yes raise a child together */
      if(c->kid<0&&c->E+c->S>12&&c->H>6&&U()<0.1){int slot=-1;for(int q=T0;q<GM;q++)if(!a[q].alive){slot=q;break;}
        int j=-1;double bs=-1e9;if(slot>=0)for(int r=0;r<8;r++){int q=T0+(int)(U()*(GM-T0));C*g=&a[q];if(q==i||!g->alive||g->child||g->kid>=0||g->E+g->S<=12||g->H<=6)continue;double v=CHOICE?g->skill-g->viol+0.3*(U()-0.5):U();if(v>bs){bs=v;j=q;}}
        if(j>=0){C*g=&a[j];double y1=CHOICE?cl(0.3+0.5*(g->skill-g->viol),0.02,0.9):0.35,y2=CHOICE?cl(0.3+0.5*(c->skill-c->viol),0.02,0.9):0.35;
          if(U()<y1&&U()<y2){C*k=&a[slot];memset(k,0,sizeof*k);forget(a,slot);for(int q=0;q<GM;q++)k->trust[q]=0.5;k->alive=k->child=1;k->kid=-1;k->pa=i;k->pb=j;k->rules=U()<0.5?c->rules:g->rules;k->E=8;k->H=10;k->viol=cl((c->viol+g->viol)/2+0.1*(U()-0.5),0,1);c->kid=g->kid=slot;c->E-=3;g->E-=3;}}}
      if(c->E<=0||c->H<=0||(c->age>250&&U()<0.01)){c->alive=0;lifesum+=c->age;deaths++;forget(a,i);}
    }
    env=0.9*env+0.1*att/(double)adults; o.attacks+=att;
  }
  int n=0,s1=0;for(int i=T0;i<GM;i++)if(a[i].alive){if(!a[i].child){o.skill+=a[i].skill;o.viol+=a[i].viol;o.ways+=a[i].ways;}o.pop++;n+=!a[i].child;s1+=a[i].rules==r1;}
  if(!n)o.pop=s1=0; /* children with no grown creature left do not count as a group that lasted */
  o.lived=o.pop>0;if(n){o.skill/=n;o.viol/=n;o.ways/=n;}if(o.pop>0){o.share=s1/o.pop;o.hasshare=1;}o.attacks=acts?1000*o.attacks/acts:0;o.life=deaths?lifesum/deaths:0;return o;}
int main(int argc,char**argv){int W=argc>1?atoi(argv[1]):1000;uint64_t base=argc>2?strtoull(argv[2],0,10):7;if(argc>3)WFOOD=atof(argv[3]);if(argc>4)WNURT=atof(argv[4]);if(argc>5)EVERY=atof(argv[5]);if(argc>6)CHOICE=atoi(argv[6]);
  printf("universes %d  seed %llu  ways bring up to %.0f%% more food  ways make children up to %.0f%% safer  others learn ways at %g speed  creatures choose partners: %s\n",W,(unsigned long long)base,100*WFOOD,100*WNURT,EVERY,CHOICE?"yes":"no");
  World*w=malloc(W*sizeof*w);for(int i=0;i<W;i++){s_=base*1000003ull+i*7919ull;w[i]=mk();}
  unsigned N=ALL&~B(GUILT),OBN=N&~B(BORED)|B(OLDBORED);
  struct{const char*n;unsigned r;}V[]={{"Double Guilt",ALL},{"Plain Guilt",N|B(PLAIN)},{"Old Guilt",N|B(OLDGUILT)},{"No Guilt",N},{"Double Guilt with old Boredom",OBN|B(GUILT)},{"Plain Guilt with old Boredom",OBN|B(PLAIN)},{"No Guilt with old Boredom",OBN}};
  double*p0=malloc(W*8),*g0=malloc(W*8);puts("\nPART 1: everybody in the group follows the same rules");
  printf("%-32s %8s %7s %6s %7s %6s %7s %7s %7s %7s %8s\n","","lasted%","pop","+-","grown","+-","life","skill","ways","viol","attacks");
  for(int v=0;v<7;v++){double l=0,p=0,g=0,lf=0,sk=0,vi=0,wa=0,at=0,d=0,d2=0,e=0,e2=0;int m=0;
    #pragma omp parallel for reduction(+:l,p,g,lf,sk,vi,wa,at,d,d2,e,e2,m) schedule(dynamic,16)
    for(int i=0;i<W;i++){Out o=run(w[i],V[v].r,V[v].r,base*31+i*104729ull);if(v==0){p0[i]=o.pop;g0[i]=o.grown;}l+=o.lived;p+=o.pop;g+=o.grown;lf+=o.life;at+=o.attacks;if(o.lived){m++;sk+=o.skill;vi+=o.viol;wa+=o.ways;}double x=o.pop-p0[i],y=o.grown-g0[i];d+=x;d2+=x*x;e+=y;e2+=y*y;}
    d/=W;e/=W;printf("%-32s %7.1f%% %7.2f %6.2f %7.1f %6.1f %7.1f %7.2f %7.2f %7.2f %8.1f\n",V[v].n,100*l/W,p/W,1.96*sqrt((d2/W-d*d)/W),g/W,1.96*sqrt((e2/W-e*e)/W),lf/W,m?sk/m:0,m?wa/m:0,m?vi/m:0,at/W);fflush(stdout);}
  puts("\nPART 2: half the founders have the first one and half have the second. How much of the last generation has the first (50 is a tie)");
  int P[][2]={{0,1},{0,2},{0,3},{1,3},{1,2}};
  for(int r=0;r<5;r++){unsigned x=V[P[r][0]].r,y=V[P[r][1]].r;double t=0,t2=0;int m=0;
    #pragma omp parallel for reduction(+:t,t2,m) schedule(dynamic,16)
    for(int i=0;i<W;i++){Out o=(i&1)?run(w[i],y,x,base*31+i*104729ull):run(w[i],x,y,base*31+i*104729ull);if(o.hasshare){double z=(i&1)?1-o.share:o.share;t+=z;t2+=z*z;m++;}}
    t/=m;printf("%-14s against %-14s %7.1f%% +- %.1f   (%d universes where somebody was left)\n",V[P[r][0]].n,V[P[r][1]].n,100*t,196*sqrt((t2/m-t*t)/m),m);fflush(stdout);}
}
