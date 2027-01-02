/* Ought detail artwork: quotient. Shares the native spatial painter and detail identity. */
function paintOughtQuotientObject(state){
 const {d,art,nodes,node,chamber,link,pulse,a,b,o,phase}=state;
 // Distinct formulations map to the same equivalence class.
  for(const p of [[-.61,-.27,-.35],[-.61,.27,.35]]){node(p);link(p,b);pulse(p,b);}
  chamber(b,.29);node(b,.15);
}
