/* Defence: authored terminal artwork. Uses the shared camera and scene state. */
function paintDefenceObject(state){
 const {k,art,c,r,detail,t,pi,cyc,osc,unit,gate,smooth,fadeCycle,f,v,spatialLine,spatialNode,spatialLoop,spatialFace,spatial,spatialFarToNear,beamPath,shell,arrow,box,spatialPath,lab,seek,agent,actionSpatialRoutePaint,drawModalAlternatives}=state;

   // Six independently clocked organism–threat relations retain their
   // existing response frames, now placed on a spatial ring with a real body.
   DEFENCE_RESPONSES.forEach((_,index)=>{
    const f=defenceMotionFrame(t,index,reduced),cs=Math.cos(f.angle),sn=Math.sin(f.angle),z=.27*Math.sin(f.angle);
    const local=(x,y)=>[f.origin[0]+x*cs-y*sn,f.origin[1]+x*sn+y*cs,z+x*.40];
    const [x,y]=f.agent,body=local(x,y),threat=local(f.cue,0);
    art.ellipsoid(body,[f.rx*1.12,f.ry*1.12,Math.max(.055,f.rx*.82)],v=>motionRotateVector(v,[0,0,1],f.angle),.98);
    if(f.rigidity)art.shell(body,.103,.43);
    // A faint body-centred depth ring distinguishes organism volume from
    // the separately projected threat across the six response positions.
    spatialLoop(body,Math.max(.065,f.rx*.85),'yz',.16);
    // Threat is a separate angular solid, not a second organism.
    box(threat,[.072,.072,.072],.60);
    if(f.name==='Guarding'){const reach=.12+.04*f.guard;const path=Array.from({length:9},(_,i)=>{const a=-1.19+i*2.38/8;return local(x+reach*Math.cos(a),y+reach*Math.sin(a));});beamPath(path,.35+.55*f.guard,1.4);}
    if(detail>.65&&r>=70){const q=art.project(local(.05,-.17));text(f.name,q.x,q.y,Math.max(8,Math.min(11,r*.085)),c,600);}
   });
}
