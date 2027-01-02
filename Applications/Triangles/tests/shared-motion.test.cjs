'use strict';
const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const path=require('node:path');
const runtime=path.join(__dirname,'../src/components/runtime');
const state=fs.readFileSync(path.join(runtime,'state.js'),'utf8');
const engine=state.slice(state.indexOf('// One phase engine serves'),state.indexOf('function motionSeconds()'));
function host({reduced=false,tumbleSpeed=3}={}){
 const context=vm.createContext({Math});
 vm.runInContext(`let padPhase=0,isGyroPhase=0,isGyroPrecession=0,feelingsGyroSpinAngle=0,feelingsGyroPrecessionAngle=0,parentSpinAngle=0,parentRockPhase=0,parentTumbleAngle=20*Math.PI/180,childPhase=0;
 let rotationSpeed=8,childRotation=22,tumbleSpeed=${tumbleSpeed},reduced=${reduced};
 const AFFECT_DEMO_SPEED=.75,SEMANTIC_PHASE_RATE=.31;
 function motionAdvanceAngle(a,s,d){return (a+s*d*Math.PI/180)%(2*Math.PI)}
 function motionRock(){return reduced||tumbleSpeed===0?0:Math.sin(parentRockPhase)}
 function resetMotionPhases(resetChild=false){padPhase=feelingsGyroSpinAngle=feelingsGyroPrecessionAngle=0;isGyroPhase=isGyroPrecession=parentSpinAngle=parentRockPhase=0;parentTumbleAngle=20*Math.PI/180;if(resetChild)childPhase=0}
 ${engine}
 globalThis.engine={advance:motionAdvancePhases,seek:motionSeekTimeline,seekDemo:motionSeekDemonstration,snapshot:()=>({padPhase,isGyroPhase,isGyroPrecession,feelingsGyroSpinAngle,feelingsGyroPrecessionAngle,parentSpinAngle,parentRockPhase,parentTumbleAngle,childPhase})};`,context);
 return context.engine;
}
function close(actual,expected){for(const [key,value] of Object.entries(expected))assert.ok(Math.abs(actual[key]-value)<1e-10,`${key}: ${actual[key]} != ${value}`)}
test('native advance preserves independent clocks and transition slowdown',()=>{
 const h=host();h.advance(2,1,{affect:true,semantic:true,spatial:true,precession:true,rock:true,child:true});
 close(h.snapshot(),{padPhase:1.5,isGyroPhase:.31,isGyroPrecession:.30,feelingsGyroSpinAngle:-6.4*Math.PI/180,feelingsGyroPrecessionAngle:.3,parentSpinAngle:8*Math.PI/180,parentRockPhase:.55,parentTumbleAngle:(20+8*Math.sin(.55))*Math.PI/180,childPhase:22*Math.PI/180});
});
test('gallery seeking reconstructs the same shared phases regardless of previous seek',()=>{
 const h=host();h.seek(20);h.seek(3);let a=h.snapshot();
 close(a,{padPhase:2.25,isGyroPhase:.93,isGyroPrecession:.9,feelingsGyroPrecessionAngle:.9,parentSpinAngle:24*Math.PI/180,parentRockPhase:1.65,childPhase:66*Math.PI/180});
 const other=host();other.advance(3,3,{affect:true,semantic:true,spatial:true,precession:true,rock:true,child:true});close(a,other.snapshot());
});
test('map can advance only its semantic and affect clocks',()=>{
 const h=host();h.advance(2,2,{semantic:true,affect:true});close(h.snapshot(),{padPhase:1.5,isGyroPhase:.62,parentSpinAngle:0,childPhase:0,feelingsGyroSpinAngle:0});
 h.seekDemo(4);close(h.snapshot(),{padPhase:3,isGyroPhase:1.24,parentSpinAngle:0});
});
test('paused and reduced-motion controls preserve stationary phases',()=>{
 const h=host({reduced:true,tumbleSpeed:0});h.advance(1,0,{affect:false,semantic:false,spatial:false,child:false});close(h.snapshot(),{padPhase:0,isGyroPhase:0,parentSpinAngle:0,childPhase:0});
 h.seek(2);close(h.snapshot(),{parentTumbleAngle:20*Math.PI/180,isGyroPhase:.62});
});
