// Production Necessity semantic invariants, independent of Canvas.
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const source=fs.readFileSync(path.join(__dirname,'../staged/components/runtime/terminal-objects.js'),'utf8');
const start=source.indexOf('function necessityContextsModel(');
const end=source.indexOf('function reviewedTerminalGlyph(',start);
assert.ok(start>=0&&end>start,'production Necessity model exists');
const context=vm.createContext({});
vm.runInContext(source.slice(start,end),context);
const contexts=JSON.parse(JSON.stringify(context.necessityContextsModel()));
test('Necessity has three distinct spatial contexts',()=>{
 assert.equal(contexts.length,3);
 assert.equal(new Set(contexts.map(c=>c.centre.join(','))).size,3);
 assert.ok(contexts.some(c=>c.centre[2]>0));
 assert.ok(contexts.some(c=>c.centre[2]<0));
});
test('the same local invariant appears in every context',()=>{
 const local=c=>c.vertices.map(v=>v.map((x,i)=>x-c.centre[i]));
 const canonical=local(contexts[0]);
 for(const context of contexts){
  assert.equal(context.vertices.length,3);
  for(const [i,vertex] of local(context).entries()) {
   assert.equal(vertex.length,canonical[i].length);
   for(const [axis,value] of vertex.entries()) assert.ok(Math.abs(value-canonical[i][axis])<1e-12);
  }
  assert.equal(context.loopPlane,'yz');
  assert.equal(context.loopRadius,.25);
 }
});

