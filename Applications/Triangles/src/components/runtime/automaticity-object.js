/* Automaticity: authored terminal artwork. Uses the shared camera and scene state. */
function paintAutomaticityObject(state){
 const {k,art,c,r,detail,t,pi,cyc,osc,unit,gate,smooth,fadeCycle,f,v,spatialLine,spatialNode,spatialLoop,spatialFace,spatial,spatialFarToNear,beamPath,shell,arrow,box,spatialPath,lab,seek,agent,actionSpatialRoutePaint,drawModalAlternatives}=state;

   // A cue precedes a rapid learned response. Unlike Repetition, this
   // illustrates one cue-triggered episode, not three recurring actions.
   const a=[-.70,.12,-.35],b=[.70,-.10,.35],route=[a,[-.18,0,-.07],[.28,-.02,.16],b],
    phase=reduced?.82:cyc(t*.19),response=unit((phase-.20)/.46);
   box(a,[.20,.20,.20],phase<.20?.70:.38);spatialNode(a,.08,phase<.20?.95:.50);
   spatialNode(b,.13);spatialLoop(b,.20,'yz',.24);
   beamPath(route,.42+.40*response,2.4);
   arrow(route[2],b,.40+.54*response,2.1);
   seek(route,response,c,.095,.40+.58*response);
   lab([-.51,.74],'Cue');lab([.52,.74],'Response');
}
