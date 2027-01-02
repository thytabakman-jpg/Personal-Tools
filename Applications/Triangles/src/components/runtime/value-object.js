/* Value: authored terminal artwork. Uses the shared camera and scene state. */
function paintValueObject(state){
 const {k,art,c,r,detail,t,pi,cyc,osc,unit,gate,smooth,fadeCycle,f,v,spatialLine,spatialNode,spatialLoop,spatialFace,spatial,spatialFarToNear,beamPath,shell,arrow,box,spatialPath,lab,seek,agent,actionSpatialRoutePaint,drawModalAlternatives}=state;

   // A stable value provides an orientation in a field of possible directions.
   // A faceted 3D compass crystal, not a set of planar rings.
   // Eight triangular surface facets enclose a real XYZ volume. Depth-sort
   // facets through the native camera so turning it changes visible surfaces.
   // The invariant north pole represents the guiding principle; three
   // independent choices orbit its lower hemisphere without moving that pole.
   const north=[0,.67,0],south=[0,-.57,0];
   const belt=[[.46,0,0],[0,0,.46],[-.46,0,0],[0,0,-.46]];
   const faces=[];
   for(let i=0;i<4;i++){
    const a=belt[i],b=belt[(i+1)%4];
    faces.push([north,a,b],[south,b,a]);
   }
   spatialFarToNear(faces,vertices=>vertices.reduce((sum,p)=>sum.map((x,j)=>x+p[j]/3),[0,0,0]))
    .forEach(vertices=>{
     const a=vertices[0],b=vertices[1],d=vertices[2];
     const u=b.map((x,j)=>x-a[j]),v=d.map((x,j)=>x-a[j]);
     const normal=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]];
     const len=Math.hypot(...normal)||1;
     const light=[.45,.72,.53],lightLength=Math.hypot(...light);
     const lighting=Math.abs((normal[0]*light[0]+normal[1]*light[1]+normal[2]*light[2])/(len*lightLength));
     spatialFace(vertices,.045+.075*lighting,.24+.34*lighting,.8);
    });
   // The centre-to-pole needle is three-dimensional and never follows a choice.
   spatialLine(south,north,.86,1.9);
   spatialNode(north,.105,.97);spatialNode(south,.065,.58);
   // A quiet transverse compass reference gives the crystal a legible
   // orientation from oblique views without thickening its surfaces.
   spatialLoop([0,0,0],.50,'xz',.16);
   const choices=[[-.62,-.22,-.27],[.59,-.24,-.31],[.03,-.28,.66]];
   const phase=reduced?.70:cyc(t*.12),chosen=Math.min(2,Math.floor(phase*3));
   for(let i=0;i<choices.length;i++){
    const q=choices[i],active=i===chosen;
    spatialLine([0,-.12,0],q,active?.82:.28,active?1.6:.9);
    spatialNode(q,active?.095:.055,active?.96:.45);
    if(active)seek([[0,-.12,0],q],reduced?1:unit((phase-i/3)*3),c,.07);
   }
   lab([0,.79],'Stable principle · changing choices');
}
