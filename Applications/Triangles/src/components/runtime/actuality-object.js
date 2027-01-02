/* Actuality: authored terminal artwork. Uses the shared camera and scene state. */
function paintActualityObject(state){
 const {k,art,c,r,detail,t,pi,cyc,osc,unit,gate,smooth,fadeCycle,f,v,spatialLine,spatialNode,spatialLoop,spatialFace,spatial,spatialFarToNear,beamPath,shell,arrow,box,spatialPath,lab,seek,agent,actionSpatialRoutePaint,drawModalAlternatives}=state;

   // Actuality is one realised state, not a menu of alternatives.
   // The enclosing world-space meridians convey a bounded 3D state;
   // the solid, depth-scaled centre distinguishes it from Possibility.
   const centre=[0,0,0],radius=.37;
   spatialLoop(centre,radius,'yz',.40);
   spatialLoop(centre,radius,'xy',.30);
   // Orthogonal meridian keeps the realised state legible at side-on yaw.
   spatialLoop(centre,radius,'xz',.25);
   for(const latitude of [-.19,.19]){
    const section=Math.sqrt(radius*radius-latitude*latitude);
    spatialLoop([0,latitude,0],section,'xz',.26);
   }
   spatialNode(centre,.16,.96);
   lab([0,.70],'Realised state');
   
}
