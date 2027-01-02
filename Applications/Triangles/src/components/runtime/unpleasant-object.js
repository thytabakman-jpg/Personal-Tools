/* Unpleasant: individual valence artwork. */
function paintUnpleasantObject(state){
 const {spatialNode,arrow,shell,f}=state;
 const frame=paintValenceFrame(state),{m,a,lo}=frame;
 // Signed direction on the shared axis; the marker is 71% along its half.
 const p=spatialMix(m,a,.71);
 spatialNode(p,.15,.98,lo);
 arrow(m,p,.74,1.65,lo);shell(p,.25+.04*f,.35,lo);
 labelValenceFrame(state,frame);
}
