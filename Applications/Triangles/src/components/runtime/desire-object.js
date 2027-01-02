/* Desire: authored terminal artwork. Uses the shared camera and scene state. */
function paintDesireObject(state){
 const {k,art,c,r,detail,t,pi,cyc,osc,unit,gate,smooth,fadeCycle,f,v,spatialLine,spatialNode,spatialLoop,spatialFace,spatial,spatialFarToNear,beamPath,shell,arrow,box,spatialPath,lab,seek,agent,actionSpatialRoutePaint,drawModalAlternatives}=state;

   const a=[-.68,0,-.32],b=[.66,0,.32];agent(a,.17);spatialNode(b,.15);shell(b,.25,.34);
   // One strong attraction with two faint alternative impulses avoids
   // five overlapping paths that read as a tangled cable.
   const primary=[a,[-.25,.18,-.18],[.22,.12,.13],b];
   spatialLoop(b,.28,'yz',.22);
   beamPath(primary,.86,1.65);seek(primary,reduced?1:v,c,.09);
   for(const y of [-.35,.35]){
    const q=[-.12,y,.05];spatialLine(a,q,.23,1);arrow(q,b,.25,1);
   }
   lab([0,.79],'Attraction toward wanted');
}
