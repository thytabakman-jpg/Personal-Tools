/* Authored ought artwork and shared geometry. */
// === Shared Ought peer-group geometry ===
// Four equally ranked research concepts share an orbital grouping. The ring
// is a navigation envelope, not a logical relation or a fifth concept.
// There are no faces, diagonals, or apex. Both hit targets and painting use
// the same native camera and four authored peer anchors.
function oughtPeerWorld(angle,tilt){
 return Array.from({length:4},(_,i)=>{
  const phase=angle-Math.PI/2+i*Math.PI/2;
  return motionRotateVector([.78*Math.cos(phase),.78*Math.sin(phase),0],[1,0,0],tilt);
 });
}
function oughtPeerPoints(at,r,angle,tilt,camera){
 const art=objectSpatialPainter(at,r,camera,ctx,color('Ought'));
 return oughtPeerWorld(angle,tilt).map(art.project);
}
function drawOughtPeers(at,r,angle,colours,detail,tilt,camera,drawVertices=true){
 const art=objectSpatialPainter(at,r,camera,ctx,color('Ought'));
 const world=oughtPeerWorld(angle,tilt),pts=world.map((v,i)=>({...art.project(v),color:colours[i]}));
 const ring=Array.from({length:24},(_,i)=>{const t=i*2*Math.PI/24;
  return motionRotateVector([.78*Math.cos(t),.78*Math.sin(t),0],[1,0,0],tilt);});
 art.path(ring,.28,.8,color('Ought'),true);
 if(drawVertices){
  const opacity=typeof drawVertices==='number'?drawVertices:1;
  art.farToNear(world.map((v,i)=>({v,i})),p=>p.v).forEach(({v,i})=>
   art.node(v,detail>.7?.115:.14,opacity,colours[i]));
 }
 return pts;
}
