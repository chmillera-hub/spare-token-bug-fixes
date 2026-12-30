/* Long run: does a small edge in raising young grow over many generations?
   Same creatures as doubleskill.c. New here: groups sit in chains of islands and a run can last a very long time.
   When a young creature is grown it may walk to another group in the same chain (chance WALK). With WALK 0 every group is on its own.
   Half of the first creatures have Double Guilt and half have the other kind.
   Build: gcc -O3 -march=native -fopenmp longrun.c -lm -o longrun
   Run:   ./longrun CHAINS GROUPS_PER_CHAIN SEED TURNS WALK FIRSTSHARE WHO   WHO: 0 is against No Guilt, 1 is against Plain Guilt, 2 is a fake rule that does nothing
   This is a toy. The numbers are about these made-up creatures and not about people. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
enum {ANGER,ANNOY,BORED,DOUBT,EFFIC,EMBAR,FEAR,FRUGAL,GUILT,HAPPY,HUMOR,HUNGER,IMPULSE,LONELY,LOVE,OVERWH,SAD,TIRED,WELL,OLDBORED,OLDGUILT,PLAIN,FAKE,NR};
static const char*NM[NR]={"Anger","Annoyance","Boredom","Doubt","Efficiency","Embarrassment","Fear","Frugality","Guilt","Happiness","Humor","Hunger","Impulsivity","Loneliness","Love","Overwhelm","Sadness","Tiredness","Wellness","OldBoredom","OldGuilt","PlainGuilt","Fake"};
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
typedef struct{unsigned rules;int alive,taker,child,pa,pb,kid,gen;double age,skill,viol,ways,same;double E,S,H,F,ey[KM],ed[KM],n[KM],wait[3],since;float trust[GM],bond[GM];}C;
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
typedef struct{World w;C a[GM];double full[KM],env;}Grp;
static __thread int walk_[GM*2],nw_;
static void start(Grp*g_,unsigned r1,unsigned r2,double first){
  World w=g_->w;C*a=g_->a;memset(a,0,sizeof g_->a);for(int k=0;k<KM;k++)g_->full[k]=1;g_->env=0;
  int T0=w.takers; /* takers sit in the first slots */
  for(int i=0;i<GM;i++){C*c=&a[i];c->pa=c->pb=c->kid=-1;for(int j=0;j<GM;j++)c->trust[j]=0.5;if(i<T0+10){c->alive=1;c->taker=i<T0;c->rules=U()<first?r1:r2;c->E=12;c->H=10;c->age=100*U();c->skill=0.2*U();c->viol=VSTART*U();for(int k=0;k<w.K;k++){c->ey[k]=w.rich;c->ed[k]=0.05;}}}
}
static void turn(Grp*g_,int t){ World w=g_->w;C*a=g_->a;double*full=g_->full,env=g_->env;int T0=w.takers;nw_=0;

    double season=1+w.amp*sin(6.283185*t/w.period);
    if(U()<w.drift)site(&w,(int)(U()*w.K)); for(int k=0;k<w.K;k++)full[k]+=w.regrow*(1-full[k]);
    int adults=0,att=0; for(int i=T0;i<GM;i++)adults+=a[i].alive&&!a[i].child; if(!adults)return; 
    for(int i=0;i<GM;i++){C*c=&a[i]; if(!c->alive)continue;
      if(c->taker){int j=(int)(U()*GM);if(a[j].alive&&!a[j].taker&&!a[j].child&&U()<0.3){C*g=&a[j];int yes=GIVES(g);if(ON(g,OVERWH)&&(g->E<8||g->H<4||g->F>7))yes=0;if(ON(g,ANNOY)&&g->trust[i]<0.3)yes=0;if(yes&&g->E>3){g->E-=2;if(ON(g,ANNOY))g->trust[i]-=0.1;if(ON(g,ANGER)&&g->trust[i]<0.4)g->trust[i]=0;}}continue;}
      if(c->child){ /* children eat what their parents bring and stay safe by what their parents know how to do */
        c->age++; C*p1=c->pa>=0?&a[c->pa]:0,*p2=c->pb>=0?&a[c->pb]:0; double need=0.5,sk=0,wy=0;int np=0;
        for(int q=0;q<2;q++){C*p=q?p2:p1;if(!p||!p->alive)continue;np++;sk+=p->skill;wy+=p->ways;p->skill+=0.002*PRACTICE*(1-p->skill);double x=fmin(need,fmax(0,p->E+p->S-2));double fs=fmin(x,p->S);p->S-=fs;p->E-=x-fs;need-=x;}
        if(np){sk/=np;wy/=np;} c->E=fmin(8,c->E-0.5+(0.5-need)); double hz=0.025*(HELPS?1-0.8*sk:0.6)+(HARMS?0.3*env:0);hz*=1-WNURT*wy;
        if(c->E<=0||U()<hz){c->alive=0;forget(a,i);continue;}
        if(c->age>=GROW){c->child=0;c->age=0;walk_[nw_++]=i;c->E=10;c->H=10;c->skill=np?0.3*sk:0;c->ways=np?0.3*wy:0;for(int q=0;q<2;q++){C*p=q?p2:p1;if(p&&p->alive){p->kid=-1;for(int k=0;k<w.K;k++){c->ey[k]=p->ey[k];c->ed[k]=p->ed[k];c->n[k]=fmin(p->n[k],3);}c->bond[(int)(p-a)]=0.6;p->bond[i]=0.6;}}c->pa=c->pb=-1;}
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
          if(U()<y1&&U()<y2){C*k=&a[slot];memset(k,0,sizeof*k);forget(a,slot);for(int q=0;q<GM;q++)k->trust[q]=0.5;k->alive=k->child=1;k->kid=-1;k->gen=1+(c->gen>g->gen?c->gen:g->gen);k->pa=i;k->pb=j;k->rules=U()<0.5?c->rules:g->rules;k->E=8;k->H=10;k->viol=cl((c->viol+g->viol)/2+0.1*(U()-0.5),0,1);c->kid=g->kid=slot;c->E-=3;g->E-=3;}}}
      if(c->E<=0||c->H<=0||(c->age>250&&U()<0.01)){c->alive=0;forget(a,i);}
    }
    env=0.9*env+0.1*att/(double)adults; 
  
  g_->env=env;g_->w=w;}
