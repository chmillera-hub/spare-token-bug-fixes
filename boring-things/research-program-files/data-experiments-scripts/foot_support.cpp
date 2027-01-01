// A foot presses on circles. Touching circles push back. Circles try to hold the foot with as few touching circles as possible.
// Overdamped motion with springy contacts. No friction and no gravity. Circle width 1 in the smart tests.
// Build: g++ -O2 -pthread -o foot foot_support.cpp   Run: ./foot all | ./foot frames | ./foot pileframes
#include <bits/stdc++.h>
using namespace std;
const double K=2000,DT=1e-4;
struct Rule{double leave=15,call=32,p=.1,hear=4,join=.3,quiet=.5,touch=.5;bool canLeave=true,canReturn=true,steer=true,talk=true,ready=true;};
struct World{
  int n=0;vector<double>x,y,r,load,press,up,dn,refr,side;vector<int>on,dead,call,want;double W=18,foot=10.02,F=60,cx=9,hw=9;double g=150,motor=4,noise=.02;
  double roof=10;mt19937 rng{1};normal_distribution<double>G{0,1};uniform_real_distribution<double>U{0,1};
  vector<vector<int>>nb;long t=0;int touching=0,carrying=0;double reach=.38;
  void add(double a,double b,double c){x.push_back(a);y.push_back(b);r.push_back(c);load.push_back(0);press.push_back(0);up.push_back(0);dn.push_back(0);refr.push_back(1);side.push_back(n%2?1:-1);on.push_back(0);dead.push_back(0);call.push_back(0);want.push_back(1);n++;}
  void lists(){nb.assign(n,{});for(int i=0;i<n;i++)if(!dead[i])for(int j=i+1;j<n;j++)if(!dead[j]&&fabs(x[i]-x[j])<2.6&&fabs(y[i]-y[j])<2.2)nb[i].push_back(j);}
  bool under(int i){return fabs(x[i]-cx)<hw;}
  double top(int i){return under(i)?foot:roof;}
  // smart=false gives plain sand
  void step(bool smart){
    if(t%200==0)lists();
    static thread_local vector<double>fx,fy;static thread_local vector<int>a,b;fx.assign(n,0);fy.assign(n,0);
    for(int i=0;i<n;i++){up[i]=dn[i]=0;on[i]=0;}
    double Ft=0;
    for(int i=0;i<n;i++)if(!dead[i])for(int j:nb[i])if(!dead[j]){double dx=x[j]-x[i],dy=y[j]-y[i],s=r[i]+r[j],d2=dx*dx+dy*dy;if(d2>=s*s||d2<1e-12)continue;double d=sqrt(d2),f=K*(s-d),ux=dx/d,uy=dy/d;
      fx[i]-=f*ux;fy[i]-=f*uy;fx[j]+=f*ux;fy[j]+=f*uy;on[i]=on[j]=1;int hi=uy>0?j:i,lo=uy>0?i:j;double v=f*fabs(uy);up[lo]+=v;dn[hi]+=v;}
    for(int i=0;i<n;i++)if(!dead[i]){
      double f=K*(r[i]-y[i]);if(f>0){fy[i]+=f;dn[i]+=f;on[i]=1;}
      f=K*(y[i]+r[i]-top(i));if(f>0){fy[i]-=f;up[i]+=f;on[i]=1;if(under(i))Ft+=f;}
      f=K*(r[i]-x[i]);if(f>0)fx[i]+=f;f=K*(x[i]+r[i]-W);if(f>0)fx[i]-=f;}
    if(smart)motors(fx,fy);
    double s=noise*sqrt(DT)*7;
    for(int i=0;i<n;i++)if(!dead[i]){x[i]+=DT*fx[i]+(s>0?s*G(rng):0);y[i]+=DT*fy[i];load[i]+=.002*(min(up[i],dn[i])-load[i]);press[i]+=.01*(max(up[i],dn[i])-press[i]);}
    foot+=DT*.04*(Ft-F);foot=max(foot,1.);t++;
    touching=carrying=0;for(int i=0;i<n;i++)if(!dead[i]){touching+=on[i];carrying+=min(up[i],dn[i])>.5;}
  }
  vector<int>A,B;vector<vector<int>>near2;double quietUntil=0;
  void near(){near2.assign(n,{});for(int i=0;i<n;i++)if(!dead[i])for(int j:nb[i]){near2[i].push_back(j);near2[j].push_back(i);}A.assign(n,-1);B.assign(n,-1);vector<double>da(n,9),db(n,9);for(int i=0;i<n;i++)if(!dead[i])for(int j:nb[i])if(!dead[j]&&fabs(x[i]-x[j])<.8){int hi=y[j]>y[i]?j:i,lo=hi==j?i:j;double d=y[hi]-y[lo];if(d<.45)continue;if(d<da[lo]){da[lo]=d;A[lo]=hi;}if(d<db[hi]){db[hi]=d;B[hi]=lo;}}}
  void motors(vector<double>&fx,vector<double>&fy){if(t%20==0)near();
    for(int i=0;i<n;i++)if(!dead[i]){double mx=0,my=0;int a=A[i],b=B[i];
      if(want[i]){if(R.steer){double c=0;int k=0;if(a>=0)c+=x[a]-x[i],k++;if(b>=0)c+=x[b]-x[i],k++;if(k)mx=g*c;}}
      else{ // step aside: zigzag away from the circles above and below and keep a small gap
        double c=0;int k=0;if(a>=0)c+=x[i]-x[a],k++;if(b>=0)c+=x[i]-x[b],k++;if(k){c/=k;double sg=fabs(c)>.05?(c>0?1:-1):side[i];mx=20*(sg*reach-c);}
        double hi=a>=0?y[a]:top(i)+.38,lo=b>=0?y[b]:-.38;my=20*((hi+lo)/2-y[i]);}
      double lf=max(-.75,x[i]-2.2),rt=min(W+.75,x[i]+2.2);
      for(int j:near2[i])if(!dead[j]&&fabs(y[i]-y[j])<.6&&fabs(x[i]-x[j])>.7){if(x[j]<x[i])lf=max(lf,x[j]);else rt=min(rt,x[j]);}
      if(R.ready)mx+=6*((lf+rt)/2-x[i]); // stay evenly spread between the columns on both sides
      for(int j:near2[i])if(!dead[j]&&fabs(y[i]-y[j])<.75){double d=x[i]-x[j],gp=fabs(d)-r[i]-r[j];if(gp<.12)mx+=(d>0?1:-1)*25*(.12-gp);} // stay clear of next-door circles
      fx[i]+=max(-motor,min(motor,mx));fy[i]+=max(-motor,min(motor,my));}}
  Rule R;
  vector<double>heardLeave;
  bool hears(int i,int j){return hypot(x[i]-x[j],y[i]-y[j])<R.hear;}
  void decide(){ // every .02 time units each circle uses only its own force and messages from nearby circles
    if((int)heardLeave.size()!=n)heardLeave.assign(n,0);
    for(int i=0;i<n;i++)call[i]=!dead[i]&&(load[i]>R.call||(press[i]>R.touch&&load[i]<.5*press[i]));
    vector<int>h(n,0);for(int i=0;i<n;i++)if(!dead[i])for(int j=0;j<n&&!h[i];j++)if(call[j]&&hears(i,j))h[i]=1;
    for(int i=0;i<n;i++){refr[i]-=.02;heardLeave[i]-=.02;}
    for(int i=0;i<n;i++)if(!dead[i]&&refr[i]<=0){
      if(R.talk){ // the circle nearest the foot speaks for its column and the message passes down from neighbor to neighbor
        if(A[i]>=0)continue;vector<int>c;for(int j=i;j>=0&&c.size()<40;j=B[j])c.push_back(j);
        int w=0;double l=0,mx=0;bool hc=false;for(int j:c){w+=want[j];l+=load[j]/c.size();mx=max(mx,press[j]);hc|=h[j];}
        if(2*w>(int)c.size()){
          if(w<(int)c.size()&&!hc)for(int j:c)want[j]=1;
          if(R.canLeave&&mx<R.leave&&!hc&&heardLeave[i]<=0&&U(rng)<R.p){for(int j:c){want[j]=0;refr[j]=R.quiet;}for(int k=0;k<n;k++)if(A[k]<0&&hears(i,k))heardLeave[k]=R.quiet;}}
        else if(R.canReturn&&hc&&U(rng)<R.join){for(int j:c){want[j]=1;refr[j]=1;}}}
      else if(want[i]){if(R.canLeave&&load[i]<R.leave&&U(rng)<(load[i]<.3?.5:R.p)){want[i]=0;refr[i]=R.quiet;}}
      else if(R.canReturn&&h[i]&&U(rng)<R.join){want[i]=1;refr[i]=1;}}}
  void grid(int lanes=12){for(int l=0;l<lanes;l++)for(int k=0;k<10;k++)add(W/lanes*(l+.5),.5+k*1.0,.5);}
};
struct Out{double held=0,touch=0,carry=0,good=0;double lost=-1;};
// stages: load and foot centre and half width and duration
struct Stage{double F,cx,hw,T;};
Out runSmart(Rule R,vector<Stage>S,unsigned seed,double cap,int killAt=-1,int kills=0,bool fr=false,vector<double>*curve=nullptr){
  World w;w.rng.seed(seed);w.R=R;w.grid();Out o;double tot=0;long step=0;bool dead=false;
  for(auto&s:S){w.F=s.F;bool moved=step==0||s.cx!=w.cx||s.hw!=w.hw;if(moved&&step){w.cx=s.cx;w.hw=s.hw;w.foot=10.02;}
    for(long k=0;k<s.T/DT;k++,step++){if(!dead){w.F=moved?s.F*min(1.,k*DT/2):s.F;w.step(true);if(k%200==0)w.decide();
        if(step==killAt){vector<int>c;for(int i=0;i<w.n;i++)if(w.load[i]>1)c.push_back(i);shuffle(c.begin(),c.end(),w.rng);for(int i=0;i<kills&&i<(int)c.size();i++)w.dead[c[i]]=1;w.lists();w.near();}
        if(w.foot<8.5){dead=true;o.lost=step*DT;}}
      if(fr&&step%1500==0&&!dead){printf("F %.2f %.3f %.0f %.2f %.2f %d\n",step*DT,w.foot,w.F,w.cx,w.hw,w.touching);for(int i=0;i<w.n;i++)if(!w.dead[i])printf("%.3f %.3f %.3f %.2f %d\n",w.x[i],w.y[i],w.r[i],min(w.up[i],w.dn[i]),w.on[i]);}
      if(k%200==0){tot++;double need=10*ceil(s.F/cap);if(!dead){o.held++;o.touch+=w.touching;o.carry+=w.carrying;o.good+=min(1.,need/max(1,w.touching));}if(curve)curve->push_back(dead?-1:w.touching);}}}
  o.touch/=max(1.,o.held);o.carry/=max(1.,o.held);o.held/=tot;o.good/=tot;return o;}
