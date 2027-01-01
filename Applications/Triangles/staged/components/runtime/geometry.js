/*
 * geometry.js | Native Canvas geometry and scene renderer
 *
 * OWNERSHIP
 * - Canonical renderer for standalone Triangles and the shared Gallery.
 * - Concatenated in staged/manifest.json order; relies on state.js, animation.js,
 *   semantic-geometry.js and pad.js runtime bindings. No independent Gallery painter.
 * - Terminal pedagogy: Applications/Triangles/Documentation/Terminal Object Audit.md.
 * - Build, tests and publication: Applications/Triangles/README.md.
 *
 * TERMINAL REVIEW CONTRACT
 * - All 27 canonical identities use reviewedTerminalGlyph; terminalGlyph
 *   retains only a generic fallback for identities outside that registry.
 * - terminalCoordinateContract owns XYZ projection, camera-space depth and
 *   intentional screen-aligned overlays. Shared helpers own faces, paths,
 *   loops and route painting; do not reintroduce independent projectors.
 * - The canonical cases mix true XYZ geometry and screen-space illustration.
 *   Possibility and Choice render XYZ indirectly through drawModalAlternatives.
 *   A projected line alone does not establish volumetric form: evaluate
 *   silhouette, occlusion, lighting and conceptual legibility in motion.
 * - Semantic source of truth: modalAlternativesModel and necessityContextsModel;
 *   visual changes must retain alternative/commitment/invariant distinctions.
 * - Paint order and Gallery camera forwarding are integration contracts;
 *   changing the glyph projector alone cannot establish Gallery parity.
 *
 * AI NAVIGATION (search exact symbols; never rely on fixed line numbers)
 * 1. resize -> cameraVector -> projectCameraVector -> project -> coords
 *    Camera rotation, perspective, viewport scale and screen coordinates.
 * 2. projectedHull -> forEachAlphaSpan -> polygon -> line -> text
 *    Projected occupancy and common Canvas drawing primitives.
 * 3. portalGeometry -> triangleCore -> terminalPortal -> drawLeafDive
 *    Scene shapes, child portals and terminal transitions.
 * 4. TERMINAL_MOTION_SCALE -> defenceMotionFrame ->
 *    modalAlternativesModel -> necessityContextsModel -> actionRouteModel ->
 *    orientApproachModel -> REVIEWED_TERMINAL_IDENTITIES ->
 *    reviewedTerminalGlyph -> terminalGlyph
 *    Semantic models, 27 canonical painters, and generic fallback.
 *    Inside reviewedTerminalGlyph, search terminalCoordinateContract,
 *    spatialPath, spatialFace, spatialLoop and drawModalAlternatives.
 * 5. drawCurrent -> node -> drawScene
 *    State-driven rendering dispatch, terminal presentation and scene assembly.
 * 6. RELATION_GLYPH_PATHS -> RELATION_MOTION -> relationGlyphFrame ->
 *    drawRelationGlyph -> sceneRelationshipIndex -> sceneEdgeClearances
 *    Relationship semantics, animation, depth presentation and clearances.
 * 7. registerSceneLabelHits -> layoutSceneLabels -> renderSceneLabel
 *    Label placement, visibility and hit registration.
 *
 * COORDINATE CONTRACT
 * - WorldXYZ: [x,y,z] before camera rotation.
 * - cameraVector(worldXYZ,camera) -> rotated XYZ, including parent spin/tumble.
 * - projectCameraVector(localXYZ,camera,screenAnchor,pixelScale) -> {x,y,z,f}.
 * - project(worldXYZ,camera) -> viewport-anchored projected point.
 * - terminalCoordinateContract(camera,screenAnchor,pixelRadius) returns
 *   project([x,y,z]), depth([x,y,z]) and overlay([x,y]).
 * - reviewedTerminalGlyph(identity,screenAnchor,pixelRadius,detail,paint,camera)
 *   -> true for the 27 canonical identities; false for other identities.
 *   terminalGlyph delegates to the generic fallback only on false.
 * - Scene project() applies viewport pan and zoom once. Glyph-local spatial()
 *   calls projectCameraVector() with its caller-owned screen anchor/radius:
 *   do not apply sceneScale(), camera.zoom or pan again inside the glyph.
 *
 * EDITING / PEDAGOGY CONTRACT
 * - Preserve camera handedness, parent motion, reduced-motion semantics,
 *   visual occupancy, hit registration, Gallery and OBS integration.
 * - Possibility: all alternatives accessible, none selected.
 * - Choice: the same alternatives, with one committed route.
 * - Necessity: the same invariant across distinct contexts.
 * - Do not mistake depth coordinates for a visually legible 3D object.
 * - No parallel camera/projector or Gallery renderer.
 * - Projection edits: tests/geometry-projection.test.cjs and native browser
 *   camera/zoom/pan checks. Terminal edits: focused semantic tests, native
 *   Triangles and Gallery checks, reduced-motion and OBS checks.
 * - Publication uses the documented qualified release, not manual edits to
 *   generated docs/Triangles assets.
 */
/* === Production Canvas geometry and scene renderer === */
/* AI navigation: section headings delimit projection, raster occupancy, drawing primitives, portal geometry, and later scene rendering. Preserve the coordinate-space assumptions at each call site; screen coordinates, world vectors, and camera transforms are not interchangeable. */
/* ===== runtime/geometry.js ===== */
// === Canvas sizing and camera projection ===
let visualReady=false;
// Resize is a display operation, not a transition: redraw only when settled.
function resize() {
    const r = C.getBoundingClientRect();
    W = r.width;
    H = r.height;
    const d = Math.min(devicePixelRatio || 1, 2);
    const w = Math.round(W * d), h = Math.round(H * d);
    if (!w || !h) return;
    if (C.width !== w || C.height !== h) {
        C.width = w;
        C.height = h;
    }
    ctx.setTransform(d, 0, 0, d, 0, 0);
    if (visualReady && !transition && !$('stage').classList.contains('full-map-active')) {
        ctx.clearRect(0, 0, W, H);
        drawCurrent(false);
    }
}
new ResizeObserver(resize).observe(C);
resize();
function cameraVector(v, camera) {
    // Same rigid rotations for every geometry, with the established camera handedness.
    let q=motionRotateVector(v,[1,0,0],parentTumbleAngle);
    q=motionRotateVector(q,[0,1,0],-parentSpinAngle);
    q=motionRotateVector(q,[0,1,0],-camera.yaw);
    return motionRotateVector(q,[1,0,0],camera.pitch);
}
// Shared perspective for world-space scenes and local terminal glyphs.
// anchor is a screen-space point; scale is pixels per local/world unit.
// cameraVector owns rotation, so projection must not rotate a second time.
function projectCameraVector(v, camera, anchor, scale) {
    const [xx, yy, depth] = cameraVector(v, camera);
    const f = 4.8 / (4.8 + depth);
    return {x: anchor.x + xx * scale * f, y: anchor.y + yy * scale * f, z: depth, f};
}
// Terminal coordinate contract: XYZ geometry uses the host camera exactly once.
// Screen-aligned annotations are a separate, explicit overlay space.
// Keep depth queries and projected geometry on the same camera transform.
// Stable depth ordering is independent of Canvas and the terminal identity.
// Depth is supplied by the caller's canonical camera coordinate contract.
// Equal-depth items retain authored order, avoiding animation flicker.
function terminalFarToNear(items, position, depth) {
 return items.map((item,index)=>({item,index,depth:depth(position(item))}))
  .sort((a,b)=>b.depth-a.depth||a.index-b.index)
  .map(entry=>entry.item);
}
function terminalCoordinateContract(camera, anchor, radius) {
    return {
        project: (xyz) => projectCameraVector(xyz, camera, anchor, radius),
        depth: (xyz) => cameraVector(xyz, camera)[2],
        overlay: ([x, y]) => ({x: anchor.x + radius * x, y: anchor.y + radius * y}),
    };
}
function labelBands() {
    return {top: 76, bottom: H - 65, clipTop: 64, clipBottom: H - 48};
}
function stageCentreY() {
    const bands = labelBands();
    return (bands.clipTop + bands.clipBottom) / 2;
}
function sceneScale() {
    const bands = labelBands();
    const nominal = W < 500
        ? Math.min(W * .275, H * .28)
        : Math.min(W * .34, H * .37);
    const available = (bands.clipBottom - bands.clipTop) / (2 * 1.32);
    return Math.max(1, Math.min(nominal, available));
}
function clipVisualGeometry() {
    const bands = labelBands();
    ctx.beginPath();
    ctx.rect(0, bands.clipTop, W, Math.max(0, bands.clipBottom - bands.clipTop));
    ctx.clip();
}
// True scale: high zoom intentionally allows geometry outside the viewport.
function project(v, camera) {
    return projectCameraVector(v, camera,
        {x: W * .5 + (camera.panX || 0), y: stageCentreY() + (camera.panY || 0)},
        sceneScale() * camera.zoom);
}
function coords(k, camera) {
    const nodes = data[k].nodes, count = nodes.length;
    if (!count) return [];
    // Equally spaced vertices on the unit circle, starting at pi/2.
    const points = nodes.map((n, i) => {
        const phase = Math.PI / 2 + i * 2 * Math.PI / count;
        const world = [Math.cos(phase), 0, Math.sin(phase)];
        return { ...project(world, camera), n, color: displayConceptColour(n), world, phase, sceneCamera: camera };
    });
    // Perspective moves the projected centroid. Translate every vertex by
    // the same vector: screen origin minus the arithmetic mean of the vertices.
    const projectedCentroid = {
        x: points.reduce((sum,p)=>sum+p.x,0)/count,
        y: points.reduce((sum,p)=>sum+p.y,0)/count
    };
    const centre = origin(camera);
    const translation = {x:centre.x-projectedCentroid.x,y:centre.y-projectedCentroid.y};
    return points.map(p=>({...p,x:p.x+translation.x,y:p.y+translation.y,centreShift:{...translation}}));
}
function transform(p, scale, o) { const c = origin(); return { ...p, x: o.x + (p.x - c.x) * scale, y: o.y + (p.y - c.y) * scale }; }

// === Shared hull and raster occupancy ===
// Ordered convex boundary of the visible projected vertices; collinear interior points are redundant.
function projectedHull(points){
    const sorted=points.filter(p=>Number.isFinite(p.x)&&Number.isFinite(p.y)).sort((a,b)=>a.x-b.x||a.y-b.y)
        .filter((p,i,a)=>!i||p.x!==a[i-1].x||p.y!==a[i-1].y);
    const turn=(a,b,c)=>(b.x-a.x)*(c.y-a.y)-(b.y-a.y)*(c.x-a.x);
    const half=ordered=>{const out=[];for(const p of ordered){while(out.length>1&&turn(out[out.length-2],out[out.length-1],p)<=0)out.pop();out.push(p);}return out;};
    if(sorted.length<3)return sorted;
    return [...half(sorted).slice(0,-1),...half([...sorted].reverse()).slice(0,-1)];
}
// For each occupied alpha row, visit its half-open horizontal span [left, right).
// The threshold is explicit: OBS includes faint edges; camera fit uses its existing cutoff.
function forEachAlphaSpan(rgba,w,h,minimumAlpha,visit){
    for(let y=0;y<h;y++){
        const row=y*w*4+3;
        let left=0,right=w;
        while(left<right&&rgba[row+left*4]<minimumAlpha)left++;
        if(left===right)continue;
        while(right>left+1&&rgba[row+(right-1)*4]<minimumAlpha)right--;
        visit(y,left,right);
    }
}

// === Shared drawing primitives ===
function polygon(pts) {
    ctx.beginPath();
    pts.forEach((p, i) => i ? ctx.lineTo(p.x, p.y) : ctx.moveTo(p.x, p.y));
    ctx.closePath();
}
function line(a, b, ca, cb, width = 1, opacity = .75, paint = ctx) {
    const g = paint.createLinearGradient(a.x, a.y, b.x, b.y);
    const stops = gradientStops(ca, cb);
    stops.forEach((c, i) => g.addColorStop(i / (stops.length - 1), c));
    paint.save();
    paint.strokeStyle = g;
    paint.lineWidth = width;
    paint.globalAlpha *= opacity;
    paint.beginPath();
    paint.moveTo(a.x, a.y);
    paint.lineTo(b.x, b.y);
    paint.stroke();
    paint.restore();
}
function text(s, x, y, size = 14, c = '#eaf3ff', weight = 500) {
    ctx.font = `${weight} ${size}px system-ui`;
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.lineJoin = 'round';
    ctx.lineWidth = 5;
    ctx.strokeStyle = '#0a1525e8';
    ctx.strokeText(s, x, y);
    ctx.fillStyle = c;
    ctx.fillText(s, x, y);
}
const origin = (camera={}) => ({ x: W * .5+(camera.panX||0), y: stageCentreY()+(camera.panY||0) });
// === Portal geometry ===
function portalGeometry(p,k,camera=cameraFor(k)){
    const m=viewModeMotion;
    if(m?.kind!=='geometry')return portalGeometryForMode(p,k,camera,geometryMode);
    const u=ease(motionTransitionProgress(m)),a=portalGeometryForMode(p,k,camera,m.from),b=portalGeometryForMode(p,k,camera,m.to);
    return {
        scale: a.scale + (b.scale - a.scale) * u,
        points: b.points.map(point => {
            const previous = a.points.find(candidate => candidate.n === point.n) || point;
            return {
                ...point,
                x: previous.x + (point.x - previous.x) * u,
                y: previous.y + (point.y - previous.y) * u,
                z: previous.z + (point.z - previous.z) * u
            };
        })
    };
}
function portalGeometryForMode(p, k, camera, mode) {
    const a = coords(k, {...camera,panX:0,panY:0});
    const c = origin();
    const r = Math.max(...a.map(q => Math.hypot(q.x - c.x, q.y - c.y)), 1);
    const scale = (p.sceneCamera?.zoom??1) * clamp(24 * p.f, 17, 29) / r;
    if (mode === 'perpendicular' && p.world) {
        // Local plane: tangent to the parent radial direction, and perpendicular to its surface.
        // The child spins IN this plane. Both basis vectors inherit the parent camera rotation.
        // Perpendicular-mode recursive triangles share this attachment, orientation, size and inset.
        const inset=childInset/100, size=childSize/100;
        const w=p.world, cam=p.sceneCamera;
        const tangent=[-Math.sin(p.phase),0,Math.cos(p.phase)];
        const pivot=[w[0]*(1-inset),w[1],w[2]*(1-inset)];
        const vertex=project(w,cam), centre=project(pivot,cam);
        const sc=sceneScale()*cam.zoom*centre.f;
        // Local affine projection at the pivot preserves the exact edge-on silhouette
        // in a face-on camera, while the parent retains its perspective projection.
        const points=data[k].nodes.map((n,i)=>{
            const a=childPhase+i*2*Math.PI/data[k].nodes.length, u=Math.sin(a), v=Math.cos(a);
            const offset=[tangent[0]*size*u,size*v,tangent[2]*size*u];
            const pos=pivot.map((q,j)=>q+offset[j]);
            const [dx,dy,dz]=cameraVector(offset,cam);
            return {x:p.x+centre.x-vertex.x+sc*dx,y:p.y+centre.y-vertex.y+sc*dy,z:centre.z+dz,f:centre.f,n,color:displayConceptColour(n),world:pos,edgeCoordinate:u};
        });
        return {scale:Math.max(...points.map(q=>Math.hypot(q.x-p.x,q.y-p.y)),1)/r,points};
    }
    return {scale,points:a.map(q=>transform(q,scale,p))};
}
// === Surface texture and triangle painting ===
// Barycentric interpolation in OKLab, cached in a tiny texture; all three vertex colours influence the surface.
function surfaceTexture(colors){
    const key=colors.join('|'); if(surfaceCache.has(key))return surfaceCache.get(key);
    const n=96, canvas=document.createElement('canvas');canvas.width=canvas.height=n;const c=canvas.getContext('2d'), im=c.createImageData(n,n), lab=colors.map(rgbLab);
    for(let y=0;y<n;y++)for(let x=0;x<n;x++){
        // Barycentric coordinates sum to one; clip the small exterior margin,
        // then renormalize before taking the weighted OKLab colour sum.
        const weightB=x/(n-1),weightC=y/(n-1),weightA=1-weightB-weightC;
        if(weightA<-.025)continue;
        const clippedWeights=[Math.max(0,weightA),weightB,weightC];
        const weightSum=clippedWeights.reduce((sum,weight)=>sum+weight,0);
        const normalized=clippedWeights.map(weight=>weight/weightSum);
        const mix=[0,1,2].map(channel=>
            normalized[0]*lab[0][channel]+normalized[1]*lab[1][channel]+normalized[2]*lab[2][channel]);
        // Row-major pixel index, with four channels per pixel.
        const pixelIndex=y*n+x;
        const h=labHex(mix),o=4*pixelIndex;
        im.data[o]=parseInt(h.slice(1,3),16);
        im.data[o+1]=parseInt(h.slice(3,5),16);
        im.data[o+2]=parseInt(h.slice(5,7),16);
        // Alpha combines distance from the interior (min weight) and vertex emphasis (max weight).
        const edgeFade=ease(clamp(1-3*Math.min(...normalized),0,1));
        const vertexFocus=.22+.78*Math.pow(Math.max(...normalized),2);
        im.data[o+3]=Math.round(255*edgeFade*vertexFocus);
    }
    c.putImageData(im,0,0);surfaceCache.set(key,canvas);return canvas;
}
// First maximum in the original edge order; stable even at equal lengths.
function longestTriangleEdge([a,b,c]){
    let lo=a,hi=b,length=Math.hypot(b.x-a.x,b.y-a.y);
    for(const [u,v] of [[a,c],[b,c]]){
        const d=Math.hypot(v.x-u.x,v.y-u.y);
        if(d>length){lo=u;hi=v;length=d;}
    }
    return {lo,hi,length};
}
// A relationship owns the centre of its edge. Split the actual coloured edge,
// rather than painting an opaque mask over it (the stage remains transparent).
function relationshipEdgeSegments(a,b,clearance=0){
    const length=Math.hypot(b.x-a.x,b.y-a.y);
    if(!Number.isFinite(length)||length<=2||!Number.isFinite(clearance)||clearance<=0)return [[a,b]];
    // Even an edge-on triangle retains a short connection at each endpoint.
    const t=Math.min(.45,clearance/length);
    const point=u=>({x:a.x+(b.x-a.x)*u,y:a.y+(b.y-a.y)*u,color:a.color});
    return [[a,point(.5-t)],[point(.5+t),b]];
}
function triangleCore(pts, accent, {glow=0,hot=false,width=2.1,surface=null,edgeClearances=null}={}){
    ctx.save();ctx.lineJoin='round';polygon(pts);
    // Soft chromatic surface, not a flat opaque fill. Child opacity is independently adjustable.
    ctx.save();ctx.clip();const [a,b,c]=pts;const determinant=(b.x-a.x)*(c.y-a.y)-(b.y-a.y)*(c.x-a.x);
    const {lo,hi,length}=longestTriangleEdge(pts),altitude=Math.abs(determinant)/Math.max(1e-9,length);
    const faceAlpha=ease(clamp(altitude/3,0,1));
    if (faceAlpha > 0 && surface !== 0) {
        ctx.globalAlpha *= faceAlpha * (surface === null ? (glow ? .16 : .22) : surface);
        ctx.transform(b.x - a.x, b.y - a.y, c.x - a.x, c.y - a.y, a.x, a.y);
        ctx.drawImage(surfaceTexture(pts.map(p => p.color)), 0, 0, 1, 1);
    }
    ctx.restore();
    if(faceAlpha<1){ctx.save();ctx.globalAlpha*=1-faceAlpha;if(glow){ctx.shadowColor=accent;ctx.shadowBlur=hot?18:10;}relationshipEdgeSegments(lo,hi,edgeClearances?.[pts.findIndex((p,i)=>p===lo&&pts[(i+1)%3]===hi||p===hi&&pts[(i+1)%3]===lo)]||0).forEach(([a,b])=>line(a,b,lo.color,hi.color,hot?3.1:2.6,.96));ctx.restore();}
    if(faceAlpha>0){ctx.save();ctx.globalAlpha*=faceAlpha;
    if (glow) {
        ctx.save();
        ctx.shadowColor = accent;
        ctx.shadowBlur = (hot ? 22 : 13) * glow;
        ctx.strokeStyle = accent;
        ctx.lineWidth = width;
        ctx.globalAlpha *= .65;
        if(!edgeClearances){polygon(pts);ctx.stroke();}
        else for(let i=0;i<3;i++)for(const [a,b] of relationshipEdgeSegments(pts[i],pts[(i+1)%3],edgeClearances[i])){ctx.beginPath();ctx.moveTo(a.x,a.y);ctx.lineTo(b.x,b.y);ctx.stroke();}
        ctx.restore();
    }
    for(let i=0;i<3;i++)for(const [a,b] of relationshipEdgeSegments(pts[i],pts[(i+1)%3],edgeClearances?.[i]))line(a,b,pts[i].color,pts[(i+1)%3].color,width,.95);ctx.restore();}
    ctx.restore();
}

