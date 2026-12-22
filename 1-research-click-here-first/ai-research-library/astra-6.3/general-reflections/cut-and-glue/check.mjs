// Run with node check.mjs. No packages or network required.
import assert from "node:assert/strict";

const {sqrt, hypot, sin, cos, PI, abs} = Math;
const L = 1 + sqrt(3);
const corners = [[0,0],[L,0],[L,1],[0,1]];
// y grows downward in the diagrams. The cap centers may slide along a side.
// On the upper side a and b measure inwards from the left and right corners.
function marks(mode, a = 0.5, b = a) {
  let tips;
  if (mode === 'ends') tips = [[-0.5,0.5],[L+0.5,0.5]];
  if (mode === 'top') tips = [[a,-0.5],[L-b,-0.5]];
  if (mode === 'opposite') tips = [[a,-0.5],[L-b,1.5]];
  if (mode === 'adjacent') tips = [[-0.5,0.5],[a,-0.5]];
  return [...corners,...tips];
}
function hull(points) {
  const sorted = points.slice().sort(([x,y],[u,v]) => x-u || y-v);
  const turn = ([x,y],[u,v],[s,t]) => (u-x)*(t-y)-(s-x)*(v-y);
  function chain(seq) {
    const stack = [];
    for (let p of seq) {
      while (stack.length >= 2 && turn(stack.at(-2),stack.at(-1),p) <= 0) stack.pop();
      stack.push(p);
    }
    return stack.slice(0,-1);
  }
  return [...chain(sorted),...chain(sorted.reverse())];
}
function cost(points) {
  const polygon = hull(points);
  return polygon.reduce((sum,[x,y],i) => {
    const [u,v] = polygon[(i+1)%polygon.length];
    return sum + hypot(x-u,y-v)/2;
  },0);
}
function span(points,angle) {
  const values = points.map(([x,y]) => x*cos(angle)+y*sin(angle));
  return Math.max(...values)-Math.min(...values);
}
function sweep(points, n = 65536) {
  // Midpoint rule on [0, pi], divided by two for a single binary label.
  let total = 0;
  for (let i=0;i<n;i++) total += span(points,(i+0.5)*PI/n);
  return total*PI/(2*n);
}
function close(a,b,tol = 1e-11) {
  assert.ok(abs(a-b) < tol, a+' vs '+b);
}
const A = L + sqrt(2);
const B = L + (1+sqrt(2))/2;
const C = (L+5)/2;
const D = 1+hypot(L,1);
const E = (L+1+sqrt(2)+hypot(L,1))/2;
const examples = [
  ['end caps',marks('ends'),A],
  ['top, outside',marks('top'),B],
  ['top, together',marks('top',(L-1)/2),C],
  ['opposite, centered',marks('opposite',L/2),D],
  ['adjacent, centered',marks('adjacent',L/2),E],
  ['unit triangle',[[0,0],[1,0],[0.5,sqrt(3)/2]],1.5],
  ['unit segment',[[0,0],[1,0]],1]
];
for (let [name,p,formula] of examples) {
  const integrated = sweep(p);
  close(cost(p),formula);
  close(integrated,formula,2e-8);
  console.log(name.padEnd(21),'formula',formula.toFixed(9),'sweep',integrated.toFixed(9));
}
close(A-B,(sqrt(2)-1)/2);
close(1+sqrt(3)+PI/4, L+PI/4); // total piece area
close(2*L+2-2+PI,2*L+PI); // perimeter after hiding the two diameters
// The exhaustive part is the four-case analytic argument in the essay.
// Here we sample the placements independently of that argument.
let tested = 0;
for (let i=0;i<=100;i++) {
  let u = i/100;
  let x = .5+u*(L-1);
  assert.ok(cost(marks('adjacent',x)) >= E-1e-11);
  tested++;
  for (let j=0;j<=100;j++) {
    let v=j/100;
    assert.ok(cost(marks('opposite',x,.5+v*(L-1))) >= D-1e-11);
    const a = .5+u*(L-2), b = .5+v*(L-1-a-.5);
    const same = cost(marks('top',a,b));
    close(same,(L+2+hypot(a,.5)+L-a-b+hypot(b,.5))/2);
    assert.ok(same >= C-1e-11);
    tested+=2;
  }
}
assert.ok(C<D && D<E && E<A);
console.log(tested,'samples. All checks passed.');
