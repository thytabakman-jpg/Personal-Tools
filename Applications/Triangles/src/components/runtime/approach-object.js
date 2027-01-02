/* Approach: authored terminal artwork. Uses the shared camera and scene state. */
function paintApproachObject(state){
 const {k,t,cyc,smooth,fadeCycle,spatialLine,spatialNode,spatialLoop,shell,arrow,lab,agent}=state;

   const q=reduced?.77:cyc(t*.16),u=smooth((q-.09)/.68),o=reduced?1:fadeCycle(q,.09,.77,.94);
   const model=orientApproachModel(k,u),a=[model.agentStart[0],0,-.30],b=[model.stimulus[0],0,.33];
   const p=[model.agentPosition[0],0,-.30+.63*.72*u];
   spatialNode(b,.095,.85);spatialLoop(b,.13,'yz',.24);
   spatialLine(a,b,.20,1);
   // The faded origin and stronger moving agent distinguish locomotion from orienting.
   spatialNode(a,.06,.2);spatialNode(p,.15,Math.max(.75,o));
   arrow(p,spatialMix(p,b,.65),.85*o,1.3);
   lab([0,.80],'Distance closes');
}
