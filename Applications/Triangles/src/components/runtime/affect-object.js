/* Authored affect artwork and shared geometry. */
// === Affect layout and lens anchors ===
// Distinct bands for the continuum, alternative model, and contextual lenses.
function affectStageLayout(at = origin(view()), scale = 1) {
    const safeHeight = Math.max(1, H - 112);
    const top = 64;
    const base = origin();
    const point = (x, y) => ({
        x: at.x + (x - base.x) * scale,
        y: at.y + (y - base.y) * scale
    });
    const bandWidth = Math.min(W * .48, 250);
    const bandHeight = Math.min(safeHeight * .25, Math.max(45, W * .24));
    const band = point(W * .5 - bandWidth / 2, top + .34 * safeHeight);
    const radius = Math.max(9, Math.min(18, W * .045, safeHeight * .05));
    const lensRadius = radius * scale;
    const labelHalf = (W < 500 ? 11 : 13) * .6 + 4;
    const lensY = Math.min(top + .83 * safeHeight, labelBands().clipBottom - radius - 12 - labelHalf - 2);
    return {
        axis: point(W * .5, top + .14 * safeHeight),
        b: {...band, w: bandWidth * scale, h: bandHeight * scale},
        heading: point(W * .5, lensY).y - lensRadius - 14 * scale,
        lenses: [.2, .5, .8].map(x => ({...point(W * x, lensY), r: lensRadius}))
    };
}
// === Shared affect rating coordinate conversion ===
function valenceBLayout(at = origin(view()), scale = view().zoom) {
    return affectStageLayout(at, scale).b;
}
// Model B uses the same affine coordinate map for painting and pointer input.
function valenceBPoint(bounds, pleasant, unpleasant) {
    return {
        x: bounds.x + bounds.w * (.5 + VALENCE_B_OCCUPANCY * (pleasant - .5)),
        y: bounds.y + bounds.h * (.5 - VALENCE_B_OCCUPANCY * (unpleasant - .5))
    };
}
function valenceBRatings(bounds, point) {
    return {
        pleasant: Math.round(100 * clamp(
            .5 + (point.x - bounds.x - bounds.w / 2) / (bounds.w * VALENCE_B_OCCUPANCY), 0, 1
        )),
        unpleasant: Math.round(100 * clamp(
            .5 - (point.y - bounds.y - bounds.h / 2) / (bounds.h * VALENCE_B_OCCUPANCY), 0, 1
        ))
    };
}
// === Affect lens anchors and drawing ===
// Lens names and model captions are positioned here, separately from the
// shared scene labels in labels.js.
function affectLensAnchors(k,at=origin(view()),scale=1){
 const layout=affectStageLayout(at,scale);
 return data[k].nodes.map((n,j)=>({...layout.lenses[j],n,color:displayConceptColour(n)}));
}
function drawAffectLenses(k,{at=origin(view()),scale=1,alpha=1,interactive=false,exclude=null,labelAlpha=1}={}){
 const layout=affectStageLayout(at,scale),pts=affectLensAnchors(k,at,scale);
 ctx.save();ctx.globalAlpha*=alpha;
 ctx.save();ctx.globalAlpha*=labelAlpha;
 text('Related lenses · not axes',at.x,layout.heading,Math.max(8,Math.min(12,11*scale)),'#a3b9d1',500);
 ctx.restore();
 for(const q of pts){
  if(q.n===exclude)continue;
  terminalGlyph(q.n,q,q.r,0);
  q.terminalHit={x:q.x,y:q.y,r:q.r};
  const fs=Math.max(8,Math.min(14,(W<500?11:13)*scale)),y=q.y+q.r+12*scale;
  ctx.save();ctx.globalAlpha*=labelAlpha;text(q.n,q.x,y,fs,'#eef5ff',600);ctx.restore();
  ctx.font='600 '+fs+'px system-ui';
  q.label={x:q.x,y,tw:ctx.measureText(q.n).width/2+5,hh:fs*.6+4,fs};
 }
 ctx.restore();
 if(interactive)hit.push(...pts.filter(q=>q.n!==exclude));
 return pts;
}
// === Affect alternative model coordinates and rendering ===
const VALENCE_B_OCCUPANCY=.82;
// A and B are native geometry, not embedded Learning Companion cards.
// The second point is a single illustrative state, never a second control marker.
const affectModelBSpecs={
 Valence:{a:'Bipolar',b:'Separate positive and negative ratings',x:'Pleasantness',y:'Unpleasantness'},
 Arousal:{a:'Activation',b:'Energetic and tense arousal',x:'Energy',y:'Tension'},
 Dominance:{a:'Perceived control',b:'Actual vs perceived control',x:'Actual control',y:'Perceived control'}
};

