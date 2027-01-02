/* Orienting: authored terminal artwork. Uses the shared camera and scene state. */
function paintOrientingObject(state){
 const {k,t,cyc,smooth,fadeCycle,spatialNode,spatialLoop,shell,arrow,lab,agent}=state;

   const q=reduced?.62:cyc(t*.16),u=smooth(q/.62),o=reduced?1:fadeCycle(q,.12,.68,.94);
   const model=orientApproachModel(k,u),a=[model.agentStart[0],0,-.30],b=[model.stimulus[0],0,.33];
   const attention=spatialMix([model.focusStart[0],0,-.19],b,u);
   agent(a,.18);shell(b,.16,.46);spatialNode(b,.09);
   spatialLoop(a,.24,'yz',.22);
   // The agent stays fixed; a prominent attention vector turns to the stimulus.
   arrow(a,attention,.95*o,1.7);shell(attention,.17,.72*o);
   lab([0,.80],'Attention shifts');
}
