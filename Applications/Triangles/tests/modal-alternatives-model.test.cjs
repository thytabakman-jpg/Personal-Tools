// Production semantic geometry contract, isolated from Canvas and browser state.
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const source=fs.readFileSync(path.join(__dirname,'../staged/components/runtime/terminal-objects.js'),'utf8');
const start=source.indexOf('function terminalProgress(');
const end=source.indexOf('function reviewedTerminalGlyph(',start);
assert.ok(start>=0&&end>start,'production semantic model exists');
const context=vm.createContext({});
vm.runInContext(source.slice(start,end),context);
const model=(name,progress=0)=>JSON.parse(JSON.stringify(context.modalAlternativesModel(name,progress)));
test('possibility and choice preserve the same accessible worlds',()=>{
 const possibility=model('Possibility'),choice=model('Choice');
 assert.deepEqual(choice.endpoints,possibility.endpoints);
 assert.deepEqual(choice.origin,possibility.origin);
 assert.deepEqual(choice.fork,possibility.fork);
 assert.equal(possibility.selectedIndex,null);
 assert.equal(possibility.marker,null);
 assert.equal(choice.selectedIndex,1);
});
test('choice marker interpolates only the selected branch',()=>{
 const start=model('Choice',0),middle=model('Choice',.5),end=model('Choice',1);
 assert.deepEqual(start.marker,start.fork);
 for(let axis=0;axis<3;axis++)assert.ok(Math.abs(end.marker[axis]-end.endpoints[end.selectedIndex][axis])<1e-12);
 for(let axis=0;axis<3;axis++)assert.ok(Math.abs(middle.marker[axis]-(start.fork[axis]+end.marker[axis])/2)<1e-12);
});
test('progress is clamped and unsupported concepts are not misclassified',()=>{
 assert.deepEqual(model('Choice',-10).marker,model('Choice',0).marker);
 assert.deepEqual(model('Choice',10).marker,model('Choice',1).marker);
 assert.equal(model('Necessity'),null);
 assert.equal(model('Planning'),null);
});

