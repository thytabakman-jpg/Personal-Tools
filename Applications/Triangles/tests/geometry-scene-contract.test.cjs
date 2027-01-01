// Source-level regression tests for the production scene preparation and
// relationship geometry contracts. No experimental renderer is involved.
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const source=fs.readFileSync(path.join(__dirname,'../staged/components/runtime/geometry.js'),'utf8');
function extract(start,end){
 const a=source.indexOf(start),b=source.indexOf(end,a+start.length);
 assert.ok(a>=0&&b>a,'source boundaries exist: '+start);
 return source.slice(a,b);
}
const context={
 coords:()=>[{x:10,y:20,n:'A'},{x:30,y:40,n:'B'}],
 transform:(p,scale,at)=>({...p,x:at.x+p.x*scale,y:at.y+p.y*scale}),
 project:()=>({x:2,y:3}),
 links:true,Path2D:function Path2D(){},
 relationGlyphPaths:()=>({}),relationGlyphRadius:()=>10
};
vm.createContext(context);
vm.runInContext(
 extract('function prepareSceneGeometry(', '// AI CONTRACT: top-level scene compositor')+
 'globalThis.sceneGeometry=prepareSceneGeometry;globalThis.edgeClearances=sceneEdgeClearances;globalThis.relationship=sceneRelationship;',context
);
test('scene preparation respects override and centre shift without mutating inputs',()=>{
 const points=[{x:10,y:20,centreShift:{x:2,y:-1}},{x:30,y:40}];
 const before=JSON.stringify(points);
 const result=context.sceneGeometry('root',{},2,{x:5,y:7},points);
 assert.equal(result.points,points);
 assert.deepEqual([result.centre.x,result.centre.y],[20,30]);
 assert.deepEqual([result.apex.x,result.apex.y],[13,11]);
 assert.equal(JSON.stringify(points),before);
});
test('scene preparation projects when override is absent',()=>{
 const result=context.sceneGeometry('root',{},2,{x:5,y:7},null);
 assert.deepEqual(Array.from(result.points,p=>[p.x,p.y]),[[25,47],[65,87]]);
});
test('relationship lookup preserves endpoint direction-independent index',()=>{
 const record={a:'A',b:'B',label:'Link'};
 const index=new Map([['A',new Map([['B',record]])],['B',new Map([['A',record]])]]);
 assert.equal(context.relationship(index,{n:'A'},{n:'B'}),record);
 assert.equal(context.relationship(index,{n:'B'},{n:'A'}),record);
});
test('edge clearance respects glyph eligibility and screen distance',()=>{
 const points=[{n:'A',x:0,y:0},{n:'B',x:100,y:0}];
 const record={label:'Link'};
 const index=new Map([['A',new Map([['B',record]])],['B',new Map([['A',record]])]]);
 const eligible=Array.from(context.edgeClearances(points,index,'Thoughts',1,1,1,1));
 assert.equal(eligible.length,2);
 assert.ok(eligible.every(value=>Math.abs(value-11.2)<1e-12));
 assert.deepEqual(Array.from(context.edgeClearances(points,index,'root',1,1,1,1)),[0,0]);
 assert.deepEqual(Array.from(context.edgeClearances(points,index,'Thoughts',1,1,0,1)),[0,0]);
});

