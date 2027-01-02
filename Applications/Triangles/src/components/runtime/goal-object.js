/* Goal: authored terminal artwork. Uses the shared camera and scene state. */
function paintGoalObject(state){
 const {c,smooth,v,spatialNode,spatialLoop,beamPath,shell,lab,seek}=state;

   const a=[-.77,.12,-.36],b=[.44,-.04,.30],phase=reduced?.85:v,
    form=smooth(phase/.28),travel=smooth((phase-.30)/.42);
   const points=[a,[-.37,-.18,-.17],[-.05,-.18,.10],b];
   spatialNode(a,.10);shell(b,.29,.58);shell(b,.16,.63);
   spatialLoop(b,.34,'yz',.23);spatialNode(b,.09+.06*form);
   beamPath(points,.62,1.4);seek(points,travel,c,.085);
   lab([0,.80],'Intended outcome');
}