template<class Fn>void par(int n,Fn f){atomic<int>k(0);vector<thread>t;for(int a=0;a<2;a++)t.emplace_back([&]{for(int i;(i=k++)<n;)f(i);});for(auto&q:t)q.join();}
Out many(Rule R,vector<Stage>S,int n,double cap,unsigned s0=1,int ka=-1,int kl=0){vector<Out>v(n);par(n,[&](int i){v[i]=runSmart(R,S,s0+i,cap,ka,kl);});Out o;int c=0;for(auto&q:v){o.held+=q.held/n;o.touch+=q.touch/n;o.carry+=q.carry/n;o.good+=q.good/n;c+=q.lost>=0;}o.lost=c;return o;}
void show(string s,Out o,int n){printf("%-46s score %5.1f | foot held up %5.1f%% of the time | touching %5.1f | carrying %5.1f | collapsed in %d of %d runs\n",s.c_str(),100*o.good,100*o.held,o.touch,o.carry,(int)o.lost,n);fflush(stdout);}
World pile(unsigned seed,double F){World w;w.rng.seed(seed);w.noise=0;w.W=16;w.cx=8;w.hw=8;w.F=F;double A=0;vector<double>r;while(A<16*10*.84){double q=.4+.2*w.U(w.rng);r.push_back(q);A+=M_PI*q*q;}
  w.foot=16;for(double q:r){w.add(q+w.U(w.rng)*(16-2*q),q+w.U(w.rng)*(15),q);}
  // soften the start: push overlaps apart with small steps
  for(int k=0;k<3000;k++){w.lists();for(int i=0;i<w.n;i++)for(int j:w.nb[i]){double dx=w.x[j]-w.x[i],dy=w.y[j]-w.y[i],s=w.r[i]+w.r[j],d=hypot(dx,dy);if(d<s&&d>1e-9){double m=.3*(s-d)/d;w.x[i]-=dx*m;w.y[i]-=dy*m;w.x[j]+=dx*m;w.y[j]+=dy*m;}}
    for(int i=0;i<w.n;i++){w.x[i]=min(16-w.r[i],max(w.r[i],w.x[i]));w.y[i]=min(16-w.r[i],max(w.r[i],w.y[i]));}}
  for(long k=0;k<400000;k++)w.step(false);return w;}
