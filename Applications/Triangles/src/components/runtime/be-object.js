/* Be: authored terminal artwork. Uses the shared camera and scene state. */
function paintBeObject(state){
 const {k,art,c,r,detail,t,pi,cyc,osc,unit,gate,smooth,fadeCycle,f,v,spatialLine,spatialNode,spatialLoop,spatialFace,spatial,spatialFarToNear,beamPath,shell,arrow,box,spatialPath,lab,seek,agent,actionSpatialRoutePaint,drawModalAlternatives}=state;

   // Current and ideal are distinct positions in one shared 3D frame.
   // The connecting distance is the discrepancy; camera rotation reveals
   // the separation without altering its meaning or the screen-space labels.
   const a=[-.48,.08,-.20],b=[.48,.08,.20],y=-.31;
   // Front-readable XY rings preserve a recognisable silhouette at zero yaw.
   // The two centres retain distinct Z positions for perspective/parallax.
   spatialLoop(a,.23,'xy',.72);spatialLoop(b,.23,'xy',.95);
   // Distinct depth meridians keep current and ideal recognisable edge-on.
   spatialLoop(a,.18,'yz',.27);spatialLoop(b,.18,'yz',.27);
   spatialNode(a,.075);spatialNode(b,.075);
   spatialLine([a[0],y,a[2]],[b[0],y,b[2]],.45+.45*f,1.3);
   spatialPath([[a[0],y-.07,a[2]],[a[0],y+.07,a[2]]],.86);
   spatialPath([[b[0],y-.07,b[2]],[b[0],y+.07,b[2]]],.86);
   spatialLoop(a,.25+.035*f,'xy',.26);spatialLoop(b,.25+.035*f,'xy',.26);
   lab([-.48,.52],'Current');lab([.48,.52],'Ideal');lab([0,-.53],'Discrepancy');
}
