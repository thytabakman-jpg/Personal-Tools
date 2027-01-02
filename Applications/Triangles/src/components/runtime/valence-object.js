/* Shared valence axis geometry and endpoint captions. */
function paintValenceFrame(state){
 const {spatialLine,spatialNode,spatialLoop}=state;
   const a=[-.75,0,-.38],m=[0,0,0],b=[.75,0,.38],
    lo=valencePolarityColour('unpleasant'),hi=valencePolarityColour('pleasant'),mid=valencePolarityColour('neutral');
   spatialLine(a,m,.78,1.8,lo);spatialLine(m,b,.78,1.8,hi);
   spatialNode(a,.09,.95,lo);spatialNode(b,.09,.95,hi);
   // A spatial balance frame remains volumetric when the valence axis turns edge-on.
   spatialLoop(m,.16,'yz',.40,mid);
   spatialLoop(m,.16,'xz',.25,mid);
 return {a,m,b,lo,hi,mid};
}
function labelValenceFrame(state,{lo,hi}){
 state.lab([-.49,.63],'Unpleasant',lo);state.lab([.49,.63],'Pleasant',hi);
}
