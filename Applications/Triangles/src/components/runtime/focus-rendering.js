/* Canvas focus painting for keyboard selection and parent return.
 * Input owns selection state; this file paints the current geometry. */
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
