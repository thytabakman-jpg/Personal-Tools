/* Reason: authored terminal artwork. Uses the shared camera and scene state. */
function paintReasonObject(state){
 const {k,art,c,r,detail,t,pi,cyc,osc,unit,gate,smooth,fadeCycle,f,v,spatialLine,spatialNode,spatialLoop,spatialFace,spatial,spatialFarToNear,beamPath,shell,arrow,box,spatialPath,lab,seek,agent,actionSpatialRoutePaint,drawModalAlternatives}=state;

   const a=[-.67,-.39,-.42],b=[-.67,.39,.42],j=[-.08,0,0],z=[.74,0,.12],
     ca=displayConceptColour('Actuality'),cb=displayConceptColour('Possibility'),q=reduced?.86:cyc(t*.15);
   spatialNode(a,.13,.95,ca);spatialNode(b,.13,.95,cb);
   arrow(a,j,.83,1.3+f,ca);arrow(b,j,.83,1.8-f,cb);spatialNode(j,.13);spatialLoop(j,.20,'yz',.22);arrow(j,z,.78,1.5);
   shell(z,.18,.5);seek([a,j],unit(q/.45),ca,.075);seek([b,j],unit((q-.07)/.45),cb,.075);
   if(q>.5)seek([j,z],unit((q-.5)/.45));lab([.12,.77],'Reasons converge on judgment');
}