// === Terminal portal and dive transitions ===
// One terminal renderer serves both miniature and expanded objects; no separate layout rules.
// The portal radius is the same one used by node(), not an arbitrary
// foreground starting size. One camera interpolation serves every graph leaf.
// Model-space limits scale with the camera, not against it.
function terminalPortalRadius(p, zoomFactor = p.sceneCamera?.zoom ?? 1) {
    const baseRadius = sceneScale() * childSize / 100 * (p.f || 1);
    return zoomFactor * Math.max(5, baseRadius);
}
function terminalPortal(k,camera){
 if(dimensionalSpaces.has(current())){const lens=affectLensAnchors(current(),origin(camera),camera.zoom).find(q=>q.n===k);if(lens)return {at:lens,r:lens.r};}
 if(current()==='Is'){
  const point=isGyroAnchor(k,semanticProject('Is',camera,origin(camera),1));
  if(point)return {at:point,r:terminalPortalRadius(point,camera.zoom)};
 }
 const point=coords(current(),camera).find(p=>p.n===k);
 if(!point)return {at:origin(camera),r:terminalPortalRadius({},camera.zoom)};
 const at=semanticAnchor(point);
 return {at,r:terminalPortalRadius(point)};
}
function terminalDiveFrame(portal,base,dest,fullRadius,p){
 const radius=portal.r+(fullRadius-portal.r)*p;
 const outerScale=Math.max(.01,radius/portal.r);
 const at=motionPoint(portal.at,dest,p);
 const outerAt={x:at.x-(portal.at.x-base.x)*outerScale,y:at.y-(portal.at.y-base.y)*outerScale};
 return {radius,outerScale,at,outerAt,outerAlpha:1-ease(clamp((p-.40)/.60,0,1))};
}
function drawLeafDive(k,interactive=true){
 const camera=view(),dest=origin(camera),base=semanticSpace(current())?origin(camera):origin(),motion=leafTransition?.key===k?leafTransition:null;
 const {raw,p}=motionContainmentProgress(motion);
 if(motion?.direction==='out'&&raw>=1){
  leafTransition=null;drawAny(current(),camera,{interactive});if(interactive)drawReturnContext();return;
 }
 const portal=terminalPortal(k,camera);
 const frame=terminalDiveFrame(portal,base,dest,Math.max(6,sceneScale()*.93)*camera.zoom,p);
 if(frame.outerAlpha>.001)drawAny(current(),camera,{alpha:frame.outerAlpha,scale:frame.outerScale,at:frame.outerAt,exclude:k,labelAlpha:1-ease(clamp(p/.38,0,1))});
 terminalGlyph(k,frame.at,frame.radius,p,camera);
 // The parent lens renderer excludes the selected lens and its label during
 // the dive. Restore that label continuously at the portal before the
 // settled parent renderer takes over on the reverse terminal frame.
 if(dimensionalSpaces.has(current())){
  const labelOpacity=1-ease(clamp(p/.20,0,1));
  if(labelOpacity>.001){
   const scale=camera.zoom*frame.outerScale;
   const fs=Math.max(8,Math.min(14,(W<500?11:13)*scale));
   const y=frame.at.y+frame.radius+12*scale;
   ctx.save();ctx.globalAlpha*=labelOpacity;
   text(k,frame.at.x,y,fs,'#eef5ff',600);
   ctx.restore();
  }
 }
 if(interactive){hit=[];edgeHit=[];}
 if(raw>=1&&motion)leafTransition=null;
}
// === Terminal glyph registry and choreography ===
// All 27 canonical terminal identities are reviewed by this painter.
// One renderer serves miniature and expanded leaves; unknown identities retain
// the legacy terminalGlyph() fallback for compatibility.
// Semantic pacing is per glyph, not tied to camera speed or radius.
// Stationary meanings breathe; directed actions have a readable onset, travel and hold.
const TERMINAL_MOTION_SCALE=Object.freeze({
 Be:1.9,Do:1.35,Reason:1.4,Actuality:2,Possibility:2,Necessity:1.9,
 Desire:1.2,Goal:1.15,Value:1.7,
 Pleasant:1.9,Unpleasant:1.9,Neutral:1.9,
 Neural:1.4,Bodily:1.05,Felt:1.85,
 Self:1.3,Situation:1.65,Others:1.3,
 Choice:1.5,Planning:1.35,Execution:1.35,
 Context:1.9,Repetition:1.7,Automaticity:1.5,
 Orienting:1.5,Approach:1.5,Defence:1.5
});
// Six illustrative biological responses, not additional graph concepts.
// The shared orbit moves the local reference frames; each response has its
// own bounded clock and organism/stimulus geometry in that frame.
const DEFENCE_RESPONSES=Object.freeze([
 ['Fight',5.8,.04],['Flight',4.9,.22],['Freeze',7.1,.41],
 ['Submission',6.7,.58],['Avoidance',6.1,.73],['Guarding',7.6,.89]
]);
function defenceMotionFrame(t,index,still=false){
 const [name,period,offset]=DEFENCE_RESPONSES[index];
 const cycle=still?.50:motionCycle(t/period+offset);
 const approach=motionSmooth(cycle/.28)*(1-motionSmooth((cycle-.66)/.34));
 const response=motionSmooth((cycle-.18)/.22)*(1-motionSmooth((cycle-.70)/.30));
 const escape=motionSmooth((cycle-.27)/.13)*(1-motionSmooth((cycle-.64)/.36));
 const angle=t*.075+index*2*Math.PI/DEFENCE_RESPONSES.length-Math.PI/2;
 const radius=.58+.014*Math.sin(t*.31);
 const origin=[radius*Math.cos(angle),radius*Math.sin(angle)];
 // Local +x points towards the diamond threat. No local cue or agent teleports.
 let x=-.073,y=0,rx=.079,ry=.082,cue=.205-.060*approach,guard=0,rigidity=0;
 switch(name){
  case 'Fight':
   x+=.050*response;rx+=.008+.017*response;ry+=.008+.024*response;
   cue+=.070*response;break;
  case 'Flight':
   x-=.137*escape;rx+=.012+.014*escape;ry-=.010+.016*escape;break;
  case 'Freeze':
   rigidity=1;break;
  case 'Submission':
   x-=.020*response;y+=.045*response;rx-=.006+.008*response;ry-=.020+.025*response;break;
  case 'Avoidance':
   x+=.039*response;y-=.151*response;rx-=.012;ry+=.012;break;
  case 'Guarding':
   guard=response;break;
 }
 return {name,cycle,origin,angle,agent:[x,y],rx,ry,cue,guard,rigidity,response};
}
// AI CONTRACT: terminal painter, NOT a concept classifier.
// Input k is an exact canonical identity; at is a screen-space anchor, r is
// its pixel radius, detail gates text, paint is the target Canvas context,
// hostCamera owns 3D orientation. Return true only when this function painted
// the identity; false delegates to terminalGlyph's legacy fallback.
// Semantic grouping for edit routing (not a replacement for canonical names):
// - Modal: Actuality / Possibility / Necessity / Choice.
// - Motivation and action: Desire / Goal / Value / Planning / Execution / Do.
// - Experience and regulation: Neural / Bodily / Felt / Pleasant / Unpleasant /
//   Neutral / Orienting / Approach / Defence / Automaticity.
// - Context and agency: Be / Reason / Self / Situation / Others / Context /
//   Repetition. Do not assume these groups imply identical visual semantics.
// Visual constraints: glyphs use one concept colour, support small radii,
// reduced motion and the same host camera as the standalone and Gallery.
// Shared progress normalization for pure terminal semantic models.
// Keeps model evaluation independent of Canvas, camera and frame clocks.
function terminalProgress(progress) {
 return Math.max(0,Math.min(1,progress));
}
// Semantic model for the two modal branch glyphs. This returns world-space
// geometry and a commitment state, with no Canvas, camera or animation access.
// Contract: both concepts expose the same alternatives; Choice differs only
// by selectedIndex. Callers provide progress in [0,1] when animating Choice.
function modalAlternativesModel(identity,progress=0){
 if(identity!=='Possibility'&&identity!=='Choice')return null;
 const origin=[-.82,0,0],fork=[-.28,0,0];
 const endpoints=[[.69,-.44,-.48],[.84,0,.05],[.69,.44,.48]];
 const selectedIndex=identity==='Choice'?1:null;
 const endpoint=selectedIndex===null?null:endpoints[selectedIndex];
 const clamped=terminalProgress(progress);
 const marker=endpoint===null?null:fork.map((v,axis)=>v+(endpoint[axis]-v)*clamped);
 return {origin,fork,endpoints,selectedIndex,marker};
}
// Necessity encodes one identical invariant in several distinct contexts.
// Context placement is world-space; local vertices are relative to each centre.
// This model is independent of Canvas, camera, animation and screen scale.
function necessityContextsModel(){
 const centres=[[-.57,0,-.46],[0,0,.34],[.57,0,-.26]];
 const invariant=[[0,-.115,0],[0,.07,-.105],[0,.07,.105]];
 return centres.map(centre=>({
  centre,
  vertices:invariant.map(offset=>offset.map((value,axis)=>centre[axis]+value)),
  loopRadius:.25,
  loopPlane:'yz'
 }));
}
// Planning and Execution share one ordered route. The former displays
// anticipated steps; the latter traverses that exact route by arc length.
// This model has no Canvas or animation dependencies.
function actionRouteModel(){
 const points=[[-.83,.24],[-.42,-.13],[-.04,.14],[.36,-.32],[.80,-.16]];
 // One authored route owns both its 2D semantic plan and its 3D rendering.
 // Arc-length progress must use the actual XYZ path, not a flattened XY path:
 // otherwise the cursor visibly accelerates through depth-bearing segments.
 const depths=[.12,-.20,.22,-.16,.10];
 const spatialPoints=points.map(([x,y],index)=>[x,y,depths[index]]);
 const lengths=spatialPoints.slice(1).map((point,i)=>
  Math.hypot(...point.map((value,axis)=>value-spatialPoints[i][axis])));
 const total=lengths.reduce((sum,length)=>sum+length,0);
 const distances=[0];
 lengths.forEach(length=>distances.push(distances[distances.length-1]+length/total));
 return {points,spatialPoints,distances};
}
// Orienting changes the location of attention; Approach changes the agent's
// location. Both share a fixed agent/stimulus frame, without Canvas coupling.
function orientApproachModel(identity,progress=0){
 if(identity!=='Orienting'&&identity!=='Approach')return null;
 const agentStart=[-.40,0],stimulus=[.67,0],focusStart=[-.22,0];
 const u=terminalProgress(progress);
 const lerp=(a,b,f)=>a.map((value,i)=>value+(b[i]-value)*f);
 return {
  agentStart,stimulus,focusStart,
  attention:identity==='Orienting'?lerp(focusStart,stimulus,u):null,
  agentPosition:identity==='Approach'?lerp(agentStart,stimulus,.72*u):agentStart
 };
}
// Canonical reviewed-terminal dispatch; keep this list aligned with the graph identities.
// The array is intentionally separate from the painter so AI tools can audit
// coverage without entering the Canvas drawing implementation.
const REVIEWED_TERMINAL_IDENTITIES=Object.freeze([
  'Be', 'Do', 'Reason', 'Actuality', 'Possibility', 'Necessity',
  'Desire', 'Goal', 'Value', 'Pleasant', 'Unpleasant', 'Neutral',
  'Neural', 'Bodily', 'Felt', 'Self', 'Situation', 'Others',
  'Choice', 'Planning', 'Execution', 'Context', 'Repetition',
  'Automaticity', 'Orienting', 'Approach', 'Defence'
]);
// Pure world-space route sampling. Shared by Planning and Execution; no Canvas,
// camera, screen anchor or terminal state is read here. Keep it independently
// testable and avoid rebuilding these closures for every terminal paint.
function spatialMix(a,b,u){
 return a.map((value,axis)=>value+(b[axis]-value)*u);
}
function actionSpatialPoint(points,distances,u){
 // At or beyond the final waypoint, remain at the destination rather than
 // wrapping to the first segment. Both action identities use this sampler.
 if(points.length<2||distances.length!==points.length)throw Error('Invalid action spatial route');
 const progress=motionUnit(u);
 if(progress>=distances[distances.length-1])return points[points.length-1].slice();
 let i=0;
 while(i<points.length-2&&progress>distances[i+1])i++;
 const span=distances[i+1]-distances[i];
 return spatialMix(points[i],points[i+1],span>0?motionUnit((progress-distances[i])/span):0);
}

