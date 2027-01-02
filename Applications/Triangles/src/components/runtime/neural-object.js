/* Neural reference object: biological multipolar neuron.
 * Owns its authored XYZ anatomy and action-potential path, not the shared camera,
 * painter, terminal dispatcher or semantic graph. Keep the same draw order.
 * Review contract: anatomy -> connected paths -> arc-length pulse -> labels.
 */
// Motion route: terminalMotionContext in object-rendering.js supplies t and
// cyc; this painter uses them for the axon pulse. The host camera supplies
// whole-object rotation independently of that pulse.
function paintNeuralObject(state){
 const {art,c,t,cyc,unit,spatialLine,spatialNode,spatialPath,lab}=state;

   // Biological multipolar neuron: dendritic arbor -> soma -> axon hillock
   // -> myelinated axon -> terminal arbor. All points live in the shared XYZ
   // camera frame; branches are connected, not decorative radial spokes.
   const soma=[-.37,0,0],phase=reduced?.76:cyc(t*.17);
   const lerp=spatialMix;
   const dendrites=[
    [soma,[-.53,.16,.07],[-.70,.32,.15],[-.86,.43,.21]],
    [[-.70,.32,.15],[-.77,.53,.07],[-.88,.61,.02]],
    [[-.77,.53,.07],[-.84,.62,-.12]],
    [soma,[-.57,-.13,.13],[-.73,-.28,.26],[-.87,-.35,.32]],
    [[-.73,-.28,.26],[-.79,-.43,.17],[-.88,-.53,.13]],
    [soma,[-.53,.03,-.15],[-.72,.12,-.31],[-.86,.22,-.38]],
    [[-.72,.12,-.31],[-.79,-.08,-.40],[-.90,-.17,-.45]],
    [soma,[-.55,-.20,-.11],[-.69,-.35,-.24],[-.81,-.48,-.33]],
    [[-.69,-.35,-.24],[-.82,-.29,-.40]]
   ];
   // Every branch junction is shared with its parent: preserve a connected tree.
   // Taper from the soma towards fine terminal twigs. Junctions share exact
   // coordinates, preventing floating or broken-looking branch segments.
   dendrites.forEach((branch,i)=>{
    for(let j=1;j<branch.length;j++)
     spatialLine(branch[j-1],branch[j],.86-j*.09,Math.max(.7,2.4-j*.46-(i>3?.2:0)));
   });
   // Stronger soma silhouette and clearly secondary nucleus aid recognition.
   art.ellipsoid(soma,[.22,.19,.17],undefined,.48);
   spatialNode(soma,.17,.85);
   spatialNode([-.39,.02,.055],.05,.72); // nucleus, offset within soma
   const hillock=[[-.19,-.025,.012],[-.11,-.04,.035]];
   spatialPath([soma,...hillock],.95,2.6);
   const axon=[hillock[1],[.07,-.07,.07],[.25,-.055,.11],
    [.43,-.075,.09],[.60,-.055,.14],[.74,-.07,.18]];
   spatialPath(axon,.95,1.9);
   // Separate sheath internodes, with visible unmyelinated Ranvier gaps.
   // Small paired contours imply thickness without false ring connections.
   const axonDistances=terminalArcDistances(axon);
   // The pulse is parameterised by physical polyline distance, never vertex index.
   // Sheath boundaries are authored as X positions on the axon. Locate
   // each boundary on its actual XYZ segment rather than treating X as
   // cumulative arc length (which drifts on a bent axon).
   const axonAtX=x=>{
    for(let i=1;i<axon.length;i++){
     const a=axon[i-1],b=axon[i];
     if(x>=a[0]&&x<=b[0])return lerp(a,b,(x-a[0])/(b[0]-a[0]));
    }
    throw new RangeError('Neural sheath boundary outside axon');
   };
   for(const [start,end] of [[.08,.22],[.28,.41],[.47,.59]]){
    const p=axonAtX(start),q=axonAtX(end);
    // Sample each crossed polyline vertex so the sheath follows the axon
    // instead of cutting diagonally across its bends.
    const sheath=[p,...axon.filter(v=>v[0]>start&&v[0]<end),q];
    spatialPath(sheath,.68,2.7);
    
   }
   const terminal=[
    [axon.at(-1),[.83,.08,.23],[.92,.21,.28]],
    [[.83,.08,.23],[.92,.05,.39]],
    [axon.at(-1),[.84,-.20,.15],[.94,-.32,.20]],
    [[.84,-.20,.15],[.93,-.18,.02]],
    [axon.at(-1),[.84,-.04,.34],[.95,-.02,.47]]
   ];
   terminal.forEach(branch=>spatialPath(branch,.77,1.05));
   terminal.forEach(branch=>spatialNode(branch.at(-1),.038,.92));
   // The action potential follows the axon, never the dendrites backwards.
   const pulse=unit((phase-.24)/.65);
   if(pulse>0&&pulse<1)spatialNode(actionSpatialPoint(axon,axonDistances,pulse),.075,1,c);
   lab([0,.78],'Dendrites · soma · axon');
}
