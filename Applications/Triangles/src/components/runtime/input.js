/*
 * OBS input maintenance contract:
 * - Keyboard delivery originates in the focused OBS Browser Source Interact page;
 *   this module handles DOM events, not OBS/CEF focus or external key injection.
 * - triangleKeyboard translates arrows and Ctrl+Alt+W/A/S/D into the same
 *   runStageKey selection path; avoid adding a parallel OBS navigation path.
 * - Pointer, touch and deferred canvas taps share current scene identities.
 * - Presentation-display toggling changes display attributes only; it must
 *   not silently disable normal stage navigation or fullscreen controls.
 * - Full Map camera input is delegated through triangleInputMapBridge.
 * Navigation: stage controls -> fullscreen -> pointer/tap -> settings ->
 * keyboard focus/dispatch -> context zoom -> Full Map bridge.
 */
/*
 * AI architecture map: runtime/input.js
 * Purpose: Stage control synchronisation and user interaction.
 * Entry points: update, bindViewFullscreen, pointer and canvas tap handlers, keyboard and gesture routes.
 * Dependencies: navigation.js owns selection; object-hit.js supplies hit regions; geometry.js supplies coordinates; map camera has separate gestures.
 * Invariant: Deferred taps cannot activate stale hit regions during transitions; keep OBS and keyboard input paths convergent.
 * This module is concatenated into the shared Triangle runtime in manifest order.
 */
/* AI navigation: controls, pointer lifecycle, deferred taps, settings, and keyboard traversal are separate input paths that converge on shared navigation. Preserve the deferred-action checks during transitions and keep keyboard focus identity tied to graph identity. */
/* ===== runtime/input.js ===== */
// === Stage controls and UI synchronization ===
// Common toolbar and hint projection; the active representation owns no competing label.
function stageMotionHint(space) {
    if (space === 'Feelings') return 'Tap an axis to dive in';
    if (!dimensionalSpaces.has(space)) return 'Tap to enter · drag to rotate · pinch or scroll to zoom';

    const modelLabel = space === 'Dominance' ? 'Models A/C' : 'Models A/B';
    const motionLabel = !spin
        ? ' · your illustrative ratings'
        : affectDemoPaused
            ? ' · ratings held · symbol motion continues'
            : ' · illustrative motion';
    return modelLabel + motionLabel + ' · select a lens below';
}
function syncStageMotionControls(k = current()) {
    $('spin').textContent = spin ? 'Motion on' : 'Motion off';
    $('spin').setAttribute('aria-pressed', String(spin));
    document.querySelector('.stage .hint').textContent = stageMotionHint(k);
}
function syncStageControls() {
    const k = current();
    const full = $('fullMap');
    full.textContent=mapMode?'Regular triangle':'Full triangle';full.setAttribute('aria-pressed',String(mapMode));full.setAttribute('aria-keyshortcuts','Space');full.title='Switch Full / Regular Triangle (Space)';full.disabled=false;
    syncStageMotionControls(k);
    $('links').setAttribute('aria-pressed',String(links));$('links').disabled=!mapMode&&k==='Feelings'&&feelingsMode==='pad';
    $('home').disabled=mapMode?mapScope==='all':!transition&&k==='root'&&!selected&&!selectedRelation;
    $('back').disabled=mapMode?mapScope==='all':(!transition&&path.length===1&&!selected&&!selectedRelation);
}
function update(){
    // Commit native Ought motion before the next input event can race the first frame.
    syncOughtNativeMotion();
    const k=current(),focus=selectedRelation||selected||k,detail=activeDetail();
    updateDimensionPanel(k);
    $('feelingsMode').hidden=true;$('feelingsMode').textContent=feelingsMode==='pad'?'Triangle view':'PAD view';$('feelingsMode').disabled=false;
    $('xray').disabled=k==='Feelings'&&feelingsMode==='pad';
    C.setAttribute('aria-hidden',String((!!detail&&!isNativeOughtDetail(detail))||!!activeAnchorVisual(k)||$('stage').classList.contains('full-map-active')));
    C.setAttribute('aria-label',k==='Feelings'&&feelingsMode==='pad'?'Three rotating affect dimensions; select Valence, Arousal or Dominance.':'Rotating psychological space; select a portal to enter.');
    const depth=detail&&isNativeOughtDetail(detail)?path.length+2:detail?objectPath(detail.key).length:k==='Ought'&&isNativeOughtGroup(selected)?path.length+1:graphLeaf(selected)?path.length+1:path.length;
    $('depth').textContent='Layer '+String(depth).padStart(2,'0');
    $('sceneName').textContent=detail?detail.name:k==='Ought'&&isNativeOughtGroup(selected)?oughtGroupName(selected):selected&&!data[selected]&&parent[selected]===k?name(selected):name(k);
    syncContextMotion($('dimensionPanel').querySelector('.context-model-frame'));if($('visualGalleryDialog').open)syncContextMotion($('visualGalleryFrame'));
    $('geometry').textContent=geometryMode==='portal'?'Geometry: portals':'Geometry: edge-on';
    $('geometry').setAttribute('aria-pressed',String(geometryMode==='perpendicular'));
    $('geometry').disabled=false;
    $('status').textContent='Viewing '+(detail?detail.name:name(focus));
    $('xray').textContent=xray?'X-ray on':'X-ray off';
    $('xray').setAttribute('aria-pressed',String(xray));
    syncMapControls();
    if(companionOpen)renderCompanion();
}

