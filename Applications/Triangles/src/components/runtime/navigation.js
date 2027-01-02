/*
 * Triangle selection and containment navigation.
 *
 * Entry-point map:
 * - Eligibility helpers decide whether graph nodes, details and relations
 *   admit a depth transition.
 * - Selection handlers maintain the current path, relation and return context.
 * - Motion initializers set transition records; animation.js paints the frames.
 * - semanticDiveCamera(), semanticDiveSource() and semanticZoom() own the
 *   semantic containment transition and its camera choreography.
 *
 * Runtime dependencies: state.js owns shared selection/camera records;
 * geometry.js and object-hit.js render and hit-test the selected identity;
 * input.js and map.js initiate navigation through this shared route.
 *
 * Do not move camera restoration into the frame renderer or introduce a
 * separate map selection history. Script assembly uses manifest order and
 * shared lexical bindings, rather than independent ES module imports.
 */
/* ===== runtime/navigation.js ===== */
// === Selection eligibility and motion initialization ===
function graphLeaf(k, space = current()) {
    return !!k && !data[k] && parent[k] === space && !detailRecord(k) &&
        !(space === 'Ought' && isNativeOughtGroup(k));
}
// Depth navigation uses the same semantic eligibility as selection, not visual shape.
function triangleNodeHasDepth(k,space=current()){
    if(!k||k===space||k===selected)return false;
    if(space==='Ought'&&isNativeOughtGroup(k))return true;
    if(detailRecord(k))return detailInSpace(k,space);
    return !!data[k]||graphLeaf(k,space);
}
function triangleRelationHasDepth(space,label){return space==='Thoughts'&&label==='Discrepancy';}
function rememberReturn(parentKey,child){returnFocus={parentKey,child,start:null};}
function beginViewModeMotion(kind, from, to) {
    viewModeMotion = reduced ? null : {kind, from, to, start: performance.now(), duration: 600};
    hit = [];
    edgeHit = [];
}
function beginLeafDive(k,direction){
 leafTransition=reduced?null:{key:k,direction,start:performance.now(),duration:entryDuration};
}
// === Selection context and containment transitions ===
// Camera restoration belongs to navigation, not the frame renderer.
// Preserve saved pan defaults when moving between containment levels.
function restoreTriangleCamera(target){
    yaw = target.yaw;
    pitch = target.pitch;
    zoom = target.zoom;
    panX=target.panX||0;panY=target.panY||0;
    xray = target.xray;
}

