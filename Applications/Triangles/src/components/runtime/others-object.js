/* Others: authored terminal artwork. Uses the shared camera and scene state. */
function paintOthersObject(state){
 const {k,art,c,r,detail,t,pi,cyc,osc,unit,gate,smooth,fadeCycle,f,v,spatialLine,spatialNode,spatialLoop,spatialFace,spatial,spatialFarToNear,beamPath,shell,arrow,box,spatialPath,lab,seek,agent,actionSpatialRoutePaint,drawModalAlternatives}=state;

   const a=[-.49,0,-.36],b=[.49,0,.36],q=reduced?.54:cyc(t*.17);
   agent(a,.19);agent(b,.19);
   // Two separate interaction volumes make reciprocity visible from either side.
   spatialLoop(a,.24,'yz',.21);spatialLoop(b,.24,'yz',.21);
   const path1=[a,[-.15,-.26,-.10],[.18,-.26,.12],b],path2=[b,[.18,.26,.12],[-.15,.26,-.10],a];
   for(const [i,p] of [path1,path2].entries()){beamPath(p,.45,1.3);arrow(p[2],p[3],.78,1.4);seek(p,reduced?.54:cyc(q+i*.46),c,.085);}
   lab([0,.80],'Reciprocal influence');
}