// === Fullscreen controls ===
// Keep fullscreen controls in each visual's camera group, including exit.
function bindViewFullscreen(button,target,fallback){
    const b=$(button), t=$(target), f=$(fallback);
    const active=()=>document.fullscreenElement===t||f.classList.contains('pb-expanded');
    function sync(){const on=active();b.setAttribute('aria-pressed',String(on));b.setAttribute('aria-label',on?'Exit full screen':'Full screen');b.title=on?'Exit full screen':'Full screen';}
    async function exitView(){if(document.fullscreenElement===t){try{await document.exitFullscreen();}catch(e){}}f.classList.remove('pb-expanded');sync();}
    b.addEventListener('click',async()=>{if(active()){await exitView();return;}try{if(!t.requestFullscreen)throw Error('Unavailable');await t.requestFullscreen();}catch(e){f.classList.add('pb-expanded');}sync();});
    document.addEventListener('fullscreenchange',sync);
    document.addEventListener('keydown',e=>{if(e.key==='Escape'&&active()){e.preventDefault();e.stopPropagation();exitView();}},true);
    if(f.tagName==='DIALOG')f.addEventListener('close',exitView);
    sync();
}

// === Pointer coordinates and gesture state ===
function pointer(e) { const r = C.getBoundingClientRect(); return { x: e.clientX - r.left, y: e.clientY - r.top }; }
const stageTouches=new Map();let stagePinch=null;
const MIN_ZOOM=.35,MAX_ZOOM=8;
// === Affect rating interaction ===
function valenceBContains(point){
    const {x,y,w,h}=valenceBLayout();
    return point.x>=x-10&&point.x<=x+w+10&&point.y>=y-10&&point.y<=y+h+10;
}
function pauseAffectDemo(){
    affectDemoPaused=true;syncStageMotionControls();
}
function selectValenceBRatings(point){
    const k=current();if(!dimensionalSpaces.has(k)||selected)return;
    const {pleasant:x,unpleasant:y}=valenceBRatings(valenceBLayout(),point);
    if(k==='Valence')Object.assign(dimensionState,{pleasant:x,unpleasant:y});
    else if(k==='Arousal')Object.assign(researchState[k],{energy:x,tension:y});
    else Object.assign(researchState[k],{actual:x,perceived:y});
    pauseAffectDemo();syncModels(k);
}
// === Zoom and pinch geometry ===
function setStageZoom(next,anchor=origin(),target=anchor){
    const z=clamp(next,MIN_ZOOM,MAX_ZOOM),factor=z/zoom,base=origin();
    panX=anchoredPan(target.x,base.x,anchor.x,panX,factor);
    panY=anchoredPan(target.y,base.y,anchor.y,panY,factor);zoom=z;
}
function pinchSnapshot(touches){const [a,b]=[...touches.values()];return {distance:Math.max(1,Math.hypot(b.x-a.x,b.y-a.y)),centre:{x:(a.x+b.x)/2,y:(a.y+b.y)/2}};}
// === Deferred canvas taps ===
// Accept a deliberate tap shortly before geometry settles. Resolve against
// fresh hit regions only, never a moving frame or a different destination.
const STAGE_TAP_GRACE=180,STAGE_TAP_EXPIRY=250;
let settlingCanvasPress=null,settledCanvasTap=null;
const tapSlop=e=>e.pointerType==='touch'?10:5;
const canvasTapScene=()=>JSON.stringify([current(),selected,selectedRelation]);
function canvasSettlementMotion() {
    // Only a finishing containment or return motion can accept a queued tap.
    if (oughtNativeMotion || viewModeMotion || deferredTriangleAction || mapHandoffAnimation ||
        waitingCommand || pending.length || pendingSelection || pendingRelationSelection || mapMode) return null;
    const motion = transition || (leafTransition?.direction === 'out' ? leafTransition : null);
    if (!motion || motion.start + (motion.duration ?? entryDuration) - performance.now() > STAGE_TAP_GRACE) return null;
    return motion;
}
function flushSettledCanvasTap(){
 const q=settledCanvasTap;if(!q)return;
 if(performance.now()>q.expires||q.scene!==canvasTapScene()||waitingCommand||mapMode){settledCanvasTap=null;return;}
 if(triangleKeyBusy())return;
 settledCanvasTap=null;commitCanvasTap(q.point);
}
// === Canvas tap completion and activation ===
function finishCanvasPointer(e,allowClick){
    if(settlingCanvasPress?.id===e.pointerId){
        const q=settlingCanvasPress;settlingCanvasPress=null;
        if(allowClick&&performance.now()<=q.expires&&q.scene===canvasTapScene()&&
           Math.hypot(e.clientX-q.x,e.clientY-q.y)<=q.slop)
            settledCanvasTap={point:pointer(e),scene:q.scene,expires:q.expires};
        return;
    }
    const pinching=!!stagePinch;if(pinching&&!stageTouches.has(e.pointerId))return;stageTouches.delete(e.pointerId);
    if(pinching){stagePinch=null;const remaining=[...stageTouches.entries()][0];if(remaining){const [id,p]=remaining,r=C.getBoundingClientRect();drag={pointerId:id,x:p.x+r.left,y:p.y+r.top,sx:p.x+r.left,sy:p.y+r.top,moved:true,pan:true};}else drag=null;return;}
    if(!drag||e.pointerId!==drag.pointerId)return;
    const moved=drag.moved;drag=null;
    if(allowClick&&!moved)commitCanvasTap(pointer(e));
}
// Give a visible lens and its caption precedence over overlapping rating
// controls. Keep the existing circular glyph and rectangular label hit areas.
function affectLensContains(point,q){
    const a=q.terminalHit,l=q.label;
    return !!a&&(Math.hypot(point.x-a.x,point.y-a.y)<=a.r+3||
        !!l&&Math.abs(point.x-l.x)<=l.tw&&Math.abs(point.y-l.y)<=l.hh);
}
function commitCanvasTap(point){
    if(dimensionalSpaces.has(current())&&!selected){
        // The visible lens and its caption take precedence over the
        // padded rating controls, which can overlap in a short viewport.
        const lens=hit.find(q=>affectLensContains(point,q));
        if(lens){select(lens.n);return;}
        if(valenceBContains(point)){selectValenceBRatings(point);return;}
        const axis=hit.find(q=>q.n===current())?.axisEnds;
        if(axis&&pointSegmentDistance(point,axis[0],axis[1])<16){
            const dx=axis[1].x-axis[0].x,dy=axis[1].y-axis[0].y;
            axisValues[current()]=Math.round(100*clamp(((point.x-axis[0].x)*dx+(point.y-axis[0].y)*dy)/(dx*dx+dy*dy||1),0,1));
            pauseAffectDemo();syncModels(current());return;
        }
    }
    const n=find(point);
    if(n)select(n);
    else{const relation=findRelation(point);if(relation)selectRelation(relation);}
}