function drawAffectModelB(k,alpha=1,at=origin(view()),scale=view().zoom,labelAlpha=1,formation=1,drawAxes=true){
 const spec=affectModelBSpecs[k];if(!spec)return;
 const base=origin(),layout=affectStageLayout(base,1);
 const {x,y,w,h}=layout.b,bounds={x,y,w,h},cx=x+w/2,cy=y+h/2;
 const val=k==='Valence',ar=k==='Arousal';
 const {x:xcol,y:ycol}=affectModelBAxisColours(k);
 ctx.save();ctx.globalAlpha*=alpha;
 ctx.translate(at.x,at.y);ctx.scale(scale,scale);ctx.translate(-base.x,-base.y);
 // Unfold the independent second rating from the Model A continuum. At zero
 // formation the comparison occupies one line; at one it has its full 2D
 // geometry. The same transform carries the axes, marker and their captions.
 const unfold=Math.max(1e-6,clamp(formation,0,1));
 ctx.translate(layout.axis.x,layout.axis.y);ctx.scale(1,unfold);ctx.translate(-layout.axis.x,-layout.axis.y);
 // Keep each label attached to its transformed anchor, but cap screen-space
 // type and outline size at the settled size. Fade parent labels with the dive.
 const modelLabel=(value,x,y,size=14,colour='#eaf3ff',weight=500)=>{
  if(labelAlpha<=.001)return;
  ctx.save();ctx.globalAlpha*=labelAlpha;ctx.translate(x,y);
  // Preserve label proportions through the vertical axis-unfold transform.
   // Cap the text at its settled size so zoom does not crowd the controls.
   const cap=1/Math.max(1,scale);ctx.scale(cap,cap/unfold);
  text(value,0,0,size,colour,weight);ctx.restore();
 };
 // Model A enters vertically from above the viewport while the existing
 // camera and axis choreography remain untouched. The offset is expressed
 // in screen space, then converted into the label's transformed coordinates.
 const modelAProgress=ease(clamp((formation-.12)/.88,0,1));
 const modelAFinalY=layout.axis.y-26;
 const modelAScreenY=at.y+scale*(layout.axis.y+unfold*(modelAFinalY-layout.axis.y)-base.y);
 const modelAStartScreenY=-24;
 const modelAOffset=(modelAStartScreenY-modelAScreenY)*(1-modelAProgress)/Math.max(1e-12,scale*unfold);
 modelLabel('Model A · '+spec.a,layout.axis.x,modelAFinalY+modelAOffset,12,'#dce9f7');
 modelLabel((k==='Dominance'?'Model C · ':'Model B · ')+spec.b,cx,y-12,W<500?10:12,'#dce9f7');
 const low=valenceBPoint(bounds,0,0);
 const right=valenceBPoint(bounds,1,0);
 const top=valenceBPoint(bounds,0,1);
 const corner=valenceBPoint(bounds,1,1);
 if(!val){line(top,corner,ycol,xcol,1,.25);line(right,corner,xcol,ycol,1,.25);}
 if(drawAxes){line(low,right,xcol,xcol,1.7,.85);line(low,top,ycol,ycol,1.7,.85);
 affectAxisBulb(right,xcol,2);affectAxisBulb(top,ycol,2);}
 modelLabel('Low',low.x,low.y+14,10);modelLabel('High',right.x,right.y+14,10);
 modelLabel(spec.x,cx,low.y+30,11,xcol);
 modelLabel('High',top.x-20,top.y,10);modelLabel('Low',low.x-20,low.y,10);
 ctx.save();ctx.translate(low.x-38,cy);ctx.rotate(-Math.PI/2);modelLabel(spec.y,0,0,11,ycol);ctx.restore();
 // The affect demo uses a slower shared phase, independent of 3D rotation.
 // Holding a rating freezes this marker while shared terminal symbols keep moving.
 const {x:px,y:py}=affectModelBState(k,padPhase);
 const point=valenceBPoint(bounds,px,py);
 if(k==='Dominance'){
  // Equality and perception gap use the same affine map as the point.
  line(low,corner,xcol,ycol,1,.32);
  const equal=valenceBPoint(bounds,px,px);
  line(equal,point,'#DB9046','#DB9046',1.8,.76);
  const projected=valenceBPoint(bounds,0,py);
  line(projected,point,xcol,xcol,1,.26);
 }
 // Valence: high-high is vivid and soft, low-low dim and sharp; the two
 // evaluations remain separately encoded by position. Arousal: energy
 // controls luminosity and tension controls sharpness. Neither is valence.
 const magnitude=(px+py)/2;
 const brightness=val?magnitude:ar?px:.68;
 const softness=val?magnitude:ar?1-py:.40;
 const markerColour=affectAxisColour(ycol,xcol,(px-py)*.16);
 affectVivid(point,markerColour,brightness,softness,4.6);
 ctx.restore();
}
function drawValenceB(alpha=1){drawAffectModelB('Valence',alpha);}


