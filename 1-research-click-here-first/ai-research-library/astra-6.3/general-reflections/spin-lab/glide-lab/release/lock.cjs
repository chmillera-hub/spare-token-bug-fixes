// Optional continuation. At full-length end contact only, identify the two
// end crossbars and continue with periodic springs and bending across the seam.
function lock(s,rev){
 const sub=(a,b)=>a.map((x,i)=>x-b[i]),add=(a,b)=>a.map((x,i)=>x+b[i]),mul=(a,v)=>a.map(x=>x*v),unit=a=>mul(a,1/(Math.hypot(...a)||1));
 const n=s.m,N=6*n,h=s.h,dt=s.c.dt;
 const P=s.P.slice(0,N),V=s.U.slice(0,N),F=new Float64Array(N);
 function index(i,g){return (((i+n)%n)*6+3*((rev&&(i<0||i>=n))?1-g:g))}
 const d=unit(add(sub(s.rail(0,1),s.rail(0,0)),mul(sub(s.rail(n,1),s.rail(n,0)),rev?-1:1)));
 const middle=mul(add(s.mid(0),s.mid(n)),.5);
 for(let g=0;g<2;g++)for(let j=0;j<3;j++){
  let a=3*g+j,b=N+3*(rev?1-g:g)+j,target=middle[j]+(g-.5)*.12*d[j];
  P[a]=target;V[a]=(s.U[a]+s.U[b])*.5;
  for(let i=1;i<8;i++){
   P[a+6*i]+=(target-s.P[a])*(1-i/8);P[b-6*i]+=(target-s.P[b])*(1-i/8);
  }
 }
 const links=[],bends=[],k=64/(h*h),damp=.38*Math.sqrt(k),kb=s.c.B/h**4,bd=.12*Math.sqrt(kb);
 for(let j=0;j<n;j++){
  links.push(index(j,0),index(j,1),.12,1);
  for(let g=0;g<2;g++){
   let i=index(j,g),a=index(j-1,g),b=index(j+1,g);
   links.push(i,b,h,1,i,index(j+1,1-g),Math.hypot(h,.12),.5);
   bends.push(a,i,b);
  }
 }
 let maxStrain=0;
 function step(){
  F.fill(0);
  for(let a=0;a<links.length;a+=4){
   let i=links[a],j=links[a+1],rest=links[a+2],w=links[a+3];
   let x=P[i]-P[j],y=P[i+1]-P[j+1],z=P[i+2]-P[j+2],r=Math.sqrt(x*x+y*y+z*z)||1e-10;
   let v=(x*(V[i]-V[j])+y*(V[i+1]-V[j+1])+z*(V[i+2]-V[j+2]))/r;
   let f=(k*(rest-r)-damp*v)*w/r;
   F[i]+=x*f;F[j]-=x*f;F[i+1]+=y*f;F[j+1]-=y*f;F[i+2]+=z*f;F[j+2]-=z*f;
   maxStrain=Math.max(maxStrain,Math.abs(r-rest)/rest);
  }
  for(let e=0;e<bends.length;e+=3)for(let c=0;c<3;c++){
   let a=bends[e]+c,i=bends[e+1]+c,b=bends[e+2]+c;
   let v=kb*(P[a]-2*P[i]+P[b])+bd*(V[a]-2*V[i]+V[b]);F[i]+=2*v;F[a]-=v;F[b]-=v
  }
  for(let i=0;i<N;i+=3)for(let j=i-i%6+18;j<N&&j<i-i%6+N-12;j+=3){
   let x=P[i]-P[j];if(Math.abs(x)>.104)continue;
   let y=P[i+1]-P[j+1],z=P[i+2]-P[j+2],q=x*x+y*y+z*z;if(q>=.104**2)continue;
   let r=Math.sqrt(q)||1e-10,v=(x*(V[i]-V[j])+y*(V[i+1]-V[j+1])+z*(V[i+2]-V[j+2]))/r;
   let f=Math.max(0,(.104-r)*6200-52*v)/r;
   F[i]+=x*f;F[j]-=x*f;F[i+1]+=y*f;F[j+1]-=y*f;F[i+2]+=z*f;F[j+2]-=z*f;
  }
  for(let i=0;i<N;i++){V[i]+=dt*F[i];P[i]+=dt*V[i]}
 }
 return {step,P,rev,max:()=>maxStrain}
}
if(typeof module!=='undefined')module.exports=lock;