function reviewedTerminalGlyph(k,at,r,detail=0,paint=ctx,hostCamera=view()){
 if(!REVIEWED_TERMINAL_IDENTITIES.includes(k))return false;
 const c=displayConceptColour(k);
 const t=reduced?1.75:isGyroPhase*3*(TERMINAL_MOTION_SCALE[k]||1);
 const pi=Math.PI;
 const cyc=motionCycle,osc=motionWave,unit=motionUnit,gate=motionGate;
 const mix=motionMix,f=osc(t*.7),v=cyc(t*.19);
 // Local 2D painter coordinates use the terminal's existing screen anchor.
 // Depth-bearing artwork below instead uses projectCameraVector via spatial().
 const coordinates=terminalCoordinateContract(hostCamera,at,r);
 const p=coordinates.overlay;
 // The remaining screen-authored concepts retain their original XY semantics,
 // but their marks now occupy a gently curved XYZ relief. The canonical camera
 // owns projection; only labels stay in the screen-aligned overlay.
 const reliefIdentities=new Set(['Do','Value','Bodily','Felt','Self','Situation',
  'Context','Orienting','Approach','Reason','Desire','Goal','Pleasant',
  'Unpleasant','Neutral','Neural','Others','Repetition','Automaticity','Defence']);
 const relief=reliefIdentities.has(k);
 const lift=(a)=>{
  const x=a[0],y=a[1];
  // Distinct conceptual depth: action travels forward, experience expands,
  // relational/defensive structures distribute around the observer.
  const radial=['Felt','Self','Others','Defence','Pleasant','Unpleasant','Neutral'].includes(k);
  const z=radial?.20*(1-Math.min(1,x*x+y*y)):
   ['Do','Reason','Desire','Goal','Approach','Automaticity','Situation'].includes(k)? .25*x+.07*y:
   .17*Math.sin(Math.PI*x)*Math.cos(Math.PI*y*.6);
  return [x,y,z];
 };
 const width=(w=1)=>Math.max(.65,Math.min(2.8,r*.027))*w;
 const stroke=(a,b,col=c,opacity=.86,w=1,col2=col)=>{if(opacity<=0)return;if(relief){const segments=8;for(let i=0;i<segments;i++){const u=i/segments,v=(i+1)/segments;spatialLine(lift(mix(a,b,u)),lift(mix(a,b,v)),opacity,w,col);}return;}line(p(a),p(b),col,col2,width(w),opacity,paint);};
 const dot=(a,rad=.045,col=c,opacity=1,outline=false,w=1)=>{
   if(opacity<=0)return;if(relief&&!outline){spatialNode(lift(a),rad,opacity,col);return;}const q=relief?spatial(lift(a)):p(a);paint.save();paint.globalAlpha*=opacity;paint.beginPath();paint.arc(q.x,q.y,Math.max(.7,r*rad*(relief?q.f:1)),0,2*pi);
   if(outline){paint.strokeStyle=col;paint.lineWidth=width(w);paint.stroke();}else{paint.fillStyle=col;paint.fill();}paint.restore();
 };
 const bulb=(a,rad=.045,col=c)=>{dot(a,rad*1.7,col,.15);dot(a,rad,col,.95);};
 const ring=(a,rad,col=c,opacity=.55,w=1)=>{if(relief){
   const centre=lift(a),radial=['Felt','Self','Others','Defence','Pleasant','Unpleasant','Neutral'].includes(k);
   // Radial concepts enclose an experience/agent in depth; action concepts
   // keep their directed, tilted orbital plane. Both rotate with the host.
   const pts=Array.from({length:32},(_,i)=>{
    const angle=i*2*pi/32,co=Math.cos(angle),si=Math.sin(angle);
    return radial
     ?[centre[0]+rad*co,centre[1]+rad*.78*si,centre[2]+rad*.62*si]
     :[centre[0]+rad*co,centre[1]+rad*si,centre[2]+rad*.45*si];
   });
   for(let i=0;i<pts.length;i++)spatialLine(pts[i],pts[(i+1)%pts.length],opacity,w,col);
   return;
  }dot(a,rad,col,opacity,true,w);};
 const poly=(pts,col=c,opacity=.75,w=1,close=false)=>{
   if(relief){for(let i=1;i<pts.length;i++)stroke(pts[i-1],pts[i],col,opacity,w);if(close&&pts.length>2)stroke(pts[pts.length-1],pts[0],col,opacity,w);return;}
   paint.save();paint.globalAlpha*=opacity;paint.strokeStyle=col;paint.lineWidth=width(w);paint.lineCap='round';paint.lineJoin='round';paint.beginPath();
   pts.forEach((a,i)=>{const q=p(a);if(i)paint.lineTo(q.x,q.y);else paint.moveTo(q.x,q.y);});if(close)paint.closePath();paint.stroke();paint.restore();
 };
 const arrow = (a, b, col = c, opacity = .86) => {
  stroke(a, b, col, opacity);
  const angle = Math.atan2(b[1] - a[1], b[0] - a[0]);
  const length = .105;
  poly([
   [b[0] - length * Math.cos(angle - .5), b[1] - length * Math.sin(angle - .5)],
   b,
   [b[0] - length * Math.cos(angle + .5), b[1] - length * Math.sin(angle + .5)]
  ], col, opacity);
 };
 // A soft light, not a travelling mechanical bead. Hidden restart for directed signals.
 const pulse=(a,b,u,col=c,opacity=1)=>{
   if(opacity<=0)return;
   const centre=mix(a,b,unit(u));if(r<18){dot(centre,.065,col,opacity);return;}
   for(let j=-3;j<=3;j++){const x=u+j*.028;if(x<0||x>1)continue;const end=Math.min(1,x+.03);stroke(mix(a,b,x),mix(a,b,end),col,opacity*Math.exp(-j*j/5),1.5+1.8*Math.exp(-j*j/4));}
 };
 const forward=(a,b,u,col=c)=>pulse(a,b,u,col,gate(u));
 // Shared arc-length traversal for constant path speed and soft light.
 const trace=(pts,u,col=c,opacity=1)=>{
   if(opacity<=0||pts.length<2)return;
   const atU=motionPathSampler(pts);
   if(r<18){dot(atU(u),.065,col,opacity);return;}
   for(let j=-3;j<=3;j++){const x=u+j*.018;if(x<0||x>1)continue;stroke(atU(x),atU(Math.min(1,x+.017)),col,opacity*Math.exp(-j*j/5),1.4+1.8*Math.exp(-j*j/4));}
 };
 const fadeCycle=motionFadeCycle,smooth=motionSmooth;
 const agent=(a,rx=.13,ry=rx,opacity=1,angle=0,phase=0)=>{
   if(opacity<=0)return;
   // The outline is explicitly closed by poly(); do not repeat its first vertex.
   const pts = Array.from({length: 36}, (_, i) => {
    const theta = i * 2 * pi / 36;
    const wobble = 1 + .075 * Math.sin(3 * theta + (t + phase) * .75);
    const x = rx * wobble * Math.cos(theta);
    const y = ry * wobble * Math.sin(theta);
    return [
     a[0] + x * Math.cos(angle) - y * Math.sin(angle),
     a[1] + x * Math.sin(angle) + y * Math.cos(angle)
    ];
   });
   // A depth-scaled body conveys the agent as a volume; the surrounding
   // contour still communicates orientation and response motion.
   if(relief)spatialNode(lift(a),Math.min(rx,ry)*.76,.48*opacity);
   else dot(a,Math.min(rx,ry)*.72,c,.14*opacity);
   poly(pts,c,.82*opacity,1.4,true);dot(a,.055,c,.95*opacity);
 };
 const stimulus=b=>{ring(b,.085,c,.70);dot(b,.035,c,.85);};
 const cueGlyph=(a,rad=.11,opacity=1)=>{poly([[a[0]-rad,a[1]],[a[0],a[1]-rad],[a[0]+rad,a[1]],[a[0],a[1]+rad]],c,opacity,1.5,true);dot(a,.035,c,.8*opacity);};
 const lab=(a,s,col=c)=>{if(detail>.65&&r>=42){const q=p(a);text(s,q.x,q.y,Math.min(W<500?11:14,Math.max(8,r*.14)),col,600);}};
 // Native camera projection in glyph-local screen coordinates. cameraVector()
 // preserves the host's handedness, parent motion, yaw and pitch. The glyph
 // anchor/radius remain controlled by the terminal portal's existing layout.
 // Glyph-local world coordinates share the production camera projector.
 // The caller owns screen anchor/radius; never apply global pan/zoom twice.
 // Contract: v3 is a local [x,y,z] vector; output is screen x/y and depth/f.
 const spatial=coordinates.project;
 // Camera-facing cylindrical beam: unlike a projected centreline, this has
 // a real world-space radius and a shaded side surface. All four side vertices
 // use the same canonical projector as the terminal's other XYZ geometry.
 // The silhouette changes with host rotation without introducing a 3D engine.
 const spatialLine=(a,b,opacity=.8,w=1,col=c)=>{
  if(opacity<=0)return;
  const delta=[b[0]-a[0],b[1]-a[1],b[2]-a[2]];
  const length=Math.hypot(...delta);
  if(length<1e-6){spatialNode(a,.022*w,opacity);return;}
  // A four-sided world-space beam: two independent cross-section axes
  // provide volume from oblique cameras, not merely one flat ribbon.
  const reference=Math.abs(delta[1]/length)<.88?[0,1,0]:[1,0,0];
  const cross=(u,v)=>[u[1]*v[2]-u[2]*v[1],
   u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]];
  const normalise=v=>{const n=Math.hypot(...v);return v.map(x=>x/n);};
  const axis=normalise(cross(delta,reference));
  const second=normalise(cross(delta,axis));
  const radius=.011*w;
  const offsets=[axis,second,axis.map(x=>-x),second.map(x=>-x)];
  const shift=(point,offset)=>point.map((v,i)=>v+radius*offset[i]);
  // Cache each beam corner's camera projection and depth once. Neural and
  // Bodily draw hundreds of beams per frame; recomputing corners for every
  // adjacent face needlessly multiplies camera transforms.
  const corners=offsets.map(offset=>{
   const start=shift(a,offset),end=shift(b,offset);
   return {near:spatial(start),far:spatial(end),
    nearDepth:coordinates.depth(start),farDepth:coordinates.depth(end)};
  });
  // Draw distant faces first using the existing host-camera depth.
  const faces=corners.map((corner,i)=>{
   const next=corners[(i+1)%corners.length];
   const vertices=[corner.near,corner.far,next.far,next.near];
   const depth=(corner.nearDepth+corner.farDepth+
    next.nearDepth+next.farDepth)/4;
   return {vertices,depth,i};
  }).sort((x,y)=>y.depth-x.depth);
  paint.save();
  for(const {vertices,i} of faces){
   paint.globalAlpha=opacity*(i===0?.43:i===1?.30:i===2?.17:.24);
   paint.fillStyle=col;
   paint.beginPath();
   vertices.forEach((q,j)=>{if(j)paint.lineTo(q.x,q.y);else paint.moveTo(q.x,q.y);});
   paint.closePath();paint.fill();
  }
  paint.restore();
  line(spatial(a),spatial(b),col,col,width(w)*.48,opacity*.82,paint);
 };
 // Native camera depth controls apparent radius. A local highlight gives
 // projected junctions a readable spherical volume without another projector.
 const spatialNode=(v3,size=.045,opacity=.85,col=c)=>{
  if(opacity<=0)return;
  const q=spatial(v3),radius=Math.max(.7,r*size*q.f);
  paint.save();paint.globalAlpha*=opacity;
  paint.beginPath();paint.arc(q.x,q.y,radius,0,2*pi);
  if(radius>=2.2){
   const light=paint.createRadialGradient(q.x-radius*.28,q.y-radius*.30,radius*.08,q.x,q.y,radius);
   light.addColorStop(0,'#ffffff');
   light.addColorStop(.25,col);
   light.addColorStop(1,'#101b31');
   paint.fillStyle=light;
  }else paint.fillStyle=col;
  paint.fill();paint.restore();
 };
 // Camera-space positive z is farther away. Stable far-to-near order keeps
 // near branches and repeated context markers legible during host rotation.
 const spatialFarToNear=(items,position)=>terminalFarToNear(items,position,coordinates.depth);
 // Responsibility boundary: model functions above define what the objects
 // mean. The following sampler consumes their world-space routes without
 // projecting or painting; subsequent helpers alone own camera and Canvas.
 // Planning and Execution share the exact same authored route and progress
 // distances. Only its spatial presentation changes; do not fork the model.
 // One XYZ interpolation contract for animated routes and dashed geometry.
 // Keep every coordinate in world space until the shared camera projects it.
 // World-space paths retain the host camera for every vertex. Use for
 // terminal geometry; keep p()/poly() for labels and intentional 2D overlays.
 const spatialPath=(points,opacity=.75,w=1,close=false)=>{
  if(opacity<=0||points.length<2)return;
  // Project each world-space vertex once; adjoining segments share the exact
  // same camera-space result, including their perspective and screen position.
  const projected=points.map(spatial);
  for(let i=1;i<projected.length;i++)
   line(projected[i-1],projected[i],c,c,width(w),opacity,paint);
  if(close)line(projected[projected.length-1],projected[0],c,c,width(w),opacity,paint);
 };
 // Solid routes share the path projector: every waypoint is transformed once.
 // Dashed routes interpolate in XYZ before projection to preserve perspective.
 const actionSpatialRoutePaint=(points,opacity=.5,dashed=false)=>{
  if(opacity<=0||points.length<2)return;
  if(!dashed){
   // Action routes are physical world-space paths, not screen-space ink.
   // Shared beam faces expose direction and depth during camera rotation.
   for(let i=1;i<points.length;i++)
    spatialLine(points[i-1],points[i],opacity,1.25);
   return;
  }
  for(let i=0;i<points.length-1;i++){
   const a=points[i],b=points[i+1];
   for(let j=0;j<5;j++){
    spatialLine(spatialMix(a,b,j/5),spatialMix(a,b,(j+.55)/5),opacity);
   }
  }
 };
 // A filled face and its outline share one set of projected XYZ vertices.
 // This prevents duplicate camera work and eliminates fill/outline drift.
 // Multiple faces are ordered by the caller using spatialFarToNear.
 const spatialFace=(vertices,fillOpacity=.22,edgeOpacity=.9,edgeWidth=1)=>{
  if(vertices.length<3||(fillOpacity<=0&&edgeOpacity<=0))return;
  const projected=vertices.map(spatial);
  if(fillOpacity>0){
   paint.save();paint.globalAlpha*=fillOpacity;paint.fillStyle=c;
   paint.beginPath();
   projected.forEach((q,i)=>{if(i)paint.lineTo(q.x,q.y);else paint.moveTo(q.x,q.y);});
   paint.closePath();paint.fill();paint.restore();
  }
  if(edgeOpacity>0){
   for(let i=0;i<projected.length;i++)
    line(projected[i],projected[(i+1)%projected.length],c,c,width(edgeWidth),edgeOpacity,paint);
  }
 };
 // A loop has 40 distinct world-space vertices. The shared path renderer
 // closes it with the original projected first vertex, avoiding a redundant
 // 41st projection and guaranteeing an identical seam under camera motion.
 const spatialLoop=(centre,rad,plane='yz',opacity=.48)=>{
  const pts=Array.from({length:40},(_,i)=>{const a=i*2*pi/40,u=rad*Math.cos(a),v=rad*Math.sin(a);
   return plane==='yz'?[centre[0],centre[1]+u,centre[2]+v]:
    plane==='xz'?[centre[0]+u,centre[1],centre[2]+v]:
    [centre[0]+u,centre[1]+v,centre[2]];});
  // Reuse the same four-faced native world-space beam as other terminals.
  // This removes the old single-ribbon loop surface and keeps camera depth,
  // thickness and material treatment consistent at every orientation.
  for(let i=0;i<pts.length;i++)
   spatialLine(pts[i],pts[(i+1)%pts.length],opacity,.9);

 };
 // Responsibility boundary: the model supplies routes and commitment state;
 // this painter only applies depth order, perspective and visual emphasis.
 // Shared branch renderer is the executable semantic invariant: Choice and
 // Possibility use identical world-space routes. Selection only changes visual
 // emphasis and introduces a moving commitment marker.
 // Renderer consumes semantic world-space model; it never selects a route.
 const drawModalAlternatives=(identity,phase=0)=>{
  const progress=unit(phase/.57);
  const model=modalAlternativesModel(identity,progress);
  if(!model)return;
  const {origin,fork,endpoints,selectedIndex,marker}=model;
  const selectedMode=selectedIndex!==null;
  spatialLine(origin,fork,selectedMode?.82:.8,selectedMode?1.2:1.3);
  spatialNode(origin,selectedMode?.052:.055);
  spatialNode(fork,selectedMode?.052:.055);
  spatialFarToNear(endpoints.map((endpoint,index)=>({endpoint,index})),item=>item.endpoint).forEach(({endpoint,index})=>{
   const selected=selectedMode&&index===selectedIndex;
   const opacity=selectedMode?(selected?.98:.34):.70;
   spatialLine(fork,endpoint,opacity,selected?2.1:selectedMode?1:1.2);
   spatialLoop(endpoint,selected?.12:selectedMode?.085:.105,'yz',selectedMode?opacity*.75:.52);
   spatialNode(endpoint,selectedMode?.05:.052,selectedMode?opacity:.92);
  });
  if(marker)spatialNode(marker,.055,phase<.57?.94:.25);
 };

 // Painter case map (canonical identities; search the exact case label):
 // Ontology and action: Be, Do, Reason, Desire, Goal, Value.
 // Modal: Actuality, Possibility, Necessity; Choice reuses the same
 //   modalAlternativesModel() geometry with a committed route.
 // Experience: Pleasant, Unpleasant, Neutral, Neural, Bodily, Felt.
 // Agency and context: Self, Situation, Others, Context.
 // Action process: Planning, Execution, Repetition, Automaticity.
 // Reactive: Orienting, Approach, Defence.
 // Per-identity implementation contract (27 canonical cases):
 // 1. Identity and semantics come from k and the shared semantic models.
 // 2. Authored coordinates remain local; XYZ uses coordinates.project/depth.
 // 3. Screen-space illustration and labels use coordinates.overlay only.
 // 4. Motion uses shared phase/timing; appearance uses shared colour and paint.
 // 5. Each case paints and exits; shared helpers own projection and primitives.
 // Case headings below expose the coordinate mode for architectural auditing.
 // Modes include delegated helper calls; they describe implementation, not approval of flat art.
 // Model functions above own semantic structure; helpers above own painting.
 paint.save();
 try{
  switch(k){
   // Terminal Be | XYZ + screen overlay | shared motion, colour and coordinate contract.
   case 'Be':{
    // Current and ideal are distinct positions in one shared 3D frame.
    // The connecting distance is the discrepancy; camera rotation reveals
    // the separation without altering its meaning or the screen-space labels.
    const a=[-.48,.08,-.20],b=[.48,.08,.20],y=-.31;
    // Front-readable XY rings preserve a recognisable silhouette at zero yaw.
    // The two centres retain distinct Z positions for perspective/parallax.
    spatialLoop(a,.23,'xy',.72);spatialLoop(b,.23,'xy',.95);
    spatialNode(a,.075);spatialNode(b,.075);
    spatialLine([a[0],y,a[2]],[b[0],y,b[2]],.45+.45*f,1.3);
    spatialPath([[a[0],y-.07,a[2]],[a[0],y+.07,a[2]]],.86);
    spatialPath([[b[0],y-.07,b[2]],[b[0],y+.07,b[2]]],.86);
    spatialLoop(a,.25+.035*f,'xy',.26);spatialLoop(b,.25+.035*f,'xy',.26);
    lab([-.48,.52],'Current');lab([.48,.52],'Ideal');lab([0,-.53],'Discrepancy');break;
   }
   // Terminal Do | screen-space illustration | shared motion, colour and coordinate contract.
   case 'Do':{const a=[-.72,.18],b=[.71,-.15],pts=[a,[-.32,.18],[-.32,-.15],b];ring(a,.13,c,.9);bulb(a,.045);poly(pts,c,.36);arrow(pts[2],b,c,.48);ring(b,.12,c,.65);
    const q=cyc(t*.16),u=unit((q-.23)/.55),o=gate(u);if(q<.27)ring(a,.14+.045*osc(t*2),c,.75);trace(pts,u,c,o);ring(b,.12,c,.65+.22*o);
    lab([-.60,.53],'Obligation');lab([.52,.40],'Possible action');break;}
   // Terminal Value | screen-space illustration | shared motion, colour and coordinate contract.
   case 'Value':{
    ring([0,0],.58,c,.42);const a=-Math.PI/2+.22*Math.sin(t*.6),tip=[.62*Math.cos(a),.62*Math.sin(a)],back=[-.24*Math.cos(a),-.24*Math.sin(a)];
    arrow(back,tip,c,.95);bulb([0,0],.07);lab([0,.83],'Direction');break;
   }
   // Terminal Bodily | screen-space illustration | shared motion, colour and coordinate contract.
   case 'Bodily':{const amp=.10+.24*f,wave=(u,j=0)=>[-.86+1.72*u,amp*Math.sin(pi*u)*Math.sin(6*pi*u-t+j*.38)];
    // Five distinct physiological channels occupy separate depth layers.
    // Unlike subjective Felt's enclosing volume, Bodily propagates signals
    // along a longitudinal axis. The central channel remains most salient.
    for(let j=-2;j<=2;j++){
     const points=Array.from({length:65},(_,i)=>{
      const [x,y]=wave(i/64,j);return [x,y,j*.115];
     });
     const opacity=j===0?.92:.13+.09*(2-Math.abs(j));
     for(let i=1;i<points.length;i++)
      spatialLine(points[i-1],points[i],opacity,j===0?1.55:1.1);
    }
    if(r>=18){const q=cyc(t*.22);dot(wave(q),.065,c,.25*gate(q));}lab([0,.60],'Bodily activation');break;}
   // Terminal Felt | screen-space illustration | shared motion, colour and coordinate contract.
   case 'Felt':{ring([0,0],.55,c,.45,1.1);const intensity=.26+.69*f;
    for(let j=5;j>=1;j--)dot([0,0],.08+j*.075*intensity,c,.055+.025*(6-j));bulb([0,0],.06+.07*intensity);ring([0,0],.34*intensity,c,.55,1.2);lab([0,.80],'Felt intensity');break;}
   // Terminal Self | screen-space illustration | shared motion, colour and coordinate contract.
   case 'Self': {
    const centre = [0, 0];
    ring(centre, .66, c, .40);
    agent(centre, .135, .135);
    for (let i = 0; i < 3; i++) {
     const angle = -pi / 2 + i * 2 * pi / 3;
     const destination = [.52 * Math.cos(angle), .52 * Math.sin(angle)];
     const source = [.19 * Math.cos(angle), .19 * Math.sin(angle)];
     arrow(source, destination, c, .68);
     forward(source, destination, cyc(v + i * .23));
     ring(destination, .063, c, .55);
    }
    lab([0,.83],'Self-directed responses');
    break;}
   // Terminal Situation | screen-space illustration | shared motion, colour and coordinate contract.
   case 'Situation':{const a=[-.48,0],b=[.65,0],g=.12+.22*f;
    poly([[-.78,-.55],[.78,-.55],[.78,.55],[-.78,.55]],c,.42,1,true);
    stroke([.20,-.55],[.20,-g],c,.87,2.8);stroke([.20,g],[.20,.55],c,.87,2.8);
    agent(a,.12,.12);arrow([-.30,0],b,c,.62);forward([-.30,0],b,v);ring(b,.075,c,.65);
    lab([0,.77],'External affordance');
    break;}
   // Terminal Execution | XYZ + screen overlay | shared motion, colour and coordinate contract.
   case 'Execution':{
    const {distances:dist,spatialPoints:points}=actionRouteModel();
    const q=cyc(t*.15),u=smooth(q/.78),fade=1-smooth((q-.82)/.18);
    actionSpatialRoutePaint(points,.28);
    // Completed sections form a continuous 3D trail, unlike Planning's
    // uncommitted dashes. Progress uses the same model arc-length fractions.
    for(let i=0;i<points.length-1;i++){
     const part=unit((u-dist[i])/(dist[i+1]-dist[i]));
     if(part>0)spatialLine(points[i],spatialMix(points[i],points[i+1],part),.93*fade,2);
    }
    spatialFarToNear(points,p=>p).forEach(point=>spatialNode(point,.057,.55));
    spatialNode(actionSpatialPoint(points,dist,u),.085,fade);
    lab([0,.65],'Action in progress');
    break;}
   // Terminal Context | screen-space illustration | shared motion, colour and coordinate contract.
   case 'Context': {
    // Context is a surrounding setting, not a flat rectangular label.
    // Three native XYZ surfaces form a shallow room around its cue.
    spatialFace([[-.77,-.50,-.24],[.77,-.50,-.24],[.77,.50,-.24],[-.77,.50,-.24]],.09,.42,.8);
    spatialFace([[-.77,-.50,-.24],[-.77,-.50,.24],[-.77,.50,.24],[-.77,.50,-.24]],.14,.40,.8);
    spatialFace([[-.77,.50,-.24],[.77,.50,-.24],[.77,.50,.24],[-.77,.50,.24]],.12,.40,.8);
    poly([[-.58, -.32], [-.35, -.32], [-.35, -.13], [-.58, -.13]], c, .35, 1, true);
    poly([[.35, -.32], [.57, -.32], [.57, -.13], [.35, -.13]], c, .35, 1, true);
    stroke([.30, .29], [.57, .29], c, .36, 2);
    const cue=[-.24,.15];cueGlyph(cue);ring(cue,.15+.09*f,c,.55*(1-f));lab([0,.77],'Stable setting · cue');break;}
   // Terminal Orienting | screen-space illustration | shared motion, colour and coordinate contract.
   case 'Orienting':{const q=cyc(t*.16),u=smooth(q/.62),o=fadeCycle(q,.12,.68,.94);
    const {agentStart,stimulus:target,focusStart,attention}=orientApproachModel('Orienting',u);
    agent(agentStart);stimulus(target);stroke(focusStart,[.56,0],c,.20);
    ring(attention,.12,c,.72*o,1.4);ring(attention,.17,c,.20*o);lab([0,.62],'Attention shifts');
    break;}
   // Terminal Approach | screen-space illustration | shared motion, colour and coordinate contract.
   case 'Approach':{const q=cyc(t*.16),u=smooth((q-.09)/.68),o=fadeCycle(q,.09,.77,.94);
    const {agentStart,stimulus:target,agentPosition}=orientApproachModel('Approach',u);
    stimulus(target);stroke(agentStart,target,c,.20);ring(agentStart,.13,c,.20);agent(agentPosition,.13,.13,o);arrow([agentPosition[0]-.18,0],[agentPosition[0]+.17,0],c,.65*o);lab([0,.62],'Distance closes');
    break;}
   // Terminal Reason | screen-space illustration | shared motion, colour and coordinate contract.
   case 'Reason':{const a=[-.78,-.35],b=[-.78,.35],j=[-.08,0],z=[.76,0],q=cyc(t*.15),weight=.3+.45*f,ca=displayConceptColour('Actuality'),cb=displayConceptColour('Possibility');
    stroke(a,j,ca,.75,1+weight);stroke(b,j,cb,.75,1.75-weight);bulb(a,.05,ca);bulb(b,.05,cb);ring(j,.12,c,.76);forward(a,j,unit(q/.43),ca);forward(b,j,unit((q-.07)/.43),cb);
    stroke(j,z,c,.46);ring(z,.13,c,.6);if(q>.50&&q<.92)pulse(j,z,(q-.50)/.42,c,.75*gate((q-.50)/.42));lab([-.70,-.57],'Reason A',ca);lab([-.70,.58],'Reason B',cb);lab([.62,.33],'Judgment');break;}
   // Terminal Actuality | XYZ + screen overlay | shared motion, colour and coordinate contract.
   case 'Actuality': {
    // Actuality is one realised state, not a menu of alternatives.
    // The enclosing world-space meridians convey a bounded 3D state;
    // the solid, depth-scaled centre distinguishes it from Possibility.
    const centre=[0,0,0],radius=.37;
    spatialLoop(centre,radius,'yz',.40);
    spatialLoop(centre,radius,'xy',.30);
    for(const latitude of [-.19,.19]){
     const section=Math.sqrt(radius*radius-latitude*latitude);
     spatialLoop([0,latitude,0],section,'xz',.26);
    }
    spatialNode(centre,.16,.96);
    lab([0,.70],'Realised state');
    break;
   }
   // MODALITY: Possibility = accessible alternatives; Necessity = an invariant
   // across contexts. The third related concept, Choice, is drawn below in
   // the action-process family: it commits to one of the same alternatives.
   // Terminal Possibility | XYZ via drawModalAlternatives + screen overlay | shared motion, colour and coordinate contract.
   case 'Possibility': {
    // Unselected branch set: accessibility without commitment.
    drawModalAlternatives('Possibility');
    lab([0,.82],'Available alternatives');
    break;
   }
   // Terminal Necessity | XYZ + screen overlay | shared motion, colour and coordinate contract.
   case 'Necessity': {
    // One invariant across distinct contexts, not one selected alternative.
    spatialFarToNear(necessityContextsModel(),context=>context.centre).forEach(({centre,vertices,loopRadius,loopPlane})=>{
     spatialLoop(centre,loopRadius,loopPlane,.48);
     // The same invariant has a genuine face in every context, rather
     // than only a wire outline. Draw the translucent face first so its
     // edges and centre remain readable at small portal sizes.
     spatialFace(vertices,.13,.91,1.3);
     spatialNode(centre,.025,.58);
    });
    lab([0,.70],'Same invariant in every context');
    break;
   }
   // Terminal Desire | screen-space illustration | shared motion, colour and coordinate contract.
   case 'Desire':{
    const source = [-.67, 0], destination = [.67, 0];
    bulb(source, .08);
    ring(destination, .20, c, .74);
    bulb(destination, .055);
    for (let j = -2; j <= 2; j++) {
     const points = Array.from({length: 25}, (_, i) => {
      const u = i / 24;
      return [-.59 + 1.18 * u, j * .12 * Math.sin(pi * u) * (.75 + .25 * f)];
     });
     poly(points, c, .19 + .10 * (2 - Math.abs(j)), 1.1);
     const phase = cyc(v + j * .09);
     trace(points, phase, c, .55 * gate(phase));
    }
    lab([0, .56], 'Attraction');
    break;
   }
   // Terminal Goal | screen-space illustration | shared motion, colour and coordinate contract.
   case 'Goal':{
    const target = [.34, 0], source = [-.78, 0];
    // Formation, travel and arrival share the host's pause-aware semantic clock.
    const phase = reduced ? .85 : v;
    const form = reduced ? 1 : smooth(phase / .28);
    const travel = reduced ? 1 : smooth((phase - .30) / .42);
    const arrival = reduced ? .45 : smooth((phase - .70) / .08) * (1 - smooth((phase - .88) / .12));
    const settle = reduced ? 1 : 1 - smooth((phase - .91) / .09);
    const path = Array.from({length: 33}, (_, i) => {
     const u = i / 32;
     return [source[0] + (target[0] - source[0]) * u, -.16 * Math.sin(pi * u)];
    });
    // Separate sparks converge into a stable, legible target.
    for (let i = 0; i < 8; i++) {
     const a = 2 * pi * i / 8 + .4;
     const radius = .48 - .28 * form;
     dot([target[0] + radius * Math.cos(a), target[1] + radius * Math.sin(a)],
         .025, c, .40 * (1 - form) * settle);
    }
    ring(target, .33, c, .56 * form * settle);
    ring(target, .18, c, .90 * form * settle);
    for (const [x, y] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
     stroke([target[0] + .24 * x, target[1] + .24 * y],
            [target[0] + .40 * x, target[1] + .40 * y], c, .65 * form * settle);
    }
    dot(target, .055, c, (.45 + .50 * form) * settle);
    poly(path, c, .48 * form * settle, 1);
    dot(source, .045, c, .9 * settle);
    if (!reduced && phase >= .30 && phase < .77) {
     trace(path, travel, c, form * settle);
    }
    ring(target, .35 + .025 * arrival, c, .32 * arrival * settle, 1.5);
    dot(target, .11, c, .22 * arrival * settle);
    lab([.24, .58], 'Intended outcome');
    break;
   }
   // Terminal Pleasant | screen-space illustration | shared motion, colour and coordinate contract.
   case 'Pleasant':
   // Terminal Unpleasant | screen-space illustration | shared motion, colour and coordinate contract.
   case 'Unpleasant':
   // Terminal Neutral | screen-space illustration | shared motion, colour and coordinate contract.
   case 'Neutral':{
    const a=[-.82,0],m=[0,0],b=[.82,0],lo=valencePolarityColour('unpleasant'),hi=valencePolarityColour('pleasant'),mid=valencePolarityColour('neutral');
    stroke(a,m,lo,.8,1.3,mid);stroke(m,b,mid,.8,1.3,hi);bulb(a,.045,lo);bulb(b,.045,hi);stroke([0,-.065],[0,.065],mid,.8);const x=k==='Neutral'?0:k==='Pleasant'?.56:-.56,col=k==='Neutral'?mid:k==='Pleasant'?hi:lo;
    dot([x,0],.10+.045*f,col,.12+.07*f);ring([x,0],.095,col,.52+.28*f);dot([x,0],.052,col,.96);lab([-.55,.28],'Unpleasant',lo);lab([.55,.28],'Pleasant',hi);break;
   }
   // Terminal Neural | screen-space illustration | shared motion, colour and coordinate contract.
   case 'Neural':{
    const soma=[-.35,0],branches=[
      [[-.52,-.10],[-.68,-.24],[-.84,-.40]],
      [[-.68,-.24],[-.62,-.48]],
      [[-.50,.12],[-.70,.26],[-.87,.39]],
      [[-.70,.26],[-.62,.48]],
      [[-.53,0],[-.86,-.05]],
      [[-.32,-.19],[-.28,-.46]],
      [[-.33,.18],[-.22,.46]]
    ],q=cyc(t*.17),inputStarts=[.02,.14,.26],inputBranches=[0,2,4];
    const flexed=branches.map((points,index)=>{
      const path=[soma,...points].map(([x,y],j)=>{
        if(j===0)return [x,y];
        const weight=j/points.length;
        return [x+.018*weight*Math.sin(t*.38+index*1.31+j*.82),y+.035*weight*Math.cos(t*.31+index*1.07+j*.63)];
      });
      // Dendrites converge on the soma from distinct depth planes.
      // Unlike Felt's enclosing intensity, Neural has directional inputs.
      const depth=(index-3)*.075;
      for(let segment=1;segment<path.length;segment++){
       const a=path[segment-1],b=path[segment];
       const za=segment===1?0:depth*(segment-1)/(path.length-1);
       const zb=depth*segment/(path.length-1);
       spatialLine([a[0],a[1],za],[b[0],b[1],zb],.78,1.25);
      }
      return path;
    });
    let somaEnergy=0;
    inputBranches.forEach((branchIndex,i)=>{
      const u=(q-inputStarts[i])/.34,progress=unit(u),arrival=Math.exp(-Math.pow((u-.90)/.18,2));
      somaEnergy=Math.max(somaEnergy,arrival);
      trace([...flexed[branchIndex]].reverse(),progress,c,(u>0&&u<1)?gate(progress):0);
    });
    const somaPulse=.28+.72*somaEnergy+.08*osc(t*.72);
    dot(soma,.19+.025*somaEnergy,c,.12+.13*somaPulse);
    ring(soma,.19+.045*somaEnergy,c,.72+.20*somaPulse,1.4);
    ring(soma,.26+.06*somaEnergy,c,.12+.20*somaPulse,1);
    dot(soma,.062+.012*somaEnergy,c,.84);
    const ax=[[-.16,0],[.04,.04],[.30,-.02],[.51,0]],tips=[[[.51,0],[.66,-.18],[.85,-.32]],[[.51,0],[.86,0]],[[.51,0],[.66,.18],[.85,.32]]];
    poly(ax,c,.82,1.35);
    const sheaths=[[-.06,.02],[.12,.02],[.30,-.02],[.43,-.01]];
    sheaths.forEach(([x,y])=>poly([[x-.055,y-.045],[x+.055,y-.045],[x+.073,y],[x+.055,y+.045],[x-.055,y+.045],[x-.073,y]],c,.28,1,true));
    const axonU=unit((q-.36)/.40);
    if(q>=.36&&q<.76)trace([soma,...ax],axonU,c,gate(axonU));
    const nodes=[[.03,.03],[.21,.01],[.39,-.01],[.51,0]];
    nodes.forEach(([x,y],i)=>{
      const hit=Math.max(0,1-Math.abs(q-(.42+i*.085))/.055);
      ring([x,y],.025+.045*hit,c,.16+.72*hit,1);
      dot([x,y],.018+.018*hit,c,.28+.72*hit);
    });
    tips.forEach((path,i)=>{
      const flex=path.map(([x,y],j)=>j===0?[x,y]:[x+.012*Math.sin(t*.42+i*1.4+j*.7),y+.018*Math.cos(t*.35+i*1.1+j*.6)]);
      poly(flex,c,.75,1.15);
      const u=(q-.68-i*.03)/.26,progress=unit(u);
      trace(flex,progress,c,(u>0&&u<1)?gate(progress):0);
      const end=flex[flex.length-1],flare=Math.max(0,1-Math.abs(u-.94)/.20);
      bulb(end,.04+.018*flare);
      const releaseU=(q-(.79+i*.025))/.16;
      if(releaseU>0&&releaseU<1){
        const release=unit(releaseU),dest=[end[0]+.12,end[1]+(i-1)*.065];
        dot(mix(end,dest,release),.022,c,.72*gate(release));
      }
    });
    lab([-.36,.74],'Neuron');lab([.54,.54],'Signal');break;}
   // Terminal Others | screen-space illustration | shared motion, colour and coordinate contract.
   case 'Others':{const a=[-.51,0],b=[.51,0],q=cyc(t*.17),w=.3+.65*osc(t*.53),w2=.3+.65*osc(t*.73+1.8);
    ring(a,.26+.08*w2,c,.36+.30*w2);ring(b,.26+.08*w,c,.36+.30*w);
    agent(a,.10,.10);agent(b,.10,.10);const l=[-.32,-.14],h=[.32,-.14],l2=[-.32,.14],h2=[.32,.14];
    arrow(l,h,c,.40+.5*w);arrow(h2,l2,c,.40+.5*w2);pulse(l,h,q,c,w*gate(q));const z=cyc(q+.41);pulse(h2,l2,z,c,w2*gate(z));lab([0,.60],'Reciprocal influence');
    break;}
   // Terminal Choice | XYZ via drawModalAlternatives + screen overlay | shared motion, colour and coordinate contract.
   case 'Choice': {
    // Same branch set; one committed option retains visible alternatives.
    drawModalAlternatives('Choice',cyc(t*.13));
    lab([0,.82],'One selected option');
    break;
   }
   // Terminal Planning | XYZ + screen overlay | shared motion, colour and coordinate contract.
   case 'Planning': {
     const {distances,spatialPoints:points}=actionRouteModel();
     const phase=cyc(t*.15),progress=unit(phase/.82);
     // Dashed 3D segments indicate an anticipated route, not completed action.
     actionSpatialRoutePaint(points,.68,true);
     spatialFarToNear(points,p=>p).forEach(point=>spatialNode(point,.065,.8));
     const cursor=actionSpatialPoint(points,distances,progress);
     spatialNode(cursor,.052,.82*gate(phase));
     lab([0,.65],'Anticipated steps');
     break;
   }
   // Terminal Repetition | screen-space illustration | shared motion, colour and coordinate contract.
   case 'Repetition':{
    const radius=.48,a=t*.83;ring([0,0],radius,c,.73,1.2);
    arrow([radius*Math.cos(-.43),radius*Math.sin(-.43)],[radius,0],c,.9);
    bulb([radius*Math.cos(a),radius*Math.sin(a)],.06);break;
   }
   // Terminal Automaticity | screen-space illustration | shared motion, colour and coordinate contract.
   case 'Automaticity': {
     const cue = [-.72, 0], response = [.72, 0];
     const phase = cyc(t * .19);
     const activation = Math.exp(-((phase - .82) ** 2) / .012);
     stroke([-.64, -.04], [.60, -.04], c, .17, 3.2);
     stroke([-.64, .04], [.60, .04], c, .17, 3.2);
     arrow(cue, response, c, .86);
     cueGlyph(cue, .11);
     ring(response, .10, c, .76);
     dot(response, .044, c, .55 + .44 * activation);
     ring(cue, .09 + .06 * gate(phase), c, .65 * gate(phase));
     if (phase < .80) forward(cue, response, phase / .80);
     ring(response, .10 + .12 * activation, c, .65 * activation);
     lab([-.62, .31], 'Cue');
     lab([.62, .31], 'Response');
     break;
   }
   // Terminal Defence | screen-space illustration | shared motion, colour and coordinate contract.
   case 'Defence':{
    DEFENCE_RESPONSES.forEach((_,index)=>{
     const f=defenceMotionFrame(t,index,reduced),cs=Math.cos(f.angle),sn=Math.sin(f.angle);
     const local=(x,y)=>[f.origin[0]+x*cs-y*sn,f.origin[1]+x*sn+y*cs];
     const [x,y]=f.agent,body=local(x,y);
     // Keep the same organic boundary and centre grammar at every radius.
     // Freeze locks the body in its local frame, not the shared orbit.
     // poly() closes this contour; sample 24 distinct points, not a repeated endpoint.
     const outline=Array.from({length:24},(_,j)=>{
      const theta=j*2*pi/24,wobble=1+(1-f.rigidity)*.045*Math.sin(3*theta+t*.75+index);
      return local(x+f.rx*wobble*Math.cos(theta),y+f.ry*wobble*Math.sin(theta));
     });
     dot(body,Math.min(f.rx,f.ry)*.72,c,.16);
     poly(outline,c,.90,1.05,true);
     dot(body,.027,c,.96);
     // A matching angular cue makes threat relative motion readable without
     // inventing a new palette or drawing unrelated connections.
     const q=f.cue,d=.034;
     poly([local(q-d,0),local(q,-d),local(q+d,0),local(q,d)],c,.82,.85,true);
     if(f.name==='Guarding'){
      const reach=.104+.040*f.guard;
      const arc=Array.from({length:17},(_,j)=>{
       const theta=-1.19+j*2.38/16;
       return local(x+reach*Math.cos(theta),y+reach*Math.sin(theta));
      });
      poly(arc,c,.20+.70*f.guard,1.25);
     }
    });
    break;}

  }
 }finally{paint.restore();}
 return true;
}
// The 27 canonical identities are handled above. This generic fallback
// is only for unreviewed identities; removed legacy per-identity branches were
// unreachable because reviewedTerminalGlyph returns first for all 27.
function terminalGlyph(k,at,r,detail=0,hostCamera=view()){
 if(reviewedTerminalGlyph(k,at,r,detail,ctx,hostCamera))return;
 const c=displayConceptColour(k),t=isGyroPhase*3,f=.5+.5*Math.sin(t);
 const angle=.14*Math.sin(t*.55),co=Math.cos(angle),si=Math.sin(angle);
 const pos=(x,y)=>({x:at.x+r*(x*co-y*si),y:at.y+r*(x*si+y*co)});
 const centre=pos(0,0),moving=pos(.46*Math.cos(t),.36*Math.sin(t));
 ctx.save();
 ctx.strokeStyle=c;ctx.lineWidth=detail?1.8:1.2;
 ctx.beginPath();ctx.ellipse(centre.x,centre.y,r*.52,r*(.40+.10*f),angle,0,2*Math.PI);ctx.stroke();
 ctx.fillStyle=c;ctx.beginPath();ctx.arc(moving.x,moving.y,detail?4:Math.max(1,4*.43),0,2*Math.PI);ctx.fill();
 ctx.restore();
}
// === Return emphasis ===
// Emphasize the restored child only once the parent has settled.
function drawReturnContext(){
 if(!returnFocus)return;
 if(returnFocus.parentKey!==current()||selectedRelation||reduced){returnFocus=null;return;}
 // One bounded envelope, beginning on the first settled frame even if the hit is absent.
 const t=performance.now();if(returnFocus.start===null)returnFocus.start=t;
 const elapsed=t-returnFocus.start;
 if(elapsed>=1600){returnFocus=null;return;}
 // Explicit keyboard or pointer focus takes precedence over the return accent.
 // Keep the original envelope clock so a suppressed accent never restarts.
 if(triangleKeySelection||triangleKeyRestore||hover||hoverRelation)return;
 const q=hit.find(x=>x.n===returnFocus.child);if(!q)return;
 const alpha=.24*ease(clamp(elapsed/220,0,1))*(1-ease(clamp((elapsed-220)/1380,0,1)));
 const c=q.color||displayConceptColour(q.n);
 ctx.save();ctx.globalAlpha*=alpha;
 drawTriangleObjectFocus(q,q.n,c);
 ctx.restore();
}
// === Feelings representation morph ===
function feelingsMorphGeometry(points,axes,centre,p){
 const mix=(a,b,t)=>({x:a.x+(b.x-a.x)*t,y:a.y+(b.y-a.y)*t,z:(a.z||0)+((b.z||0)-(a.z||0))*t});
 return points.map((v,i)=>{
  const other=points[(i+1)%points.length],axis=axes[v.n],mid=mix(v,other,.5);
  return {n:v.n,source:v,other,hi:mix(v,axis.hi,p),mid:mix(mid,centre,p),lo:mix(other,axis.lo,p)};
 });
}
function drawFeelingsModeMorph(camera,p){
 const points=coords('Feelings',camera),frame=semanticProject('Feelings',camera,origin(camera),1),centre=frame([0,0,0]);
 const axes=Object.fromEntries(semanticSpec('Feelings').axes.map(({n,v})=>[n,{hi:frame(v),lo:frame(v.map(x=>-x))}]));
 const rows=feelingsMorphGeometry(points,axes,centre,p),byName=Object.fromEntries(rows.map(r=>[r.n,r]));
 const mixColour=(a,b,t)=>{
        const from=rgbLab(a),to=rgbLab(b);
        return labHex(from.map((x,i)=>x+(to[i]-x)*t));
    };
 const decoration=1-ease(p),merge=ease(clamp(p/.12,0,1));
 // Only the non-edge triangle details fade. Every edge travels into its corresponding axis.
 const moving=points.map(q=>({...q,...byName[q.n].hi}));
 drawScene('Feelings',camera,{alpha:decoration,override:moving,coreAlpha:1-merge,interactive:false});
 ctx.save();ctx.globalAlpha*=merge*(1-p);
 for(const r of rows){
  const colours=affectDesignColours[r.n],low=colours[0],high=colours.at(-1);
  const sourceMid=mixColour(r.source.color,r.other.color,.5),targetMid=mixColour(low,high,.5);
  const middle=mixColour(sourceMid,targetMid,p);
  line(r.hi,r.mid,mixColour(r.source.color,high,p),middle,2.1+.4*p,.95);
  line(r.mid,r.lo,middle,mixColour(r.other.color,low,p),2.1+.4*p,.95);
 }
 ctx.restore();
 // Existing axis bulbs, labels, pulses and shared luminous centre use the moving geometry.
 const path=(n,x)=>{const r=byName[n],a=x<0?r.mid:r.mid,b=x<0?r.lo:r.hi,t=Math.abs(x);return {x:a.x+(b.x-a.x)*t,y:a.y+(b.y-a.y)*t,z:0,f:1};};
 path.affectSpatialAmount=p;
 semanticDraw('Feelings',frame,{alpha:p,detail:1,interactive:false,axisProjection:path,drawAxisLines:true,zoomFactor:camera.zoom});
 ctx.save();ctx.globalAlpha*=p*p;affectCentre(centre,Math.max(...rows.map(r=>Math.hypot(r.hi.x-centre.x,r.hi.y-centre.y))),padPhase,camera.zoom);ctx.restore();
}
// === Scene rendering dispatch ===
function drawCurrent(interactive=true){
 if(interactive)clearDetailVertices();
 if(viewModeMotion){
  const m=viewModeMotion,raw=motionTransitionProgress(m);
  if(raw>=1)viewModeMotion=null;
  else if(m.kind==='feelings'&&current()==='Feelings'){
   const camera=view(),u=ease(raw),pad=m.to==='pad'?u:1-u;
   drawFeelingsModeMorph(camera,pad);
   hit=[];edgeHit=[];return;
  }
 }
 if(drawOughtNativeStage(interactive)){if(interactive&&!oughtNativeMotion)drawReturnContext();return;}
 if(activeDetail()){if(interactive){hit=[];edgeHit=[];}return;}
 if(current()==='Thoughts'&&(selectedRelation==='Discrepancy'||leafTransition?.key==='Discrepancy')){
  const camera=view(),o=origin(camera),a=leafTransition;
  const {raw,p:progress}=motionContainmentProgress(a);
  if(a?.direction==='out'&&raw>=1){leafTransition=null;drawAny(current(),camera,{interactive});return;}
  if(progress<1){
   drawAny(current(),camera,{alpha:1-progress});
   const points=coords('Thoughts',camera),v=points.find(q=>q.n==='Ought'),w=points.find(q=>q.n==='Is');
   const at=v&&w?{x:(v.x+w.x)/2,y:(v.y+w.y)/2}:a.at;
   const length=v&&w?Math.hypot(v.x-w.x,v.y-w.y):null;
   const radius=length===null?null:thoughtsProductTileRadius(length,camera.zoom);
   const initial=radius===null?a.initialScale:clamp(radius/(2*thoughtsProductRadius()*camera.zoom),.04,1);
   const scale=initial+(1-initial)*progress;
   ctx.save();ctx.translate(at.x+(o.x-at.x)*progress,at.y+(o.y-at.y)*progress);ctx.scale(scale,scale);ctx.translate(-o.x,-o.y);
   ctx.globalAlpha*=ease(clamp(progress/.18,0,1));drawThoughtsProductSpace(camera);ctx.restore();
  }else{leafTransition=null;drawThoughtsProductSpace(camera);}
  return;
 }
 if(leafTransition?.key&&graphLeaf(leafTransition.key)){drawLeafDive(leafTransition.key,interactive);return;}
 if(graphLeaf(selected)){drawLeafDive(selected,interactive);return;}
 drawAny(current(),view(),{interactive});if(interactive)drawReturnContext();
}