// Selection and Companion context change together when entering a new graph space.
// Pending destinations, camera pose and return cues have distinct lifetimes.
function setTriangleSelection(node,relation){selected=node;selectedRelation=relation;}
function resetTriangleSelectionContext(){
    setTriangleSelection(null,null);
    activeCompanionView='Learn';guidedStep=-1;
    hover=null;hoverRelation=null;
}
function stepTo(k) {
    leafTransition=null;
    const old = current(), oldCamera = view(), np = pathTo(k), enter = parent[k] === old;
    if(enter)returnFocus=null;else if(parent[old]===k)rememberReturn(k,old);
    memories[old] = oldCamera;
    const target = cameraFor(k);
    path = np;
    resetTriangleSelectionContext();
    hit = [];
    edgeHit = [];
    restoreTriangleCamera(target);
    if (!reduced) {
        // Orient the two endpoints by containment, not by travel direction.
        const outer = enter ? old : k;
        const inner = enter ? k : old;
        const outerCamera = enter ? oldCamera : target;
        const innerCamera = enter ? target : oldCamera;
        transition = {
            outer, inner, outerCamera, innerCamera,
            semantic: semanticSpace(inner) && !(inner === 'Feelings' && feelingsMode === 'triangle'),
            direction: enter ? 'in' : 'out',
            start: performance.now(),
            duration: entryDuration
        };
    }
    update();
}
// Both motion paths finish through the same navigation-state owner.
function completeNavigation() {
    transition = null;
    hit = [];
    edgeHit = [];
    while (pending.length) {
        stepTo(pending.shift());
        if (transition) return;
        hit = [];
        edgeHit = [];
    }
    // Map handoffs must not bypass native group selection, the common graph-leaf
    // dive, Companion tab handling or relation-specific entry behaviour.
    const leaf=pendingSelection,relation=pendingRelationSelection;
    pendingSelection=null;pendingRelationSelection=null;
    if(relation){selectedRelation=null;selectRelation(relation);return;}
    if(leaf){select(leaf);return;}
    update();
}
// === Containment route calculation ===
function navigationRoute(fromPath, targetPath) {
    // Root-to-node paths share a prefix ending at their lowest common ancestor.
    // Work from independent paths: navigation must never mutate caller history.
    const commonPrefixLimit = Math.min(fromPath.length, targetPath.length);
    let sharedLength = 0;
    while (sharedLength < commonPrefixLimit && fromPath[sharedLength] === targetPath[sharedLength])
        sharedLength++;
    const ancestorIndex = sharedLength - 1;
    // Exclude the current node, include the ancestor on ascent;
    // exclude the already visited ancestor on descent.
    const upwardSteps = fromPath.slice(ancestorIndex, -1).reverse();
    const downwardSteps = targetPath.slice(sharedLength);
    return [...upwardSteps, ...downwardSteps];
}
// === Deferred command queue ===
// Retain one deliberate command. Resolve its target after motion settles.
let waitingCommand=null;
let waitingCommandFrameScheduled=false;
function scheduleWaitingCommandFlush(){
    if(waitingCommandFrameScheduled)return;
    waitingCommandFrameScheduled=true;
    requestAnimationFrame(flushCommand);
}
function clearPendingTriangleRoute(){
    pending=[];pendingSelection=null;pendingRelationSelection=null;
}
function afterMotion(run,{preserveRoute=false}={}){
    // Finish the currently drawn edge, not obsolete edges or destination
    // selection from an earlier command. The newest deliberate command wins.
    // Key-repeat updates may replace the waiting command without destroying
    // a multi-step containment route on every browser repeat event.
    if(transition&&!preserveRoute)clearPendingTriangleRoute();
    if(!preserveRoute)deferredTriangleAction=null;
    if(!triangleKeyBusy()){waitingCommand=null;run();return;}
    waitingCommand=run;
    scheduleWaitingCommandFlush();
}
function flushCommand(){
    waitingCommandFrameScheduled=false;
    if(!waitingCommand)return;
    if(triangleKeyBusy()){scheduleWaitingCommandFlush();return;}
    const run=waitingCommand;
    waitingCommand=null;
    run();
}

