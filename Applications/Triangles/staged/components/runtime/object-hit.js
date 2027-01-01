/*
 * AI architecture map: runtime/object-hit.js
 * Purpose: Canvas object and relationship hit testing.
 * Entry points: pointSegmentDistance, detailVertexAt, portalFaceHit, find and findRelation.
 * Dependencies: Geometry registers screen-projected vertices and edges; input dispatches clicks through these hit tests.
 * Invariant: Preserve stable object IDs, portal face containment and distance thresholds; do not use world-space distances for pointer hits.
 * Loaded into the Triangle bundle in manifest order; do not move declarations across modules.
 */
/* Canvas hit testing: geometry supplies positions and stable IDs;
   input events ask this module which object or relationship was hit. */
// === Geometric hit-test primitives ===
// Exact closest-point distance to a finite segment, including zero-length segments.
function pointSegmentDistance(q,a,b){
    const dx=b.x-a.x,dy=b.y-a.y;
    const qx=q.x-a.x,qy=q.y-a.y;
    // Orthogonal projection of q-a onto b-a, clamped to the finite segment.
    const lengthSquared=dx*dx+dy*dy;
    const dotProduct=qx*dx+qy*dy;
    const closestParameter=clamp(dotProduct/(lengthSquared||1),0,1);
    // For a zero-length segment the displacement is zero, so the closest point is a.
    return Math.hypot(qx-closestParameter*dx,qy-closestParameter*dy);
}
function inLabel(q,l){
    if(!l||l.visible===false)return false;
    const dx=q.x-l.x,dy=q.y-l.y,c=Math.cos(l.angle||0),s=Math.sin(l.angle||0);
    return Math.abs(dx*c+dy*s)<=l.tw&&Math.abs(-dx*s+dy*c)<=l.hh;
}

// === Detail vertex registration and lookup ===
let detailVertexHits=[];
function clearDetailVertices(){detailVertexHits=[];}
function registerDetailVertices(points,keys){
    if(points.length!==keys.length)throw Error('detail vertex identity count mismatch');
    // The i-th point belongs to the i-th key; only registered identities are eligible.
    for(let i=0;i<points.length;i++){
        const key=keys[i];
        if(detailRecord(key)){
            const point=points[i];
            detailVertexHits.push({x:point.x,y:point.y,key});
        }
    }
}
function detailVertexAt(q,anchor){
    // First Euclidean minimum among vertices whose parent is anchor and distance is < 16 px.
    const hitRadius=16;
    let closestKey=null,closestDistance=hitRadius;
    for(const p of detailVertexHits){
        if(detailRecord(p.key)?.parent!==anchor)continue;
        const distance=Math.hypot(q.x-p.x,q.y-p.y);
        if(distance<closestDistance){
            closestDistance=distance;
            closestKey=p.key;
        }
    }
    return closestKey;
}

// === Object hit resolution ===
// Inspect a projected portal as an ordered polygon. Keep face containment
// and proximity independent so edge-on portals remain selectable.
function portalFaceHit(q,pts){
    const sides=pts.map((a,i)=>[a,pts[(i+1)%pts.length]]);
    const signedDoubleArea=(a,b,c)=>(b.x-a.x)*(c.y-a.y)-(b.y-a.y)*(c.x-a.x);
    const faceDoubleArea=pts.slice(1,-1).reduce((sum,a,i)=>sum+signedDoubleArea(pts[0],a,pts[i+2]),0);
    const sideSigns=sides.map(([a,b])=>signedDoubleArea(a,b,q));
    const hasArea=Math.abs(faceDoubleArea)>1;
    const inFace=hasArea && (sideSigns.every(v=>v>=0)||sideSigns.every(v=>v<=0));
    const edgeDistance=Math.min(...sides.map(([a,b])=>pointSegmentDistance(q,a,b)));
    return {inFace,edgeDistance};
}

// Resolve object and relationship hits using the current rendered geometry.
function find(q) {
    const bounds=labelBands();
    if(!activeDetail()){if(q.y>=bounds.clipTop&&q.y<=bounds.clipBottom){const vertex=detailVertexAt(q,current());if(vertex)return vertex;}}
    for(const p of hit){const l=p.label;if(l&&Math.abs(q.x-l.x)<=l.tw&&Math.abs(q.y-l.y)<=l.hh)return p.n;}
    if(edgeHit.some(e=>inLabel(q,e)))return null;
    if(q.y<bounds.clipTop||q.y>bounds.clipBottom)return null;
    if(current()==='Feelings'&&feelingsMode==='pad'){
        // Argmin of axis-segment distance, excluding the central disc and distant axes.
        let nearest=null,closestDistance=14;
        for(const p of hit){
            if(!p.axisEnds||Math.hypot(q.x-p.axisCentre.x,q.y-p.axisCentre.y)<15)continue;
            const [a,b]=p.axisEnds,distance=pointSegmentDistance(q,a,b);
            if(distance<closestDistance){closestDistance=distance;nearest=p.n;}
        }
        return nearest;
    }
    let best = null, dist = Infinity;
    for (const p of hit) {
        const anchor=p.terminalHit||p;
        const d = Math.hypot(anchor.x - q.x, anchor.y - q.y), l = p.label, lab = l && Math.abs(q.x - l.x) < l.tw + 6 && Math.abs(q.y - l.y) < l.fs;
        const r = p.portalPoints ? Math.max(32, ...p.portalPoints.map(v => Math.hypot(v.x - p.x, v.y - p.y))) + 5 : Math.max(32,(anchor.r||0)+5);
        let score=d, inside=d<r||lab;
        if((geometryMode==='perpendicular'||p.n==='Ought') && p.portalPoints?.length>=3){
            const {inFace,edgeDistance}=portalFaceHit(q,p.portalPoints);
            score=inFace?0:Math.min(d,edgeDistance);inside=inFace||edgeDistance<17||d<22||lab;
        }
        if (inside && score < dist) {
            best = p.n;
            dist = score;
        }
    }
    return best;
}
// === Relationship hit resolution ===
function findRelation(q) {
    let best=null,dist=Infinity;
    const bounds=labelBands(),withinGeometry=q.y>=bounds.clipTop&&q.y<=bounds.clipBottom;
    for(const e of edgeHit){
        const d=pointSegmentDistance(q,e.p1,e.p2);
        const labelHit=inLabel(q,e);
        const score=labelHit?0:d;
        const eligible=labelHit||(withinGeometry&&d<14);
        if(eligible&&score<dist){best=e.label;dist=score;}
    }
    return best;
}
