/* Ought detail artwork: nogap. Shares the native spatial painter and detail identity. */
function paintOughtNogapObject(state){
 const {d,art,nodes,node,chamber,link,pulse,a,b,o,phase}=state;
 // Same reduct; incompatible reason rankings remain possible.
  node(a,.14);for(const [i,q] of [[.48,-.29,-.32],[.48,.29,.35]].entries()){link(a,q,.48);art.box(q,[.39,.23,.30],.28);node([q[0]+.16,q[1]+(i?-.10:.10),q[2]],.09);node([q[0]-.16,q[1]-(i?-.10:.10),q[2]],.12);nodes.push(art.project(q));}
  
}