// === Lateral jump history ===
// Keep lateral jumps separate from ordinary parent/child travel.
const jumpReturns=[];
function trackJump(to){
    const from=current();
    if(from===to)return;
    if(to==='root'){jumpReturns.length=0;return;}
    if(pathTo(to).includes(from))return;
    if(path.includes(to)){
        while(jumpReturns.length&&!pathTo(to).includes(jumpReturns.at(-1).to))jumpReturns.pop();
        return;
    }
    jumpReturns.push({from,to});
    if(jumpReturns.length>100)jumpReturns.shift();
}
function takeJumpReturn(){
    return jumpReturns.at(-1)?.to===current()?jumpReturns.pop().from:null;
}
// === Graph navigation entry point ===
function navigate(k,record=true) {
    if(transition||leafTransition?.key||oughtNativeMotion||viewModeMotion){
        afterMotion(()=>navigate(k,record));return;
    }

    if (!data[k] || k === current())
        return;
    if(!mapMode&&(selected||selectedRelation)){requestTriangleAction('navigate',k);return;}
    if(typeof setMapMode==='function')setMapMode(false);
    if(record)trackJump(k);
    pending = navigationRoute(path, pathTo(k));
    if (pending.length) {
        stepTo(pending.shift());
        if (!transition) completeNavigation();
    }
}
// === Discrepancy transition ===
function beginDiscrepancyDive(direction){
    const tile=edgeHit.find(e=>e.label==='Discrepancy'&&Number.isFinite(e.tw)&&Number.isFinite(e.hh));
    if(direction==='in')discrepancyAnchor=tile?{at:{x:tile.x,y:tile.y},initialScale:clamp(tile.tw/(2*thoughtsProductRadius()*view().zoom),.04,1)}:{at:origin(view()),initialScale:.04};
    const anchor=discrepancyAnchor||{at:origin(view()),initialScale:.04};
    leafTransition=reduced?null:{...anchor,key:'Discrepancy',direction,start:performance.now(),duration:entryDuration};
}
// === Deferred destination and reverse navigation ===
let discrepancyAnchor=null,deferredTriangleAction=null;
// One deferred destination, unwinding the current geometry through Back first.
function triangleActionNeedsBack(kind,key){
    if(kind==='navigate')return !!(selected||selectedRelation);
    if(selectedRelation==='Discrepancy'&&current()==='Thoughts')return kind!=='relation'||key!=='Discrepancy';
    if(graphLeaf(selected))return kind!=='select'||key!==selected;
    if(current()==='Ought'&&selected){
        if(kind!=='select')return true;
        if(key===selected)return false;
        if(isNativeOughtGroup(selected)&&oughtGroupForDetail(key)===selected)return false;
        return !!(isNativeOughtGroup(selected)||isNativeOughtDetail(activeDetail()));
    }
    return false;
}
function requestTriangleAction(kind,key){
    if(mapMode)return;
    clearPendingTriangleRoute();waitingCommand=null;
    deferredTriangleAction={kind,key};advanceTriangleHome();
}
function requestTriangleHome(){requestTriangleAction('navigate','root');}
function advanceTriangleHome(){
    if(!deferredTriangleAction||transition||leafTransition||oughtNativeMotion||viewModeMotion||mapMode)return;
    const {kind,key}=deferredTriangleAction;
    if(triangleActionNeedsBack(kind,key)){visualBack();return;}
    deferredTriangleAction=null;
    if(kind==='navigate'){if(current()!==key)navigate(key);}
    else if(kind==='select')select(key);
    else if(kind==='relation')selectRelation(key);
}
// === Back and containment restoration ===
function visualBack(){
    if(transition||leafTransition?.key||oughtNativeMotion||viewModeMotion){afterMotion(visualBack);return;}
    if(typeof mapBridgeOrigin!=='undefined')mapBridgeOrigin=null;
    const detail=activeDetail();
    if(detail){
        rememberReturn(current(),detail.key);
        selected=current()==='Ought'&&isNativeOughtDetail(detail)?oughtGroupForDetail(detail.key):detail.parent===current()?null:detail.parent;selectedRelation=null;leafTransition=null;
        activeCompanionView=selected?'Explore':'Learn';update();return;
    }
    if(graphLeaf(selected)){rememberReturn(current(),selected);beginLeafDive(selected,'out');setTriangleSelection(null,null);activeCompanionView='Learn';update();return;}
    if(current()==='Thoughts'&&selectedRelation==='Discrepancy'){beginDiscrepancyDive('out');selectedRelation=null;activeCompanionView='Learn';update();return;}
    if(selected||selectedRelation){if(selected)rememberReturn(current(),selected);setTriangleSelection(null,null);leafTransition=null;activeCompanionView='Learn';update();return;}
    const previous=takeJumpReturn()||path[path.length-2];if(previous&&previous!==current())navigate(previous,false);
}
// === Object selection ===
function select(k) {
    if(transition||leafTransition?.key||oughtNativeMotion||viewModeMotion){afterMotion(()=>select(k));return;}
    if(k===selected)return;
    if(!mapMode&&triangleActionNeedsBack('select',k)){requestTriangleAction('select',k);return;}
    returnFocus=null;
    if(current()==='Ought'&&isNativeOughtGroup(k)){
        setTriangleSelection(k,null);leafTransition=null;activeCompanionView='Explore';
        update();return;
    }
    if(detailRecord(k)){
        if(!detailInSpace(k,current()))return;
        queueDetailStageEntry(k,activeDetail()?null:detailVertexHits.find(p=>p.key===k)||null);
        setTriangleSelection(k,null);leafTransition=null;activeCompanionView='Explore';
        if(!companionOpen)setCompanion(true);else update();return;
    }
    if (data[k]) {
        selectedRelation = null;
        navigate(k);
    } else {
        if(!graphLeaf(k))return;
        beginLeafDive(k,'in');
        setTriangleSelection(k,null);
        activeCompanionView='Explore';
        update();
    }
}
// === Relationship selection ===
function selectRelation(label) {
    if(transition||leafTransition?.key||oughtNativeMotion||viewModeMotion){afterMotion(()=>selectRelation(label));return;}
    returnFocus=null;
    if (!relationRecordByLabel.has(label)) return;
    if(!mapMode&&triangleActionNeedsBack('relation',label)){requestTriangleAction('relation',label);return;}
    if(current()==='Thoughts'&&selectedRelation==='Discrepancy'&&label==='Discrepancy'){visualBack();return;}
    setTriangleSelection(null,selectedRelation === label ? null : label);
    leafTransition=null;
    if(triangleRelationHasDepth(current(),selectedRelation))beginDiscrepancyDive('in');
    activeCompanionView=selectedRelation?'Explore':'Learn';
    update();
}



