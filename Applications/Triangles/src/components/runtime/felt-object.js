/* Felt: authored terminal artwork. Uses the shared camera and scene state. */
function paintFeltObject(state){
 const {k,art,c,r,detail,t,pi,cyc,osc,unit,gate,smooth,fadeCycle,f,v,spatialLine,spatialNode,spatialLoop,spatialFace,spatial,spatialFarToNear,beamPath,shell,arrow,box,spatialPath,lab,seek,agent,actionSpatialRoutePaint,drawModalAlternatives}=state;

   // Felt intensity is one subjective experience, not another physiological path.
   const o=[0,0,0],intensity=.26+.69*f;
   // Felt is an embodied inner signal: outer awareness, an internal
   // fluctuating sensation and a clear path between them.
   shell(o,.50,.20);
   // A depth-separated inner ring makes the distinction between awareness
   // and sensation legible even from the side.
   spatialLoop([0,-.10,.22],.31,'yz',.22);
   const sensation=[0,-.10,.22],awareness=[0,.46,-.22];
   spatialNode(sensation,.13+.10*intensity,.92);
   spatialLoop(sensation,.21+.09*intensity,'xz',.30);
   arrow(sensation,awareness,.64,1.4);
   spatialNode(awareness,.085,.72);
   lab([0,.78],'Sensation becomes felt');
}
