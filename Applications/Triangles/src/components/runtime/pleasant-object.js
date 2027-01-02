/* Pleasant: individual valence artwork. */
function paintPleasantObject(state){
 const {spatialNode,arrow,shell,f}=state;
 const frame=paintValenceFrame(state),{m,b,hi}=frame;
 // Signed direction on the shared axis; the marker is 71% along its half.
 const p=spatialMix(m,b,.71);
 spatialNode(p,.15,.98,hi);
 arrow(m,p,.74,1.65,hi);shell(p,.25+.04*f,.35,hi);
 labelValenceFrame(state,frame);
}
