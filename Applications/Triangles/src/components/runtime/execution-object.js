/* Execution: authored terminal artwork. Uses the shared camera and scene state. */
function paintExecutionObject(state){
 const {k,art,c,r,detail,t,pi,cyc,osc,unit,gate,smooth,fadeCycle,f,v,spatialLine,spatialNode,spatialLoop,spatialFace,spatial,spatialFarToNear,beamPath,shell,arrow,box,spatialPath,lab,seek,agent,actionSpatialRoutePaint,drawModalAlternatives}=state;

   const {distances:dist,spatialPoints:points}=actionRouteModel();
   const q=reduced?.78:cyc(t*.15),u=smooth(q/.78),fade=reduced?1:1-smooth((q-.82)/.18);
   actionSpatialRoutePaint(points,.28);
   // Completed sections form a continuous 3D trail, unlike Planning's
   // uncommitted dashes. Progress uses the same model arc-length fractions.
   for(let i=0;i<points.length-1;i++){
    const part=unit((u-dist[i])/(dist[i+1]-dist[i]));
    if(part>0)spatialLine(points[i],spatialMix(points[i],points[i+1],part),.93*fade,2);
   }
   spatialFarToNear(points,p=>p).forEach(point=>{
    spatialLoop(point,.10,'yz',.15);
    spatialNode(point,.057,.55);
   });
   spatialNode(actionSpatialPoint(points,dist,u),.085,fade);
   lab([0,.65],'Action in progress');
   
}
