// Moving discs that form temporary wires by touching.
// Two requests at a time ask for a wire between two end posts. Discs decide to join or stay back.
// Score = share of time a requested wire is complete and not touching the other wire.
// Build: g++ -O2 -o discs moving_disc_networks.cpp   Run: ./discs all   or   ./discs frames > frames.txt
#include <bits/stdc++.h>
using namespace std;
typedef array<double,3> V;
static V operator+(V a,V b){return{a[0]+b[0],a[1]+b[1],a[2]+b[2]};}
static V operator-(V a,V b){return{a[0]-b[0],a[1]-b[1],a[2]-b[2]};}
static V operator*(V a,double s){return{a[0]*s,a[1]*s,a[2]*s};}
static double dot(V a,V b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
static double len(V a){return sqrt(dot(a,a));}
struct Rule{double hear=40,queue=2,keep=3,wiggle=.08,patience=60;bool wander=false,follow=false;};
struct Cfg{int D=2;double box=40,depth=10;vector<double> rad=vector<double>(60,1.0);int period=400,periods=8;
  double drift=0;bool cross=false,same=false;int kill=0,killAt=-1;bool frames=false;};
struct Out{double score=0,linked=0,shorted=0,first=0;int firstN=0;double used=0,rejoin=0,everUsed=0;vector<double> curve;};
Out run(const Cfg&c,const Rule&R,unsigned seed){
  mt19937 g(seed);uniform_real_distribution<double>U(0,1);normal_distribution<double>G(0,1);
  const int P=6,N=c.rad.size(),M=P+N;const double tol=.06,speed=.3;
  vector<V>x(M);vector<double>r(M);vector<int>job(M,-1),dead(M,0),wait(M,0),tryT(M,0),serves(M,0);vector<V>pv(P);
  for(int i=0;i<P;i++){double a=M_PI/3*i+.3;x[i]={20+17*cos(a),20+17*sin(a),0};r[i]=1;double b=U(g)*2*M_PI;pv[i]={cos(b),sin(b),0};}
  for(int i=P;i<M;i++){r[i]=c.rad[i-P];x[i]={r[i]+U(g)*(c.box-2*r[i]),r[i]+U(g)*(c.box-2*r[i]),c.D==3?r[i]+U(g)*(c.depth-2*r[i]):0};}
  int q[2][2]={{0,1},{2,3}};vector<int>L[2][2];double firstAt[2];Out o;long tot=0;o.curve.assign(c.period,0);
  auto release=[&](int i){if(i>=P){job[i]=-1;tryT[i]=0;}};
  auto newReq=[&](){
    for(int i=P;i<M;i++)release(i);
    vector<int>p(P);iota(p.begin(),p.end(),0);
    for(;;){shuffle(p.begin(),p.end(),g);int a=min(p[0],p[1]),b=max(p[0],p[1]);bool i1=p[2]>a&&p[2]<b,i2=p[3]>a&&p[3]<b;
      if((i1!=i2)==c.cross)break;}
    for(int k=0;k<2;k++){for(int e=0;e<2;e++){q[k][e]=p[2*k+e];L[k][e]={q[k][e]};}firstAt[k]=-1;}
    if(c.D==3)for(int k=0;k<2;k++)for(int e=0;e<2;e++)x[q[k][e]][2]=k?c.depth-2.5:2.5;
    if(c.D==3)for(int j=4;j<6;j++)x[p[j]][2]=c.depth/2;
  };
  for(int t=0;t<c.period*c.periods;t++){
    int tp=t%c.period;if(tp==0&&(t==0||!c.same))newReq();
    if(c.kill&&tp==c.killAt){vector<int>m;for(int k=0;k<2;k++)for(int e=0;e<2;e++)for(size_t j=1;j<L[k][e].size();j++)m.push_back(L[k][e][j]);
      shuffle(m.begin(),m.end(),g);for(int j=0;j<c.kill&&j<(int)m.size();j++){dead[m[j]]=1;x[m[j]]={-100.-j*9-t,-100,0};job[m[j]]=-1;}}
    if(c.drift>0)for(int i=0;i<P;i++){V n=x[i]+pv[i]*c.drift;for(int d=0;d<2;d++)if(n[d]<2||n[d]>c.box-2)pv[i][d]*=-1;
      double a=G(g)*.03;V v=pv[i];pv[i]={v[0]*cos(a)-v[1]*sin(a),v[0]*sin(a)+v[1]*cos(a),0};x[i]=x[i]+pv[i]*c.drift;}
    vector<V>goal(M);vector<int>has(M,0);
    if(!R.wander)for(int k=0;k<2;k++){
      // drop any disc past a broken contact
      for(int e=0;e<2;e++){auto&l=L[k][e];for(size_t j=1;j<l.size();j++)if(dead[l[j]]||len(x[l[j]]-x[l[j-1]])>r[l[j]]+r[l[j-1]]+tol){
          for(size_t m=j;m<l.size();m++)if(!dead[l[m]])release(l[m]);l.resize(j);break;}}
      int A=L[k][0].back(),B=L[k][1].back();double gap=len(x[A]-x[B]);
      if(gap<=r[A]+r[B]+tol)continue;
      for(int e=0;e<2;e++){int T=e?B:A,O=e?A:B;V u=(x[O]-x[T])*(1/gap);
        vector<pair<double,int>>near;vector<V>tg(M);
        for(int i=P;i<M;i++){if(job[i]>=0||dead[i]||wait[i]>0||len(x[i]-x[T])>R.hear)continue;
          double a=r[T]+r[i],b=r[O]+r[i];V s;
          if(gap<a+b){if(e)continue;double h=(gap*gap+a*a-b*b)/(2*gap),y=sqrt(max(0.,a*a-h*h));V w=x[i]-x[T];w=w-u*dot(w,u);if(len(w)<1e-6)w={-u[1],u[0],0};s=x[T]+u*h+w*(y/len(w));}
          else s=x[T]+u*a;
          tg[i]=s;near.push_back({len(x[i]-s),i});}
        sort(near.begin(),near.end());
        for(size_t j=0;j<near.size()&&j<(size_t)max(1.,round(R.queue));j++){int i=near[j].second;if(has[i]&&len(x[i]-goal[i])<near[j].first)continue;
          goal[i]=tg[i];has[i]=1+2*k+e;}
      }}
    // move
    for(int i=P;i<M;i++){if(dead[i])continue;if(wait[i]>0)wait[i]--;if(job[i]>=0){if(R.follow){int k=job[i]/2,e=job[i]%2;auto&l=L[k][e];size_t j=find(l.begin(),l.end(),i)-l.begin();V f={0,0,0};
          int nb[2]={l[j-1],j+1<l.size()?l[j+1]:(len(x[i]-x[L[k][1-e].back()])<r[i]+r[L[k][1-e].back()]+1?L[k][1-e].back():-1)};
          for(int n:nb)if(n>=0){V w=x[n]-x[i];double d=len(w);f=f+w*((d-r[i]-r[n])/d*.5);}
          double m=len(f);if(m>speed)f=f*(speed/m);x[i]=x[i]+f;}continue;}
      V v={0,0,0};if(has[i]){V w=goal[i]-x[i];double d=len(w);v=w*(min(speed,d)/max(d,1e-9));if(++tryT[i]>R.patience){tryT[i]=0;wait[i]=60;}}
      else{tryT[i]=0;if(R.keep>0){double bd=1e9;int bj=-1;for(int j=0;j<M;j++)if(j!=i&&!dead[j]&&(job[j]>=0||j<P)){double d=len(x[i]-x[j])-r[i]-r[j];if(d<bd){bd=d;bj=j;}}
          if(bj>=0&&bd<R.keep){V w=x[i]-x[bj];v=w*(speed/len(w));}}}
      double w=R.wander?speed:R.wiggle;v[0]+=G(g)*w;v[1]+=G(g)*w;if(c.D==3)v[2]+=G(g)*w;double m=len(v);if(m>speed)v=v*(speed/m);x[i]=x[i]+v;}
    // no overlaps
    for(int it=0;it<4;it++){for(int i=0;i<M;i++)if(!dead[i])for(int j=i+1;j<M;j++)if(!dead[j]){V w=x[j]-x[i];double s=r[i]+r[j];if(fabs(w[0])>=s||fabs(w[1])>=s)continue;double d=len(w);if(d>=s||d<1e-9)continue;
        double mi=i<P?0:(job[i]>=0?(R.follow?.05:0):1),mj=j<P?0:(job[j]>=0?(R.follow?.05:0):1);if(mi+mj==0)continue;V p=w*((s-d)/d/(mi+mj));x[i]=x[i]-p*mi;x[j]=x[j]+p*mj;}
      for(int i=P;i<M;i++)if(!dead[i]&&job[i]<0)for(int d=0;d<c.D;d++){double hi=(d==2?c.depth:c.box)-r[i];x[i][d]=min(hi,max(r[i],x[i][d]));}}
    // join the wire
    if(!R.wander)for(int k=0;k<2;k++)for(int e=0;e<2;e++){int bi=-1;double bd=.25;for(int i=P;i<M;i++)if(has[i]==1+2*k+e&&!dead[i]){double d=len(x[i]-goal[i]);if(d<bd){bd=d;bi=i;}}
      if(bi>=0){bool ok=true;for(int j=0;j<M;j++)if(j!=bi&&!dead[j]&&(j<P||job[j]>=0)&&len(x[j]-goal[bi])<r[j]+r[bi]-1e-6-(R.follow?.05:0))ok=false;
        if(ok){x[bi]=goal[bi];job[bi]=2*k+e;L[k][e].push_back(bi);serves[bi]++;tryT[bi]=0;}}}
    // which posts are joined by touching, counting every disc
    vector<int>f(M);iota(f.begin(),f.end(),0);function<int(int)>F=[&](int a){while(f[a]!=a)a=f[a]=f[f[a]];return a;};
    for(int i=0;i<M;i++)if(!dead[i])for(int j=i+1;j<M;j++)if(!dead[j]){V w=x[i]-x[j];double s=r[i]+r[j]+tol;if(fabs(w[0])<s&&dot(w,w)<=s*s)f[F(i)]=F(j);}
    bool sh=F(q[0][0])==F(q[1][0])||F(q[0][0])==F(q[1][1])||F(q[0][1])==F(q[1][0])||F(q[0][1])==F(q[1][1]);
    for(int k=0;k<2;k++){bool l=F(q[k][0])==F(q[k][1]);tot++;o.linked+=l;o.shorted+=l&&sh;o.score+=l&&!sh;o.curve[tp]+=l&&!sh;if(l&&firstAt[k]<0){firstAt[k]=tp;o.first+=tp;o.firstN++;}}
    for(int i=P;i<M;i++)o.used+=job[i]>=0;
    if(c.frames&&t%4==0){printf("F %d %d %d %d %d\n",t,q[0][0],q[0][1],q[1][0],q[1][1]);for(int i=0;i<M;i++)if(!dead[i])printf("%d %.2f %.2f %.2f %d\n",i,x[i][0],x[i][1],r[i],job[i]);}
  }
  o.used/=c.period*c.periods;for(int i=P;i<M;i++){o.everUsed+=serves[i]>0;o.rejoin+=serves[i]>1;}
  o.score/=tot;o.linked/=tot;o.shorted/=tot;for(double&v:o.curve)v/=2*c.periods;return o;}
struct S{double m=0,se=0,linked=0,sh=0,first=0,used=0,ever=0,re=0,got=0;vector<double>curve;};
S many(const Cfg&c,const Rule&R,int n,unsigned s0){vector<Out>v(n);vector<thread>th;atomic<int>k(0);for(int a=0;a<2;a++)th.emplace_back([&]{for(int i;(i=k++)<n;)v[i]=run(c,R,s0+i);});for(auto&t:th)t.join();
  S s;double fn=0;s.curve.assign(c.period,0);for(auto&o:v){s.m+=o.score/n;s.linked+=o.linked/n;s.sh+=o.shorted/n;s.first+=o.first;fn+=o.firstN;s.used+=o.used/n;s.ever+=o.everUsed/n;s.re+=o.rejoin/n;for(int i=0;i<c.period;i++)s.curve[i]+=o.curve[i]/n;}
  s.first/=max(1.,fn);s.got=fn/(n*2.*(c.same?1:c.periods));for(auto&o:v)s.se+=pow(o.score-s.m,2);s.se=sqrt(s.se/(n-1)/n);return s;}
void show(string n,S s){printf("%-44s clean %5.1f%% (+-%.1f) linked %5.1f%% shorted %5.1f%% requests met %5.1f%% first link %5.1f used %4.1f ever %4.1f served twice+ %4.1f\n",n.c_str(),100*s.m,100*s.se,100*s.linked,100*s.sh,100*s.got,s.first,s.used,s.ever,s.re);fflush(stdout);}
int main(int ac,char**av){string w=ac>1?av[1]:"all";Rule W;W.wander=true;Rule Rush;Rush.queue=999;Rush.keep=0;Rule Q;Q.keep=0;Rule K;Rule E;E.hear=40;E.queue=7;E.keep=0;E.wiggle=.005;E.patience=118;const int n=60;
  if(w=="frames"){Cfg c;c.frames=true;c.periods=3;c.period=240;c.rad.assign(60,1);run(c,E,ac>2?atoi(av[2]):7);return 0;}
  if(w=="framesmix"){Cfg c;c.frames=true;c.periods=3;c.period=240;c.rad.assign(28,1);for(int i=0;i<8;i++)c.rad.push_back(2);run(c,E,ac>2?atoi(av[2]):7);return 0;}
  Cfg c;if(w=="all"){puts("== 1 deciding rules (60 equal discs)");show("random wandering",many(c,W,n,1));show("everyone rushes to every opening",many(c,Rush,n,1));show("nearest two go and the rest ignore",many(c,Q,n,1));show("nearest two go and the rest keep away",many(c,K,n,1));
  show("evolved rule (see part 9)",many(c,E,n,1));
  puts("== 2 how many wait in line");for(double q:{1,2,3,5,10,20,60}){Rule r=E;r.queue=q;show("line "+to_string((int)q),many(c,r,n,1));}
  puts("== 3 hearing distance");for(double h:{3,5,8,12,16,24,40}){Rule r=E;r.hear=h;show("hear "+to_string((int)h),many(c,r,n,1));}
  puts("== 4 number of discs");for(int m:{10,20,30,40,60,90,130}){Cfg d=c;d.rad.assign(m,1);show("discs "+to_string(m),many(d,E,n,1));}
  puts("== 4b crowding and keeping away");for(int z:{130,250}){Cfg d=c;d.rad.assign(z,1);Rule r=E;show(to_string(z)+" evolved rule",many(d,r,n,1));r.keep=3;show(to_string(z)+" evolved rule plus keep away",many(d,r,n,1));show(to_string(z)+" everyone rushes",many(d,Rush,n,1));}
  puts("== 5 sizes with equal total material (area of 60 unit discs)");{Cfg d=c;show("60 radius 1",many(d,E,n,1));d.rad.assign(27,1.5);show("27 radius 1.5",many(d,E,n,1));d.rad.assign(15,2);show("15 radius 2",many(d,E,n,1));d.rad.assign(28,1);for(int i=0;i<8;i++)d.rad.push_back(2);show("28 radius 1 + 8 radius 2",many(d,E,n,1));d.rad.assign(107,.75);show("107 radius 0.75",many(d,E,n,1));
    puts("   scarce material (area of 24 unit discs)");d.rad.assign(24,1);show("24 radius 1",many(d,E,n,1));d.rad.assign(6,2);show("6 radius 2",many(d,E,n,1));d.rad.assign(12,1);for(int i=0;i<3;i++)d.rad.push_back(2);show("12 radius 1 + 3 radius 2",many(d,E,n,1));d.rad.assign(43,.75);show("43 radius 0.75",many(d,E,n,1));}
  puts("== 6 damage: discs in the wires removed at step 200 (one request set of 400 steps)");for(int kl:{0,1,3,6}){Cfg d=c;d.periods=1;d.kill=kl;d.killAt=200;S s=many(d,E,400,1);printf("removed %d: clean at step 199 %.1f%%  200 %.1f%%  210 %.1f%% 220 %.1f%% 240 %.1f%% 280 %.1f%% 399 %.1f%%\n",kl,100*s.curve[199],100*s.curve[200],100*s.curve[210],100*s.curve[220],100*s.curve[240],100*s.curve[280],100*s.curve[399]);}
  puts("== 7 moving posts: follow pull off and on");for(double dr:{.01,.03,.06,.1})for(int f:{0,1}){Cfg d=c;d.same=true;d.periods=4;d.drift=dr;Rule r=E;r.follow=f;show("drift "+to_string(dr).substr(0,4)+(f?" follow on":" follow off"),many(d,r,n,1));}
  puts("== 8 crossing requests flat and in 3D");{Cfg d=c;show("flat not crossing",many(d,E,n,1));d.cross=true;show("flat crossing",many(d,E,n,1));d.D=3;d.rad.assign(90,1);show("3D crossing",many(d,E,n,1));}
  puts("== 9 evolving the rule (score only)");{mt19937 g(5);uniform_real_distribution<double>U(0,1);normal_distribution<double>G(0,1);double lo[5]={2,1,0,0,5},hi[5]={45,60,10,.3,250};typedef array<double,5>A;
    auto mk=[&](A a){Rule r;r.hear=lo[0]+a[0]*(hi[0]-lo[0]);r.queue=exp(a[1]*log(60));r.keep=a[2]*hi[2];r.wiggle=a[3]*hi[3];r.patience=lo[4]+a[4]*(hi[4]-lo[4]);return r;};
    vector<pair<double,A>>pop;for(int i=0;i<24;i++){A a;for(double&v:a)v=U(g);pop.push_back({0,a});}
    for(int gen=0;gen<=30;gen++){for(auto&p:pop)p.first=many(c,mk(p.second),10,100000+gen*100).m;sort(pop.rbegin(),pop.rend());double av=0;for(auto&p:pop)av+=p.first/pop.size();
      if(gen%5==0){Rule r=mk(pop[0].second);printf("gen %2d best %.1f%% average %.1f%% | hear %.1f line %.0f keep %.1f wiggle %.3f patience %.0f\n",gen,100*pop[0].first,100*av,r.hear,round(r.queue),r.keep,r.wiggle,r.patience);fflush(stdout);}
      if(gen==30)break;for(int i=8;i<24;i++){A a=pop[g()%8].second,b=pop[g()%8].second;for(int j=0;j<5;j++){if(U(g)<.5)a[j]=b[j];a[j]=min(1.,max(0.,a[j]+G(g)*.08));}pop[i].second=a;}}
    A m={0,0,0,0,0};for(int i=0;i<8;i++)for(int j=0;j<5;j++)m[j]+=pop[i].second[j]/8;Rule r=mk(m);printf("average of top 8: hear %.1f line %.1f keep %.1f wiggle %.3f patience %.0f\n",r.hear,r.queue,r.keep,r.wiggle,r.patience);
    show("hand-written rule on fresh runs",many(c,K,200,900000));show("evolved rule on fresh runs",many(c,r,200,900000));}
  }
  if(w=="all"||w=="3d"){puts("== 10 why the flat rule struggles in 3D (crossing requests and 90 discs)");Cfg d=c;d.cross=true;d.D=3;d.rad.assign(90,1);for(int q:{1,2,7})for(double wi:{.005,.08,.16})for(double kp:{0.,3.}){Rule r=E;r.queue=q;r.wiggle=wi;r.keep=kp;char b[80];snprintf(b,80,"3D line %d wiggle %.3f keep %.0f",q,wi,kp);show(b,many(d,r,n,1));}}
}
