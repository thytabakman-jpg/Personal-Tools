/* Ought detail artwork: proof. Shares the native spatial painter and detail identity. */
function paintOughtProofObject(state){
 const {d,art,nodes,node,chamber,link,pulse,a,b,o,phase}=state;
 // Premises and normative proof target as a proof tree.
  for(const p of [[-.55,-.35,-.30],[-.55,.35,.28]]){art.box(p,[.24,.19,.24],.32);link(p,o);}
  art.box(o,[.27,.23,.26],.40);link(o,b);art.box(b,[.29,.26,.26],.50);nodes.push(art.project(a),art.project(o),art.project(b));
}
