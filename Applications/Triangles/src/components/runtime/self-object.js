/* Self: authored terminal artwork. Uses the shared camera and scene state. */
function paintSelfObject(state){
 const {k,art,c,r,detail,t,pi,cyc,osc,unit,gate,smooth,fadeCycle,f,v,spatialLine,spatialNode,spatialLoop,spatialFace,spatial,spatialFarToNear,beamPath,shell,arrow,box,spatialPath,lab,seek,agent,actionSpatialRoutePaint,drawModalAlternatives}=state;

   const o=[0,0,0],ends=[[.53,-.24,-.39],[-.50,-.28,.34],[0,.59,.24]];
   // A stable agent evaluates several possible directions; the self is
   // the common origin, not an anonymous sphere of outgoing arrows.
   agent(o,.24);spatialLoop(o,.39,'xz',.40);spatialLoop(o,.29,'yz',.24);
   ends.forEach((q,i)=>{
    spatialLine(o,q,.22,1);spatialNode(q,.065,.44);
    if(i===2){arrow(o,q,.92,1.8);seek([o,q],reduced?1:cyc(v),c,.075);}
   });
   lab([0,.82],'One agent · many responses');
}
