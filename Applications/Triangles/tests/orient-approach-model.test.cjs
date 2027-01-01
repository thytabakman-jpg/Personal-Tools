const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const source=fs.readFileSync(path.join(__dirname,'../staged/components/runtime/terminal-objects.js'),'utf8');
const start=source.indexOf('function terminalProgress(');
const end=source.indexOf('function reviewedTerminalGlyph(',start);
assert.ok(start>=0&&end>start,'production orient/approach model exists');
const context=vm.createContext({Math});
vm.runInContext(source.slice(start,end),context);
const model=(identity,progress)=>JSON.parse(JSON.stringify(context.orientApproachModel(identity,progress)));
test('both concepts share the same fixed stimulus and initial agent position',()=>{
 const orient=model('Orienting',1),approach=model('Approach',1);
 assert.deepEqual(orient.stimulus,approach.stimulus);
 assert.deepEqual(orient.agentStart,approach.agentStart);
 assert.deepEqual(orient.agentPosition,orient.agentStart);
 assert.equal(approach.attention,null);
});
test('orienting shifts attention, not the agent',()=>{
 const start=model('Orienting',0),end=model('Orienting',1);
 assert.deepEqual(start.attention,start.focusStart);
 assert.deepEqual(end.attention,end.stimulus);
 assert.deepEqual(end.agentPosition,start.agentPosition);
});
test('approach shifts the agent toward a stationary stimulus',()=>{
 const start=model('Approach',0),end=model('Approach',1);
 assert.deepEqual(start.agentPosition,start.agentStart);
 assert.ok(end.agentPosition[0]>start.agentPosition[0]);
 assert.ok(end.agentPosition[0]<end.stimulus[0]);
 assert.deepEqual(end.stimulus,start.stimulus);
});
test('progress is bounded and unsupported concepts return null',()=>{
 assert.deepEqual(model('Orienting',-1),model('Orienting',0));
 assert.deepEqual(model('Approach',2),model('Approach',1));
 assert.equal(model('Defence',.5),null);
});

