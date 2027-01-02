/* Ought detail artwork: choice. Shares the native spatial painter and detail identity. */
function paintOughtChoiceObject(state){
 const {d,art,nodes,node,chamber,link,pulse,a,b,o,phase}=state;
 // Alternative choice cells with the same guaranteed outcome.
  node(a,.13);for(const q of [[-.05,-.37,-.32],[-.05,.37,.32]]){link(a,q);art.box(q,[.38,.33,.33],.22);node(q,.10);link(q,b);}
  chamber(b,.22);node(b,.12);
}
