/* Context: authored terminal artwork. Uses the shared camera and scene state. */
function paintContextObject(state){
 const {k,art,c,r,detail,t,pi,cyc,osc,unit,gate,smooth,fadeCycle,f,v,spatialLine,spatialNode,spatialLoop,spatialFace,spatial,spatialFarToNear,beamPath,shell,arrow,box,spatialPath,lab,seek,agent,actionSpatialRoutePaint,drawModalAlternatives}=state;

   const cue=[-.43,.02,.28],response=[.48,.02,-.25];
   // Context is the surrounding conditions that change a cue's meaning,
   // not simply a stack of boxes.
   const anchors=[[-.65,.49,-.42],[.61,.49,-.40],[-.58,-.44,-.32],[.60,-.42,.36]];
   anchors.forEach(p=>{spatialNode(p,.07,.48);spatialLine(p,cue,.20,1);});
   spatialNode(cue,.14,.93);shell(cue,.22+.04*f,.34);
   // Context spans foreground and background rather than a flat cue line.
   spatialLoop([-.02,0,-.12],.48,'yz',.17);
   arrow(cue,response,.80,1.7);spatialNode(response,.12,.84);
   lab([0,.82],'Surroundings shape response');
}