// === Semantic containment navigation and camera transition ===
// Pure camera choreography for a semantic dive. The existing easing and
// camera offsets are shared by the parent and child render paths.
function semanticDiveCamera(progress, base, outerBase, anchor) {
    const travel = ease(clamp(progress / .88, 0, 1));
    const outerScale = 1 + 1.35 * travel;
    const diveAt = {
        x: base.x - (anchor.x - outerBase.x) * outerScale,
        y: base.y - (anchor.y - outerBase.y) * outerScale
    };
    const outerAt = {
        x: outerBase.x + (diveAt.x - outerBase.x) * travel,
        y: outerBase.y + (diveAt.y - outerBase.y) * travel
    };
    const outerAlpha = 1 - ease(clamp((progress - .68) / .32, 0, 1));
    return {outerScale, outerAt, outerAlpha};
}

// Resolve the source geometry for a semantic dive before camera interpolation.
// The PAD, Is, and ordinary parent scenes have distinct authored anchors.
function semanticDiveSource(navigation) {
    if (navigation.outer === 'Feelings' && feelingsMode === 'pad') {
        const sourceFrame = semanticProject('Feelings', navigation.outerCamera, origin(navigation.outerCamera), 1);
        const axis = semanticSpec('Feelings').axes.find(item => item.n === navigation.inner);
        const direction = axis?.v || [1, 0, 0];
        return {
            anchor: sourceFrame([0, 0, 0]),
            startFrame: ([x, y, z]) => sourceFrame(direction.map(value => value * x)),
            startNative: sourceFrame
        };
    }
    if (navigation.outer === 'Is') {
        const outerFrame = semanticProject('Is', navigation.outerCamera, origin(navigation.outerCamera), 1);
        const anchor = isGyroAnchor(navigation.inner, outerFrame);
        return {anchor, startFrame: anchor ? semanticPreviewFrame(navigation.inner, anchor) : undefined};
    }
    const source = coords(navigation.outer, navigation.outerCamera)
        .find(point => point.n === navigation.inner);
    return {
        anchor: source ? semanticAnchor(source) : undefined,
        startFrame: source ? semanticPreviewFrame(navigation.inner, source) : undefined
    };
}

