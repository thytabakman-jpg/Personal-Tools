/* Zero-dependency source contract checks. Run: node Applications/Triangles/tests/test_terminal_object_contract.js */
'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const runtime=path.resolve(__dirname,'../src/components/runtime');
const read=name=>fs.readFileSync(path.join(runtime,name),'utf8');
const source=read('terminal-objects.js');
const definitions=read('object-definitions.js');
const artwork=Object.fromEntries(fs.readdirSync(runtime).filter(n=>n.endsWith('-object.js')).map(n=>[n,read(n)]));
const bundle=[read('object-definitions.js'),read('object-geometry.js'),...Object.values(artwork),source].join('\n');
const sandbox={Math,motionUnit:u=>Math.max(0,Math.min(1,u)),motionSmooth:u=>{const x=Math.max(0,Math.min(1,u));return x*x*(3-2*x);}};
vm.createContext(sandbox);
vm.runInContext(bundle+`
 globalThis.__terminalTest={
  names:REVIEWED_TERMINAL_IDENTITIES,
  contracts:TERMINAL_OBJECT_CONTRACTS,
  scale:TERMINAL_MOTION_SCALE,
  arc:terminalArcDistances,
  point:actionSpatialPoint,
  route:actionRouteModel,
  modal:modalAlternativesModel,
  necessity:necessityContextsModel,
  defence:DEFENCE_RESPONSES,
  frame:defenceMotionFrame
 };`,sandbox);
