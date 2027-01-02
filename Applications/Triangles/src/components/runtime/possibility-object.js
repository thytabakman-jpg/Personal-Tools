/* Possibility: authored terminal artwork. Uses the shared camera and scene state. */
function paintPossibilityObject(state){
 const {k,art,c,r,detail,t,pi,cyc,osc,unit,gate,smooth,fadeCycle,f,v,spatialLine,spatialNode,spatialLoop,spatialFace,spatial,spatialFarToNear,beamPath,shell,arrow,box,spatialPath,lab,seek,agent,actionSpatialRoutePaint,drawModalAlternatives}=state;

   // Unselected branch set: accessibility without commitment.
   drawModalAlternatives('Possibility');
   lab([0,.82],'Available alternatives');
   
}
