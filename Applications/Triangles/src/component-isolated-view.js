/* AI navigation: isolated view lifecycle
 * installTriangleIsolatedView(spec) is the single instance owner.
 * Inputs/state -> applyTime -> paintEdge/paintAxis/paintStage -> paint
 * -> setState and external playback controls.
 * setState accepts camera/rate; seek and step own time; state is diagnostic.
 * Runtime globals are scoped to the isolated iframe, not shared Gallery records.
 * Geometry and reviewed artwork are delegated to native runtime painters.
 * Keep instance camera offsets local; do not create a second glyph renderer.
 */
/* Native isolated component view (public Triangles and Gallery). No artwork, geometry paths or independent
 * painter definitions live here. It selects the existing canonical painters,
 * projects the viewing camera and drives the existing phase variables.
 * Installed only for an explicit isolated component request.
 */
function installTriangleIsolatedView(spec) {
  // === Inputs and instance state ===
  const {kind,space,name,record}=spec;
  const supportedKinds = new Set(['space','node','glyph','edge','axis','detail','group']);
  if (!supportedKinds.has(kind)) throw Error('Unsupported isolated component kind: '+kind);
  if (kind === 'edge' && (!record || !record.a || !record.b)) throw Error('Missing native relationship record');
  // Only relationship artwork is authored on a plane. Terminal node glyphs
  // contain native XYZ geometry and must retain their 3D camera projection.
  const planar=kind==='edge';
  // Preserve native XYZ projection for all non-edge component kinds.
  let time=0,rate=1,roll=0,orbitPitch=0;
  const canonicalRings=isGyroRings;
  // Camera offsets belong to this instance; the same native ring projection
  // applies them, including the disc, orbit, label and bead geometry.
  isGyroRings=radius=>canonicalRings(radius).map(r=>({...r,tilt:r.tilt+orbitPitch,yaw:r.yaw+yaw}));
  // === Timeline and shared phase bindings (components/runtime/animation.js) ===
  // Every isolated iframe owns its runtime globals; no gallery card shares this state.
  // Seek reconstructs these runtime phases from absolute time. Keep them in
  // step with advanceScenePhases in runtime/animation.js when changing motion.
  function applyTime(){
    const t=time;
    padPhase=t*AFFECT_DEMO_SPEED;
    isGyroPhase=t*SEMANTIC_PHASE_RATE;
    isGyroPrecession=t*.30;
    parentSpinAngle=motionAdvanceAngle(0,t,rotationSpeed);
    parentRockPhase=t*(.25+tumbleSpeed*.10)%(2*Math.PI);
    parentTumbleAngle=(20+8*motionRock())*Math.PI/180;
    childPhase=motionAdvanceAngle(0,t,childRotation);
    feelingsGyroSpinAngle=motionAdvanceAngle(0,t,-rotationSpeed*.80);
    feelingsGyroPrecessionAngle=t*.30%(2*Math.PI);
  }
  // The canonical frame loop still paints each frame; replace only its local
  // phase source so pause, seek and frame stepping cover every motion phase.
  advanceScenePhases=(dt)=>{
    if(spin)time+=dt/1000*rate;
    applyTime();
  };
  // === Object-specific dispatch helpers; native painters own the geometry ===
  function paintEdge(centre){
    const a={x:W*.12,y:centre.y,n:record.a},b={x:W*.88,y:centre.y,n:record.b};
    line(a,b,displayConceptColour(a.n),displayConceptColour(b.n),2,.92);
    if(space==='Thoughts'&&record.label==='Discrepancy')drawThoughtsProductTile(a,b,false,2.5);
    else if(space!=='root')drawRelationGlyph(space,record,a,b,false,2.5);
    text(a.n,a.x+12,a.y-24,11,displayConceptColour(a.n),600);
    text(b.n,b.x-12,b.y-24,11,displayConceptColour(b.n),600);
  }
  function paintAxis(centre){
    const direction=semanticSpec('Feelings').axes.find(a=>a.n===name).v;
    const frame=padFrame({yaw,pitch:orbitPitch,zoom:1.5,panX:0,panY:0},centre);
    const project=affectAttachSpatial(u=>frame(direction.map(x=>x*u)),name,frame);
    const queue=[];
    affectAxisPulse(project,name,affectAxisLineState(name,padPhase),1,1.5,true,queue);
    affectPaintList(queue);
  }
  function paintStage(centre,r,camera){
    const key=kind==='node'?name:space;
    if (!data[key]) throw Error('Unknown native stage: '+key);
    if(key==='Is')drawIsGyroscope(v=>({x:centre.x+v[0]*r,y:centre.y+v[1]*r,z:v[2]}));
    else if(key==='Feelings'&&feelingsMode==='pad')drawPAD({yaw,pitch:orbitPitch,zoom:1.3,panX:0,panY:0},false,1,centre);
    else drawAny(key,camera,{interactive:false,at:centre});
  }

  // === Component dispatch: canonical painters remain the sole artwork owners ===
  // Dispatch by native identity, never by a generic default scene.
  function paintComponent(centre,r,camera){
    if(kind==='glyph'||(kind==='node'&&!isNativeOughtGroup(name))){
      if(!reviewedTerminalGlyph(name,centre,r,1,ctx,camera))throw Error('No native terminal painter: '+name);
    }else if(kind==='edge'){
      paintEdge(centre);
    }else if(kind==='axis'){
      paintAxis(centre);
    }else if(kind==='detail'){
      oughtTerminalModel(name,centre,r,camera);
    }else if(kind==='group'||(kind==='node'&&space==='Ought'&&isNativeOughtGroup(name))){
      oughtExpandedGroup(name,{...centre,r:r*.9},camera,1,false);
    }else if(kind==='space'||kind==='node'){
      paintStage(centre,r,camera);
    }else{
      throw Error('No isolated painter for component kind: '+kind);
    }
  }

  // === Camera and paint dispatch (geometry.js, semantic-geometry.js, object-rendering.js) ===
  function paint(){
    hit=[];edgeHit=[];
    const centre={x:W/2,y:H/2};
    const r=Math.min(W,H)*.33;
    const camera={yaw,pitch:.91+orbitPitch,zoom:1,panX:0,panY:0};
    ctx.save();
    ctx.translate(centre.x+panX,centre.y+panY);
    ctx.scale(zoom,zoom);
    ctx.rotate(roll);
    if(planar){
      // Project the actual artwork plane; do not manufacture thickness.
      const project=v=>motionRotateVector(motionRotateVector(v,[0,1,0],yaw),[1,0,0],orbitPitch);
      const x=project([1,0,0]),y=project([0,1,0]);
      ctx.transform(x[0],x[1],y[0],y[1],0,0);
    }
    ctx.translate(-centre.x,-centre.y);
    try{
      paintComponent(centre,r,camera);
    }finally{ctx.restore();}
  }
  drawCurrent=paint;
  // === External state and playback controls (component bridge) ===
  // Camera state is supplied by the adapter; time is supplied independently via seek.
  // Keep these validation boundaries distinct from canonical painter dispatch.
  function setState(value){
    if (!value || typeof value !== 'object') throw TypeError('Isolated camera state must be an object');
    if(Number.isFinite(value.pitch))orbitPitch=clamp(value.pitch,-Math.PI,Math.PI);
    if(Number.isFinite(value.roll))roll=clamp(value.roll,-Math.PI,Math.PI);
    if(Number.isFinite(value.rate))rate=clamp(value.rate,.05,4);
    if(Number.isFinite(value.yaw))yaw=value.yaw;
    if(Number.isFinite(value.zoom))zoom=clamp(value.zoom,.25,4);
    if(Number.isFinite(value.panX))panX=clamp(value.panX,-W,W);
    if(Number.isFinite(value.panY))panY=clamp(value.panY,-H,H);
  }
  function seek(seconds){
    if (!Number.isFinite(seconds) || seconds < 0) throw RangeError('Invalid isolated seek time');
    time=seconds;
    applyTime();
  }
  function step(frames){
    if (!Number.isInteger(frames)) throw TypeError('Frame step must be an integer');
    spin=false;
    time=Math.max(0,time+frames/30);
    applyTime();
  }
  function state(){return {time,rate,roll,orbitPitch};}
  applyTime();
  return {setState,seek,step,state};
}
