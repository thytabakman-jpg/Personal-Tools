// Private candidate qualification: actual Chromium renderer + actual sandbox transport.
// Uses installed Edge on the authorized Windows runner, Node 22, and loopback only.
// The diagnostic hook is injected into an in-memory test copy, never into public output.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {spawn} from 'node:child_process';
import {createServer} from 'node:http';
import {once} from 'node:events';
import {setTimeout as delay} from 'node:timers/promises';
import {fileURLToPath} from 'node:url';

const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const [componentPath, revision, standalonePath, cataloguePath, galleryPath] = process.argv.slice(2);
assert(componentPath && /^[a-f0-9]{40}$/.test(revision), 'Usage: test_triangle_component_browser.mjs COMPONENT_HTML SHA');
const original=fs.readFileSync(componentPath,'utf8');
const catalogue=cataloguePath?JSON.parse(fs.readFileSync(cataloguePath,'utf8')):null;
if(catalogue)assert.equal(catalogue.source_revision,revision);
// Test-only error capture, using the same early head injection as the component harness.
const standalone=standalonePath?fs.readFileSync(standalonePath,'utf8').replace('</head>',"<script>window.__triangleErrors=[];addEventListener('error',e=>window.__triangleErrors.push(e.message));addEventListener('unhandledrejection',e=>window.__triangleErrors.push(String(e.reason)));</script></head>"):null;
const gallery=galleryPath?fs.readFileSync(galleryPath,'utf8'):null;
const transport=fs.readFileSync(path.join(root,'src/component-transport.js'),'utf8');
const marker='/* Native Triangle component bridge.';
assert.equal(original.split(marker).length,2,'Expected one canonical bridge injection point');
const probe=String.raw`
let testIsolated=null;
const installIsolated=installTriangleIsolatedView;
installTriangleIsolatedView=function(...args){testIsolated=installIsolated.apply(this,args);return testIsolated;};
const testPaint={pad:new Set(),terminals:new Set(),lines:new Set(),details:new Set()};
const nativeDetailPainter=oughtTerminalModel;
oughtTerminalModel=function(...args){testPaint.details.add(args[0]);return nativeDetailPainter.apply(this,args);};
const testPad=affectCompassV8, testTerminal=reviewedTerminalGlyph, testLine=drawRelationGlyph;
affectCompassV8=function(...args){testPaint.pad.add(args[1]);return testPad.apply(this,args);};
reviewedTerminalGlyph=function(...args){testPaint.terminals.add(args[0]);return testTerminal.apply(this,args);};
drawRelationGlyph=function(...args){testPaint.lines.add(args[1]?.label);return testLine.apply(this,args);};
window.addEventListener('message',event=>{
 if(event.source!==window.parent||event.data?.type!=='triangle-test-snapshot')return;
 const pixels=ctx.getImageData(0,0,C.width,C.height).data;
 let visible=0,hash=2166136261;
 for(let i=0;i<pixels.length;i+=4){if(pixels[i+3])visible++;if(i%32===0){hash=Math.imul(hash^pixels[i],16777619);hash=Math.imul(hash^pixels[i+3],16777619);}}
 window.parent.postMessage({type:'triangle-test-result',id:event.data.id, state:{
   current:current(),selected,selectedRelation,feelingsMode,spin,reduced,affectDemoPaused,yaw,pitch,zoom,padPhase,isGyroPhase,
   isolated:testIsolated?.state(),visible,hash:hash>>>0,width:C.width,height:C.height,panX,panY,oughtNativeView,details:[...testPaint.details],
   pad:[...testPaint.pad],terminals:[...testPaint.terminals],lines:[...testPaint.lines]
 }},'*');
});
`;
const reportErrors="<script>window.addEventListener('error',e=>window.parent.postMessage({type:'triangle-test-error',message:e.message},'*'));window.addEventListener('unhandledrejection',e=>window.parent.postMessage({type:'triangle-test-error',message:String(e.reason)},'*'));</script>";
const normalMotion="<script>{const nativeMatchMedia=window.matchMedia.bind(window);window.matchMedia=q=>q==='(prefers-reduced-motion: reduce)'?{matches:false,media:q,addEventListener(){},removeEventListener(){}}:nativeMatchMedia(q);}</script>";
// Set normal motion in the test-only component frame before its runtime initializes.
const candidate=original.replace('</head>',normalMotion+reportErrors+'</head>').replace(marker,probe+'\n'+marker);
const harness=String.raw`<!doctype html><html><body>
<style>body{margin:0;display:grid;grid-template-columns:repeat(2,460px);gap:5px}section{width:460px;height:420px}</style>
<script src="/transport.js"></script>
<script>
const errors=[],ready=new Set(),pending=new Map();let nonce=0;
addEventListener('message',event=>{
 const d=event.data;
 if(d?.type==='triangle-test-error'||d?.type==='error')errors.push(d.message);
 if(d?.type==='ready')ready.add(event.source);
 if(d?.type==='triangle-test-result'&&pending.has(d.id)){
  const callback=pending.get(d.id);pending.delete(d.id);callback(d.state);
 }
});
function mount(id,revision=REVISION,mode='object'){const element=document.createElement('section');document.body.append(element);
 const controller=TriangleComponentTransport.mount({element,componentId:id,sourceUrl:'/component.html',sourceRevision:revision,mode});
 const frame=element.querySelector('iframe');frame.loading='eager';return {controller,frame,element};}
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
async function until(fn,desc){for(let i=0;i<150;i++){if(errors.length)throw Error(errors.join('; '));if(fn())return;await sleep(100);}throw Error('Timeout: '+desc);}
function snapshot(view){return new Promise((resolve,reject)=>{const id=++nonce;pending.set(id,resolve);view.frame.contentWindow.postMessage({type:'triangle-test-snapshot',id},'*');setTimeout(()=>{if(pending.delete(id))reject(Error('Snapshot timeout'))},5000);});}
function check(value,description){if(!value)throw Error(description);results.push(description);}
const results=[];
window.runTests=async()=>{
 const pad=mount('space:Feelings'), terminal=mount('node:Is:Necessity'), line=mount('edge:Behaviours:Intentional:Habitual');
 const views=[pad,terminal,line];
 await until(()=>views.every(v=>ready.has(v.frame.contentWindow)), 'component ready');
 await sleep(350);
 const [p,t,l]=await Promise.all(views.map(snapshot));
 check([p,t,l].every(s=>s.width>0&&s.height>0&&s.visible>100),'All three sandbox canvases contain actual painted pixels');
 check(p.current==='Feelings'&&p.feelingsMode==='pad'&&['Valence','Arousal','Dominance'].every(x=>p.pad.includes(x)),'All three native PAD axis painters invoked');
 check(t.current==='Is'&&t.selected==='Necessity'&&t.terminals.includes('Necessity'),'Native Necessity terminal painter invoked');
 check(l.current==='Behaviours'&&l.selectedRelation==='Readjustment'&&l.lines.includes('Readjustment'),'Native relationship line painter invoked');
 pad.controller.setState({yaw:.42,zoom:1.3,panX:12,panY:-8});pad.controller.seek(2);await sleep(200);
 const [changed,unchanged]=await Promise.all([snapshot(pad),snapshot(terminal)]);
 check(Math.abs(changed.yaw-.42)<.001&&Math.abs(changed.zoom-1.3)<.001&&Math.abs(changed.padPhase-1.5)<.001&&changed.panX===12&&changed.panY===-8,'Transport modifies native camera and seek state');
 check(unchanged.yaw===t.yaw&&unchanged.zoom===t.zoom&&unchanged.padPhase===t.padPhase&&unchanged.panX===t.panX&&unchanged.panY===t.panY,'Independent instance camera and phase isolated');
 pad.controller.play();let moving;
 for(let attempt=0;attempt<30;attempt++){
  await sleep(100);moving=await snapshot(pad);
  if(moving.spin&&moving.padPhase>changed.padPhase&&moving.hash!==changed.hash)break;
 }
 check(moving.spin&&moving.padPhase>changed.padPhase&&moving.hash!==changed.hash,'Native canvas animates through transport play: '+JSON.stringify({before:changed,after:moving}));
 pad.controller.pause();await sleep(150);const paused=await snapshot(pad);await sleep(150);const held=await snapshot(pad);
 check(!held.spin&&held.padPhase===paused.padPhase,'Native affect clock pauses');
 terminal.controller.dispose();check(!terminal.frame.isConnected,'Component disposal unmounts only its iframe');
 check((await snapshot(pad)).current==='Feelings','Remaining component still renders after sibling disposal');
 check(views.every(v=>!v.controller.getError())&&!errors.length,'No component errors');
 views.forEach(v=>v.controller.dispose());
 const mismatch=mount('space:Feelings','0'.repeat(40));
 for(let i=0;i<100&&!mismatch.controller.getError();i++)await sleep(100);
 check(mismatch.controller.getError()==='Renderer source revision mismatch'&&!ready.has(mismatch.frame.contentWindow),'Incorrect source revision cannot handshake');
 mismatch.controller.dispose();
 return results;
};
window.runCatalogue=async(records)=>{
 // Reuse only four real, independent viewers at a time to keep the Windows machine responsive.
 for(const section of document.querySelectorAll('section'))section.remove();
 ready.clear();errors.length=0;
 const counts={},failures=[];
 for(let offset=0;offset<records.length;offset+=4){
  const batch=records.slice(offset,offset+4),views=batch.map(r=>mount(r.id));
  try{
   await until(()=>views.every(v=>ready.has(v.frame.contentWindow)),'catalogue batch '+offset);
   await sleep(350);
   const snapshots=await Promise.all(views.map(snapshot));
   for(let i=0;i<batch.length;i++){
    const r=batch[i],s=snapshots[i],expected=r.kind==='edge'?s.selectedRelation:s.selected;
    const identity=r.kind==='space'?s.selected===null:r.kind==='edge'?expected===r.name:expected===r.name;
    const painted=s.visible>100&&s.width>0&&s.height>0;
    const detail=r.kind!=='detail'||(s.oughtNativeView===r.name&&s.details.includes(r.name));
    if(s.current!==r.space||!identity||!painted||!detail)failures.push({id:r.id,current:s.current,selected:s.selected,relation:s.selectedRelation,painted,detail});
    else counts[r.kind]=(counts[r.kind]||0)+1;
   }
  }catch(e){failures.push({batch:batch.map(r=>r.id),error:String(e)});}
  finally{for(const v of views){ready.delete(v.frame.contentWindow);v.controller.dispose();v.element.remove();}errors.length=0;}
 }
 return {counts,failures};
};
// Optional, private Pedagogy evidence: same native glyph across camera and time.
// This captures reproducible pixel fingerprints, not a subjective 3D quality grade.
window.runTerminalPedagogyEvidence=async(identities)=>{
 const evidence=[];
 for(const identity of identities){
  const view=mount('glyph:'+identity,REVISION,'isolated');
  try{
   await until(()=>ready.has(view.frame.contentWindow),'glyph ready: '+identity);
   const samples=[];
   for(const sample of [
    {name:'front',yaw:0,pitch:0,time:0},
    {name:'oblique',yaw:.65,pitch:.35,time:0},
    {name:'animated',yaw:.65,pitch:.35,time:2},
   ]){
    view.controller.pause();
    view.controller.setState({yaw:sample.yaw,pitch:sample.pitch,roll:0,zoom:1,panX:0,panY:0});
    view.controller.seek(sample.time);
    await sleep(100);
    const state=await snapshot(view);
    samples.push({...sample,hash:state.hash,visible:state.visible,
     actualTime:state.isolated?.time,painted:state.terminals.includes(identity)});
   }
   evidence.push({identity,samples,cameraChanged:samples[0].hash!==samples[1].hash,
    phaseChanged:samples[1].hash!==samples[2].hash});
  }finally{ready.delete(view.frame.contentWindow);view.controller.dispose();view.element.remove();}
 }
 return {schema:1,sourceRevision:REVISION,method:'native-browser-pixel-fingerprints',
  caveat:'Camera/phase changes and visibility do not establish true volumetric geometry or instructional quality',
  evidence};
};
window.runIsolated=async()=>{
 for(const section of document.querySelectorAll('section'))section.remove();
 ready.clear();errors.length=0;
 const glyph=mount('glyph:Necessity',REVISION,'isolated'),axis=mount('axis:Feelings:Valence',REVISION,'isolated'),
  edge=mount('edge:Is:Necessity:Actuality',REVISION,'isolated'),gyro=mount('space:Is',REVISION,'isolated');
 const views=[glyph,axis,edge,gyro];
 await until(()=>views.every(v=>ready.has(v.frame.contentWindow)),'isolated ready');
 await sleep(350);
 const [g,a,e,y]=await Promise.all(views.map(snapshot));
 check([g,a,e,y].every(s=>s.visible>100&&s.isolated),'Four simultaneous isolated native canvases');
 check(g.terminals.includes('Necessity')&&a.pad.includes('Valence')&&e.lines.includes('Necessary truth'),'Isolated glyph, PAD axis and relationship native painters invoked');
 // Regression guard: distinct Gallery identities must not silently paint the
 // same default triangle scene even when every iframe reports ready and visible.
 const neural=mount('glyph:Neural',REVISION,'isolated');
 const actuality=mount('glyph:Actuality',REVISION,'isolated');
 await until(()=>[neural,actuality].every(v=>ready.has(v.frame.contentWindow)),'distinct native terminal identities ready');
 await sleep(350);
 const [neuralPaint,actualityPaint]=await Promise.all([snapshot(neural),snapshot(actuality)]);
 check(neuralPaint.terminals.includes('Neural')&&actualityPaint.terminals.includes('Actuality'),
  'Neuron and Actuality invoke their own canonical painters');
 check(new Set([g.hash,neuralPaint.hash,actualityPaint.hash]).size===3,
  'Necessity, Neuron and Actuality paint distinct pixel images at identical camera and time');
 neural.controller.dispose();neural.element.remove();
 actuality.controller.dispose();actuality.element.remove();
 glyph.controller.seek(2);glyph.controller.setState({yaw:.4,pitch:.3,roll:.45,zoom:1.4,panX:20,panY:-10});
 await sleep(180);const changed=await snapshot(glyph),other=await snapshot(axis);
 check(changed.isolated.time===2&&changed.isolated.roll===.45&&changed.isolated.orbitPitch===.3&&changed.yaw===.4&&changed.zoom===1.4&&changed.panX===20&&changed.panY===-10&&changed.hash!==g.hash,'Isolated yaw, pitch, roll, zoom and pan modify pixels');
 check(other.hash===a.hash&&other.isolated.time===a.isolated.time,'Independent isolated artwork held unchanged');
 glyph.controller.step(1);await sleep(100);const stepped=await snapshot(glyph);
 check(Math.abs(stepped.isolated.time-(2+1/30))<1e-8,'Exact forward frame step');
 glyph.controller.step(-1);await sleep(100);const back=await snapshot(glyph);
 check(Math.abs(back.isolated.time-2)<1e-8&&back.hash===changed.hash,'Backward frame step restores exact painted frame');
 gyro.controller.setState({yaw:.5,pitch:.4,roll:.2});await sleep(100);check((await snapshot(gyro)).hash!==y.hash,'Gyroscope camera alters actual native paint');
 glyph.controller.setState({rate:.5});glyph.controller.play();await sleep(300);glyph.controller.pause();await sleep(100);
 const slow=await snapshot(glyph);check(slow.isolated.time>2&&slow.isolated.time<2.4,'Half-speed playback advances native time');
 await sleep(120);check((await snapshot(glyph)).hash===slow.hash,'Pause holds all native phases and pixels');
 glyph.controller.seek(0);await sleep(100);check((await snapshot(glyph)).isolated.time===0,'Restart resets time');
 views.forEach(v=>{v.controller.dispose();v.element.remove();});
 return results.slice(-10);
};
</script></body></html>`.replaceAll('REVISION',JSON.stringify(revision));