int main(int argc,char**argv){int M=atoi(argv[1]),L=atoi(argv[2]);uint64_t base=strtoull(argv[3],0,10);int T=atoi(argv[4]);double WALK=atof(argv[5]),first=atof(argv[6]);int who=atoi(argv[7]);
  unsigned N=ALL&~B(GUILT),x=ALL,y=who==0?N:who==1?N|B(PLAIN):ALL|B(FAKE);
  int ck[]={0,1500,3000,6000,12000,18000,24000,36000,48000},nc=0;while(nc<9&&ck[nc]<=T)nc++;
  double sh[9]={0},sh2[9]={0},gn[9]={0},gr[9]={0},hi[9]={0},lo[9]={0},pp[9]={0};int m[9]={0};
  #pragma omp parallel for schedule(dynamic,1) reduction(+:sh,sh2,gn,gr,hi,lo,pp,m)
  for(int z=0;z<M;z++){Grp*g=malloc(L*sizeof*g);s_=base*1000003ull+z*7919ull;for(int q=0;q<L;q++){g[q].w=mk();start(&g[q],x,y,first);}
    int c=0;for(int t=0;t<=T;t++){
      if(c<nc&&t==ck[c]){double n=0,k=0,ge=0;int live=0;for(int q=0;q<L;q++){int u=0;for(int i=g[q].w.takers;i<GM;i++)if(g[q].a[i].alive){n++;u++;k+=g[q].a[i].rules==x;ge+=g[q].a[i].gen;}live+=u>0;}
        gr[c]+=100.0*live/L;pp[c]+=n/L;if(n){double f=k/n;sh[c]+=f;sh2[c]+=f*f;m[c]++;gn[c]+=ge/n;hi[c]+=f>0.9;lo[c]+=f<0.1;}c++;}
      if(t==T)break;
      for(int q=0;q<L;q++){turn(&g[q],t);int n=nw_,wk[GM*2];memcpy(wk,walk_,n*sizeof(int));
        for(int e=0;e<n;e++)if(WALK>0&&U()<WALK){C*a=&g[q].a[wk[e]];if(!a->alive)continue;int d=(int)(U()*L);if(d==q)continue;int slot=-1;for(int i=g[d].w.takers;i<GM;i++)if(!g[d].a[i].alive){slot=i;break;}if(slot<0)continue;
          C k=*a;a->alive=0;forget(g[q].a,wk[e]);for(int i=0;i<GM;i++){k.trust[i]=0.5;k.bond[i]=0;}k.kid=k.pa=k.pb=-1;for(int r=0;r<KM;r++){k.ey[r]=g[d].w.rich;k.ed[r]=0.05;k.n[r]=0;}k.same=0;forget(g[d].a,slot);g[d].a[slot]=k;}}}
    free(g);}
  printf("\nDouble Guilt against %s   %d chains of %d groups   seed %llu   chance of walking to another group %g   starting share %g\n",who==0?"No Guilt":who==1?"Plain Guilt":"a fake rule that does nothing",M,L,(unsigned long long)base,WALK,first);
  printf("%7s %12s %10s %6s %16s %16s %14s %10s\n","turns","generations","share%","+-","chains over 90%","chains under 10%","groups alive%","per group");
  for(int c=0;c<nc;c++){double f=sh[c]/m[c];printf("%7d %12.1f %9.1f%% %6.1f %15.0f%% %15.0f%% %13.1f%% %10.1f\n",ck[c],gn[c]/m[c],100*f,196*sqrt((sh2[c]/m[c]-f*f)/m[c]),100*hi[c]/m[c],100*lo[c]/m[c],gr[c]/M,pp[c]/M);}
}
