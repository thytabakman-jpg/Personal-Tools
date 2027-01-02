/* Situation: authored terminal artwork. Uses the shared camera and scene state. */
function paintSituationObject(state){
 const {c,v,spatialNode,spatialLoop,beamPath,arrow,box,lab,seek,agent}=state;

   const a=[-.63,.05,-.27],b=[.59,.05,.29],barrier=[.02,0,.02];
   // A situation is a particular obstacle and available route, unlike
   // Context's distributed background conditions.
   agent(a,.17);spatialNode(b,.13,.88);spatialLoop(b,.19,'yz',.28);
   box(barrier,[.12,.53,.37],.45);
   const detour=[a,[-.28,-.38,-.20],[.25,-.38,.10],b];
   beamPath(detour,.62,1.5);seek(detour,reduced?1:v,c,.08);
   arrow(detour[2],b,.80,1.5);
   lab([0,.83],'Obstacle · available path');
}
