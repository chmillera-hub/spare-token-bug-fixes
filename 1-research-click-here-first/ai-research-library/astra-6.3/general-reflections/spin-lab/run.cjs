// Run with Node.js in this directory. No packages. Uses exactly the browser's solver.
const fs = require('node:fs');
const src = fs.readFileSync(__dirname+'/spin-lab.html','utf8').split('<script id="physics">')[1].split('</script>')[0];
const {ids,launch,step,tap,pole,deviation,angle,momentum,norm,energy,sub,shapes,rad} =
  Function(src+'\nreturn {ids,launch,step,tap,pole,deviation,angle,momentum,norm,energy,sub,shapes,rad}')();
const hz = Number(process.argv[2]||960);
if(!Number.isInteger(hz)||hz<120||hz%120)throw Error('Use a positive multiple of 120 steps per second');
const summary=['shape,test,axis,error_deg,rpm,tap,impulse_Ns,duration_s,max_departure_deg,min_cone_deg,max_cone_deg,first_150_s,reversals,cm_speed_m_s,max_rel_energy_err,max_rel_L_vector_err'];
const traces=['shape,test,time_s,departure_deg,cone_deg,pole_x,pole_y,pole_z'];
const checks=['shape,test,time_s,qw,qx,qy,qz,wx,wy,wz'];
const props=['shape,cm_x,cm_y,cm_z,I_min,I_mid,I_max,max_axis_offset_deg'];
const fmt=x=>typeof x==='number'?Number(x.toPrecision(12)):x;
function row(dest,...vals){dest.push(vals.map(fmt).join(','))}
const cases=[
  ['square','face',0],['center','face',0,'center'],['tangent','face',0,'tangent'],
  ['lift','face',0,'lift'],['fast_lift','face',0,'lift',240],
  ['largest','2',0],['near_largest','2',1],['near_smallest','0',1],
  ['middle','1',0],['near_middle','1',1],['tiny_error','1',.1],
  ['fast_middle','1',1,'none',240]
];
for (let id of ids){
  const shape=shapes[id];
  row(props,id,...shape.cm,...shape.I,shape.tilt/rad);
  for(let [label,axis,err,kind='none',rpm=120] of cases){
    if(axis==='1'&&shape.I[0]===shape.I[1])continue;
    let s=launch(id,axis,err,rpm),J=kind==='none'?0:2;
    if(J)tap(s,kind,J);
    const K=energy(s),L=momentum(s),ln=norm(L);
    let maxD=0,minC=180,maxC=0,maxE=0,maxL=0;
    for(let i=0;i<=60*hz;i++){
      if(i)step(s,1/hz);
      let d=deviation(s),c=angle(pole(s),L);
      maxD=Math.max(d,maxD);minC=Math.min(c,minC);maxC=Math.max(c,maxC);
      maxE=Math.max(maxE,Math.abs(energy(s)/K-1));
      maxL=Math.max(maxL,norm(sub(momentum(s),L))/ln);
      if(i<=12*hz&&i%(hz/120)===0&&['square','lift','near_middle'].includes(label))
        row(traces,id,label,i/hz,d,c,...pole(s));
      if([0,hz/4,hz,5*hz,12*hz,60*hz].includes(i))row(checks,id,label,i/hz,...s.y);
    }
    row(summary,id,label,axis,err,rpm,kind,J,60,maxD,minC,maxC,s.first,s.flips,norm(s.vel),maxE,maxL);
  }
}
for(const [file,rows] of Object.entries({summary,traces,checks,properties:props})){
  fs.writeFileSync(__dirname+'/'+file+'.csv',rows.join('\n')+'\n');
}
console.log(summary.length-1,'trials at',hz,'steps/s');
