/* Bodily: authored terminal artwork. Uses the shared camera and scene state. */
function paintBodilyObject(state){
 const {k,art,c,r,detail,t,pi,cyc,osc,unit,gate,smooth,fadeCycle,f,v,spatialLine,spatialNode,spatialLoop,spatialFace,spatial,spatialFarToNear,beamPath,shell,arrow,box,spatialPath,lab,seek,agent,actionSpatialRoutePaint,drawModalAlternatives}=state;

   // Bodily activation propagates through spatial physiological channels.
   const phase=reduced?.72:cyc(t*.22),amp=.10+.25*f;
   const channels=Array.from({length:5},(_,j)=>Array.from({length:25},(_,i)=>{
    const u=i/24,theta=j*2*pi/5,rad=Math.max(.04,.24+amp*Math.sin(pi*u)*Math.sin(5*pi*u-t));
    return [-.82+1.64*u,rad*Math.cos(theta),rad*Math.sin(theta)];
   }));
   channels.forEach((p,j)=>{beamPath(p,j===0?.95:.38,j===0?1.6:1.1);seek(p,phase,c,.085,j===0?.95:.45);});
   for(const x of [-.63,0,.63])spatialLoop([x,0,0],.28,'yz',.22);
   // One longitudinal contour ties the transverse physiological channels
   // into a readable volume instead of disconnected edge-on cross sections.
   spatialLoop([0,0,0],.37,'xz',.16);
   lab([0,.79],'Bodily activation');
}