function semanticZoom(navigation, time) {
    // Terminal frame uses the same renderer as the following idle frame.
    if (motionTransitionProgress(navigation, time) >= 1) {
        completeNavigation();
        drawCurrent(true);
        return;
    }
    const a = navigation;
    const {raw, p} = motionContainmentProgress(a, time);
    const base = origin(a.innerCamera);
    const outerBase = origin(a.outerCamera);
    const {anchor, startFrame, startNative} = semanticDiveSource(a);
    if (!anchor) {
        completeNavigation();
        return;
    }
    const dest = semanticProject(a.inner, a.innerCamera, base, 1);
 // Move the camera toward the selected object while the same geometry expands from its anchor.
 const {outerScale,outerAt,outerAlpha}=semanticDiveCamera(p,base,outerBase,anchor);
 if(outerAlpha>.001){
  if(semanticSpace(a.outer)&&!(a.outer==='Feelings'&&feelingsMode==='triangle')){
   const outerFrame=semanticProject(a.outer,a.outerCamera,outerAt,outerScale);
   semanticDraw(a.outer, outerFrame, {
    detail: 1,
    alpha: outerAlpha,
    exclude: a.inner,
    excludeAxes: a.outer === 'Feelings' && semanticNames.includes(a.inner) ? semanticNames : null,
    zoomFactor: a.outerCamera.zoom
   });
   if (semanticNames.includes(a.outer)) {
    const scale = outerScale * a.outerCamera.zoom;
    drawAffectModelB(a.outer, outerAlpha, outerAt, scale, outerAlpha);
    drawAffectLenses(a.outer, {at: outerAt, scale, alpha: outerAlpha, labelAlpha: outerAlpha});
   }
  } else {
   drawScene(a.outer, a.outerCamera, {
    alpha: outerAlpha,
    scale: outerScale,
    at: {
     x: outerAt.x - (a.outerCamera.panX || 0) * outerScale,
     y: outerAt.y - (a.outerCamera.panY || 0) * outerScale
    },
    exclude: a.inner,
    labelAlpha: outerAlpha,
    departAlpha: 1 - ease(clamp(p / .22, 0, 1))
   });
  }
 }
 const morph=ease(clamp((p-.04)/.96,0,1));
 const frame=v=>{
  const q=startFrame(v),r=dest(v);
  // The selected geometry travels with the expanding parent camera until its own scale takes over.
  const moved={x:outerAt.x+(q.x-outerBase.x)*outerScale,y:outerAt.y+(q.y-outerBase.y)*outerScale};
  return {x:moved.x+(r.x-moved.x)*morph,y:moved.y+(r.y-moved.y)*morph,z:(q.z||0)*(1-morph)+(r.z||0)*morph,f:1};
 };
 const fromPad=a.outer==='Feelings'&&feelingsMode==='pad';
 if (startNative) {
  frame.affectNative = (name, projectAxis) => affectAttachSpatial(
   projectAxis,
   name,
   vertex => {
    const projected = startNative(vertex);
    return {
     x: outerAt.x + (projected.x - outerBase.x) * outerScale,
     y: outerAt.y + (projected.y - outerBase.y) * outerScale,
     z: projected.z || 0
    };
   },
   1 - morph
  );
 }
 // The parent renderer excludes the selected portal. Its replacement must
 // therefore already be visible at the first frame, including on Back.
 const innerAlpha=1;
 const detail=fromPad?1:ease(clamp((p-.12)/.88,0,1));
 const sourceZoom=a.outerCamera.zoom*outerScale;
 const zoomFactor=sourceZoom+(a.innerCamera.zoom-sourceZoom)*morph;
 if (semanticSpace(a.inner)) {
  semanticDraw(a.inner, frame, {
   detail,
   alpha: innerAlpha,
   zoomFactor,
   drawAxisLines: true,
   axisCaptionAlpha: fromPad ? motionRamp(p, .12, 1) : null,
   axisSourceLabelAlpha: fromPad ? 1 - motionRamp(p, 0, .65) : 0
  });
 }
 if(semanticNames.includes(a.inner)){
  // Assemble the auxiliary model and semantic lenses from the selected
  // parent's portal instead of revealing a stationary, completed scene.
  // One shared transform carries every label, glyph and Model B axis.
  // Use the same interpolated semantic frame as the primary geometry.
  // Independent interpolation of the auxiliary scene made Model B and the
  // related lenses appear to fade in at a different position and speed.
  const sourceCentre=frame([0,0,0]);
  const sourceUnit=frame([1,0,0]);
  const targetCentre=dest([0,0,0]);
  const targetUnit=dest([1,0,0]);
  const sourceRadius=Math.hypot(sourceUnit.x-sourceCentre.x,sourceUnit.y-sourceCentre.y);
  const targetRadius=Math.max(1e-6,Math.hypot(targetUnit.x-targetCentre.x,targetUnit.y-targetCentre.y));
  const at={x:base.x+sourceCentre.x-targetCentre.x,
            y:base.y+sourceCentre.y-targetCentre.y};
  const scale=a.innerCamera.zoom*Math.max(.02,sourceRadius/targetRadius);
  const alpha=ease(clamp(p/.32,0,1));
  const assembly=morph; // Keep auxiliary unfolding on the same clock as endpoint travel.
  drawAffectModelB(a.inner,alpha,at,scale,alpha,assembly,!fromPad);
  if(fromPad){
   // The two unselected PAD axes are the actual source geometry for the
   // auxiliary model axes. Interpolate their endpoints, not their opacity.
   const parentFrame=semanticProject('Feelings',a.outerCamera,outerAt,outerScale);
   const layout=affectStageLayout(base,1),bounds=layout.b;
   const low=valenceBPoint(bounds,0,0),right=valenceBPoint(bounds,1,0),top=valenceBPoint(bounds,0,1);
   const unfold=Math.max(1e-6,clamp(assembly,0,1));
   const targetPoint=point=>({
    x:at.x+scale*(point.x-base.x),
    y:at.y+scale*(layout.axis.y+unfold*(point.y-layout.axis.y)-base.y)
   });
   const axesByName=Object.fromEntries(semanticSpec('Feelings').axes.map(axis=>[axis.n,axis]));
   // Explicit source identities for each destination. Keep the established visual
   // mapping, but make it independent of the source array's incidental order.
   const axisRoutes={
    Valence:{x:'Arousal',y:'Dominance'},
    Arousal:{x:'Valence',y:'Dominance'},
    Dominance:{x:'Valence',y:'Arousal'}
   };
   const destinations={x:[low,right],y:[low,top]};
   const colours=affectModelBAxisColours(a.inner);
   const blend=(source,target)=>({x:source.x+(target.x-source.x)*morph,y:source.y+(target.y-source.y)*morph});
   const sourceCentre=parentFrame([0,0,0]);
   ctx.save();
   ctx.globalAlpha *= 1 - morph;
   const radius = Math.max(...Object.values(axesByName).map(axis => {
    const point = parentFrame(axis.v);
    return Math.hypot(point.x - sourceCentre.x, point.y - sourceCentre.y);
   }));
   affectCentre(sourceCentre, radius, padPhase, zoomFactor);
   ctx.restore();
   Object.entries(axisRoutes[a.inner]).forEach(([destination,sourceName])=>{
    const axis=axesByName[sourceName];
    const sourceLo=parentFrame(axis.v.map(v=>-v)),sourceHi=parentFrame(axis.v);
    const [targetLo,targetHi]=destinations[destination].map(targetPoint);
    const c=colours[destination];
    const lo=blend(sourceLo,targetLo),hi=blend(sourceHi,targetHi);
    const midpoint=blend(sourceCentre,targetLo);
    const project=u=>{
     const a=u<0?lo:midpoint,b=u<0?midpoint:hi,t=u<0?u+1:u;
     return {x:a.x+(b.x-a.x)*t,y:a.y+(b.y-a.y)*t};
    };
    affectAttachSpatial(project,sourceName,parentFrame,1-morph);
    ctx.save();
    ctx.globalAlpha*=1-morph;
    affectAxisPulse(project,sourceName,affectAxisLineState(sourceName),1,zoomFactor);
    ctx.restore();
    ctx.save();ctx.globalAlpha*=morph;line(lo,hi,c,c,1.7,.85);affectAxisBulb(hi,c,2);ctx.restore();
   });
  }
  drawAffectLenses(a.inner,{at,scale,alpha,labelAlpha:alpha});
 }
 if(raw>=1)completeNavigation();
}

