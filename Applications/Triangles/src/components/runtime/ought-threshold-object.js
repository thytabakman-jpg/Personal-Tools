/* Ought detail artwork: threshold. Shares the native spatial painter and detail identity. */
function paintOughtThresholdObject(state){
 const {d,art,nodes,node,chamber,link,pulse,a,b,o,phase}=state;
 // All actions meeting the baseline threshold entail target.
  art.face([[-.70,.15,-.52],[.32,.15,-.52],[.32,.15,.52],[-.70,.15,.52]],.18,.6);
  for(const q of [[-.56,-.31,-.36],[-.10,-.08,.35]]){node(q,.13);link(q,b);pulse(q,b);}
  node([-.35,.43,.12],.09,.38);chamber(b,.23);node(b,.12);
}
