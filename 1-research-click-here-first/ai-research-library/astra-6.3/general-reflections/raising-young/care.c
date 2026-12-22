/* Compiled with build.py, which imports the exact foraging engine. */
#include "life.generated.c"
enum {WANDER=4, MIX=5, NPOL=5, CAP=10, KIDS=12, METRICS=23};
static const char *names[]={"ordinary","study","peace","both","wander"};
static const char *modes[]={"blind","skill","conduct","both","weak"};
static const char *labels[]={"regular","no_witness","no_solution","expensive","quiet","backup"};
typedef long long Counts[NPOL][METRICS];

static uint64_t key(uint64_t base,int index,int gen,int stream){
    return base*988777ull+index*103043ull+gen*6000000089ull+stream*433494437ull;
}
static void init(int group,int index,uint64_t base){
    s_=key(base,index,0,1);
    memset(kind,0,sizeof kind);
    for(int i=0;i<CAP;i++) kind[i]=group==MIX?(i+index)%4:group;
    if(group==MIX)shuffle(kind,CAP);
}
static void adults(World w,int n,uint64_t base,int index,int gen) {
    memset(track,0,sizeof track);
    encounter_seed=key(base,index,gen,2);
    double sv;
    run(w,ALL,n,0,base*31+index*104729ull+gen*901231789ull,&sv);
    int force=0,hits=0;
    for(int i=0;i<n;i++) {
        force+=track[i].force; hits+=track[i].hit;
        assert(track[i].lessons<=6 && track[i].learned<=track[i].search);
        assert((kind[i]&1)||!track[i].lessons);
        assert((kind[i]&2)||(!track[i].calls&&!track[i].search));
    }
    assert(force==hits);
}
static int eligible(int i) {
    C *c=endstate+i;
    return c->alive && c->H>=4 && c->E+c->S>=6;
}
static double reputation(int i,int mode) {
    Record *r=track+i;
    double v=0;
    if(mode==4) return .25*(.6*r->lessons/6.-1.2*r->force/fmax(1,r->offers));
    if(mode&1) v+=.6*r->lessons/6.;
    if(mode&2) v-=1.2*r->force/fmax(1,r->offers);
    return v;
}
static int breed(int n,int mode,int transfer,int *next,uint64_t seed,Counts totals) {
    int free_now[CAP],kids[KIDS],count=0;
    double pair[CAP][CAP]={{0}};
    for(int i=0;i<n;i++) {
        C *c=endstate+i;
        Record *r=track+i;
        long long *x=totals[kind[i]];
        free_now[i]=eligible(i);
        x[0]++; x[1]+=c->died; x[2]+=c->alive; x[3]+=free_now[i];
        x[4]+=r->ticks; x[5]+=r->hungry; x[6]+=r->hurt;
        x[7]+=r->lessons; x[8]+=r->offers; x[9]+=r->risks;
        x[10]+=r->search; x[11]+=r->learned; x[12]+=r->calls;
        x[13]+=r->called; x[14]+=r->force; x[15]+=r->hit; x[21]+=r->own; x[22]+=r->help;
        /* Draw once per candidate pair, shared by both participants.
           No policy flag is read by the pairing or care scoring functions. */
        for(int j=i+1;j<n;j++) {
            s_=seed+8179*i+101103*j;
            pair[i][j]=U()+reputation(i,mode)+reputation(j,mode);
        }
    }
    for(int slot=0;slot<3;slot++){
        int u=-1,v=-1;
        double top=-1e10;
        for(int i=0;i<n;i++)if(free_now[i])
            for(int j=i+1;j<n;j++)if(free_now[j]&&pair[i][j]>top) {
                u=i;v=j;top=pair[i][j];
            }
        if(u<0)break;
        assert(u!=v && eligible(u)&&eligible(v));
        free_now[u]=free_now[v]=0;
        int passed=0;
        /* Each parent can spend up to 4 units without dipping below 4.
           This is a terminal budget, since adults retire after breeding. */
        int born=(int)fmin(4,floor(fmin(endstate[u].E+endstate[u].S,
                                        endstate[v].E+endstate[v].S)-4));
        assert(born>=2 && born<=4);
        for(int k=0;k<born;k++) {
            s_=seed+10000003ull+u*1000033ull+v*8191ull+k*97ull;
            int feed=U()<.5?u:v, shelter=feed==u?v:u;
            int food_skill=(track[feed].lessons+1)/2;
            int home_skill=track[shelter].lessons/2;
            double test1=U(),test2=U(),inherit=U();
            if(test1<.72+transfer*.08*food_skill && test2<.72+transfer*.08*home_skill) {
                kids[count++]=kind[inherit<.5?u:v]; passed++;
            }
        }
        for(int j=0;j<2;j++) {
            long long *x=totals[kind[j?u:v]];
            x[16]++;x[17]+=born;x[18]+=passed;x[19]+=(passed>0);
        }
    }
    assert(count<=KIDS);
    s_=seed+2147119ull;
    shuffle(kids,count);
    int keep=count<CAP?count:CAP;
    for(int j=0;j<keep;j++) {next[j]=kids[j]; totals[kids[j]][20]++;}
    return keep;
}
static void dump(int w,int g,int mode,int group,int setup,int transfer,Counts totals) {
    for(int k=0;k<NPOL;k++) if(totals[k][0] || totals[k][20]) {
        printf("%d,%d,%s,%s,%s,%d,%s",w,g,modes[mode],group==MIX?"mixed":"uniform",
               labels[setup],transfer,names[k]);
        for(int j=0;j<METRICS;j++)printf(",%lld",totals[k][j]);
        puts("");
    }
}
static void setup_world(int setup){
    backup=(setup==5); disputes=(setup!=4); witnesses=(setup!=1);
    chances=(setup==2?0:1); tuition=(setup==3?5:1.2);
}
int main(int argc,char **argv){
    if(argc!=4){fprintf(stderr,"usage: ./care first_index stop_index seed\n");return 1;}
    int first=atoi(argv[1]),stop=atoi(argv[2]);
    uint64_t base=strtoull(argv[3],0,10);
    FAMILY=1;TOGETHER=0;
    puts("world,generation,choice,pool,setup,transfer,policy,entered,turns,alive,eligible,active,hungry,hurt,lessons,offers,risks,searches,solutions,calls,interruptions,force,hits,paired,birth_credit,independent_credit,parents,retained,own,help");
    for(int w=first;w<stop;w++){
        s_=base*1000003ull+w*7919ull;
        World world=mk();
        for(int setup=0;setup<=5;setup++){
            setup_world(setup);
            for(int group=setup?MIX:0;group<=MIX;group++){
                init(group,w,base);
                adults(world,CAP,base,w,0);
                int founders[CAP]; memcpy(founders,kind,sizeof founders);
                for(int mode=(group==MIX?0:3);mode<=(group==MIX && !setup?4:3);mode++) {
                    for(int transfer=1;transfer>=((group==MIX&&!setup)?0:1);transfer--){
                        int next[CAP],n=CAP;
                        memcpy(kind,founders,sizeof founders);
                        Counts row={{0}};
                        n=breed(n,mode,transfer,next,key(base,w,0,3),row);
                        dump(w,0,mode,group,setup,transfer,row);
                    }
                }
                if(!setup&&group==MIX) {
                    /* Four reproductive rounds. The first row is already saved. */
                    for(int mode=0;mode<=3;mode+=3){
                        memcpy(kind,founders,sizeof founders);
                        if(mode)adults(world,CAP,base,w,0);
                        int n=CAP,next[CAP];
                        for(int g=0;g<4 && n>0;g++){
                            if(g) {
                                memcpy(kind,next,n*sizeof *kind);
                                adults(world,n,base,w,g);
                            }
                            Counts row={{0}};
                            n=breed(n,mode,1,next,key(base,w,g,3),row);
                            if(g)dump(w,g,mode,group,setup,1,row);
                        }
                    }
                }
            }
        }
    }
    return 0;
}