// === Node rendering ===
function node(p, k, hot, detail = 1) {
    if (semanticSpace(k)&&!(k==='Feelings'&&feelingsMode==='triangle')) {
        const portalVertices=k==='Ought'?[]:null,focusGeometry={};
        semanticDraw(k,semanticPreviewFrame(k,p),{detail:0,alpha:1,portalVertices,focusGeometry,zoomFactor:p.sceneCamera?.zoom??1});
        if(portalVertices?.length)p.portalPoints=projectedHull(portalVertices);
        if(focusGeometry.axes?.length)p.focusAxes=focusGeometry.axes;
        if(focusGeometry.paths?.length)p.focusPaths=focusGeometry.paths;
        if(focusGeometry.centre)p.focusCentre=focusGeometry.centre;
        return;
    }
    if (data[k]) {
        const g = portalGeometry(p, k);
        triangleCore(g.points, p.color, { glow: childGlow/100, hot, width: hot ? 2.5 : 1.9, surface: childSurface/100 });
        p.portalPoints = g.points;
        return;
    }
    const at=semanticAnchor(p),radius=terminalPortalRadius(p);
    p.terminalHit={x:at.x,y:at.y,r:radius};
    terminalGlyph(k,at,radius,0,p.sceneCamera||cameraFor(k));
}
// === Relationship glyph path registry ===
// Relationship line symbols: shared normalized paths, one semantic design per authored
// non-root relationship. The map uses the same shape; no new graph edges or axes.
const RELATION_GLYPH_PATHS = {
 "Discrepancy": [
  "M-0.85 -0.85H0.85V0.85H-0.85Z M0 -0.85V0.85 M-0.85 0H0.85",
  "M-0.7 -0.7H-0.15V-0.15H-0.7Z M0.15 0.15H0.7V0.7H0.15Z"
 ],
 "Unfulfilled desire": [
  "M-1 0Q-0.35 -0.85 0.28 0 M0.57 0 A0.37 0.37 0 1 0 1.31 0 A0.37 0.37 0 1 0 0.57 0",
  "M-0.8 0Q-0.35 -0.5 0.28 0 L0.04 -0.23 M0.28 0L-0.04 0.12"
 ],
 "Tension": [
  "M-1 0H-0.2L-0.46 -0.26 M-0.2 0L-0.46 0.26",
  "M1 0H0.2L0.46 -0.26 M0.2 0L0.46 0.26"
 ],
 "Affective agency": [
  "M-0.95 0A0.55 0.55 0 1 0 0.15 0A0.55 0.55 0 1 0 -0.95 0 M-0.4 0H0.9",
  "M0.2 -0.65Q0.8 0 0.2 0.65 M0.6 -0.85Q1.2 0 0.6 0.85"
 ],
 "Activated agency": [
  "M-1 0Q-0.75 -0.25 -0.5 0T0 0Q0.25 -0.7 0.5 0T1 0",
  "M-0.85 0.55L0.88 -0.55 M0.56 -0.57L0.88 -0.55L0.78 -0.23"
 ],
 "Affective activation": [
  "M-1 0Q-0.75 -0.85 -0.5 0T0 0T0.5 0T1 0",
  "M-1 0Q-0.75 0.38 -0.5 0T0 0T0.5 0T1 0"
 ],
 "Readjustment": [
  "M-0.7 -0.35A0.68 0.68 0 1 1 -0.45 0.53 M-0.7 -0.35L-0.78 -0.02 M-0.7 -0.35L-0.37 -0.33",
  "M-0.2 0Q0.2 0.05 0.95 -0.65 M0.64 -0.6L0.95 -0.65L0.91 -0.32"
 ],
 "Automatic responding": [
  "M-1 0H-0.55L-0.32 -0.65L0.03 0.65L0.28 0H1",
  "M0.5 0H1L0.73 -0.25 M1 0L0.73 0.25"
 ],
 "Modulation": [
  "M-1 0Q-0.75 -1 -0.5 0T0 0Q0.25 -0.35 0.5 0T1 0",
  "M0 -0.78V0.78 M0.17 -0.46V0.46"
 ],
 "Normative agency": [
  "M-0.8 -0.65V0.5H0.7 M-0.8 -0.65H-0.45",
  "M-0.65 0.35L-0.1 -0.2L0.22 0.05L0.95 -0.62 M0.65 -0.62H0.95V-0.32"
 ],
 "Justification": [
  "M-0.85 0.65H0.85 M-0.64 0.25H0.64 M-0.4 -0.15H0.4",
  "M0 0.65V-0.8 M-0.22 -0.5L0 -0.8L0.22 -0.5"
 ],
 "Grounding": [
  "M-0.9 0.7H0.9 M-0.65 0.7V0.3H0.65V0.7 M-0.4 0.3V-0.15H0.4V0.3",
  "M0 -0.15V-0.75 M-0.2 -0.5L0 -0.75L0.2 -0.5"
 ],
 "Contingency": [
  "M-1 0H-0.35Q0.1 0 0.8 0.65",
  "M-0.35 0Q0.1 0 0.8 -0.65"
 ],
 "Constraint": [
  "M-1 -0.75L0.3 -0.2H1 M-1 0.75L0.3 0.2H1",
  "M-0.8 0H0.95"
 ],
 "Necessary truth": [
  "M-0.87 0A0.87 0.87 0 1 0 0.87 0A0.87 0.87 0 1 0 -0.87 0",
  "M-0.45 0L-0.12 0.35L0.48 -0.4"
 ],
 "Goal formation": [
  "M-1 -0.6Q-0.25 -0.6 0.45 0 M-1 0.6Q-0.25 0.6 0.45 0",
  "M0.48 0A0.25 0.25 0 1 0 0.98 0A0.25 0.25 0 1 0 0.48 0"
 ],
 "Self-concordance": [
  "M-0.95 0A0.65 0.65 0 1 0 0.35 0A0.65 0.65 0 1 0 -0.95 0",
  "M-0.35 0A0.65 0.65 0 1 0 0.95 0A0.65 0.65 0 1 0 -0.35 0 M-0.2 0L0 0.22L0.24 -0.22"
 ],
 "Preference": [
  "M-1 0H-0.45L0.9 -0.65 M-0.45 0L0.9 0.65",
  "M-0.45 0L0.9 -0.65 M0.59 -0.66L0.9 -0.65L0.74 -0.38"
 ],
 "Ambivalence": [
  "M-0.9 0Q-0.5 -0.9 0 0T0.9 0",
  "M-0.9 0Q-0.5 0.9 0 0T0.9 0"
 ],
 "Negative contrast": [
  "M-1 0H1 M-0.7 0V0.72H0V0",
  "M-0.7 0V0.72H0"
 ],
 "Positive contrast": [
  "M-1 0H1 M0 0V-0.72H0.7V0",
  "M0 0V-0.72H0.7"
 ],
 "Mastery": [
  "M-0.9 0A0.45 0.45 0 1 0 0 0A0.45 0.45 0 1 0 -0.9 0 M0.12 -0.7V0.7H0.95V-0.7Z",
  "M-0.45 0H0.55L0.32 -0.22 M0.55 0L0.32 0.22"
 ],
 "Influence": [
  "M-0.9 0H0.9 M-0.72 -0.55Q0 0.4 0.72 -0.55 M-0.72 0.55Q0 -0.4 0.72 0.55",
  "M-0.72 -0.55Q0 0.4 0.72 -0.55"
 ],
 "Interpersonal agency": [
  "M-0.9 0A0.32 0.32 0 1 0 -0.26 0A0.32 0.32 0 1 0 -0.9 0 M0.26 0A0.32 0.32 0 1 0 0.9 0A0.32 0.32 0 1 0 0.26 0",
  "M-0.55 -0.45Q0 -0.95 0.55 -0.45 M0.55 0.45Q0 0.95 -0.55 0.45"
 ],
 "Autonomic regulation": [
  "M-1 0Q-0.8 -0.65 -0.6 0T-0.2 0 M0.2 0Q0.4 -0.65 0.6 0T1 0",
  "M-0.2 0Q0 -0.35 0.2 0 M0.2 0Q0 0.35 -0.2 0"
 ],
 "Interoception": [
  "M-0.85 0L-0.6 -0.5L-0.25 0.5L0 0 M0.18 0A0.4 0.4 0 1 0 0.98 0A0.4 0.4 0 1 0 0.18 0",
  "M-0.6 0.7Q0.05 0.9 0.58 0.45"
 ],
 "Conscious activation": [
  "M-0.95 0L-0.5 -0.55L0 0L-0.5 0.55Z M0 0L0.55 -0.55L0.95 0L0.55 0.55Z",
  "M-0.5 0H0.55"
 ],
 "Strategizing": [
  "M-1 0H-0.5L0.1 -0.65H0.95 M-0.5 0L0.1 0.65H0.95 M-0.5 0H0.95",
  "M-1 0H-0.5L0.1 -0.65H0.95"
 ],
 "Implementation": [
  "M-1 0H-0.5V-0.4H0V-0.7H0.95 M-1 0.5H0.95",
  "M-1 0.5L-0.5 0.15L0 -0.15L0.95 -0.7"
 ],
 "Volition": [
  "M-1 0H1 M-0.25 -0.55V0.55 M0.25 -0.55V0.55",
  "M-0.8 0L0.92 0L0.63 -0.26 M0.92 0L0.63 0.26"
 ],
 "Consistent practice": [
  "M-0.95 0Q-0.7 -0.6 -0.45 0T0.05 0T0.55 0T1 0",
  "M-0.95 0Q-0.7 0.6 -0.45 0T0.05 0T0.55 0T1 0"
 ],
 "Habit formation": [
  "M-0.95 -0.6Q0.95 -0.6 0.95 0Q0.95 0.6 -0.95 0.6",
  "M-0.95 0Q-0.52 -0.42 -0.1 0T0.75 0"
 ],
 "Triggering": [
  "M-0.95 -0.55V0.55 M-0.95 0H-0.58",
  "M-0.58 0H-0.1L0.1 -0.6L0.3 0.6L0.5 0H1"
 ],
 "Opportunity recognition": [
  "M-0.95 0Q-0.35 -0.7 0.25 0Q-0.35 0.7 -0.95 0Z M-0.35 -0.23A0.23 0.23 0 1 0 -0.35 0.23A0.23 0.23 0 1 0 -0.35 -0.23",
  "M0.25 0H0.95L0.7 -0.25 M0.95 0L0.7 0.25"
 ],
 "Competition": [
  "M-0.95 -0.55L0.62 0.45L0.31 0.42 M0.62 0.45L0.48 0.16",
  "M0.95 -0.55L-0.62 0.45L-0.31 0.42 M-0.62 0.45L-0.48 0.16"
 ],
 "Threat detection": [
  "M-0.95 0Q-0.4 -0.7 0.15 0Q-0.4 0.7 -0.95 0Z M0.4 0.55L0.72 -0.55L1.04 0.55Z",
  "M0.72 -0.25V0.12 M0.72 0.3V0.38"
 ],
 "Striving": [
  "M-1 0.65Q-0.55 0.2 0 -0.05T0.95 -0.65",
  "M0.58 -0.66L0.95 -0.65L0.86 -0.29"
 ],
 "Self-determination": [
  "M-0.95 0A0.5 0.5 0 1 0 0.05 0A0.5 0.5 0 1 0 -0.95 0 M0.05 0H0.95",
  "M-0.45 0L0.8 0L0.5 -0.25 M0.8 0L0.5 0.25"
 ],
 "Commitment": [
  "M-0.95 0H0.95 M-0.55 -0.45H0.55V0.45H-0.55Z",
  "M-0.35 0L-0.08 0.22L0.36 -0.25"
 ],
 "Monitoring": [
  "M-0.8 -0.45H0.8V0.45H-0.8Z M-0.65 0H0.65",
  "M-0.65 0.3Q-0.2 -0.55 0.25 0.1T0.65 -0.3"
 ],
 "Valuation": [
  "M-0.95 0H0.95 M0 -0.65V0.65 M-0.7 0.45L0.7 -0.45",
  "M-0.7 0.45L0.7 -0.45 M0.43 -0.46L0.7 -0.45L0.65 -0.2"
 ],
 "Impulse management": [
  "M-0.95 0Q-0.72 -0.95 -0.48 0T0 0 M0 -0.68V0.68 M0 0H0.95",
  "M0.25 0Q0.45 -0.22 0.65 0T0.95 0"
 ]
};
// === Relationship motion profiles ===
// Motion describes the relation, not a physiological measurement or a causal claim.
// One shared semantic clock; bounded local transforms and continuous periodic envelopes.
// A glyph is a small event, evaluated from the existing pause-aware semantic clock.
// Periods are illustrative choreography, never physiological measurements.
const RELATION_MOTION = {
 'Discrepancy':['compare',3.4], 'Unfulfilled desire':['reach',3.2],
 'Tension':['strain',3.2], 'Affective agency':['radiate',2.8],
 'Activated agency':['activate',2.6], 'Affective activation':['wave',2.8],
 'Readjustment':['adjust',3.6], 'Automatic responding':['respond',2.2],
 'Modulation':['dampen',3.0], 'Normative agency':['apply',3.2],
 'Justification':['support',3.4], 'Grounding':['foundation',3.8],
 'Contingency':['alternatives',3.4], 'Constraint':['filter',3.2],
 'Necessary truth':['invariant',5.4], 'Goal formation':['arrive',3.0],
 'Self-concordance':['fit',3.6], 'Preference':['choose',3.2],
 'Ambivalence':['coexist',3.8], 'Negative contrast':['lower',3.2],
 'Positive contrast':['higher',3.2], 'Mastery':['master',3.4],
 'Influence':['responding-wave',3.6], 'Interpersonal agency':['exchange',3.8],
 'Autonomic regulation':['feedback',3.6], 'Interoception':['sense',2.8],
 'Conscious activation':['related',3.4], 'Strategizing':['consider',3.8],
 'Implementation':['steps',3.4], 'Volition':['commit-action',3.2],
 'Consistent practice':['repeat',2.6], 'Habit formation':['learn',6.4],
 'Triggering':['cue-response',2.4], 'Opportunity recognition':['orient',3.0],
 'Competition':['compete',3.4], 'Threat detection':['detect',3.2],
 'Striving':['climb',3.4], 'Self-determination':['initiate',3.2],
 'Commitment':['persist',5.2], 'Monitoring':['read',3.2],
 'Valuation':['weigh',3.6], 'Impulse management':['hold-release',3.4]
};
function relationPhaseOffset(label){
 let h=0;for(let i=0;i<label.length;i++)h=(h*31+label.charCodeAt(i))>>>0;
 return (h%997)/997;
}
function relationMotion(label,seconds){
 const period=(RELATION_MOTION[label]||['',3.2])[1];
 const phase=motionCycle(seconds/period+relationPhaseOffset(label));
 return {phase,power:motionEnvelope(phase,.08,.22,.66,.94),opacity:.9};
}
// === Relationship path sampling ===
// Flatten authored normalized SVG paths once; disconnected strokes remain disconnected.
// The sampler supports every command in this glyph family, including reflected Q/T
// controls and endpoint-parameterized elliptical arcs. No DOM path-length queries.
const relationPolylineCache=new Map();
function relationPolylines(d){
 if(relationPolylineCache.has(d))return relationPolylineCache.get(d);
 // Reject unparsed characters rather than silently altering authored geometry.
 // SVG permits comma/whitespace separators and adjacent signed numbers.
 const tokenPattern=/[a-zA-Z]|[-+]?(?:\d*\.\d+|\d+\.?\d*)(?:e[-+]?\d+)?/gi;
 const tokens=[];
 let cursor=0,match;
 while((match=tokenPattern.exec(d))!==null){
  if(/[^,\s]/.test(d.slice(cursor,match.index)))throw Error('Invalid relation path: unexpected token');
  tokens.push(match[0]);
  cursor=tokenPattern.lastIndex;
 }
 if(/[^,\s]/.test(d.slice(cursor)))throw Error('Invalid relation path: trailing token');
 const lines=[];let line=[],i=0,cmd='',x=0,y=0,start=[0,0],control=null,previous='';
 const number = () => {
  const token = tokens[i++];
  if (token === undefined || /^[a-z]$/i.test(token)) {
   throw Error('Invalid relation path: missing numeric parameter');
  }
  const value = Number(token);
  if (!Number.isFinite(value)) {
   throw Error('Invalid relation path: non-finite numeric parameter');
  }
  return value;
 };
 const point=(xx,yy)=>{x=xx;y=yy;line.push([x,y]);};
 const flush=()=>{if(line.length)lines.push(line);line=[];};
 while(i<tokens.length){
  if(/^[a-z]$/i.test(tokens[i]))cmd=tokens[i++];
  if(!cmd)throw Error('Invalid relation path: expected command');
  const relative=cmd===cmd.toLowerCase(),op=cmd.toUpperCase(),ox=x,oy=y;
  if(op==='Z'){
   // Closing a path is a segment back to its subpath start. A subsequent
   // relative command starts at that start point, per SVG path semantics.
   point(...start);control=null;previous=op;cmd='';continue;
  }

  if(op==='M'||op==='L'){
   let xx=number(),yy=number();if(relative){xx+=ox;yy+=oy;}
   if(op==='M'){flush();start=[xx,yy];}point(xx,yy);control=null;
   if(op==='M')cmd=relative?'l':'L';
  }else if(op==='H'){point(number()+(relative?ox:0),oy);control=null;
  }else if(op==='V'){point(ox,number()+(relative?oy:0));control=null;
  }else if(op==='Q'||op==='T'){
   let cx,cy;if(op==='Q'){cx=number();cy=number();if(relative){cx+=ox;cy+=oy;}}
   else{cx=control&&['Q','T'].includes(previous)?2*ox-control[0]:ox;cy=control&&['Q','T'].includes(previous)?2*oy-control[1]:oy;}
   let ex=number(),ey=number();if(relative){ex+=ox;ey+=oy;}
   for(let n=1;n<=16;n++){const t=n/16,v=1-t;point(v*v*ox+2*v*t*cx+t*t*ex,v*v*oy+2*v*t*cy+t*t*ey);}control=[cx,cy];
  }else if(op==='A'){
   let rx=Math.abs(number()),ry=Math.abs(number());const phi=number()*Math.PI/180,large=number(),sweep=number();let ex=number(),ey=number();if(relative){ex+=ox;ey+=oy;}
   if(!rx||!ry||Math.hypot(ex-ox,ey-oy)<1e-10){point(ex,ey);}
   else{
    const co=Math.cos(phi),si=Math.sin(phi),dx=(ox-ex)/2,dy=(oy-ey)/2,xp=co*dx+si*dy,yp=-si*dx+co*dy;
    const scale=Math.sqrt(xp*xp/(rx*rx)+yp*yp/(ry*ry));if(scale>1){rx*=scale;ry*=scale;}
    const denominator=rx*rx*yp*yp+ry*ry*xp*xp;
    const factor=(large===sweep?-1:1)*Math.sqrt(Math.max(0,(rx*rx*ry*ry-denominator)/Math.max(denominator,1e-20)));
    const cxp=factor*rx*yp/ry,cyp=-factor*ry*xp/rx,cx=co*cxp-si*cyp+(ox+ex)/2,cy=si*cxp+co*cyp+(oy+ey)/2;
    const a=Math.atan2((yp-cyp)/ry,(xp-cxp)/rx),b=Math.atan2((-yp-cyp)/ry,(-xp-cxp)/rx);let delta=b-a;
    if(sweep&&delta<0)delta+=2*Math.PI;if(!sweep&&delta>0)delta-=2*Math.PI;
    for(let n=1;n<=24;n++){const theta=a+delta*n/24;point(cx+co*rx*Math.cos(theta)-si*ry*Math.sin(theta),cy+si*rx*Math.cos(theta)+co*ry*Math.sin(theta));}
   }control=null;
  }else throw Error('Unsupported relation path command '+op);
  previous=op;
 }
 flush();const segments=[];let length=0;
 for(const points of lines)for(let j=1;j<points.length;j++){
  const a=points[j-1],b=points[j],size=Math.hypot(b[0]-a[0],b[1]-a[1]);if(!size)continue;
  segments.push({a,b,start:length,size});length+=size;
 }
 const result={lines,segments,length};
 // Dynamic geometry is bounded, not retained once per animation frame forever.
 if(relationPolylineCache.size>=256)relationPolylineCache.delete(relationPolylineCache.keys().next().value);
 relationPolylineCache.set(d,result);return result;
}
// Arc-length segments are ordered. This shared lower-bound lookup is used
// by both point sampling and partial-stroke rendering.
function relationSegmentIndex(segments,distance){
 let low=0,high=segments.length;
 while(low<high){
  const mid=(low+high)>>>1;
  if(segments[mid].start+segments[mid].size<distance)low=mid+1;
  else high=mid;
 }
 return low;
}
function relationStrokeInterval(d,from,to){
 const path=relationPolylines(d),lo=motionUnit(Math.min(from,to))*path.length,hi=motionUnit(Math.max(from,to))*path.length;
 const result=[];if(hi-lo<1e-8)return result;
 for(let i=relationSegmentIndex(path.segments,lo);i<path.segments.length;i++){
  const s=path.segments[i];
  if(s.start>=hi)break;
  const a=Math.max(lo,s.start),b=Math.min(hi,s.start+s.size);if(b<=a)continue;
  const point=t=>[s.a[0]+(s.b[0]-s.a[0])*t,s.a[1]+(s.b[1]-s.a[1])*t];
  result.push([point((a-s.start)/s.size),point((b-s.start)/s.size)]);
 }return result;
}
function relationPathPoint(d,unit){
 const path=relationPolylines(d),at=motionUnit(unit)*path.length;
 if(!path.segments.length)return null;
 const s=path.segments[Math.min(relationSegmentIndex(path.segments,at),path.segments.length-1)];
 const t=motionUnit((at-s.start)/s.size);return [s.a[0]+(s.b[0]-s.a[0])*t,s.a[1]+(s.b[1]-s.a[1])*t];
}
function relationSignalPath(points) {
    return points.map(path => path.map((point, index) => {
        const command = index ? 'L' : 'M';
        return command + point.map(value => value.toFixed(4)).join(' ');
    }).join(' ')).join(' ');
}
function relationWave(amplitude,crest,gate=null,from=-1,to=1){
 const points=[];for(let n=0;n<=40;n++){
  const x=from+(to-from)*n/40;const envelope=Math.exp(-Math.pow((x-crest)/.27,2));
  const a=amplitude*(gate!==null&&x>0?gate:1);points.push([x,-a*envelope*Math.sin((x-crest)*11)]);
 }return points.map((p,i)=>(i?'L':'M')+p.map(x=>x.toFixed(4)).join(' ')).join(' ');
}
// === Relationship frame evaluation ===
// AI CONTRACT: a relationship is a directed semantic connection, not just
// decorative motion. The canonical label selects its path silhouettes;
// relationMotion supplies time; traces and lights are frame-local overlays.
// Return an array of layer records. An unknown label returns [] and is not
// evidence that the relationship itself is absent from the semantic model.
// staticOnly disables motion while retaining the base silhouettes; never
// substitute a frozen intermediate frame for the static teaching state.
function relationGlyphFrame(label,seconds,staticOnly=false){
 const original=RELATION_GLYPH_PATHS[label];if(!original)return [];
 const layers=original.map(d=>({d,x:0,y:0,sx:1,sy:1,opacity:.86,traces:[],lights:[]}));
 if(staticOnly)return layers;
 const p=relationMotion(label,seconds).phase;
 const ramp=(a,b)=>motionRamp(p,a,b),env=(a,b,c,d)=>motionEnvelope(p,a,b,c,d);
 const hold=env(.12,.28,.70,.97),recovery=1-ramp(.78,1),flow=Math.sin(Math.PI*p)**2;
 const trace=(index,a,b,{reverse=false,head=true,tail=.24,strength=1,rangeStart=0,rangeEnd=1}={})=>{
  if(p<a||p>b)return;const u=(p-a)/(b-a),position=rangeStart+(rangeEnd-rangeStart)*(reverse?1-u:u);
  const alpha=Math.min(1,u*12,(1-u)*12)*strength;
  if(alpha<=0)return;
  const layer=layers[index],from=Math.max(rangeStart,reverse?position:position-tail),to=Math.min(rangeEnd,reverse?position+tail:position);
  layer.traces.push({segments:relationStrokeInterval(layer.d,from,to),opacity:alpha});
  if (head) {
   const segments = relationStrokeInterval(
    layer.d,
    Math.max(rangeStart, position - .035),
    Math.min(rangeEnd, position + .035)
   );
   if (segments.length) layer.lights.push({segments, opacity: alpha});
  }
 };
 const draw=(index,a,b)=>{const u=ramp(a,b)*recovery;if(u>0)layers[index].traces.push({segments:relationStrokeInterval(layers[index].d,0,u),opacity:hold});};
 const beat=env(.16,.20,.24,.33)-.55*env(.30,.34,.38,.48);
 switch(label){
 case 'Discrepancy':trace(0,.05,.32);draw(1,.30,.48);trace(1,.48,.78,{head:false,tail:.5});break;
 case 'Unfulfilled desire':layers[1].sx=1+.22*hold;trace(1,.08,.60);break;
 case 'Tension':{
  const bow=.44*hold;
  layers[0].d=`M-1 0Q-.65 ${-bow} -.2 0L-.46 -.26 M-.2 0L-.46 .26`;
  layers[1].d=`M1 0Q.65 ${bow} .2 0L.46 -.26 M.2 0L.46 .26`;
  trace(0,.06,.40);trace(1,.06,.40);break;}
 case 'Affective agency':layers[1].sx=layers[1].sy=.72+.50*hold;trace(0,.02,.25);trace(1,.22,.77,{head:false,tail:.22});break;
 case 'Activated agency':layers[0].d=relationWave(.42*flow,-1.5+3*ramp(.02,.45));trace(1,.38,.80);break;
 case 'Affective activation':layers[0].d=relationWave(.65*flow,-1.5+3*p);layers[1].d=relationWave(-.32*flow,-1.8+3*p);trace(0,.10,.84,{head:false,tail:.20});break;
 case 'Readjustment':trace(0,.02,.45);layers[1].d=`M-.2 0Q.2 ${.42*hold} .95 -.65 M.64 -.6L.95 -.65L.91 -.32`;draw(1,.42,.66);break;
 case 'Automatic responding':layers[0].d=`M-1 0H-.55L-.32 ${-.18-.68*beat}L.03 ${.18+.68*beat}L.28 0H1`;trace(0,.02,.19);trace(1,.33,.65);break;
 case 'Modulation':layers[0].d=relationWave(.78*flow,-1.5+3*p,.23);draw(1,.20,.36);trace(0,.08,.86,{head:false,tail:.17});break;
 case 'Normative agency':trace(0,.03,.30);draw(1,.29,.72);trace(1,.35,.77);break;
 case 'Justification':trace(0,.04,.45,{reverse:true,head:false,tail:.30});draw(1,.40,.70);break;
 case 'Grounding':trace(0,.04,.52,{head:false,tail:.32});trace(1,.49,.78);break;
 case 'Contingency':trace(0,.05,.43);trace(1,.48,.86);break;
 case 'Constraint':layers[0].sy=1-.30*hold;trace(0,.06,.40,{head:false,tail:.16});trace(1,.35,.84);break;
 case 'Necessary truth':draw(1,.08,.25);break;
 case 'Goal formation':layers[0].sy=1-.24*hold;trace(0,.02,.48,{head:false,tail:.35});draw(1,.43,.64);layers[1].sx=layers[1].sy=1+.16*env(.47,.54,.60,.72);break;
 case 'Self-concordance':layers[0].x=.13*hold;layers[1].x=-.13*hold;trace(0,.05,.38,{head:false});trace(1,.35,.76,{head:false,tail:.35});break;
 case 'Preference':trace(0,.03,.27,{head:false,tail:.14,strength:.55});draw(1,.28,.64);trace(1,.34,.77);break;
 case 'Ambivalence':layers[0].sy=.85+.25*Math.sin(2*Math.PI*p);layers[1].sy=.85+.25*Math.sin(2*Math.PI*p+.9);trace(0,.08,.84);trace(1,.13,.89,{reverse:true});break;
 case 'Negative contrast':trace(0,.03,.23,{head:false,tail:.1});draw(1,.26,.60);layers[1].y=.16*hold;break;
 case 'Positive contrast':trace(0,.03,.23,{head:false,tail:.1});draw(1,.26,.60);layers[1].y=-.16*hold;break;
 case 'Mastery':trace(1,.06,.51);draw(0,.49,.78);break;
 case 'Influence':layers[0].d=`M-.9 0H.9 M-.72 -.55Q0 ${.4+.35*env(.08,.28,.39,.55)} .72 -.55 M-.72 .55Q0 ${-.4-.22*env(.38,.53,.66,.83)} .72 .55`;trace(1,.12,.65);break;
 case 'Interpersonal agency':trace(1,.05,.45,{tail:.14,rangeEnd:.5});trace(1,.49,.91,{tail:.14,rangeStart:.5});break;
 case 'Autonomic regulation':layers[0].d=relationWave(.58*flow,-1.5+3*p,.52);trace(1,.29,.74,{head:false,tail:.28});break;
 case 'Interoception':layers[0].d=`M-.85 0L-.6 ${-.16-.48*beat}L-.25 ${.16+.48*beat}L0 0 M.18 0A.4 .4 0 1 0 .98 0A.4 .4 0 1 0 .18 0`;trace(1,.36,.78);break;
 case 'Conscious activation':trace(0,.04,.48,{tail:.30});trace(1,.35,.72);layers[0].opacity=.76+.18*env(.08,.24,.65,.92);break;
 case 'Strategizing':trace(0,.04,.38,{tail:.15,head:false,strength:.6});trace(0,.30,.51,{reverse:true,tail:.12,strength:.5});draw(1,.54,.82);break;
 case 'Implementation':trace(0,.04,.68,{tail:.20});draw(1,.31,.81);break;
 case 'Volition':trace(1,.12,.78,{tail:.34});draw(1,.55,.72);break;
 case 'Consistent practice':trace(0,.03,.45,{tail:.22});trace(0,.50,.92,{tail:.22});trace(1,.03,.92,{head:false,tail:.16,strength:.5});break;
 case 'Habit formation':{const training=env(.04,.60,.75,.99);layers[1].sy=1-.65*training;for(let n=0;n<3;n++)trace(1,.04+n*.29,.27+n*.29,{tail:.28});break;}
 case 'Triggering':draw(0,.04,.15);layers[1].d=`M-.58 0H-.1L.1 ${-.12-.65*env(.22,.26,.33,.44)}L.3 ${.12+.65*env(.22,.26,.33,.44)}L.5 0H1`;trace(1,.25,.76);break;
 case 'Opportunity recognition':trace(0,.03,.38,{head:false,tail:.16});layers[1].sx=.80+.20*hold;trace(1,.34,.80);break;
 case 'Competition':layers[0].x=.24*Math.sin(2*Math.PI*p);layers[1].x=-layers[0].x;trace(0,.06,.48);trace(1,.48,.90);break;
 case 'Threat detection':trace(0,.03,.35,{head:false,tail:.14});draw(1,.35,.46);trace(1,.47,.68,{head:false,tail:.55});break;
 case 'Striving':trace(0,.05,.79,{tail:.30});draw(1,.65,.80);break;
 case 'Self-determination':trace(0,.03,.26,{head:false,tail:.28});trace(1,.28,.79,{tail:.34});break;
 case 'Commitment':trace(0,.02,.35,{tail:.20});draw(1,.32,.48);break;
 case 'Monitoring':trace(1,.05,.83,{tail:.22});draw(0,.48,.55);break;
 case 'Valuation':trace(1,.10,.78,{tail:.30});layers[1].x=.12*Math.sin(2*Math.PI*p);layers[1].y=-layers[1].x;break;
 case 'Impulse management':
  layers[0].d = relationWave(.78 * flow, -1.5 + 1.5 * ramp(.02, .30), null, -1, 0) + ' M0 -.68V.68 M0 0H.95';
  layers[1].d = relationWave(.20 * flow, .10 + 1.15 * ramp(.49, .90), null, .25, .95);
  trace(1, .52, .91, {head: false, tail: .26});
  break;
 }
 return layers;
}
// === Relationship glyph painting ===
const relationGlyphCache=new Map();
function relationGlyphPaths(label){return RELATION_GLYPH_PATHS[label]||null;}
// Projected length and model-space radius cap share the camera factor.
function relationGlyphRadius(length,zoomFactor=1){return Math.min(length*.115,zoomFactor*Math.max(9,Math.min(18,sceneScale()*.065)));}
function drawRelationGlyph(owner,record,a,b,hot=false,zoomFactor=a.sceneCamera?.zoom??1){
 if(owner==='root'||!links)return null;
 const paths=relationGlyphPaths(record.label);
 if(!paths||typeof Path2D==='undefined')return null;
 const length=Math.hypot(b.x-a.x,b.y-a.y);
 if(length<48)return null;
 const r=relationGlyphRadius(length,zoomFactor);
 const at={x:(a.x+b.x)/2,y:(a.y+b.y)/2};
 ctx.save();
 ctx.translate(at.x,at.y);
 const first=a.n&&a.n!==record.a?b:a,last=first===a?b:a;
 const angle=Math.atan2(last.y-first.y,last.x-first.x);
 ctx.rotate(angle);ctx.scale(r,r);
 const inherited=ctx.globalAlpha;
 ctx.lineCap='round';ctx.lineJoin='round';
 // Frame evaluation owns animation semantics; this function only paints the
 // resulting paths and traces into the current transformed Canvas space.
 const frame=relationGlyphFrame(record.label,motionSeconds(),reduced);
 for(let i=0;i<frame.length;i++){
  const m=frame[i];ctx.save();ctx.translate(m.x,m.y);ctx.scale(m.sx,m.sy);
  const colour=displayConceptColour(i?record.b:record.a);
  ctx.strokeStyle=colour;ctx.fillStyle=colour;
  ctx.globalAlpha=inherited*m.opacity;ctx.lineWidth=hot?.17:(i?.14:.12);
  // Cache only unchanged silhouettes; deforming paths have frame-local lifetime.
  const key=record.label+':'+i;let cached=relationGlyphCache.get(key);
  if(!cached||cached.d!==m.d){cached={d:m.d,path:new Path2D(m.d)};relationGlyphCache.set(key,cached);}
  ctx.stroke(cached.path);
  for(const trace of m.traces){
   ctx.globalAlpha=inherited*trace.opacity;ctx.lineWidth=hot?.25:.21;
   ctx.beginPath();for(const [a,b] of trace.segments){ctx.moveTo(...a);ctx.lineTo(...b);}ctx.stroke();
  }
  for(const light of m.lights){
   ctx.globalAlpha=inherited*light.opacity;ctx.strokeStyle=colour;ctx.lineWidth=hot?.34:.29;ctx.beginPath();for(const [from,to] of light.segments){ctx.moveTo(...from);ctx.lineTo(...to);}ctx.stroke();
  }
  ctx.restore();
 }
 ctx.restore();
 return {...at,tw:r*1.85,hh:r*1.5,angle,visible:true};
}

