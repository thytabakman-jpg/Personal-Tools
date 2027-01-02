/* Approach: authored terminal artwork. Uses the shared camera and scene state. */
function paintApproachObject(state){
 const {k,art,c,r,detail,t,pi,cyc,osc,unit,gate,smooth,fadeCycle,f,v,spatialLine,spatialNode,spatialLoop,spatialFace,spatial,spatialFarToNear,beamPath,shell,arrow,box,spatialPath,lab,seek,agent,actionSpatialRoutePaint,drawModalAlternatives}=state;

   const q=reduced?.77:cyc(t*.16),u=smooth((q-.09)/.68),o=reduced?1:fadeCycle(q,.09,.77,.94);
   const model=orientApproachModel(k,u),a=[model.agentStart[0],0,-.30],b=[model.stimulus[0],0,.33];
   const p=[model.agentPosition[0],0,-.30+.63*.72*u];
   shell(b,.16,.47);spatialNode(b,.09);spatialLine(a,b,.35,1.25);
   spatialLoop(b,.23,'yz',.24);
   agent(a,.13,.22);agent(p,.18,Math.max(.30,o));arrow(p,spatialMix(p,b,.65),.78*o,1.2);
   lab([0,.80],'Distance closes');
}
