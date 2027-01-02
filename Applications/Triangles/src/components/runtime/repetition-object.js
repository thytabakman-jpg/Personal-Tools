/* Repetition: authored terminal artwork. Uses the shared camera and scene state. */
function paintRepetitionObject(state){
 const {k,art,c,r,detail,t,pi,cyc,osc,unit,gate,smooth,fadeCycle,f,v,spatialLine,spatialNode,spatialLoop,spatialFace,spatial,spatialFarToNear,beamPath,shell,arrow,box,spatialPath,lab,seek,agent,actionSpatialRoutePaint,drawModalAlternatives}=state;

   // One action recurs in three successive depth-separated episodes.
   // Unlike Automaticity, no cue triggers a single response; each orbit
   // completes before the next begins. Earlier episodes remain as traces.
   const episodes=[[-.43,-.13,-.35],[0,.15,0],[.43,-.13,.35]];
   const cycle=reduced?1:cyc(t*.10),episode=cycle*3;
   episodes.forEach(([cx,cy,z],index)=>{
    const progress=unit(episode-index),active=episode>=index;
    // Separate each episode in screen space as well as depth: three
    // coincident circles collapse into one from the default camera.
    const radius=.26;
    // A second orthogonal arc reveals the episode's volume at edge-on yaw.
    spatialLoop([cx,cy,z],radius,'xy',active?.32+.26*progress:.14);
    spatialLoop([cx,cy,z],radius*.72,'yz',active?.19+.16*progress:.10);
    if(active){
     const angle=-pi/2+2*pi*progress;
     spatialNode([cx+radius*Math.cos(angle),cy+radius*Math.sin(angle),z],
      .075+.018*progress,.55+.40*progress);
    }
    if(index<episodes.length-1)
     spatialLine([cx+radius*.75,cy,z],episodes[index+1],.25,1);
   });
   lab([0,.79],'Repeated action');
}