// === Canvas pointer lifecycle ===
C.addEventListener('pointerdown',e=>{
    if(e.button!==0)return;
    settledCanvasTap=null;
    if(settlingCanvasPress){settlingCanvasPress=null;return;}
    if(triangleKeyBusy()){
        if(!drag&&!stageTouches.size&&canvasSettlementMotion()&&e.isPrimary!==false&&!e.shiftKey){
            settlingCanvasPress={id:e.pointerId,x:e.clientX,y:e.clientY,slop:tapSlop(e),scene:canvasTapScene(),expires:performance.now()+STAGE_TAP_EXPIRY};
            C.setPointerCapture(e.pointerId);
        }
        return;
    }
    if(e.pointerType==='touch'){
        if(stageTouches.size>=2)return;
        stageTouches.set(e.pointerId,pointer(e));C.setPointerCapture(e.pointerId);
        if(stageTouches.size===2){stagePinch=pinchSnapshot(stageTouches);if(drag)drag.moved=true;hover=null;hoverRelation=null;return;}
    }
    if(drag)return;
    drag={pointerId:e.pointerId,x:e.clientX,y:e.clientY,sx:e.clientX,sy:e.clientY,moved:false,pan:e.shiftKey||(e.pointerType==='touch'&&zoom>1.05),valenceB:dimensionalSpaces.has(current())&&!selected&&!e.shiftKey&&valenceBContains(pointer(e))};
    C.setPointerCapture(e.pointerId);
});
C.addEventListener('pointermove',e=>{
    if(settlingCanvasPress?.id===e.pointerId){
        const q=settlingCanvasPress;
        if(Math.hypot(e.clientX-q.x,e.clientY-q.y)>q.slop)settlingCanvasPress=null;
        return;
    }
    if(stageTouches.has(e.pointerId)){
        stageTouches.set(e.pointerId,pointer(e));
        if(stagePinch&&stageTouches.size===2){const now=pinchSnapshot(stageTouches);setStageZoom(zoom*now.distance/stagePinch.distance,stagePinch.centre,now.centre);stagePinch=now;return;}
    }
    if(drag){
        if(e.pointerId!==drag.pointerId)return;
        if(Math.hypot(e.clientX-drag.sx,e.clientY-drag.sy)>tapSlop(e))drag.moved=true;
        if(drag.moved){const dx=e.clientX-drag.x,dy=e.clientY-drag.y;if(drag.valenceB){selectValenceBRatings(pointer(e));}else if(drag.pan){panX+=dx;panY+=dy;}else{yaw+=dx*.008;pitch=clamp(pitch+dy*.004,.15,Math.PI/2);}hoverRelation=null;}
        drag.x=e.clientX;drag.y=e.clientY;
    }else if(e.pointerType!=='touch'){
        const point=pointer(e);
        const node=find(point),relation=node?null:findRelation(point);
        // A deliberate pointer move onto a target transfers transient focus.
        // Empty space does not cancel keyboard traversal or its timeout.
        if((node||relation)&&(triangleKeySelection||triangleKeyRestore))triangleKeyClear(true,false);
        hover=node;hoverRelation=relation;
        C.style.cursor=(hover||hoverRelation)?'pointer':'grab';
    }
});
C.addEventListener('pointerup',e=>finishCanvasPointer(e,true));
C.addEventListener('pointercancel',e=>finishCanvasPointer(e,false));
C.addEventListener('lostpointercapture',e=>finishCanvasPointer(e,false));
C.addEventListener('pointerleave',()=>{hover=null;hoverRelation=null;});
C.addEventListener('wheel',e=>{e.preventDefault();if(!triangleKeyBusy())setStageZoom(zoom*Math.exp(-e.deltaY*.001),pointer(e));},{passive:false});
// === Settings controls ===
function showSettings(open) { $('settingsPanel').hidden = !open; $('settings').setAttribute('aria-expanded', String(open)); }
function updateSettings() {
    $('childRotation').value=childRotation;$('childRotationValue').textContent=childRotation+'°/s';
    $('rotationSpeed').value=rotationSpeed;$('rotationValue').textContent=rotationSpeed===0?'Still':`${rotationSpeed}°/s`;
    $('tumbleSpeed').value=tumbleSpeed;$('tumbleValue').textContent=tumbleSpeed===0?'Still':`${(.25+tumbleSpeed*.10).toFixed(2)} rad/s`;
    $('childSize').value=childSize;$('childSizeValue').textContent=childSize+'%';
    $('childInset').value=childInset;$('childInsetValue').textContent=childInset+'%';
    $('childGlow').value=childGlow;$('childGlowValue').textContent=childGlow+'%';
    $('childSurface').value=childSurface;$('childSurfaceValue').textContent=childSurface+'%';
    $('entryDuration').value=entryDuration;$('durationValue').textContent=(entryDuration/1000).toFixed(1)+' s';
}
$('settings').onclick = () => showSettings($('settingsPanel').hidden);
$('closeSettings').onclick = () => { showSettings(false); $('settings').focus(); };
$('presentationDisplay').onclick = () => {
    const enabled = document.body.dataset.presentationDisplay !== 'true';
    document.body.dataset.presentationDisplay = String(enabled);
    $('presentationDisplay').setAttribute('aria-pressed', String(enabled));
    $('presentationDisplay').textContent = enabled ? 'Restore normal stage' : 'Clean display for OBS';
};
$('rotationSpeed').oninput=e=>{rotationSpeed=Number(e.target.value);updateSettings();saveSettings();};
$('tumbleSpeed').oninput=e=>{tumbleSpeed=Number(e.target.value);updateSettings();saveSettings();};
$('entryDuration').oninput=e=>{entryDuration=Number(e.target.value);updateSettings();saveSettings();};
$('childSize').oninput=e=>{childSize=Number(e.target.value);updateSettings();saveSettings();};
$('childInset').oninput=e=>{childInset=Number(e.target.value);updateSettings();saveSettings();};
$('childGlow').oninput=e=>{childGlow=Number(e.target.value);updateSettings();saveSettings();};
$('childSurface').oninput=e=>{childSurface=Number(e.target.value);updateSettings();saveSettings();};
$('feelingsMode').onclick=()=>{if(triangleKeyBusy()){afterMotion(()=>$('feelingsMode').click());return;}if(current()!=='Feelings'||selected||selectedRelation)return;const from=feelingsMode;feelingsMode=from==='pad'?'triangle':'pad';beginViewModeMotion('feelings',from,feelingsMode);update();};
$('geometry').onclick = () => {
    if(triangleKeyBusy()){afterMotion(()=>$('geometry').click());return;}
    const from=geometryMode;geometryMode = geometryMode === 'portal' ? 'perpendicular' : 'portal';
    beginViewModeMotion('geometry',from,geometryMode);
    saveSettings();
    update();
};
$('childRotation').oninput = e => { childRotation = Number(e.target.value); updateSettings(); saveSettings(); };
$('resetSettings').onclick=()=>{
    rotationSpeed=DEFAULT_SPEED;tumbleSpeed=DEFAULT_TUMBLE;entryDuration=DEFAULT_DURATION;paletteMode='anchored';geometryMode='perpendicular';
    childRotation=DEFAULT_CHILD_ROTATION;childSize=APPROVED_CHILD_GEOMETRY.size;childInset=APPROVED_CHILD_GEOMETRY.inset;childGlow=0;childSurface=0;
    resetMotionPhases(true);updateSettings();saveSettings();update();
};
document.addEventListener('pointerdown', e => {
    if (!$('settingsPanel').hidden && !$('settingsPanel').contains(e.target) && !$('settings').contains(e.target))
        showSettings(false);
});
updateSettings();
// === Shared toolbar navigation ===
// The shared toolbar is bound once. Each representation retains its camera.
function stageHome(){
    if(mapMode){if(mapScope!=='all'&&!mapFocusBegin&&!mapHandoffAnimation)focusMap('all',mapDepthForScope('all'),false,true);}
    else requestTriangleHome();
}
function stageZoomBy(factor){
    if(mapMode)scaleMap(factor);
    else if(!triangleKeyBusy())setStageZoom(zoom*factor);
}
$('back').onclick=()=>afterMotion(stageParent);
$('home').onclick=()=>afterMotion(stageHome);
$('fullMap').onclick=()=>afterMotion(triangleKeySwitch);
$('spin').onclick=()=>{spin=!spin;if(spin)affectDemoPaused=false;if(mapMode)syncMapControls();else update();};
$('links').onclick=()=>{links=!links;if(mapMode)syncMapControls();else update();};
$('xray').onclick=()=>{if(!triangleKeyBusy()){xray=!xray;update();}};
$('plus').onclick=()=>stageZoomBy(1.25);
$('minus').onclick=()=>stageZoomBy(1/1.25);
$('reset').onclick=()=>{
    if(mapMode)fitMap();
    else if(!triangleKeyBusy()){yaw=0;pitch=.91;zoom=1;panX=panY=0;resetMotionPhases();}
};
document.addEventListener('keydown', e => {
    if (e.key === 'Escape') {
        if (document.querySelector('dialog[open]'))
            return;
        if (!$('settingsPanel').hidden) {
            showSettings(false);
            $('settings').focus();
        }
    }
});

