/* Choice: authored terminal artwork. Uses the shared camera and scene state. */
function paintChoiceObject(state){
 const {k,art,c,r,detail,t,pi,cyc,osc,unit,gate,smooth,fadeCycle,f,v,spatialLine,spatialNode,spatialLoop,spatialFace,spatial,spatialFarToNear,beamPath,shell,arrow,box,spatialPath,lab,seek,agent,actionSpatialRoutePaint,drawModalAlternatives}=state;

   // Same branch set; one committed option retains visible alternatives.
   drawModalAlternatives('Choice',reduced?1:cyc(t*.13));
   lab([0,.82],'One selected option');
   
}