// === Regular scene assembly and hit registration ===
// Keep label hit registration separate from painting. Invisible edge labels
// remain in the hit list with visible:false for keyboard eligibility.
function registerSceneLabelHits(placed, localEdgeHits) {
    for (const a of placed) {
        if (a.visible && a.kind === 'node') {
            a.p.label = {x:a.x,y:a.y,tw:a.tw,fs:a.fs,hh:a.hh};
        } else if (a.kind === 'edge') {
            localEdgeHits.push({
                label:a.record.label,a:a.record.a,b:a.record.b,
                x:a.x,y:a.y,tw:a.tw,hh:a.hh,angle:a.angle,
                p1:a.p1,p2:a.p2,visible:a.visible,keyboardVisible:links
            });
        }
    }
}

// Index undirected relationship endpoints once per scene. First authored record
// wins when duplicates exist, matching the former Array.find behaviour.
// Relationship lists are authored model data; reuse their undirected lookup across frames.
// Key by array identity so a replaced relationship list gets a fresh index.
const sceneRelationshipIndexCache=new WeakMap();
function sceneRelationshipIndex(relationships){
 const cached=sceneRelationshipIndexCache.get(relationships);
 if(cached)return cached;
 const byNode=new Map();
 for(const record of relationships){
  for(const [from,to] of [[record.a,record.b],[record.b,record.a]]){
   let neighbours=byNode.get(from);
   if(!neighbours){neighbours=new Map();byNode.set(from,neighbours);}
   if(!neighbours.has(to))neighbours.set(to,record);
  }
 }
 sceneRelationshipIndexCache.set(relationships,byNode);
 return byNode;
}
// Relationship clearance is a geometry concern shared by triangle faces,
// the coloured core and the relationship highlight. Compute it once per edge
// so these three painters cannot disagree about the reserved glyph space.
// Scene geometry preparation: compute projections, but do not paint or register hits.
// The compositor consumes one consistent set of projected vertices and apex.
function prepareSceneGeometry(space,camera,scale,anchor,override){
 const points=override||coords(space,camera).map(point=>transform(point,scale,anchor));
 const centre={
  x:points.reduce((sum,point)=>sum+point.x,0)/Math.max(1,points.length),
  y:points.reduce((sum,point)=>sum+point.y,0)/Math.max(1,points.length)
 };
 const apex=transform(project([0,-1.33,0],camera),scale,anchor);
 if(points[0]?.centreShift){
  apex.x+=points[0].centreShift.x*scale;
  apex.y+=points[0].centreShift.y*scale;
 }
 return {points,centre,apex};
}
// Lookup ownership is independent of the Canvas painter. Keep the undirected
// first-authored-record semantics from sceneRelationshipIndex().
function sceneRelationship(relationshipsByNode,a,b){
 return relationshipsByNode.get(a.n)?.get(b.n);
}
function sceneEdgeClearances(points,relationshipsByNode,space,cameraZoom,scale,detail,coreAlpha){
 return points.map((a,index)=>{
  const b=points[(index+1)%points.length];
  const record=sceneRelationship(relationshipsByNode,a,b);
  if(!record||!links||detail<=0||coreAlpha<=0||space==='root'||typeof Path2D==='undefined')return 0;
  const length=Math.hypot(b.x-a.x,b.y-a.y);
  if(length<48||!relationGlyphPaths(record.label))return 0;
  return relationGlyphRadius(length,cameraZoom*scale)*1.12;
 });
}
// AI CONTRACT: top-level scene compositor and hit-registration owner.
// k selects a semantic space; camera is the production camera object.
// opts.override supplies already projected points; otherwise coords(k,camera)
// projects the canonical geometry. opts.scale/at are screen-space composition
// transforms, not additional world-space camera rotations.
// interactive controls hit registration; alpha/labelAlpha control visibility.
// Keep visible geometry and registered hit targets aligned across camera
// motion, reduced-motion output, Gallery transport and OBS presentation.
function drawScene(k, camera, opts = {}) {
    const {
        alpha = 1,
        scale = 1,
        at = origin(),
        interactive = false,
        detail = 1,
        exclude = null,
        glow = 0,
        coreWidth = 2.1,
        override = null,
        labelAlpha = 1,
        parentSurface = .18,
        coreAlpha = 1,
        departAlpha = 0
    } = opts;
    const {points:pts,centre,apex}=prepareSceneGeometry(k,camera,scale,at,override);
    ctx.save();
    ctx.globalAlpha *= alpha;
    const localEdgeHits = [], labelItems = [];
    const relationshipsByNode = sceneRelationshipIndex(data[k].relationships);
    const edgeClearances=sceneEdgeClearances(pts,relationshipsByNode,k,camera.zoom,scale,detail,coreAlpha);
    // The geometry clip is balanced below before label layout and hit targets.
    ctx.save();clipVisualGeometry();
    // The same three coloured edges are present in the miniature portal and in the expanded scene.
    if (!camera.xray && detail > 0) {
        ctx.save();
        ctx.globalAlpha *= detail;
        const faces = pts.map((p, i) => [apex, p, pts[(i + 1) % pts.length]]).sort((a, b) => b.reduce((s, p) => s + p.z, 0) - a.reduce((s, p) => s + p.z, 0));
        for (const f of faces) {
            polygon(f);
            ctx.fillStyle = f[1].color + '08';
            ctx.fill();
            ctx.strokeStyle = '#91afc95c';
            ctx.lineWidth = 1;
            // The face's base is also a relationship edge: respect its glyph
            // clearance rather than redrawing a continuous line over the art.
            // Each face is constructed from an adjacent authored edge.
            // Resolve its clearance using the same edge order as triangleCore().
            const edgeIndex=pts.indexOf(f[1]);
            ctx.beginPath();ctx.moveTo(f[0].x,f[0].y);ctx.lineTo(f[1].x,f[1].y);
            ctx.moveTo(f[0].x,f[0].y);ctx.lineTo(f[2].x,f[2].y);
            for(const [from,to] of relationshipEdgeSegments(f[1],f[2],edgeClearances[edgeIndex]||0)){
                ctx.moveTo(from.x,from.y);ctx.lineTo(to.x,to.y);
            }
            ctx.stroke();
        }
        ctx.restore();
    }
    // Preserve parent connections beneath transparent, rotating child outlines.
    if(coreAlpha>0){ctx.save();ctx.globalAlpha*=coreAlpha;triangleCore(pts, displayConceptColour(k), { glow, width: coreWidth, surface: parentSurface,edgeClearances });ctx.restore();}
    if (detail > 0) {
        ctx.save();
        ctx.globalAlpha *= detail;
        for (let i = 0; i < pts.length; i++) {
            const a = pts[i], b = pts[(i + 1) % pts.length], mx = (a.x + b.x) / 2, my = (a.y + b.y) / 2, dx = mx - centre.x, dy = my - centre.y, d = Math.hypot(dx, dy) || 1;
            const record=sceneRelationship(relationshipsByNode,a,b);
            if(!record)continue;
            const label=record.label,displayLabel=k==='Thoughts'?(thoughtsVisual.relationLabels[label]||label):label,fs=W<500?10:12;
            const hot=hoverRelation===label||selectedRelation===label||triangleKeySelection==='relation:'+label;
            // Paint selection underneath the glyph so no highlight crosses its strokes.
            if (selectedRelation === label || hoverRelation === label) {
                ctx.save();
                ctx.globalAlpha *= selectedRelation === label ? .92 : .58;
                ctx.strokeStyle = selectedRelation === label ? '#f4fbff' : '#9ddcf5';
                ctx.lineWidth = selectedRelation === label ? 4.2 : 3.2;
                ctx.lineCap = 'round';
                ctx.shadowColor = '#b7e7ff';
                ctx.shadowBlur = selectedRelation === label ? 13 : 8;
                for(const [from,to] of relationshipEdgeSegments(a,b,edgeClearances[i])){ctx.beginPath();ctx.moveTo(from.x,from.y);ctx.lineTo(to.x,to.y);ctx.stroke();}
                ctx.restore();
            }
            const tile=k==='Thoughts'&&label==='Discrepancy'?drawThoughtsProductTile(a,b,hot,camera.zoom*scale):drawRelationGlyph(k,record,a,b,hot,camera.zoom*scale);
            if(interactive&&tile)localEdgeHits.push({...tile,label,a:record.a,b:record.b,p1:a,p2:b,keyboardVisible:true});
            // Continuous outward displacement, including edge-on orientations.
            const norm=Math.sqrt(dx*dx+dy*dy+16);
            const lx=mx+dx/norm*24,ly=my+dy/norm*24;
            labelItems.push({id:'edge:'+label,kind:'edge',label:displayLabel,offset:tile?tile.hh+13:13,fs,weight:500,x:lx,y:ly,ax:mx,ay:my,color:'#a2bbd2',visible:links,record,p1:a,p2:b});

        }
        const sorted = [...pts].sort((a, b) => b.z - a.z);
        for (const p of sorted)
            if (p.n !== exclude) {
                ctx.save();
                if (scale < .55 || scale > 1) {
                    const r = scale > 1 ? scale : clamp(scale / .55, .2, 1);
                    ctx.translate(p.x, p.y);
                    ctx.scale(r, r);
                    ctx.translate(-p.x, -p.y);
                }
                node(p, p.n, interactive && (p.n === hover || p.n === selected));
                ctx.restore();
            }
        for (const p of pts) {
            // The entered concept's name leaves with the other names instead of vanishing on the first frame.
            const departing=p.n===exclude;
            if(departing&&departAlpha<=.001)continue;
            const dx=p.x-centre.x,dy=p.y-centre.y,d=Math.max(Math.hypot(dx,dy),1);
            const fs=W<500?15:19;
            // Smooth radial offset: no sign branch at the horizontal axis.
            labelItems.push({
                id: 'node:' + p.n,
                kind: 'node',
                departing,
                label: p.n,
                fs,
                weight: 600,
                x: p.x + dx / Math.sqrt(dx * dx + dy * dy + 16) * 24,
                y: p.y + dy / Math.sqrt(dx * dx + dy * dy + 16) * 44,
                ux: dx / d,
                uy: dy / d,
                ax: p.x,
                ay: p.y,
                color: p.color,
                visible: true,
                p
            });
        }
        ctx.restore(); // detail geometry
        ctx.restore(); // geometry clip
        ctx.save();ctx.globalAlpha *= detail*labelAlpha;
        // Place stable labels and retain their exact hit boxes.
        if(k==='Thoughts'){
            const portal=pts.find(p=>p.n==='Ought')?.portalPoints;
            const relation=labelItems.find(a=>a.id==='edge:Discrepancy');
            if(portal?.length&&relation)relation.avoidPortal=portal;
        }
        const placed=layoutSceneLabels(k,labelItems);
        if (interactive) registerSceneLabelHits(placed, localEdgeHits);
        for(const a of placed)if(a.visible){
            if(!a.departing){renderSceneLabel(a);continue;}
            ctx.save();ctx.globalAlpha*=Math.min(1,departAlpha/Math.max(labelAlpha,1e-6));renderSceneLabel(a);ctx.restore();
        }
        ctx.restore();
    } else ctx.restore();
    ctx.restore();
    if (interactive) {
        hit = pts;
        edgeHit = localEdgeHits;
    }
    return pts;
}