int prune(World&w,double&f0,int mode){ // mode 0: remove only zero force circles at once. mode 1: one at a time keep the removal if the foot sinks less than .3
  f0=w.foot;if(mode==0){for(int i=0;i<w.n;i++)if(!w.on[i])w.dead[i]=1;}
  else{vector<int>need(w.n,0);for(;;){int b=-1;double bf=1e9;for(int i=0;i<w.n;i++)if(!w.dead[i]&&!need[i]){double f=max(w.up[i],w.dn[i]);if(f<bf){bf=f;b=i;}}if(b<0)break;World s=w;w.dead[b]=1;w.lists();for(int k=0;k<20000;k++)w.step(false);
      if(w.foot<f0-.3){need[b]=1;auto q=need;w=s;need=q;}}}
  w.lists();for(int k=0;k<50000;k++)w.step(false);int c=0;for(int i=0;i<w.n;i++)c+=!w.dead[i];return c;}
double breakLoad(double g,bool steer,unsigned seed){World w;w.rng.seed(seed);w.g=g;w.R.steer=steer;w.W=3;w.cx=1.5;w.hw=1.5;w.F=1;for(int k=0;k<10;k++)w.add(1.5,.5+k,.5);for(long k=0;;k++){w.step(true);w.F=1+k*DT*4;if(w.foot<8.5)return w.F;if(w.F>400)return 400;}}
int main(int c,char**v){string m=c>1?v[1]:"all";
  if(m=="pileframes"){World w=pile(3,60);auto pr=[&](){printf("F %.2f %.3f %.0f %.2f %.2f %d\n",0.,w.foot,w.F,w.cx,w.hw,w.touching);for(int i=0;i<w.n;i++)if(!w.dead[i])printf("%.3f %.3f %.3f %.2f %d\n",w.x[i],w.y[i],w.r[i],max(w.up[i],w.dn[i]),w.on[i]);};pr();double f;prune(w,f,1);pr();return 0;}
  vector<Stage>steps={{60,9,9,8},{120,9,9,8},{40,9,9,8},{60,5.25,4.5,8},{60,12.75,4.5,8}};const double cap=40;Rule B;
  if(m=="frames"){runSmart(B,steps,c>2?atoi(v[2]):1,cap,-1,0,true);return 0;}
  if(m=="all"||m=="col"){puts("== 1 how much load one column of 10 circles holds before it folds");for(double g:{0.,20.,50.,100.,150.}){vector<double>q(20);par(20,[&](int i){q[i]=breakLoad(g,g>0,1+i);});sort(q.begin(),q.end());printf("steering strength %3.0f folds at load %.1f (middle of 20 runs; range %.1f to %.1f)\n",g,(q[9]+q[10])/2,q[0],q[19]);}fflush(stdout);}
  if(m=="all"||m=="pile"){puts("== 2 plain sand: 16 wide and about 10 deep with a load of 60");const int N=10;vector<array<double,7>>q(N);par(N,[&](int s){World w=pile(s+1,60);int all=w.n,on=w.touching;double top=0,tot=0;vector<double>f;for(int i=0;i<w.n;i++){double a=max(w.up[i],w.dn[i]);f.push_back(a);tot+=a;}sort(f.rbegin(),f.rend());double ac=0;int k=0;while(ac<.5*tot)ac+=f[k++];top=k;
      World z=w;double f0;int z0=prune(z,f0,0);double d0=f0-z.foot;int p=prune(w,f0,1);q[s]={(double)all,(double)on,top,(double)z0,d0,(double)p,f0-w.foot};});
    array<double,7>a{};for(auto&u:q){for(int j=0;j<7;j++)a[j]+=u[j]/N;printf("  circles %.0f touching %.0f half the force in %.0f | drop untouched ones: %.0f left sank %.3f | careful removal: %.0f left sank %.3f\n",u[0],u[1],u[2],u[3],u[4],u[5],u[6]);}
    printf("average circles %.1f touching %.1f half the force in %.1f | drop untouched: %.1f left sank %.3f | careful removal: %.1f left sank %.3f\n",a[0],a[1],a[2],a[3],a[4],a[5],a[6]);fflush(stdout);}
  const int n=24;
  if(m=="dbg"){for(int j=1;j<9;j++){vector<double>cv;Out o=runSmart(B,steps,j,cap,-1,0,false,&cv);printf("lost %.2f :",o.lost);for(size_t i=0;i<cv.size();i+=50)printf(" %.0f",cv[i]);puts("");}return 0;}
  if(m=="all"||m=="rules"){puts("== 3 smart circles: load 60 then 120 then 40 then a narrow foot on the left then on the right");{Rule q=B;q.talk=false;q.p=.0005;q.leave=6;show("each circle decides alone (slow and careful)",many(q,steps,n,cap),n);q.p=.05;show("each circle decides alone (eager)",many(q,steps,n,cap),n);}Rule r=B;r.canLeave=false;show("everyone stays",many(r,steps,n,cap),n);r=B;r.canReturn=false;show("leave but never return",many(r,steps,n,cap),n);r=B;r.p=1;r.quiet=0;show("columns leave without waiting for each other",many(r,steps,n,cap),n);r=B;r.steer=false;r=B;r.touch=4;show("full rule but slow to notice the foot",many(r,steps,n,cap),n);r=B;r.ready=false;show("leave and return but drift when idle",many(r,steps,n,cap),n);r=B;r.steer=false;show("leave and return without steering",many(r,steps,n,cap),n);show("full rule: leave return steer and stay ready",many(B,steps,n,cap),n);}
  if(m=="all"||m=="sweep"){puts("== 4 how eager to leave (chance per decision)");for(double p:{.0002,.0005,.001,.002,.005,.01,.05,1.}){Rule r=B;r.p=p;show("chance "+to_string(p).substr(0,6),many(r,steps,n,cap),n);}}
  if(m=="all"||m=="hurt"){puts("== 5 circles deleted from the support at time 6 with a steady load of 60");for(int k:{0,1,2,4}){show("deleted "+to_string(k),many(B,{{60,9,9,14}},n,cap,1,60000,k),n);}}
  if(m=="all"||m=="evolve"){puts("== 6 evolving the rule");mt19937 g(7);uniform_real_distribution<double>U(0,1);normal_distribution<double>G(0,1);typedef array<double,6>A;
    auto mk=[&](A a){Rule r=B;r.leave=3+32*a[0];r.call=10+45*a[1];r.p=pow(10,-2.5+2.5*a[2]);r.hear=1.2+14*a[3];r.join=pow(10,-2+2*a[4]);r.quiet=1.5*a[5];return r;};
    auto pr=[&](Rule r){printf("leave %.1f call %.1f chance %.3f hear %.1f join %.2f quiet %.2f\n",r.leave,r.call,r.p,r.hear,r.join,r.quiet);fflush(stdout);};
    vector<pair<double,A>>P;for(int i=0;i<20;i++){A a;for(double&q:a)q=U(g);P.push_back({0,a});}
    for(int e=0;e<=8;e++){vector<double>sc(20*4);par(80,[&](int i){sc[i]=runSmart(mk(P[i/4].second),steps,50000+e*10+i%4,cap).good;});for(int i=0;i<20;i++){P[i].first=0;for(int k=0;k<4;k++)P[i].first+=sc[i*4+k]/4;}
      sort(P.rbegin(),P.rend());double av=0;for(auto&q:P)av+=q.first/20;printf("round %2d best %.1f average %.1f | ",e,100*P[0].first,100*av);pr(mk(P[0].second));if(e==8)break;
      for(int i=6;i<20;i++){A a=P[g()%6].second,b=P[g()%6].second;for(int j=0;j<6;j++){if(U(g)<.5)a[j]=b[j];a[j]=min(1.,max(0.,a[j]+.09*G(g)));}P[i].second=a;}}
    A a{};for(int i=0;i<6;i++)for(int j=0;j<6;j++)a[j]+=P[i].second[j]/6;printf("average of the top 6: ");pr(mk(a));show("hand-tuned rule on fresh runs",many(B,steps,60,cap,900000),60);show("evolved rule on fresh runs",many(mk(a),steps,60,cap,900000),60);}
}
