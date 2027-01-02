/* Necessity: authored terminal artwork. Uses the shared camera and scene state. */
function paintNecessityObject(state){
 const {k,art,c,r,detail,t,pi,cyc,osc,unit,gate,smooth,fadeCycle,f,v,spatialLine,spatialNode,spatialLoop,spatialFace,spatial,spatialFarToNear,beamPath,shell,arrow,box,spatialPath,lab,seek,agent,actionSpatialRoutePaint,drawModalAlternatives}=state;

   // One invariant across distinct contexts, not one selected alternative.
   spatialFarToNear(necessityContextsModel(),context=>context.centre).forEach(({centre,vertices,loopRadius,loopPlane})=>{
    spatialLoop(centre,loopRadius,loopPlane,.48);
    // An orthogonal context contour keeps the shared invariant in a
    // spatial frame when its first portal is viewed edge-on.
    spatialLoop(centre,loopRadius*.78,'xz',.19);
    // The same invariant has a genuine face in every context, rather
    // than only a wire outline. Draw the translucent face first so its
    // edges and centre remain readable at small portal sizes.
    spatialFace(vertices,.035,.78,1.05);
    spatialNode(centre,.025,.58);
   });
   lab([0,.70],'Same invariant in every context');
   
}
