/*
 * AI architecture map: runtime/labels.js
 * Purpose: Shared projected relationship label layout.
 * Entry points: uprightEdgeLabel, sceneLabelHalfWidth, layoutSceneLabels and renderSceneLabel.
 * Dependencies: Geometry supplies projected edges; canvas text metrics and the Full Map use label placement and orientation.
 * Invariant: Keep text upright, font-cache invalidation correct and label visibility independent of ordinary camera rotation.
 * Loaded into the Triangle bundle in manifest order; do not move declarations across modules.
 */
/* ===== runtime/labels.js ===== */
/* Label placement and orientation. Shared by the canvas renderer and Full Triangle SVG. */
// Relationship words follow their projected edge and retain the upright correction.
// Rotation alone must not hide a label: the former vertical-angle fade was
// intended to conceal end-over-end flips, not ordinary triangle motion.
function uprightEdgeLabel(raw){
    const horizontal=Math.cos(raw),vertical=Math.sin(raw);
    const horizontalSign=Math.sign(horizontal)||1;
    const angle=Math.atan2(vertical,Math.abs(horizontal))*horizontalSign;
    return {angle,opacity:1};
}
// Label width depends on text and the resolved canvas font, not the camera angle.
// Bound storage and invalidate after font loads so measurements remain exact.
const sceneLabelWidths=new Map();
const clearSceneLabelWidths=()=>sceneLabelWidths.clear();
document.fonts?.addEventListener('loadingdone',clearSceneLabelWidths);
document.fonts?.addEventListener('loadingerror',clearSceneLabelWidths);
function sceneLabelHalfWidth(a){
    ctx.font=`${a.weight} ${a.fs}px system-ui`;
    const key=JSON.stringify([ctx.font,a.label]);
    if(!sceneLabelWidths.has(key)){
        if(sceneLabelWidths.size>=256)sceneLabelWidths.delete(sceneLabelWidths.keys().next().value);
        sceneLabelWidths.set(key,ctx.measureText(a.label).width/2+4);
    }
    return sceneLabelWidths.get(key);
}
// Project a rotated label rectangle onto the screen axes for both portal
// avoidance and viewport clipping. This is geometry only, not a paint step.
function rotatedLabelExtent(a){
    const co=Math.abs(Math.cos(a.angle||0)),si=Math.abs(Math.sin(a.angle||0));
    return {extentX:co*a.tw+si*a.hh,extentY:si*a.tw+co*a.hh};
}
// Portal clearance is a reusable constraint on projected label bounds,
// not an alternate scene-specific positioning engine.
function applySceneLabelPortalClearance(a){
    if(a.avoidPortal?.length){
        const {extentX,extentY}=rotatedLabelExtent(a);
        const portalXs=a.avoidPortal.map(p=>p.x),portalYs=a.avoidPortal.map(p=>p.y);
        const x0=Math.min(...portalXs)-6-extentX;
        const x1=Math.max(...portalXs)+6+extentX;
        const y0=Math.min(...portalYs)-6-extentY;
        const y1=Math.max(...portalYs)+6+extentY;
        // Find the nearest available centre in the viewport outside the
        // expanded portal envelope; preserve edge orientation and avoid
        // trading an overlap for an offscreen relationship label.
        const left=extentX+3,right=W-extentX-3;
        const top=extentY+3,bottom=H-extentY-3;
        if(left<=right&&top<=bottom){
            const x=a.x,y=a.y,candidates=[];
            const offer=(loX,hiX,loY,hiY)=>{
                if(loX>hiX||loY>hiY)return;
                const cx=clamp(x,loX,hiX),cy=clamp(y,loY,hiY);
                candidates.push({x:cx,y:cy,d:(cx-x)**2+(cy-y)**2});
            };
            offer(left,Math.min(right,x0),top,bottom);
            offer(Math.max(left,x1),right,top,bottom);
            offer(left,right,top,Math.min(bottom,y0));
            offer(left,right,Math.max(top,y1),bottom);
            if(candidates.length){
                candidates.sort((p,q)=>p.d-q.d);
                a.x=candidates[0].x;a.y=candidates[0].y;
            }else{a.x=clamp(x,left,right);a.y=clamp(y,top,bottom);}
        }
    }
}
function layoutSceneLabels(k,items,clipBounds={clipTop:0,clipBottom:H},anchorCentre=null){
    const visible=items.filter(a=>a.visible);
    const initiallyVisible=new Set(visible);
    const nodes=visible.filter(a=>a.kind==='node');
    // Arithmetic mean of visible vertex anchors; no visible nodes gives (0,0).
    const anchorCount=Math.max(1,nodes.length);
    const centre=anchorCentre||{
        x:nodes.reduce((sum,a)=>sum+a.ax,0)/anchorCount,
        y:nodes.reduce((sum,a)=>sum+a.ay,0)/anchorCount
    };
    for(const a of visible){
        a.tw=sceneLabelHalfWidth(a);
        a.hh=a.fs*.60+3;
        if(a.kind==='edge'&&a.p1&&a.p2){
            // The midpoint and outward radial offset are derived from the same edge.
            // On a regular triangle this is the edge normal; under projection it remains
            // tied to the same relationship rather than jumping between independent rows.
            const ex=a.p2.x-a.p1.x,ey=a.p2.y-a.p1.y;
            const orientation=uprightEdgeLabel(Math.atan2(ey,ex));
            const dx=a.ax-centre.x,dy=a.ay-centre.y,d=Math.hypot(dx,dy)||1;
            const radialX=dx/d,radialY=dy/d;
            const radialOffset=a.offset??13;
            a.angle=orientation.angle;
            a.x=a.ax+radialX*radialOffset;
            a.y=a.ay+radialY*radialOffset;
            a.opacity=orientation.opacity;
            // Keep the Normative relation label attached to its edge while
            // respecting the actual projected Four/Twelve portal envelope.
            applySceneLabelPortalClearance(a);

            // Preserve the requested visibility; angle is not a hiding condition.
            continue;
        }
        // Vertex names stay horizontal and move continuously with their vertex.
        // Unlike a top/bottom branch, the radial vector has no sign-change jump.
        const dx=a.ax-centre.x,dy=a.ay-centre.y,d=Math.hypot(dx,dy,3),ux=dx/d,uy=dy/d;
        // Project the label rectangle onto the softened radial vector: |ux|·halfWidth + |uy|·halfHeight.
        const projectedHalfExtent=Math.abs(ux)*a.tw+Math.abs(uy)*a.hh;
        const gap=14;
        a.x=a.ax+ux*(projectedHalfExtent+gap);
        a.y=a.ay+uy*(projectedHalfExtent+gap);
        a.angle=0;a.opacity=1;
    }
    // Constrain visible anchors' labels to the viewport without hiding them.
    for(const a of visible){
        if(a.avoidPortal?.length||a.ax<0||a.ax>W||a.ay<0||a.ay>H)continue;
        const {extentX:ex,extentY:ey}=rotatedLabelExtent(a);
        if(W>2*ex+6)a.x=clamp(a.x,ex+3,W-ex-3);
        const band=clipBounds;
        if(band.clipBottom-band.clipTop>2*ey+6)a.y=clamp(a.y,band.clipTop+ey+3,band.clipBottom-ey-3);
    }
    return [...visible,...items.filter(a=>!initiallyVisible.has(a)).map(a=>({...a,tw:0,hh:0,angle:0,opacity:0}))];
}
function renderSceneLabel(a,leaderOnly=false){
    if(leaderOnly||a.visible===false||a.opacity<.015)return;
    ctx.save();ctx.globalAlpha*=a.opacity??1;ctx.translate(a.x,a.y);ctx.rotate(a.angle||0);
    text(a.label,0,0,a.fs,a.color||(a.kind==='node'?'#eef5ff':'#d9e7f7'),a.weight);ctx.restore();
}



// Terminal objects use the same radial positioning, width measurement,
// viewport constraints and upright Canvas painter as the triangle.
// Coordinates are already projected through the canonical terminal camera.
function renderProjectedObjectLabel(label,anchor,centre,fs,color,weight=600){
    const item={kind:'node',label,fs,weight,ax:anchor.x,ay:anchor.y,color,visible:true};
    const placed=layoutSceneLabels('terminal',[item],undefined,centre)[0];
    renderSceneLabel(placed);
    return placed;
}
