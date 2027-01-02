/* Planning: authored terminal artwork. Uses the shared camera and scene state. */
function paintPlanningObject(state){
 const {t,cyc,unit,gate,spatialNode,spatialLoop,spatialFarToNear,lab,actionSpatialRoutePaint}=state;

    const {distances,spatialPoints:points}=actionRouteModel();
    const phase=reduced?.50:cyc(t*.15),progress=unit(phase/.82);
    // Dashed 3D segments indicate an anticipated route, not completed action.
    actionSpatialRoutePaint(points,.68,true);
    spatialFarToNear(points,p=>p).forEach(point=>{
     spatialLoop(point,.105,'yz',.16);
     spatialNode(point,.065,.8);
    });
    const cursor=actionSpatialPoint(points,distances,progress);
    // A small prospective cursor is secondary to the uncommitted dashed plan.
    spatialNode(cursor,.038,.48*gate(phase));
    lab([0,.65],'Anticipated steps');
    
}
