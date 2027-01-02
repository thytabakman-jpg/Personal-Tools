/* Do: authored terminal artwork. Uses the shared camera and scene state. */
function paintDoObject(state){
 const {k,art,c,r,detail,t,pi,cyc,osc,unit,gate,smooth,fadeCycle,f,v,spatialLine,spatialNode,spatialLoop,spatialFace,spatial,spatialFarToNear,beamPath,shell,arrow,box,spatialPath,lab,seek,agent,actionSpatialRoutePaint,drawModalAlternatives}=state;

   // Obligation is a gate between a subject and an action, not a flat arrow.
   const a=[-.73,.17,-.29],gateAt=[-.14,.03,.13],b=[.70,-.14,.38],route=[a,[-.4,.17,-.29],gateAt,b];
   box(gateAt,[.24,.68,.56],.20,c,true);agent(a,.12);shell(b,.18,.28);
   // The obligation gate occupies space between actor and outcome.
   spatialLoop(gateAt,.30,'yz',.20);arrow(gateAt,b,.88,1.6);
   beamPath(route,.55,1.2);seek(route,reduced?1:cyc(t*.16));lab([0,.77],'Obligation to act');
}
