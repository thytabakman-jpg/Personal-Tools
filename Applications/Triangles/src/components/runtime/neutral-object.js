/* Neutral: individual valence artwork. */
function paintNeutralObject(state){
 const {spatialNode,arrow,spatialLoop}=state;
 const frame=paintValenceFrame(state),{m,lo,hi,mid}=frame;
 spatialNode(m,.15,.98,mid);
 // Neutral is a centred valence marker; opposing cues are illustrative.
 arrow([-.39,.25,-.16],[-.11,.25,0],.62,1.35,lo);
 arrow([.39,-.25,.16],[.11,-.25,0],.62,1.35,hi);
 spatialLoop(m,.29,'xz',.48,mid);
 spatialLoop(m,.29,'yz',.35,mid);
 labelValenceFrame(state,frame);
}
