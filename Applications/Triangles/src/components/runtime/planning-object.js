/* Planning: authored terminal artwork. Uses the shared camera and scene state. */
function paintPlanningObject(state){
 const {k,art,c,r,detail,t,pi,cyc,osc,unit,gate,smooth,fadeCycle,f,v,spatialLine,spatialNode,spatialLoop,spatialFace,spatial,spatialFarToNear,beamPath,shell,arrow,box,spatialPath,lab,seek,agent,actionSpatialRoutePaint,drawModalAlternatives}=state;

    const {distances,spatialPoints:points}=actionRouteModel();
    const phase=reduced?.82:cyc(t*.15),progress=unit(phase/.82);
    // Dashed 3D segments indicate an anticipated route, not completed action.
    actionSpatialRoutePaint(points,.68,true);
    spatialFarToNear(points,p=>p).forEach(point=>{
     spatialLoop(point,.105,'yz',.16);
     spatialNode(point,.065,.8);
    });
    const cursor=actionSpatialPoint(points,distances,progress);
    spatialNode(cursor,.052,.82*gate(phase));
    lab([0,.65],'Anticipated steps');
    
}