const candidates=[process.env.TRIANGLE_BROWSER,
 path.join(process.env['ProgramFiles(x86)']||'C:/Program Files (x86)','Microsoft/Edge/Application/msedge.exe'),
 path.join(process.env.ProgramFiles||'C:/Program Files','Microsoft/Edge/Application/msedge.exe'),
 path.join(process.env.ProgramFiles||'C:/Program Files','Google/Chrome/Application/chrome.exe')].filter(Boolean);
const executable=candidates.find(p=>fs.existsSync(p));
assert(executable,'Installed Edge/Chrome not found; no browser download attempted');
const profile=fs.mkdtempSync(path.join(os.tmpdir(),'triangle-component-'));
const server=createServer((req,res)=>{
 const url=new URL(req.url,'http://localhost');
 const body=url.pathname==='/gallery.html'?gallery:url.pathname==='/standalone.html'?standalone:(url.pathname==='/component.html'||url.pathname==='/Personal-Tools/Triangles/component.html')?candidate:url.pathname==='/transport.js'?transport:url.pathname==='/'?harness:null;
 if(body===null){res.writeHead(404);res.end();return;}
 res.setHeader('Content-Type',url.pathname.endsWith('.js')?'text/javascript; charset=utf-8':'text/html; charset=utf-8');
 res.setHeader('Content-Security-Policy',"default-src 'none'; script-src 'self' 'unsafe-inline'; style-src 'unsafe-inline'; img-src data: blob:; frame-src http://localhost:* blob: data:; font-src data:; connect-src 'none'");
 res.end(body);
});
let browser,ws;
try{
 server.listen(0,'localhost');await once(server,'listening');
 const url='http://localhost:'+server.address().port+'/';
 browser=spawn(executable,['--headless=new','--disable-gpu','--no-first-run','--disable-background-networking','--disable-sync','--remote-debugging-port=0','--user-data-dir='+profile,'--window-size=1100,1000',url],{stdio:'ignore'});
 const portFile=path.join(profile,'DevToolsActivePort');
 for(let n=0;n<100&&!fs.existsSync(portFile);n++)await delay(200);
 assert(fs.existsSync(portFile),'Browser debugging endpoint unavailable');
 const port=fs.readFileSync(portFile,'utf8').split(/\r?\n/)[0];
 let page;
 for(let n=0;n<100&&!page;n++){
  const tabs=await fetch('http://127.0.0.1:'+port+'/json/list').then(r=>r.json());
  page=tabs.find(t=>t.type==='page'&&t.url===url);if(!page)await delay(200);
 }
 assert(page,'Browser test page unavailable');
 ws=new WebSocket(page.webSocketDebuggerUrl);await once(ws,'open');
 let serial=0;
 const call=(method,params)=>new Promise((resolve,reject)=>{
  const id=++serial;const timer=setTimeout(()=>reject(Error('CDP timeout: '+method)),240000);
  function receive(event){const message=JSON.parse(event.data);if(message.id!==id)return;ws.removeEventListener('message',receive);clearTimeout(timer);if(message.error)reject(Error(JSON.stringify(message.error)));else resolve(message.result);}
  ws.addEventListener('message',receive);ws.send(JSON.stringify({id,method,params}));
 });
 // Exercise normal-motion behavior consistently across runner settings.
 await call('Emulation.setEmulatedMedia',{features:[{name:'prefers-reduced-motion',value:'no-preference'}]});
 let boot;
 for(let n=0;n<100;n++){
  boot=await call('Runtime.evaluate',{expression:"({ready:document.readyState,run:typeof window.runTests,title:document.title})",returnByValue:true});
  if(boot.result.value?.run==='function')break;
  await delay(100);
 }
 assert.equal(boot?.result.value?.run,'function','Test harness did not initialize: '+JSON.stringify(boot?.result.value));
 const result=await call('Runtime.evaluate',{expression:'window.runTests()',awaitPromise:true,returnByValue:true});
 if(result.exceptionDetails)throw Error(result.exceptionDetails.exception?.description||result.exceptionDetails.text);
 assert(Array.isArray(result.result.value),'Browser returned no test results');
 for(const item of result.result.value)console.log('PASS '+item);
 if(catalogue){
  const checked=await call('Runtime.evaluate',{expression:'window.runCatalogue('+JSON.stringify(catalogue.records)+')',awaitPromise:true,returnByValue:true});
  if(checked.exceptionDetails)throw Error(checked.exceptionDetails.exception?.description||checked.exceptionDetails.text);
  const report=checked.result.value;console.log('CATALOGUE '+JSON.stringify(report));
  assert.deepEqual(report.failures,[],'Catalogue native view failures');
  assert.equal(Object.values(report.counts).reduce((a,b)=>a+b,0),catalogue.records.length);
  console.log('PASS All '+catalogue.records.length+' catalogue identities boot and paint in native viewers');
 }
 if(process.env.TRIANGLE_PEDAGOGY_EVIDENCE){
  const identities=['Be','Do','Reason','Actuality','Possibility','Necessity','Desire','Goal','Value',
   'Pleasant','Unpleasant','Neutral','Neural','Bodily','Felt','Self','Situation','Others','Choice',
   'Planning','Execution','Context','Repetition','Automaticity','Orienting','Approach','Defence'];
  const result=await call('Runtime.evaluate',{expression:'window.runTerminalPedagogyEvidence('+JSON.stringify(identities)+')',awaitPromise:true,returnByValue:true});
  if(result.exceptionDetails)throw Error(result.exceptionDetails.exception?.description||result.exceptionDetails.text);
  const evidence=result.result.value;
  assert.equal(evidence.evidence.length,27,'Missing canonical terminal evidence');
  assert(evidence.evidence.every(item=>item.samples.length===3&&item.samples.every(s=>s.painted&&s.visible>0)),'Missing native terminal paint evidence');
  fs.writeFileSync(process.env.TRIANGLE_PEDAGOGY_EVIDENCE,JSON.stringify(evidence,null,2)+'\\n');
  console.log('TERMINAL EVIDENCE '+JSON.stringify(evidence.evidence.map(({identity,cameraChanged,phaseChanged,samples})=>({identity,cameraChanged,phaseChanged,visible:samples.map(s=>s.visible)}))));
  console.log('PASS 27 canonical terminals: native camera/phase pixel evidence written');
 }
 if(gallery){
  const result=await call('Runtime.evaluate',{expression:'window.runIsolated()',awaitPromise:true,returnByValue:true});
  if(result.exceptionDetails)throw Error(result.exceptionDetails.exception?.description||result.exceptionDetails.text);
  for(const item of result.result.value)console.log('PASS '+item);
  await call('Page.navigate',{url:url+'gallery.html'});
  let boot;
  for(let i=0;i<120;i++){
   boot=await call('Runtime.evaluate',{expression:"({count:document.querySelectorAll('.card').length,frames:document.querySelectorAll('.card iframe').length,errors:window.galleryStats?.errors,ready:typeof window.gallerySetFilter})",returnByValue:true});
   if(boot.result.value?.ready==='function'&&boot.result.value.frames>=2)break;
   await delay(150);
  }
  assert(boot.result.value.count>=70&&boot.result.value.frames>=2,'Existing gallery cards did not mount: '+JSON.stringify(boot.result.value));
  const ui=await call('Runtime.evaluate',{expression:String.raw`(async()=>{
   const wait=ms=>new Promise(r=>setTimeout(r,ms));
   function check(value,message){if(!value)throw Error(message);}
   window.gallerySetFilter('Terminal Objects','Necessity','');
   await wait(750);
   const card=[...document.querySelectorAll('.card')].find(c=>!c.hidden&&c.record.id==='glyph:Necessity');
   check(card,'Existing gallery ID not preserved');
   [...card.querySelectorAll('button')].find(b=>b.textContent==='Inspect').click();
   await wait(900);
   const inspector=document.querySelector('#inspectCanvas');
   check(inspector.querySelector('iframe')&&document.querySelector('#inspector').open,'Native inspector did not mount');
   const set=(id,value)=>{const e=document.getElementById(id);e.value=String(value);e.dispatchEvent(new Event('input',{bubbles:true}));};
   set('timeControl',2);set('rollControl',.5);set('yawControl',.4);set('pitchControl',.3);set('zoomControl',1.4);set('panXControl',20);set('panYControl',-10);
   const baseTime=card.record.time,actualRoll=Number(document.querySelector('#rollControl').value),actualPan=Number(document.querySelector('#panXControl').value);
   document.querySelector('#frameNext').click();await wait(250);
   const time=card.record.time;
   check(Math.abs(time-baseTime-1/30)<1e-8&&card.record.roll===actualRoll&&card.record.panX===actualPan,'Original GUI controls did not update state: '+JSON.stringify({time,baseTime,actualRoll,actualPan,roll:card.record.roll,pan:card.record.panX}));
   const snapshot=await new Promise((resolve,reject)=>{
    const frame=inspector.querySelector('iframe');let timer;
    const receive=e=>{if(e.source===frame.contentWindow&&e.data?.type==='triangle-test-result'&&e.data.id===1234){removeEventListener('message',receive);clearTimeout(timer);resolve(e.data.state);}};
    addEventListener('message',receive);timer=setTimeout(()=>reject(Error('Gallery inspector snapshot timeout')),6000);
    frame.contentWindow.postMessage({type:'triangle-test-snapshot',id:1234},'*');
   });
   check(snapshot.isolated&&snapshot.visible>100&&snapshot.isolated.roll===actualRoll&&Math.abs(snapshot.isolated.time-time)<1e-8&&snapshot.panX===actualPan,'Original controls did not drive actual native inspector');
   set('inspectNotes','qualification-test-note');
   check(JSON.parse(localStorage.getItem('triangle-object-gallery-review-v2'))['glyph:Necessity'].notes==='qualification-test-note','Existing review storage ID not preserved');
   document.querySelector('#closeInspector').click();await wait(100);
   check(!inspector.querySelector('iframe')&&card.querySelector('iframe'),'Inspector disposal removed the card or retained its own renderer');
   check(!window.galleryStats.errors.length,'Gallery errors: '+window.galleryStats.errors.join('; '));
   const records=[...document.querySelectorAll('.card')].map(c=>c.record);
   const originalVisible=records.filter(r=>!r.card.hidden).length;
   window.gallerySetFilter('All','__no_matching_object__','');
   await wait(100);
   const host=document.createElement('div');host.style.cssText='position:fixed;inset:0;display:grid;grid-template-columns:repeat(2,1fr);grid-template-rows:repeat(2,1fr);z-index:999;background:#0a1525';document.body.append(host);
   const failures=[];
   for(let i=0;i<records.length;i+=4){
    const batch=records.slice(i,i+4),views=batch.map(r=>{const element=document.createElement('div');element.style.minHeight='0';host.append(element);return {r,element,view:NativeTriangleGallery.mount(element,r,nativeOptions)};});
    try{
     for(let n=0;n<100&&!views.every(v=>v.view.controller.isReady()||v.view.controller.getError());n++)await wait(100);
     await wait(250);
     for(const v of views){
      if(!v.view.controller.isReady()){failures.push({id:v.r.id,error:v.view.controller.getError()||'Viewer timeout'});continue;}
      const frame=v.element.querySelector('iframe');
      const state=await new Promise((resolve,reject)=>{
       let timer;
       const receive=e=>{if(e.source===frame.contentWindow&&e.data?.type==='triangle-test-result'&&e.data.id===9001){removeEventListener('message',receive);clearTimeout(timer);resolve(e.data.state);}};
       addEventListener('message',receive);timer=setTimeout(()=>{removeEventListener('message',receive);reject(Error('Viewer snapshot timeout: '+v.r.id));},5000);
       frame.contentWindow.postMessage({type:'triangle-test-snapshot',id:9001},'*');
      });
      if(!state.isolated||state.visible<=100)failures.push({id:v.r.id,visible:state.visible});
      // Gallery identity must reach its specific native painter, not just a
      // nonempty fallback canvas. This probes the actual card/inspector path.
      if(v.r.kind==='glyph'&&!state.terminals.includes(v.r.key))
       failures.push({id:v.r.id,error:'Wrong terminal painter',painted:state.terminals});
     }
    }finally{for(const v of views){v.view.dispose();v.element.remove();}}
   }
   host.remove();
   check(!failures.length,'Isolated gallery catalogue failures: '+JSON.stringify(failures));
   return {cards:records.length,isolatedQualified:records.length,visible:originalVisible};
  })()`,awaitPromise:true,returnByValue:true});
  if(ui.exceptionDetails)throw Error(ui.exceptionDetails.exception?.description||ui.exceptionDetails.text);
  console.log('PASS Existing Drawing Library UI, native inspector, review IDs, frame step, camera controls and disposal: '+JSON.stringify(ui.result.value));
 }
 if(standalone){
  const expression=String.raw`(()=>{
   const c=document.querySelector('#space'),header=document.querySelector('main>header');
   if(!c||!header||document.readyState!=='complete')return null;
   const pixels=c.getContext('2d').getImageData(0,0,c.width,c.height).data;
   let visible=0;for(let i=3;i<pixels.length;i+=4)if(pixels[i])visible++;
   return {title:document.title,visible,width:c.width,height:c.height,header:getComputedStyle(header).display,
    toolbar:getComputedStyle(document.querySelector('.toolbar')).display,obs:document.body.dataset.obsOutput,
    stageBackground:getComputedStyle(document.querySelector('#stage')).backgroundColor,
    companion:!!document.querySelector('#companion'),study:!!document.querySelector('#studyModeSwitch'),
    clean:!!document.querySelector('#presentationDisplay'),errors:window.__triangleErrors,
    revision:document.querySelector('meta[name="triangle-standalone-source"]')?.content};
  })()`;
  for(const obs of [false,true]){
   await call('Page.navigate',{url:url+'standalone.html'+(obs?'?obs=1':'')});
   let state;
   for(let n=0;n<120;n++){
    const response=await call('Runtime.evaluate',{expression,returnByValue:true});
    state=response.result.value;
    if(state?.revision===revision&&state.visible>100&& (state.obs==='true')===obs)break;
    await delay(150);
   }
   assert(state?.visible>100&&state.width>0&&state.height>0,'Standalone native canvas failed: '+JSON.stringify(state));
   assert.equal(state.revision,revision);assert.equal(state.study,false);assert(state.clean&&state.companion);
   assert.equal(state.title,'Tzvi’s Triangles');assert.deepEqual(state.errors,[]);
   assert.equal(state.obs==='true',obs);
   assert.equal(state.header==='none',obs);assert.equal(state.toolbar==='none',obs);
   if(obs)assert.equal(state.stageBackground,'rgba(0, 0, 0, 0)');
   console.log('PASS Standalone '+(obs?'OBS query opens the transparent audience surface':'normal controls and native canvas render'));
  }
 }
 console.log('Browser qualification passed for the supplied surfaces; public-data gate and physical OBS are separate checks.');
}finally{
 if(ws)ws.close();
 if(browser)browser.kill();
 await new Promise(r=>server.close(r));
 try{fs.rmSync(profile,{recursive:true,force:true,maxRetries:3,retryDelay:500});}catch{}
}
