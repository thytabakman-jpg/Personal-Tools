/* Authored thoughts-product artwork and its rendering helpers. */
// === Thoughts product tile and space ===
// Shared by paint, clearance and reverse travel.
function thoughtsProductTileRadius(length,zoomFactor=1){
 const v=triangleVisualDefinitions['Thoughts.ProductSpace'];
 return clamp(
  Math.min(length*v.tileFraction,sceneScale()*v.sceneFraction*zoomFactor),
  v.minRadius*zoomFactor,v.maxRadius*zoomFactor
 );
}
function drawThoughtsProductTile(a,b,hot=false,zoomFactor=a.sceneCamera?.zoom??1){
  const length=Math.hypot(b.x-a.x,b.y-a.y);
  if(length<60)return null;
  const at={x:(a.x+b.x)/2,y:(a.y+b.y)/2};
  const v=triangleVisualDefinitions['Thoughts.ProductSpace'];
  const r=thoughtsProductTileRadius(length,zoomFactor),c=thoughtsVisual.anchors;
  const tilt=reduced?0:Math.sin(isGyroPhase*.8)*v.wobbleDegrees*Math.PI/180;
  ctx.save();const inheritedAlpha=ctx.globalAlpha;ctx.translate(at.x,at.y);ctx.rotate(tilt);
  ctx.shadowColor = c.Ought;
  ctx.shadowBlur = hot ? v.hotGlow : v.glow;
  ctx.strokeStyle = c.Ought;
  ctx.lineWidth = hot ? 2 : 1.4;
  ctx.strokeRect(-r, -r, 2 * r, 2 * r);
  ctx.shadowBlur = 0;
  ctx.fillStyle='#0a1525';ctx.globalAlpha*=.92;ctx.fillRect(-r,-r,2*r,2*r);
  ctx.globalAlpha=inheritedAlpha;
  const phase=relationMotion('Discrepancy',motionSeconds()).phase;
  const emphasis=reduced?0:motionEnvelope(phase,.25,.40,.70,.94);
  ctx.fillStyle=c.Ought;ctx.globalAlpha=inheritedAlpha*(.35+.19*emphasis);ctx.fillRect(-r,-r,r,r);
  ctx.fillStyle=c.Is;ctx.globalAlpha=inheritedAlpha*(.35+.19*emphasis);ctx.fillRect(0,0,r,r);
  if(!reduced){
   // Trace the mismatch-cell borders after comparison inputs arrive; truth values stay fixed.
   const progress=motionRamp(phase,.28,.62),fade=1-motionRamp(phase,.76,1);
   for(const [x,y,colour] of [[-r,-r,c.Ought],[0,0,c.Is]]){
    const corners=[[x,y],[x+r,y],[x+r,y+r],[x,y+r],[x,y]];
    ctx.strokeStyle=colour;ctx.globalAlpha=inheritedAlpha*fade;ctx.lineWidth=2.3;
    ctx.beginPath();ctx.moveTo(x,y);
    for (let n = 0; n < 4; n++) {
     const t = clamp(progress * 4 - n, 0, 1);
     if (!t) break;
     ctx.lineTo(
      corners[n][0] + (corners[n + 1][0] - corners[n][0]) * t,
      corners[n][1] + (corners[n + 1][1] - corners[n][1]) * t
     );
    }
    ctx.stroke();
   }
  }
  ctx.globalAlpha=inheritedAlpha;ctx.strokeStyle=c.Ought;ctx.lineWidth=1.1;ctx.strokeRect(-r,-r,2*r,2*r);
  ctx.beginPath();ctx.moveTo(-r,0);ctx.lineTo(r,0);ctx.moveTo(0,-r);ctx.lineTo(0,r);ctx.stroke();ctx.restore();
  return {...at,tw:r*1.12,hh:r*1.12,angle:0,visible:true};
}
function thoughtsProductRadius(){
  const b=labelBands();return Math.max(15,Math.min((W-108)/4,(b.clipBottom-b.clipTop-100)/4,110));
}
function drawThoughtsProductSpace(camera){
  const o=origin(camera),r=thoughtsProductRadius()*camera.zoom,size=2*r;
  const x=o.x-size,y=o.y-size,c=thoughtsVisual.anchors;
  ctx.save();
  text('Is × Ought',o.x,y-30,W<500?14:19,'#eef5ff',650);
  for(let n=0;n<2;n++)for(let d=0;d<2;d++){
    const xx=x+d*size,yy=y+(1-n)*size;
    const active=Boolean(d)===thoughtsProductState.is&&Boolean(n)===thoughtsProductState.ought;
    const colour=d===n?'#91ABC8':n?c.Ought:c.Is;
    ctx.save();ctx.globalAlpha=active?.25:.07;ctx.fillStyle=colour;ctx.fillRect(xx,yy,size,size);ctx.restore();
    ctx.strokeStyle=colour;ctx.lineWidth=active?2.5:1;ctx.strokeRect(xx,yy,size,size);
    const fs=Math.min(W<500?11:14,size/7.8);
    text(d===n?(d?'Both true':'Both false'):'Counterexample',xx+r,yy+r-(d===n?0:7),fs,'#eef5ff',600);
    if(d!==n)text(n?'Ought → Is':'Is → Ought',xx+r,yy+r+9,fs,colour);
    if(active){ctx.fillStyle=colour;ctx.beginPath();ctx.arc(xx+r,yy+size*.2,4,0,2*Math.PI);ctx.fill();}
  }
  text('False',x+r,y+2*size+13,11);text('True',x+3*r,y+2*size+13,11);
  text('True',x-21,y+r,11);text('False',x-21,y+3*r,11);
  text('Is',o.x,y+2*size+30,15,c.Is,650);
  ctx.save();ctx.translate(x-42,o.y);ctx.rotate(-Math.PI/2);text('Ought',0,0,15,c.Ought,650);ctx.restore();
  text('Under coordinate separation and joint realizability',o.x,y+2*size+46,Math.min(10,W/39),'#dce9f7');
  ctx.restore();
  hit=[];edgeHit=[];
}

// Dimensional semantic spaces: axes, caption fades, spatial attachment and hit geometry.
