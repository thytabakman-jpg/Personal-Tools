/* AI navigation: production renderer ownership map
 * 1. Canvas sizing, native camera, perspective and terminal coordinate contract.
 * 2. Shared hull, alpha occupancy and drawing primitives.
 * 3. Portal geometry and triangle surface painting.
 * 4. Relationship glyph painting and stage scene composition.
 * 5. drawCurrent(): top-level scene/transition dispatch.
 *
 * Ownership boundary: semantic stage coordinates live in semantic-geometry.js;
 * reviewed terminal identities live in object-definitions.js; animation timing
 * lives in animation.js. Keep the single cameraVector/project authority here.
 * When changing an output, inspect the manifest order and Gallery/OBS consumers.
 */
/*
 * geometry.js | Native Canvas camera, geometry and scene renderer
 *
 * OWNERSHIP
 * - Canonical camera, projection and scene assembly for standalone Triangles
 *   and the shared Gallery; terminal artwork lives in named object files.
 * - Concatenated in src/manifest.json order; shares state, animation,
 *   semantic geometry and input/pad runtime bindings. No independent Gallery painter.
 * - Terminal artwork: named *-object.js files; object-definitions.js selects them.
 * - Terminal pedagogy: Applications/Triangles/Documentation/Terminal Object Audit.md.
 * - Build, tests and publication: Applications/Triangles/README.md.
 *
 * TERMINAL REVIEW CONTRACT
 * - All 27 canonical identities use reviewedTerminalGlyph in object-rendering.js; terminalGlyph
 *   retains only a generic fallback for identities outside that registry.
 * - terminalCoordinateContract owns XYZ projection, camera-space depth and
 *   intentional screen-aligned overlays. object-geometry.js owns terminal
 *   faces and loops; object-rendering.js composes route painting; do not reintroduce projectors.
 * - The canonical cases use authored XYZ geometry with screen-aligned labels.
 *   Possibility and Choice render XYZ indirectly through drawModalAlternatives.
 *   A projected line alone does not establish volumetric form: evaluate
 *   silhouette, occlusion, lighting and conceptual legibility in motion.
 * - Terminal semantic models: modalAlternativesModel and necessityContextsModel
 *   in object-geometry.js;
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
 * 4. drawCurrent -> node -> drawScene
 *    State-driven rendering dispatch, terminal presentation and scene assembly.
 * 5. visual-definitions.js: RELATION_GLYPH_PATHS -> animation.js:
 *    RELATION_MOTION -> relationGlyphFrame ->
 *    drawRelationGlyph -> sceneRelationshipIndex -> sceneEdgeClearances
 *    Relationship semantics, animation, depth presentation and clearances.
 * 6. registerSceneLabelHits -> sceneRelationshipIndex -> drawScene
 *    Label-hit registration, relationship lookup and scene composition.
 * For shared object models use object-geometry.js; fallback is in object-rendering.js
 * and follow its local AI navigation map.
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
// === Native camera and scene renderer ===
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
function terminalPortal(k, camera) {
    if (dimensionalSpaces.has(current())) {
        const lens = affectLensAnchors(current(), origin(camera), camera.zoom).find(q => q.n === k);
        if (lens) return {at: lens, r: lens.r};
    }
    if (current() === 'Is') {
        const point = isGyroAnchor(k, semanticProject('Is', camera, origin(camera), 1));
        if (point) return {at: point, r: terminalPortalRadius(point, camera.zoom)};
    }
    const point = coords(current(), camera).find(p => p.n === k);
    if (!point) return {at: origin(camera), r: terminalPortalRadius({}, camera.zoom)};
    const at = semanticAnchor(point);
    return {at, r: terminalPortalRadius(point)};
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
// Terminal composition and fallback are defined in object-rendering.js.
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

// === Regular scene: model preparation, hit registration and drawing ===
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
// The compositor consumes one consistent set of projected vertices.
function prepareSceneGeometry(space,camera,scale,anchor,override){
 const points=override||coords(space,camera).map(point=>transform(point,scale,anchor));
 const centre={
  x:points.reduce((sum,point)=>sum+point.x,0)/Math.max(1,points.length),
  y:points.reduce((sum,point)=>sum+point.y,0)/Math.max(1,points.length)
 };
 return {points,centre};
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
// Single responsibility: paintSceneNodes (scene composition helper).
function paintSceneNodes(pts,exclude,scale,interactive){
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
}

// Single responsibility: collectSceneNodeLabels (scene composition helper).
function collectSceneNodeLabels(pts,centre,exclude,departAlpha,labelItems){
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
}

// Single responsibility: paintSceneLabels (scene composition helper).
function paintSceneLabels(k,pts,labelItems,interactive,localEdgeHits,departAlpha,labelAlpha){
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
}
// Relationship painter owns edge highlights, glyphs and relationship-label candidates.
// Hit boxes and labels share the same projected endpoints as the coloured core.
function paintSceneRelationships(k,pts,centre,relationshipsByNode,edgeClearances,camera,scale,interactive,localEdgeHits,labelItems){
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
    const {points:pts,centre}=prepareSceneGeometry(k,camera,scale,at,override);
    ctx.save();
    ctx.globalAlpha *= alpha;
    const localEdgeHits = [], labelItems = [];
    const relationshipsByNode = sceneRelationshipIndex(data[k].relationships);
    const edgeClearances=sceneEdgeClearances(pts,relationshipsByNode,k,camera.zoom,scale,detail,coreAlpha);
    // The geometry clip is balanced below before label layout and hit targets.
    ctx.save();clipVisualGeometry();
    // Preserve parent connections beneath transparent, rotating child outlines.
    if(coreAlpha>0){ctx.save();ctx.globalAlpha*=coreAlpha;triangleCore(pts, displayConceptColour(k), { glow, width: coreWidth, surface: parentSurface,edgeClearances });ctx.restore();}
    if (detail > 0) {
        ctx.save();
        ctx.globalAlpha *= detail;
        paintSceneRelationships(k,pts,centre,relationshipsByNode,edgeClearances,camera,scale,interactive,localEdgeHits,labelItems);
        paintSceneNodes(pts,exclude,scale,interactive);
        collectSceneNodeLabels(pts,centre,exclude,departAlpha,labelItems);
        ctx.restore(); // detail geometry
        ctx.restore(); // geometry clip
        ctx.save();ctx.globalAlpha *= detail*labelAlpha;
        paintSceneLabels(k,pts,labelItems,interactive,localEdgeHits,departAlpha,labelAlpha);
        ctx.restore();
    } else ctx.restore();
    ctx.restore();
    if (interactive) {
        hit = pts;
        edgeHit = localEdgeHits;
    }
    return pts;
}

// === Thoughts discrepancy transition: owns its expansion and return frames ===
// Returns true only when this transition has painted the current frame.
function drawThoughtsDiscrepancyTransition(){
 if(current()==='Thoughts'&&(selectedRelation==='Discrepancy'||leafTransition?.key==='Discrepancy')){
  const camera=view(),o=origin(camera),a=leafTransition;
  const {raw,p:progress}=motionContainmentProgress(a);
  if(a?.direction==='out'&&raw>=1){leafTransition=null;drawAny(current(),camera,{interactive});return true;}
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
  return true;
 }
 return false;
}

// === Scene rendering dispatch (transition selection) ===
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
 if(drawThoughtsDiscrepancyTransition())return;
 if(leafTransition?.key&&graphLeaf(leafTransition.key)){drawLeafDive(leafTransition.key,interactive);return;}
 if(graphLeaf(selected)){drawLeafDive(selected,interactive);return;}
 drawAny(current(),view(),{interactive});if(interactive)drawReturnContext();
}