// === Visual gallery dialog bindings ===
$('visualGalleryFrame').addEventListener('load',()=>{if($('visualGalleryDialog').open)bindReviewMotion($('visualGalleryFrame'));});$('visualGallery').onclick=()=>{const d=$('visualGalleryDialog'),f=$('visualGalleryFrame');d.showModal();f.srcdoc=recolourTriangleLegacy(terminalReviewHTML);};$('closeVisualGallery').onclick=()=>$('visualGalleryDialog').close();$('visualGalleryDialog').addEventListener('close',()=>{$('visualGalleryFrame').removeAttribute('srcdoc');$('visualGallery').focus();});

// === Keyboard focus state and restoration ===
/* Keyboard input uses the existing model identity and navigation functions, never a copied graph. */
let triangleKeySelection=null,triangleKeyElement=null,triangleKeyRestore=null,triangleKeyClearTimer=null,triangleKeyGeometry=[];
function triangleKeyStatusLabel(){
    const k=current(),focus=selectedRelation||selected||k,detail=activeDetail();
    return 'Viewing '+(detail?detail.name:name(focus));
}
function triangleKeyClear(restoreStatus=true,clearHover=true){
    if(triangleKeyClearTimer!==null){clearTimeout(triangleKeyClearTimer);triangleKeyClearTimer=null;}
    triangleKeyElement?.removeAttribute('data-triangle-key-focus');triangleKeyElement=null;
    for(const el of triangleKeyGeometry)el.removeAttribute('data-triangle-key-geometry');triangleKeyGeometry=[];
    triangleKeySelection=null;triangleKeyRestore=null;
    if(clearHover){hover=null;hoverRelation=null;}
    if(restoreStatus)$('status').textContent=triangleKeyStatusLabel();
}
function triangleKeyBusy(){return !!(transition||leafTransition||oughtNativeMotion||viewModeMotion||deferredTriangleAction||(mapMode&&mapFocusBegin)||mapHandoffAnimation);}
function triangleKeyContext(){return mapMode?'map:'+mapScope:'regular:'+current()+':'+(selected||selectedRelation||'');}
// Restore an identity, not its old screen coordinates. The first settled frame
// supplies its new position. No jump to an unrelated first item on a mode switch.
function triangleKeyQueue(key){
    if(!key)return;
    triangleKeyRestore={key,context:triangleKeyContext()};
}
function triangleKeyRestoreFrame(){
    const restore=triangleKeyRestore;
    if(!restore||triangleKeyBusy())return;
    triangleKeyRestore=null;
    if(restore.context!==triangleKeyContext())return;
    const choice=triangleKeyChoices().find(c=>c.key===restore.key);
    if(choice)triangleKeyMark(choice);
}
function triangleKeyBack(){
    const oldMode=mapMode,oldScope=mapScope,oldCurrent=current(),oldSelected=selected,oldRelation=selectedRelation;
    const previous=triangleKeySelection;
    if(!oldMode&&oldCurrent==='root'&&!oldSelected&&!oldRelation)return;
    triangleKeyClear();stageParent();
    const key=oldMode?(oldScope==='all'?previous:'node:'+oldScope):
        oldRelation?'relation:'+oldRelation:'node:'+(oldSelected||oldCurrent);
    triangleKeyQueue(key);
}
function triangleKeySwitch(){
    const key=triangleKeySelection||(selectedRelation?'relation:'+selectedRelation:selected?'node:'+selected:null);
    const wasMap=mapMode;triangleKeyClear(false);toggleMapMode();
    if(wasMap!==mapMode)triangleKeyQueue(key);
}
// === Authored traversal and eligible choices ===
// Traverse the authored perimeter from its closing edge, then alternate each
// vertex with the authored edge to the next vertex. Missing edges stay missing;
// any remaining authored edges follow after the perimeter.
function triangleGraphFocusOrder(space){
    const record=data[space],nodes=record?.nodes||[],relationships=record?.relationships||[];
    const ordered=[],used=new Set();
    // Preserve authored order while avoiding repeated full-list searches for each edge.
    const byEndpoint=new Map();
    for(const relation of relationships){
        for(const [a,b] of [[relation.a,relation.b],[relation.b,relation.a]]){
            const key=JSON.stringify([a,b]);
            if(!byEndpoint.has(key))byEndpoint.set(key,[]);
            byEndpoint.get(key).push(relation);
        }
    }
    const appendRelation=(a,b)=>{
        const rel=byEndpoint.get(JSON.stringify([a,b]))?.find(r=>!used.has(r));
        if(!rel)return;
        used.add(rel);ordered.push({kind:'relation',key:rel.label});
    };
    if(nodes.length){
        if(nodes.length>1)appendRelation(nodes[nodes.length-1],nodes[0]);
        nodes.forEach((node,index)=>{
            ordered.push({kind:'node',key:node});
            if(index<nodes.length-1)appendRelation(node,nodes[index+1]);
        });
    }
    for(const rel of relationships)if(!used.has(rel)){used.add(rel);ordered.push({kind:'relation',key:rel.label});}
    return ordered;
}
function triangleKeyEdgeAvailable(e){return e.keyboardVisible??(links&&e.visible!==false);}
function triangleRelationFocusLabel(space,key){return space==='Thoughts'?(thoughtsVisual.relationLabels[key]||key):key;}
function triangleKeyChoices(){
    if(mapMode){
        const choices=new Map();
        for(const el of mapSvg.querySelectorAll('[data-map-node][tabindex="0"],[data-map-relation-label][tabindex="0"]')){
            if(!mapTargetCanActivate(el)||!obsVisible(el,mapSvg))continue;
            const rel=el.dataset.mapRelationLabel,node=el.dataset.mapNode;
            const portal=el.dataset.mapPortal;
            const key=(portal&&data[portal]?'portal:':rel?'relation:':'node:')+(portal||rel||node);
            // A node can have both a polygon and a text target. Highlight the
            // readable label, not an invisible branch outline.
            if(choices.has(key)&&!portal&&(choices.get(key).el.dataset.mapPortal||el.localName!=='text'))continue;
            choices.set(key,{key,label:portal?'Open '+portal+' in Regular triangle':rel||node,el,depth:mapTargetHasDepth(node,rel,portal),run:()=>portal?jumpFromMap(portal):rel?selectMapRelation(rel):selectMapNode(node)});
        }
        // Full Triangle uses the same authored perimeter order as Regular Triangle.
        // Screen rotation never reshuffles the cycle; nested branches follow their parent.
        const order=new Map();let rank=0;
        function addOrder(key){if(!order.has(key))order.set(key,rank++);}
        function visit(k){
            for(const item of triangleGraphFocusOrder(k)){
                if(item.kind==='node'){
                    addOrder('node:'+item.key);
                    if(mapScope===k&&mapScope!=='all'&&data[item.key])addOrder('portal:'+item.key);
                }else addOrder('relation:'+item.key);
            }
            if(k==='root')for(const rel of cross)addOrder('relation:'+rel.label);
            for(const child of data[k]?.nodes||[])if(data[child])visit(child);
        }
        visit(mapScope==='all'?'root':mapScope);
        return [...choices.values()].sort((a,b)=>(order.get(a.key)??Infinity)-(order.get(b.key)??Infinity));
    }
    const choices=[],seen=new Set();
    function add(key,label,run,el=null,kind='node'){
        const id=kind+':'+key;if(seen.has(id))return;seen.add(id);choices.push({key:id,label,run,el,kind,target:key,depth:kind==='relation'?triangleRelationHasDepth(current(),key):triangleNodeHasDepth(key)});
    }
    const detail=activeDetail(),anchor=activeAnchorVisual();
    // The four Ought presentation groups are native stage identities, not graph leaves.
    if(current()==='Ought'&&(!detail||isNativeOughtDetail(detail))){
        if(detail)return choices;
        if(isNativeOughtGroup(selected)){
            for(const key of oughtGroupIds(selected))add(key,detailRecord(key)?.name||key,()=>select(key));
        }else if(!selected&&!selectedRelation){
            for(const group of oughtGroups)add(group,oughtGroupName(group),()=>select(group));
        }
        return choices;
    }
    if(detail||anchor){
        const owner=detail?.key||anchor.key;
        for(const child of detailRegistry.children.get(owner)||[]){
            const el=[...$('dimensionPanel').querySelectorAll('[data-triangle-hotspot]')].find(n=>n.dataset.triangleHotspot===child.key);
            add(child.key,child.name||child.key,()=>select(child.key),el||null);
        }
        if(anchor)for(const key of data[owner]?.nodes||[])add(key,key,()=>select(key));
        return choices;
    }
    if(selected&&!data[selected])return [];
    const visibleEdges=new Set(edgeHit.filter(triangleKeyEdgeAvailable).map(e=>e.label));
    const visibleNodes=new Set(hit.map(p=>p.n));
    for(const item of triangleGraphFocusOrder(current())){
        if(item.kind==='node'&&visibleNodes.has(item.key))add(item.key,item.key,()=>select(item.key));
        else if(item.kind==='relation'&&visibleEdges.has(item.key))add(item.key,triangleRelationFocusLabel(current(),item.key),()=>selectRelation(item.key),null,'relation');
    }
    // Loose terminal/detail objects remain reachable after the authored graph perimeter.
    for(const item of detailVertexHits)add(item.key,detailRecord(item.key)?.name||item.key,()=>select(item.key));
    return choices;
}
// === Map focus projection ===
function triangleKeyMapGeometry(choice){
    const [kind,...parts]=choice.key.split(':'),key=parts.join(':');
    const attrs=kind==='relation'?['data-relation-line','data-relation-glyph']:
        ['data-map-space','data-map-branch-outline','data-edge-owner','data-map-terminal-glyph','data-map-vertex-dot'];
    for(const el of mapSvg.querySelectorAll(attrs.map(a=>'['+a+']').join(','))){
        if(attrs.some(a=>el.getAttribute(a)===key)){
            el.setAttribute('data-triangle-key-geometry','true');triangleKeyGeometry.push(el);
        }
    }
}
// Label orientation changes do not change the underlying relationship identity
// or restart the ten-second cue. Transfer to the surviving actual edge.
function triangleKeySyncMapFocus(){
    if(!mapMode||!triangleKeySelection||!triangleKeyElement)return;
    if(mapTargetCanActivate(triangleKeyElement)&&obsVisible(triangleKeyElement,mapSvg)&&triangleKeyElement.localName==='text')return;
    const choice=triangleKeyChoices().find(c=>c.key===triangleKeySelection);
    if(!choice){triangleKeyClear();return;}
    if(choice.el===triangleKeyElement)return;
    triangleKeyElement.removeAttribute('data-triangle-key-focus');
    triangleKeyElement=choice.el;triangleKeyElement?.setAttribute('data-triangle-key-focus','true');
}
function triangleKeyMark(choice){
    triangleKeyClear(false);triangleKeySelection=choice.key;triangleKeyElement=choice.el||null;
    triangleKeyElement?.setAttribute('data-triangle-key-focus','true');
    if(mapMode)triangleKeyMapGeometry(choice);
    $('status').textContent='Keyboard selection: '+choice.label;
    const key=choice.key;
    triangleKeyClearTimer=setTimeout(()=>{if(triangleKeySelection===key)triangleKeyClear(true,false);},10000);
}
// === Focus drawing primitives ===
function triangleKeyFocusStroke(colour,trace){
    const alpha=ctx.globalAlpha;
    ctx.save();ctx.strokeStyle=colour;ctx.lineJoin='round';ctx.lineCap='round';ctx.shadowColor=colour;
    ctx.globalAlpha=alpha*.38;ctx.shadowBlur=18;ctx.lineWidth=8;trace();ctx.stroke();
    ctx.globalAlpha=alpha;ctx.shadowBlur=8;ctx.lineWidth=3.2;trace();ctx.stroke();
    ctx.restore();
}
function triangleKeyFocusPolyline(points,colour,closed=false){
    if(!Array.isArray(points)||points.length<2)return;
    triangleKeyFocusStroke(colour,()=>{
        ctx.beginPath();
        points.forEach((point,index)=>index?ctx.lineTo(point.x,point.y):ctx.moveTo(point.x,point.y));
        if(closed)ctx.closePath();
    });
}
function triangleKeyFocusLine(a,b,colour){triangleKeyFocusPolyline([a,b],colour);}
function triangleKeyFocusPoint(point,colour){
    const alpha=ctx.globalAlpha;
    ctx.save();ctx.fillStyle=colour;ctx.shadowColor=colour;
    ctx.globalAlpha=alpha*.42;ctx.shadowBlur=18;ctx.beginPath();ctx.arc(point.x,point.y,5,0,2*Math.PI);ctx.fill();
    ctx.globalAlpha=alpha;ctx.shadowBlur=8;ctx.beginPath();ctx.arc(point.x,point.y,2.3,0,2*Math.PI);ctx.fill();
    ctx.restore();
}
// === Canvas focus rendering ===
// Focus follows the current frame's actual preview geometry. It expires after
// ten seconds; the separate 1.6-second parent-return accent remains unchanged.
function drawTriangleKeyFocus(){
    if(mapMode||triangleKeyBusy()||!triangleKeySelection)return;
    const key=triangleKeySelection.slice(triangleKeySelection.indexOf(':')+1);
    const relation=triangleKeySelection.startsWith('relation:');
    const q=relation?edgeHit.find(e=>e.label===key&&triangleKeyEdgeAvailable(e)):
        hit.find(p=>p.n===key)||detailVertexHits.find(p=>p.key===key);
    if(!q)return;
    const c=relation?'#a9d9ff':q.color||displayConceptColour(key)||'#a9d9ff';
    ctx.save();ctx.globalAlpha *= relation ? .82 : .95;
    if(relation&&q.p1&&q.p2)triangleKeyFocusLine(q.p1,q.p2,c);
    else drawTriangleObjectFocus(q,key,c);
    ctx.restore();
}
// Both keyboard selection and parent return consume the actual painted geometry.
// Hit bounds remain useful for clicks, but are never used as a painted outline.
function drawTriangleObjectFocus(q,key,c){
    if(q.focusAxes?.length){
        for(const axis of q.focusAxes)triangleKeyFocusLine(axis.ends[0],axis.ends[1],axis.color||c);
        if(q.focusCentre)triangleKeyFocusPoint(q.focusCentre,c);
    }else if(q.focusPaths?.length){
        for(const path of q.focusPaths)triangleKeyFocusPolyline(path.points,path.color||c,path.closed!==false);
        if(q.focusCentre)triangleKeyFocusPoint(q.focusCentre,c);
    }else if(q.axisEnds){
        triangleKeyFocusLine(q.axisEnds[0],q.axisEnds[1],c);
        if(q.axisCentre)triangleKeyFocusPoint(q.axisCentre,c);
    }else if(q.terminalHit){
        const at=q.terminalHit;
        ctx.save();ctx.shadowColor=c;ctx.shadowBlur=14;
        terminalGlyph(key,at,at.r,0);ctx.restore();
    }else if(q.focusText){
        ctx.save();ctx.shadowColor=c;ctx.shadowBlur=12;
        text(q.focusText,q.x,q.y,q.label?.fs||13,c,650);ctx.restore();
    }else if(q.portalPoints?.length>=3){
        triangleKeyFocusPolyline(q.portalPoints,c,true);
    }else if(Number.isFinite(q.x)&&Number.isFinite(q.y)){
        triangleKeyFocusPoint(q,c);
    }
}
// === Keyboard command dispatch ===
function triangleKeyHome(){stageHome();}
function triangleKeyboard(event){
    const physicalKey=event.key;
    // W/S share arrow entry and Back; A/D traverse only depth-capable choices.
    // Resolve these before the general modified-key guard so all navigation
    // still flows through runStageKey and the same focus/selection logic.
    // Ctrl+Alt can change event.key into a printable symbol on international
    // keyboard layouts. Prefer the physical key code for the OBS shortcut set.
    const shortcutLetter=/^Key[WASD]$/.test(event.code||'')
        ? event.code.slice(3).toLowerCase() : physicalKey.toLowerCase();
    const shortcut=event.ctrlKey&&event.altKey&&!event.metaKey&&!event.shiftKey
        ? ({w:'ArrowUp',a:'ArrowLeft',s:'ArrowDown',d:'ArrowRight'}[shortcutLetter]||null)
        : null;
    const key=shortcut||physicalKey;
    const depthOnly=shortcut==='ArrowLeft'||shortcut==='ArrowRight';
    if(event.defaultPrevented||
       ((event.altKey||event.ctrlKey||event.metaKey||event.shiftKey)&&!shortcut)||
       document.body.classList.contains('study-mode')||document.querySelector('dialog[open]')||
       !$('settingsPanel').hidden||event.target?.closest?.('input,select,textarea,[contenteditable]:not([contenteditable="false"]),[role="tablist"],[role="slider"],[role="listbox"],[role="combobox"],[role="menu"],#companion'))return;
    if(!['ArrowLeft','ArrowRight','ArrowUp','ArrowDown',' ','Spacebar','h','H'].includes(key))return;
    const space=key===' '||key==='Spacebar';
    // Native buttons and form controls retain Space activation. SVG map targets
    // use Enter for activation, leaving Space to the shared view switch.
    if(space&&event.target?.closest?.('button,a[href],summary,[role="button"]:not([data-map-node]):not([data-map-relation-label])'))return;
    event.preventDefault();
    if(event.repeat&&(space||key.toLowerCase()==='h'))return;
    if(triangleKeyBusy()){
        // Preserve the latest intentional direction even when the keyboard is
        // held through an animation. A queued command is replaced, not stacked.
        afterMotion(()=>runStageKey(key,space,depthOnly),{preserveRoute:event.repeat});
        return;
    }
    runStageKey(key,space,depthOnly);
}
function runStageKey(key,space,depthOnly=false){
    if(document.body.classList.contains('study-mode')||document.querySelector('dialog[open]'))return;
    if(space){triangleKeySwitch();return;}
    if(key.toLowerCase()==='h'){triangleKeyClear();triangleKeyHome();return;}
    if(key==='ArrowDown'){triangleKeyBack();return;}
    const choices=triangleKeyChoices();if(!choices.length){if(!depthOnly)triangleKeyClear();return;}
    const selectedKey=mapMode?null:selectedRelation?'relation:'+selectedRelation:selected?'node:'+selected:null;
    const focusedIndex=choices.findIndex(c=>c.key===triangleKeySelection);
    const currentIndex=focusedIndex>=0?focusedIndex:choices.findIndex(c=>c.key===selectedKey);
    if(key==='ArrowUp'){
        const choice=choices[currentIndex>=0?currentIndex:0];
        triangleKeyClear();
        // A relationship already selected by pointer is already entered. Keep it
        // selected instead of toggling it off when Up is pressed without a new focus.
        if(choice.kind==='relation'&&choice.target===selectedRelation)return;
        choice.run();return;
    }
    const step=key==='ArrowRight'?1:-1;
    const nextIndex=currentIndex<0?(step>0?0:choices.length-1):(currentIndex+step+choices.length)%choices.length;
    // Keep the complete perimeter as the positional reference, even when the
    // current focus is an ordinary relationship selected with the arrow keys.
    for(let offset=0;offset<choices.length;offset++){
        const choice=choices[(nextIndex+offset*step+choices.length)%choices.length];
        if(!depthOnly||choice.depth){triangleKeyMark(choice);return;}
    }
    // No eligible depth target: preserve the current focus and its lifetime.
}
document.addEventListener('keydown',triangleKeyboard);
$('stage').addEventListener('pointerdown',triangleKeyClear);

