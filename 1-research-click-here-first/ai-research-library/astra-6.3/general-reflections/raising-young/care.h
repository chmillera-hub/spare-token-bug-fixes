/* Supplement to the unchanged adult foraging model. Every occurrence of
   aggression is a stylized transfer plus injury. No biological calibration. */
#include <assert.h>
typedef struct {
    int ticks, hungry, hurt, lessons;
    int offers, risks, search, learned, calls, called, force, hit, own, help;
} Record;
static Record track[GM];
static C endstate[GM];
/* bit 0 = study after familiarity, bit 1 = nonviolent search + witness.
   4 = old wandering in place of study. Old giving stays on everywhere. */
static int kind[GM], disputes, witnesses, backup;
static double tuition, chances;
static uint64_t encounter_seed;
static void shuffle(int *v,int n) {
    for(int i=n-1;i>0;i--) { int j=(int)(U()*(i+1)); int tmp=v[i];v[i]=v[j];v[j]=tmp; }
}
static void encounter(C *a,int n,int t) {
    uint64_t saved=s_;
    s_=encounter_seed+100003ull*t;
    int ids[GM],m=0;
    for(int i=0;i<n;i++) if(a[i].alive) ids[m++]=i;
    shuffle(ids,m);
    for(int p=0;p+1<m;p+=2) {
        int i=ids[p],j=ids[p+1],k=m>=3?ids[(p+2)%m]:-1;
        Record *r=&track[i];
        double proposal=U(), alternative=U(), voice=U();
        r->offers++;
        /* The background is a 2+2 ration. An unresolved act makes it 3+1.
           Normal sharing is already included in daily intake, hence net zero. */
        if(proposal >= ((a[i].E+a[i].S<10)?0.75:0.35))continue;
        r->risks++;
        int peaceful=0;
        if((kind[i]&2) && a[i].E>4.25) {
            a[i].E-=.25;
            r->search++;
            if(alternative < chances*(.6+.1*fmin(3,r->learned))) {
                r->learned++; peaceful=1;
            }
        }
        if(!peaceful && k>=0 && witnesses && (kind[k]&2) && a[k].E>6.25) {
            a[k].E-=.25; track[k].calls++;
            if(voice < chances*.5) { track[k].called++; peaceful=1; }
        }
        /* Optional second route for an initiator whose initial attempt
           and any intervention failed. Spend one stored unit instead of
           taking it from the partner, or accept one from a willing witness.
           Each transfer debits a real store and protects the last 4 units. */
        if(!peaceful && backup && (kind[i]&2) && a[i].E<=19) {
            if(a[i].S>=5) {
                a[i].S--; a[i].E++; r->own++; peaceful=1;
            } else if(k>=0 && (kind[k]&2) && a[k].H>=6 && a[k].E>=8 && a[k].S>=5){
                a[k].S--; a[i].E++; r->help++; peaceful=1;
            }
        }
        if(!peaceful) {
            r->force++; track[j].hit++;
            a[i].E=fmin(20,a[i].E+1);
            a[j].E-=1; a[j].H-=1.5;
        }
    }
    /* Match the adult code's zero-based lifespan definition. */
    for(int i=0;i<n;i++) if(a[i].alive && (a[i].E<=0 || a[i].H<=0)) {
        a[i].alive=0; a[i].died=t;
    }
    s_=saved;
}
