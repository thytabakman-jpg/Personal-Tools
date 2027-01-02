// Gallery UI source: catalogue and review helpers are embedded at build time. Rendering is
// mounted through component-gallery-adapter.js; build_native_gallery_preview.py
// embeds the native transport and catalogue metadata. Geometry lives in Triangles/src/components/runtime.
//
// AI maintenance route (in execution order):
// 1. Constants, graph-derived display order, records and filter classifications.
// 2. Per-record camera defaults, inspector control mapping and review persistence.
// 3. Card construction, observer registration and filter/URL synchronisation.
// 4. Inspector lifecycle, focus restoration and timeline interactions.
// 5. Card/inspector painting requests and animation clock.
// Ownership invariants: this file creates review records and DOM controls;
// component-gallery-adapter.js maps them to native component IDs;
// component-transport.js owns iframe messages; native renderer owns geometry.
// A display-order edit must not change a record's identity or renderer dispatch.
'use strict';
// === Constants & Initial State ===
/*__PUBLIC_TRIANGLE_RENDERER__*/
// === Ordered catalogue ===
/*__GALLERY_CATALOGUE__*/
const visible=new Set(),cards=[],grid=document.querySelector('#grid'),nav=document.querySelector('#filters'),query=document.querySelector('#query');
const $=id=>document.getElementById(id);
/*__GALLERY_REVIEW_OPTIONS__*/
const kindNames = {
  triangle: 'Native triangle geometry',
  gyro: 'Native gyroscope',
  tetra: 'Native four-peer research group',
  pad: 'Native three-axis geometry',
  axis: 'Native axis artwork',
  glyph: 'Native animated spatial terminal artwork',
  relation: 'Native animated relationship artwork · planar artwork'
};
// Movement route: orbit and inspector controls update each record; tick
// advances its time; draw passes both to the native Gallery adapter. The
// isolated view maps playback time to the runtime phases for that instance.
// === Camera input and record defaults ===
// Inspector controls share one explicit mapping for both state-to-UI and UI-to-state.
// Add a camera or speed control here only after defining its HTML ID and record key.
const inspectorStateControls = [
 ['zoomControl','zoom'], ['yawControl','yaw'], ['pitchControl','pitch'],
 ['rollControl','roll'], ['panXControl','panX'], ['panYControl','panY'],
 ['inspectSpeed','speed']
];
// Keep the mapping and state synchronization in one place. Renderer state
// belongs to each record; the inspector only edits the selected record.
function syncInspectorControls(record){
 for(const [id,key] of inspectorStateControls)$(id).value=String(record[key]);
}
function bindInspectorControls(){
 for(const [id,key] of inspectorStateControls){
  $(id).oninput=()=>{
   if(!selected)return;
   selected[key]=Number($(id).value);
   drawInspector();
   drawCard(selected);
  };
 }
}
const wrapAngle=a=>Math.atan2(Math.sin(a),Math.cos(a));
function orbit(r,dx,dy){r.yaw=wrapAngle(r.yaw+dx);r.pitch=wrapAngle(r.pitch+dy)}
function rotateKey(r,key){
 if(key==='ArrowLeft'||key==='ArrowRight')orbit(r,key==='ArrowRight'?.1:-.1,0);
 else if(key==='ArrowUp'||key==='ArrowDown')orbit(r,0,key==='ArrowDown'?.1:-.1);
 else if(key.toLowerCase()==='q'||key.toLowerCase()==='e')r.roll=wrapAngle(r.roll+(key.toLowerCase()==='e'?.1:-.1));
 else return false;
 return true;
}
const sourceName=r=>r.kind==='glyph'?'object-rendering.js':r.kind==='gyro'||r.kind==='tetra'?'semantic-geometry.js':r.kind==='pad'||r.kind==='axis'?'pad.js':'geometry.js';
// Record camera state belongs to each card; no shared camera singleton.
const defaults = () => ({
  yaw: 0, pitch: 0, roll: 0, zoom: 1.12, panX: 0, panY: 0,
  speed: 1, time: 0, paused: false
});
let reviewMode=new URLSearchParams(location.search).get('review')==='1';document.body.classList.toggle('review-mode',reviewMode);$('reviewMode').setAttribute('aria-pressed',String(reviewMode));$('reviewMode').textContent=reviewMode?'Exit review':'Review tools';
const params=new URLSearchParams(location.search);
let filter=legacyCategories[params.get('category')]||params.get('category')||'All';
if(!categories.includes(filter))filter='All';
let roleFilter=params.get('role')||'All roles';
if(!roles.includes(roleFilter))roleFilter='All roles';
let playing=true,globalRate=1,selected=null,review={};
try{review=JSON.parse(localStorage.getItem('triangle-object-gallery-review-v2')||'{}')||{}}catch(e){}
/*__GALLERY_REVIEW_PERSISTENCE__*/
const observer=new IntersectionObserver(es=>{for(const e of es){const r=e.target.record;if(e.isIntersecting&&!e.target.hidden)visible.add(r);else{visible.delete(r);NativeTriangleGallery.dispose(r.canvas)}}},{threshold:0});
const makeButton=(name,fn)=>{const b=document.createElement('button');b.textContent=name;b.type='button';b.onclick=fn;return b};
/*__GALLERY_REVIEW_CONTROLS__*/
function syncCard(r){r.pauseButton.textContent=r.paused?'Play':'Pause';r.pauseButton.setAttribute('aria-pressed',String(!r.paused));r.statusSelect.value=r.status;r.card.dataset.status=r.status;r.noteLine.textContent=r.notes?'Review note saved':''}
// === Card lifecycle: construct, interact, observe and dispose ===
// Inspector lifecycle is separate below; cards retain independent camera and time state.
// Owns each card's DOM, camera input, controls and observer registration.
function createGalleryCard(r){
 Object.assign(r,defaults());
 r.id=r.kind+':'+(r.edge?r.space+':'+r.edge.a+':'+r.edge.b:r.key||r.name);
 r.status=review[r.id]?.status||'none';r.notes=review[r.id]?.notes||'';
 const card=document.createElement('article');card.className='card';card.record=r;r.card=card;
 const heading=document.createElement('h2');heading.textContent=r.name;
 const caption=document.createElement('p');caption.textContent=kindNames[r.kind];
 const canvas=document.createElement('div');canvas.className='viewport';canvas.tabIndex=0;canvas.setAttribute('aria-label',r.name+' animated preview. Drag or use arrow keys to rotate; Enter to inspect.');r.canvas=canvas;
 let cardDrag=null,dragged=false;
 canvas.addEventListener('pointerdown',e=>{dragged=false;if(e.button!==0)return;cardDrag={x:e.clientX,y:e.clientY};canvas.setPointerCapture(e.pointerId)});
 canvas.addEventListener('pointermove',e=>{if(!cardDrag)return;const dx=e.clientX-cardDrag.x,dy=e.clientY-cardDrag.y;if(!dragged&&Math.hypot(dx,dy)<3)return;dragged=true;orbit(r,dx*.012,dy*.008);cardDrag={x:e.clientX,y:e.clientY};drawCard(r)});
 canvas.addEventListener('pointerup',()=>cardDrag=null);canvas.addEventListener('pointercancel',()=>{cardDrag=null;dragged=false});
 canvas.onclick=()=>{if(!dragged)openInspector(r);dragged=false};
 canvas.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();openInspector(r);return}if(e.key===' '){e.preventDefault();r.paused=!r.paused;syncCard(r);return}if(e.key==='+'||e.key==='='){r.zoom=clamp(r.zoom+.1,.5,2.5)}else if(e.key==='-'){r.zoom=clamp(r.zoom-.1,.5,2.5)}else if(!rotateKey(r,e.key))return;e.preventDefault();drawCard(r)});
 const row=document.createElement('div');row.className='card-controls';
 r.pauseButton=makeButton('Pause',()=>{r.paused=!r.paused;syncCard(r);if(selected===r)syncInspector()});
 r.statusSelect=statusSelect(r.status,v=>reviewStatus(r,v));r.statusSelect.classList.add('review-only');r.noteLine=document.createElement('div');r.noteLine.className='reviewline';
 row.append(makeButton('Inspect',()=>openInspector(r)),r.pauseButton,makeButton('−',()=>{r.zoom=clamp(r.zoom-.15,.5,2.5);drawCard(r)}),makeButton('+',()=>{r.zoom=clamp(r.zoom+.15,.5,2.5);drawCard(r)}),r.statusSelect);
 card.append(heading,caption,canvas,row,r.noteLine);grid.append(card);cards.push(r);observer.observe(card);syncCard(r);
}
for(const r of recs)createGalleryCard(r);
for(const cat of categories){const b=makeButton(cat,()=>{filter=cat;update();syncUrl()});nav.append(b)}
const roleSelect=$('roleFilter');
for(const role of roles){const option=document.createElement('option');option.value=role;option.textContent=role;roleSelect.append(option)}
roleSelect.value=roleFilter;
roleSelect.onchange=()=>{roleFilter=roleSelect.value;update();syncUrl()};
function syncUrl(){const url=new URL(location.href);if(filter==='All')url.searchParams.delete('category');else url.searchParams.set('category',filter);if(roleFilter==='All roles')url.searchParams.delete('role');else url.searchParams.set('role',roleFilter);if(query.value)url.searchParams.set('q',query.value);else url.searchParams.delete('q');history.replaceState(null,'',url)}
$('reviewMode').onclick=()=>{reviewMode=!reviewMode;document.body.classList.toggle('review-mode',reviewMode);$('reviewMode').setAttribute('aria-pressed',String(reviewMode));$('reviewMode').textContent=reviewMode?'Exit review':'Review tools';$('statusFilter').value='';update();const url=new URL(location.href);if(reviewMode)url.searchParams.set('review','1');else url.searchParams.delete('review');history.replaceState(null,'',url)};
function update(){
 let n=0;const q=query.value.trim().toLowerCase(),st=$('statusFilter').value;
 for(const r of cards){const show=(filter==='All'||r.cats.includes(filter))&&(roleFilter==='All roles'||(r.roles||[]).includes(roleFilter))&&(r.name+' '+r.id).toLowerCase().includes(q)&&(!st?r.status!=='hide':r.status===st);r.card.hidden=!show;if(!show){visible.delete(r);NativeTriangleGallery.dispose(r.canvas);}if(show)n++}
 for(const b of nav.children)b.setAttribute('aria-pressed',String(b.textContent===filter));
 $('count').textContent=n?n+' objects · '+(playing?'continuous motion':'motion paused'):'No matching objects.';
}
// === Filters, playback controls, and review export ===
query.addEventListener('input',()=>{update();syncUrl()});$('statusFilter').onchange=update;
$('motionToggle').onclick=()=>{playing=!playing;$('motionToggle').textContent=playing?'Pause all':'Play all';$('motionToggle').setAttribute('aria-pressed',String(playing));update()};
$('globalSpeed').onchange=()=>globalRate=Number($('globalSpeed').value);
/*__GALLERY_REVIEW_EXPORT__*/
query.value=new URLSearchParams(location.search).get('q')||'';
window.gallerySetFilter=(category,search,status)=>{const mapped=legacyCategories[category]||category;if(categories.includes(mapped))filter=mapped;roleFilter=category==='Terminal Objects'||category==='Ends'?'Terminal concepts':category==='Labels & Colours'?'Labels & Colours':'All roles';roleSelect.value=roleFilter;query.value=search||'';$('statusFilter').value=({ok:'good',del:'hide',fix:'fix',none:'none'})[status]||'';update();syncUrl()};update();
const dialog=$('inspector'),inspectCanvas=$('inspectCanvas');let inspectorOpener=null;
// === Inspector lifecycle: selection, focus restoration, state sync ===
// Control bindings below use inspectorStateControls; timeline/review data remain separate.
function syncInspector(){
 if(!selected)return;const r=selected;
 $('inspectTitle').textContent=r.name;$('inspectSubtitle').textContent=kindNames[r.kind];
 $('inspectPause').textContent=r.paused?'Play':'Pause';
 syncInspectorControls(r);
 $('inspectStatus').value=r.status;$('inspectNotes').value=r.notes;
 $('sourceInfo').textContent='Source: Personal-Tools / Applications/Triangles/src/components/runtime/'+sourceName(r)+' · identity: '+r.id+' · '+r.cats.join(' / ')+' · roles: '+(r.roles||[]).join(', ');
 refreshTime();
}
// === Inspector timeline and transport-facing camera controls ===
function refreshTime(){
 if(!selected)return;
 const t=selected.time;
 const range=$('timeControl');
 range.max=String(Math.max(30,Math.ceil(t/30)*30));
 range.value=String(t);
 $('timeReadout').textContent=t.toFixed(2)+' s';
}
function openInspector(r){if(!dialog.open)inspectorOpener=document.activeElement;selected=r;syncInspector();if(!dialog.open)dialog.showModal();drawInspector();inspectCanvas.focus()}
$('closeInspector').onclick=()=>dialog.close();dialog.addEventListener('close',()=>{NativeTriangleGallery.dispose(inspectCanvas);selected=null;if(inspectorOpener?.isConnected)inspectorOpener.focus();inspectorOpener=null});
function stepObject(direction){const list=cards.filter(r=>!r.card.hidden);if(!list.length)return;let i=list.indexOf(selected);if(i<0)i=direction>0?-1:0;openInspector(list[(i+direction+list.length)%list.length])}
$('prevObject').onclick=()=>stepObject(-1);$('nextObject').onclick=()=>stepObject(1);
function pauseSelected(){if(!selected)return;selected.paused=!selected.paused;syncCard(selected);syncInspector()}
$('inspectPause').onclick=pauseSelected;
$('restartObject').onclick=()=>{if(selected){selected.time=0;refreshTime();drawInspector();drawCard(selected)}};
function stepFrame(n){
 if(!selected)return;
 selected.paused=true;
 selected.time=Math.max(0,selected.time+n/30);
 syncCard(selected);
 syncInspector();
 drawInspector();
 drawCard(selected);
}
$('framePrev').onclick=()=>stepFrame(-1);$('frameNext').onclick=()=>stepFrame(1);
$('resetView').onclick=()=>{if(!selected)return;for(const k of ['yaw','pitch','roll','zoom','panX','panY'])selected[k]=defaults()[k];syncInspector();drawInspector();drawCard(selected)};
$('fullScreen').onclick=()=>{if(document.fullscreenElement){document.exitFullscreen?.()}else if(inspectCanvas.requestFullscreen){inspectCanvas.requestFullscreen().catch(()=>{})}};
bindInspectorControls();
$('timeControl').oninput=()=>{if(selected){selected.time=Number($('timeControl').value);selected.paused=true;syncCard(selected);$('inspectPause').textContent='Play';refreshTime();drawInspector();drawCard(selected)}};
$('inspectStatus').onchange=()=>{if(selected)reviewStatus(selected,$('inspectStatus').value)};
$('inspectNotes').oninput=()=>{if(!selected)return;selected.notes=$('inspectNotes').value;review[selected.id]={status:selected.status,notes:selected.notes};syncCard(selected);persist()};
// === Inspector pointer, wheel and keyboard gestures ===
let drag=null;
inspectCanvas.addEventListener('pointerdown',e=>{if(!selected)return;drag={x:e.clientX,y:e.clientY,pan:e.shiftKey};inspectCanvas.setPointerCapture(e.pointerId)});
inspectCanvas.addEventListener('pointermove',e=>{if(!drag||!selected)return;const dx=e.clientX-drag.x,dy=e.clientY-drag.y;if(drag.pan){selected.panX=clamp(selected.panX+dx*.6,-90,90);selected.panY=clamp(selected.panY+dy*.6,-65,65)}else{orbit(selected,dx*.012,dy*.008)}drag.x=e.clientX;drag.y=e.clientY;syncInspector();drawInspector()});
inspectCanvas.addEventListener('pointerup',()=>drag=null);inspectCanvas.addEventListener('pointercancel',()=>drag=null);
inspectCanvas.addEventListener('wheel',e=>{if(!selected)return;e.preventDefault();selected.zoom=clamp(selected.zoom*Math.exp(-e.deltaY*.001),.5,2.5);syncInspector();drawInspector()},{passive:false});
inspectCanvas.addEventListener('keydown',e=>{if(!selected)return;const r=selected;if(e.key===' '){pauseSelected()}else if(e.key==='+'||e.key==='='){r.zoom=clamp(r.zoom+.1,.5,2.5)}else if(e.key==='-'){r.zoom=clamp(r.zoom-.1,.5,2.5)}else if(!rotateKey(r,e.key))return;e.preventDefault();syncInspector();drawInspector()});
// === Renderer navigation map ===
// draw(r, t): shared native component entry point for cards and inspector.
// drawCard(r): renders an individual gallery preview.
// drawInspector(): renders the selected object in the enlarged inspector.
// tick(now): advances animation and refreshes visible previews.
// The canonical renderer is injected by build_native_gallery_preview.py.
function draw(r,t){
 if(!r || !r.kind || !r.canvas)throw Error('Gallery renderer requires a complete record');
 NativeTriangleGallery.render(r,t,nativeOptions);
}
function drawCard(r){draw(r,r.time)}
function drawInspector(){if(!selected||!dialog.open)return;draw({...selected,canvas:inspectCanvas},selected.time)}
// One scheduler advances all records; each viewport retains its native identity.
let last=0,previous=null;window.galleryStats={frames:0,errors:[]};
function tick(now){
 if(now-last>=32){
  const dt=previous===null?0:Math.min(.1,(now-previous)/1000);last=now;previous=now;
  for(const r of cards)if(playing&&!r.paused)r.time+=dt*globalRate*r.speed;
  for(const r of visible){if(r.card.hidden)continue;try{drawCard(r)}catch(e){if(!r.failed){r.failed=true;window.galleryStats.errors.push(r.name+': '+e.message);console.error(r.name,e)}}}
  if(selected&&dialog.open){try{drawInspector();refreshTime()}catch(e){if(!selected.inspectFailed){selected.inspectFailed=true;window.galleryStats.errors.push('Inspector '+selected.name+': '+e.message)}}}
  window.galleryStats.frames++;
 }
 requestAnimationFrame(tick);
}
// === Start the shared animation loop ===
requestAnimationFrame(tick);
