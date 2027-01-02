const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const source=fs.readFileSync(path.join(__dirname,'../src/components/runtime/terminal-objects.js'),'utf8');
const start=source.indexOf('function terminalProgress(');
const end=source.indexOf('function reviewedTerminalGlyph(',start);
assert.ok(start>=0&&end>start,'production route model exists');
const context=vm.createContext({Math});
vm.runInContext(fs.readFileSync(path.join(__dirname,'../src/components/runtime/object-geometry.js'),'utf8')+source.slice(start,end),context);
const route=JSON.parse(JSON.stringify(context.actionRouteModel()));
test('action route is ordered and nondegenerate',()=>{
 assert.equal(route.points.length,5);
 assert.equal(route.spatialPoints.length,5);
 assert.ok(route.spatialPoints.every(p=>p.length===3));
 assert.ok(new Set(route.spatialPoints.map(p=>p[2])).size>1);
 assert.equal(route.distances.length,route.points.length);
 assert.equal(route.distances[0],0);
 assert.ok(Math.abs(route.distances.at(-1)-1)<1e-12);
 for(let i=1;i<route.distances.length;i++)assert.ok(route.distances[i]>route.distances[i-1]);
});
test('progress boundaries match actual geometric arc lengths',()=>{
 const lengths=route.spatialPoints.slice(1).map((p,i)=>Math.hypot(...p.map((v,axis)=>v-route.spatialPoints[i][axis])));
 const total=lengths.reduce((a,b)=>a+b,0);
 for(let i=0;i<lengths.length;i++)assert.ok(Math.abs(route.distances[i+1]-route.distances[i]-lengths[i]/total)<1e-12);
});
test('planning and execution consume the same model',()=>{
 const planning=fs.readFileSync(path.join(__dirname,'../src/components/runtime/planning-object.js'),'utf8');
 const execution=fs.readFileSync(path.join(__dirname,'../src/components/runtime/execution-object.js'),'utf8');
 assert.match(planning,/actionRouteModel\(\)/);
 assert.match(execution,/actionRouteModel\(\)/);
});