// === Context-sensitive keyboard zoom ===
/* Ctrl zoom follows the selected surface, not the entire browser page.
   Reuse the existing buttons so Regular and Full keep their camera math. */
(function bindSurfaceKeyboardZoom(){
    const stage=$('stage'),panel=$('companion');
    let surface=null;
    function choose(target){
        surface=stage.contains(target)?'stage':panel.contains(target)?'companion':null;
    }
    // Capture before an interactive child handles a click or rebuilds itself.
    document.addEventListener('pointerdown',e=>choose(e.target),true);
    document.addEventListener('focusin',e=>choose(e.target),true);
    window.addEventListener('study-guide-modechange',()=>{surface=null;});
    document.addEventListener('keydown',e=>{
        if(e.defaultPrevented||!e.ctrlKey||e.altKey||e.metaKey||
           document.body.classList.contains('study-mode')||document.querySelector('dialog[open]')||
           !$('settingsPanel').hidden||!surface)return;
        const key=e.key;
        const action=key==='+'||key==='='||key==='Add'?'in':key==='-'||key==='Subtract'?'out':key==='0'?'reset':null;
        if(!action)return;
        if(surface==='companion'&&(panel.hidden||panel.closest('.workspace')?.classList.contains('companion-closed')||!panel.getClientRects().length))return;
        const ids=surface==='stage'?{in:'plus',out:'minus',reset:'reset'}:
            {in:'companionZoomIn',out:'companionZoomOut',reset:'companionZoomReset'};
        const control=$(ids[action]);if(!control)return;
        e.preventDefault();
        // Do not fall through to browser zoom at limits or during travel.
        if(surface==='stage'&&triangleKeyBusy())return;
        if(!control.disabled)control.click();
    },true);
})();

// === Map bridge contract ===
// Narrow ownership boundary between keyboard/navigation state and the Full Triangle camera.
// Camera code consumes snapshots and explicit actions rather than reaching into input internals.
const triangleInputMapBridge=Object.freeze({
 snapshot(){return {current:current(),path:[...path],selected,selectedRelation};},
 setPath(value){path.splice(0,path.length,...value);},
 setSelection(node,relation){setTriangleSelection(node,relation);},
 restoreNavigation(saved){path.splice(0,path.length,...saved.path);setTriangleSelection(saved.selected,saved.selectedRelation);},
 resetSelectionContext(){resetTriangleSelectionContext();},
 clearPendingSelection(){pendingSelection=null;pendingRelationSelection=null;},
 clearFocus(){triangleKeyClear();},
 syncFocus(){triangleKeySyncMapFocus();},
 restoreFocus(){triangleKeyRestoreFrame();}
});