const t=sandbox.__terminalTest;
// One dispatcher owns the scene state. Each artwork family reads the exact
// same object; a redundant state adapter previously risked recursive calls.
assert.equal(source.includes('function terminalSceneState('),false);
for(const family of ['paintTerminalConcepts','paintTerminalExperience','paintTerminalActions']){
 const body=definitions.slice(definitions.indexOf('function '+family+'(state){'));
 assert.ok(body.startsWith('function '+family+'(state){'));
 assert.ok(body.slice(0,500).includes('}=state;'));
}
// Neural sheath endpoints use the actual X-coordinate on the authored
// polyline, and intermediate bends remain in the sheath path.
assert.ok(artwork['neural-object.js'].includes('const axonAtX=x=>'));
assert.ok(artwork['neural-object.js'].includes('const sheath=[p,...axon.filter(v=>v[0]>start&&v[0]<end),q]'));
assert.ok(!artwork['neural-object.js'].includes('terminalProgress((x-.07)/(.74-.07))'));
// Inspect every identity's source owner and enforce a one-to-one
// reviewed dispatch. Every terminal identity has its own case.
const reviewedCaseCounts=new Map();
const reviewedSource=definitions.slice(definitions.indexOf('function paintTerminalConcepts(state){'),definitions.indexOf('function paintOughtDetail('));
for(const match of reviewedSource.matchAll(/case '([^']+)':/g)){
 reviewedCaseCounts.set(match[1],(reviewedCaseCounts.get(match[1])||0)+1);
}
for(const name of t.names)assert.equal(reviewedCaseCounts.get(name),1,name+' exactly one case');
assert.equal(reviewedCaseCounts.size,27);
// Individual motion/geometry fixes: Desire uses the shared normalised
// phase without wrapping it again; bodily channels never invert radius.
assert.ok(artwork['desire-object.js'].includes('seek(primary,reduced?1:v,c,.09)'));
assert.ok(artwork['bodily-object.js'].includes('rad=Math.max(.04,.24+amp*Math.sin(pi*u)*Math.sin(5*pi*u-t))'));
for(let phase=0;phase<=100;phase++){
 const u=phase/100;
 for(let channel=0;channel<5;channel++){
  const amp=.10+.25*u;
  for(let sample=0;sample<=24;sample++){
   const x=sample/24;
   const radius=Math.max(.04,.24+amp*Math.sin(Math.PI*x)*Math.sin(5*Math.PI*x-phase));
   assert.ok(Number.isFinite(radius)&&radius>=.04);
  }
 }
}
const identities=Array.from(t.names);
assert.equal(identities.length,27);
assert.equal(new Set(identities).size,27);
const contracts=t.contracts;
assert.deepEqual(Object.keys(contracts).sort(),identities.slice().sort());
for(const name of identities){
 const contract=contracts[name];
 assert.ok(contract&&Object.isFrozen(contract),name+' contract is immutable');
 for(const key of ['intent','geometry','invariant']){
  assert.equal(typeof contract[key],'string',name+' '+key);
  assert.ok(contract[key].length>12,name+' '+key+' is informative');
 }
 const owner=artwork[name.toLowerCase()+'-object.js'];
 assert.ok(owner?.includes('function paint'+name+'Object(state)'),name+' artwork owner');
}
assert.deepEqual(Object.keys(t.scale).sort(),identities.slice().sort());
for(const name of identities){
 assert.match(definitions,new RegExp("case '"+name+"':"));
}
const arc=Array.from(t.arc([[0,0,0],[3,0,0],[3,4,0]]));
assert.ok(Math.abs(arc[1]-3/7)<1e-12);
const point=(u)=>Array.from(t.point([[0,0,0],[3,0,0],[3,4,0]],arc,u));
assert.deepEqual(point(0),[0,0,0]);
assert.deepEqual(point(1),[3,4,0]);
assert.ok(Math.abs(point(3/7)[0]-3)<1e-12);
assert.ok(Math.abs(point(3/7)[1])<1e-12);
// Degenerate paths must fail early rather than producing NaN or unstable frames.
for(const bad of [
 [],[[0,0,0]],[[0,0,0],[0,0,0]],
 [[0,0,0],[1,0,0],[1,0,0]],
 [[0,0],[1,0,0]],[[0,0,0],[Infinity,0,0]],
 [[0,0,0],[NaN,0,0]],[[0,0,0],[1,0]]
]){
 assert.throws(()=>t.arc(bad),/Terminal path/);
}
for(const invalid of [NaN,Infinity,-Infinity])assert.throws(()=>t.point([[0,0,0],[3,0,0],[3,4,0]],arc,invalid),/Invalid action spatial route/);
assert.deepEqual(point(-3),[0,0,0]);
assert.deepEqual(point(4),[3,4,0]);
for(let i=0;i<=100;i++){
 const p=point(i/100);
 assert.ok(p.every(Number.isFinite));
 assert.ok(i===0||Math.hypot(...p.map((v,j)=>v-point((i-1)/100)[j]))<=.071);
}
assert.throws(()=>t.point([[0,0,0],[3,0,0],[3,4,0]],[0,.5,.5],.75),/Invalid action spatial route/);
const route=t.route();
assert.equal(route.spatialPoints.length,route.distances.length);
assert.ok(route.distances.every(Number.isFinite));
for(let i=1;i<route.distances.length;i++)assert.ok(route.distances[i]>route.distances[i-1]);
for(const name of ['Possibility','Choice']){
 const m=t.modal(name,.5);
 assert.equal(m.endpoints.length,3);
 assert.equal(m.selectedIndex,name==='Choice'?1:null);
}
const contexts=t.necessity();
assert.equal(contexts.length,3);
for(const context of contexts){
 for(let i=0;i<context.vertices.length;i++){
  const offset=Array.from(context.vertices[i]).map((v,j)=>v-context.centre[j]);
  assert.ok(offset.every(Number.isFinite));
 }
}
assert.equal(t.defence.length,6);
for(let i=0;i<6;i++){
 const frame=t.frame(1.75,i,true);
 assert.ok(frame.origin.every(Number.isFinite));
 assert.ok(frame.agent.every(Number.isFinite));
}
console.log('Terminal contract checks passed: 27 identities, XYZ arc length, modal, contexts, defence.');
