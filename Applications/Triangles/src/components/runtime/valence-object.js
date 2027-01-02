/* Pleasant, Unpleasant, Neutral: authored terminal artwork. Uses the shared camera and scene state. */
function paintValenceObject(state){
 const {k,art,c,r,detail,t,pi,cyc,osc,unit,gate,smooth,fadeCycle,f,v,spatialLine,spatialNode,spatialLoop,spatialFace,spatial,spatialFarToNear,beamPath,shell,arrow,box,spatialPath,lab,seek,agent,actionSpatialRoutePaint,drawModalAlternatives}=state;

   const a=[-.75,0,-.38],m=[0,0,0],b=[.75,0,.38],
    lo=valencePolarityColour('unpleasant'),hi=valencePolarityColour('pleasant'),mid=valencePolarityColour('neutral');
   spatialLine(a,m,.78,1.8,lo);spatialLine(m,b,.78,1.8,hi);
   spatialNode(a,.09,.95,lo);spatialNode(b,.09,.95,hi);
   // A spatial balance frame remains volumetric when the valence axis turns edge-on.
   spatialLoop(m,.16,'yz',.40,mid);
   spatialLoop(m,.16,'xz',.25,mid);
   const p=k==='Neutral'?m:spatialMix(m,k==='Pleasant'?b:a,.71),col=k==='Neutral'?mid:k==='Pleasant'?hi:lo;
   spatialNode(p,.15,.98,col);
   if(k==='Neutral'){
    // Balanced forces cancel rather than merely placing a marker at zero.
    arrow([-.39,.25,-.16],[-.11,.25,0],.62,1.35,lo);
    arrow([.39,-.25,.16],[.11,-.25,0],.62,1.35,hi);
    spatialLoop(m,.29,'xz',.48,mid);
    spatialLoop(m,.29,'yz',.35,mid);
   }else if(k==='Pleasant'){
    arrow(m,p,.74,1.65,hi);shell(p,.25+.04*f,.35,hi);
   }else{
    arrow(m,p,.74,1.65,lo);shell(p,.25+.04*f,.35,lo);
   }
   lab([-.49,.63],'Unpleasant',lo);lab([.49,.63],'Pleasant',hi);
}
